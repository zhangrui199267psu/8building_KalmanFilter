"""Item 3: selection of the oil-damper constitutive law from measured force-deformation records.

Candidate laws (single device, deformation u, rate v):
  K    Kelvin                    F = c v + k u
  PK   power-law Kelvin          F = c sgn(v)|v|^a + k u
  M    Maxwell                   dF/dt = kb (v - F/c)
  MP   Maxwell, power dashpot    dF/dt = kb (v - sgn(F)(|F|/c)^(1/a))
  SLS  standard linear solid     F = ke u + Maxwell(c, kb)
  MG   Maxwell with lost motion  Maxwell driven by backlash(u, gap g)
Fits share parameters across all supplied records (amplitude-independent law). Model comparison
by BIC with an effective sample size N_eff = 2 B T per record (B = 10 Hz bandwidth), i.e. the
Laplace approximation of the log-evidence under correlated, band-limited residuals."""
from __future__ import annotations
import numpy as np
from scipy import optimize
from .io import velocity, FS

LAWS = {
    "K": ["c", "k"],
    "PK": ["c", "k", "a"],
    "M": ["c", "kb"],
    "MP": ["c", "kb", "a"],
    "SLS": ["c", "kb", "ke"],
    "MG": ["c", "kb", "g"],
}


def backlash(u, g):
    out = np.empty_like(u)
    y = u[0]
    for i, x in enumerate(u):
        if x - y > g / 2:
            y = x - g / 2
        elif y - x > g / 2:
            y = x + g / 2
        out[i] = y
    return out


def maxwell(v, c, kb, a=1.0, dt=1 / FS):
    """Implicit (backward-Euler + Newton) integration, robust for any a > 0."""
    F = np.zeros_like(v)
    f = 0.0
    inv = 1.0 / a
    for i in range(1, len(v)):
        fn = f
        for _ in range(6):
            g = np.sign(fn) * (abs(fn) / c) ** inv
            dg = inv / c * (abs(fn) / c) ** (inv - 1) if fn != 0 else (1 / c if a == 1 else 1e3 / c)
            r = fn - f - dt * kb * (v[i] - g)
            fn = fn - r / (1 + dt * kb * dg)
        f = fn
        F[i] = f
    return F


def predict(law, p, u, v):
    if law == "K":
        return p["c"] * v + p["k"] * u
    if law == "PK":
        return p["c"] * np.sign(v) * np.abs(v) ** p["a"] + p["k"] * u
    if law == "M":
        return maxwell(v, p["c"], p["kb"])
    if law == "MP":
        return maxwell(v, p["c"], p["kb"], p["a"])
    if law == "SLS":
        return p["ke"] * u + maxwell(v, p["c"], p["kb"])
    if law == "MG":
        ub = backlash(u, p["g"])
        return maxwell(np.gradient(ub, 1 / FS), p["c"], p["kb"])
    raise ValueError(law)


X0 = {"c": 3e5, "k": 2e6, "kb": 4e6, "a": 0.6, "ke": 5e5, "g": 1e-3}
LOG = {"c", "k", "kb", "ke", "g"}


def fit(law, records, x0=None):
    """records: list of (u, f). Shared parameters; residuals weighted by record RMS."""
    names = LAWS[law]
    data = [(u, velocity(u), f, 1 / np.sqrt(np.mean(f ** 2))) for u, f in records]
    th0 = np.array([np.log((x0 or X0)[n]) if n in LOG else (x0 or X0)[n] for n in names])

    def unpack(th):
        return {n: (np.exp(t) if n in LOG else t) for n, t in zip(names, th)}

    def res(th):
        p = unpack(th)
        return np.concatenate([w * (predict(law, p, u, v) - f) for u, v, f, w in data])

    best = None
    starts = [th0]
    if "a" in names:
        for a in (0.3, 1.0, 2.0):
            t = th0.copy(); t[names.index("a")] = a; starts.append(t)
    if "g" in names:
        for g in (2e-4, 3e-3):
            t = th0.copy(); t[names.index("g")] = np.log(g); starts.append(t)
    for s in starts:
        lb = np.array([0.05 if n == "a" else -np.inf for n in names])
        ub = np.array([3.0 if n == "a" else np.inf for n in names])
        try:
            r = optimize.least_squares(res, np.clip(s, lb + 1e-9, ub - 1e-9), bounds=(lb, ub), x_scale=1.0, max_nfev=200)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    p = unpack(best.x)
    out = {"law": law, "params": p, "records": []}
    logL, n_eff_tot = 0.0, 0.0
    for u, v, f, w in data:
        fh = predict(law, p, u, v)
        sse = np.sum((f - fh) ** 2)
        n_eff = 2 * 10.0 * len(f) / FS
        logL += -0.5 * n_eff * np.log(sse / len(f))
        n_eff_tot += n_eff
        out["records"].append({"nrmse": float(np.sqrt(sse / np.sum(f ** 2))), "r2": float(1 - sse / np.sum((f - f.mean()) ** 2))})
    k = len(names) + len(data)            # law parameters + one noise variance per record
    out["logL"] = logL
    out["bic"] = -2 * logL + k * np.log(n_eff_tot)
    out["log_evidence_laplace"] = -out["bic"] / 2
    return out
