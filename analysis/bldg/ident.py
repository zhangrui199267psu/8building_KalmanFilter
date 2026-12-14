"""System identification: damper constitutive fits, output-error (prediction-error) identification
of the global model with parameter covariance, and an adaptive extended Kalman filter (AEKF)."""
from __future__ import annotations
from dataclasses import replace
import numpy as np
from scipy import optimize, linalg
from .model import Building, simulate, drifts, chain
from .io import velocity, FS


# ----------------------------------------------------------------- damper models
def fit_kelvin(u, f, fs=FS):
    """F = cd*v + kd*u  (linear Kelvin / equivalent-linear oil damper)."""
    v = velocity(u, fs)
    A = np.c_[v, u]
    th, *_ = np.linalg.lstsq(A, f, rcond=None)
    r = f - A @ th
    r2 = 1 - r.var() / f.var()
    s2 = r.var()
    cov = s2 * np.linalg.pinv(A.T @ A)
    return {"cd": th[0], "kd": th[1], "r2": r2, "se_cd": np.sqrt(cov[0, 0]), "se_kd": np.sqrt(cov[1, 1]),
            "v": v, "fit": A @ th}


def fit_maxwell(u, f, fs=FS):
    """Oil damper (dashpot cd) in series with brace/oil-column stiffness kb:
       dF/dt = kb*(v - F/cd). Fitted by output error on F."""
    v = velocity(u, fs)
    dt = 1 / fs

    def sim(th):
        cd, kb = np.exp(th)
        a = np.exp(-kb / cd * dt)
        F = np.zeros_like(f)
        g = cd * (1 - a)
        for i in range(1, len(f)):
            F[i] = a * F[i - 1] + g * v[i]
        return F
    k0 = fit_kelvin(u, f, fs)
    th0 = np.log([max(k0["cd"], 1e4) * 1.2, max(k0["kd"], 1e5) * 5])
    res = optimize.least_squares(lambda th: sim(th) - f, th0, x_scale=1.0)
    F = sim(res.x)
    return {"cd": np.exp(res.x[0]), "kb": np.exp(res.x[1]), "r2": 1 - (f - F).var() / f.var(), "fit": F}


# ----------------------------------------------------------------- output error
CHANNELS = ("a4", "a8", "u1", "u7")
GROUPS = [[0], [1], [2, 3], [4, 5], [6]]  # story-stiffness groups (stories 3-4 and 5-6 share sections)


def predict(b: Building, ev, eta=None):
    u, v, a = simulate(b, ev.a0, 1 / FS)
    d = drifts(u)
    return {"a4": a[1], "a8": a[5], "u1": d[0], "u7": d[6], "u": u, "v": v, "a": a}


def nrmse(y, yhat):
    return np.sqrt(np.mean((y - yhat) ** 2)) / np.sqrt(np.mean(y ** 2))


def output_error(base: Building, ev, free=("k", "zeta"), channels=CHANNELS, skip=2.0,
                 eta_story1=None, groups=None, init=None):
    """Prediction-error identification. Unknowns (log-scale): story stiffness k (grouped by
    `groups`), frame damping ratio zeta, and optionally the efficiency factor eta of the 1F dampers.
    Returns dict with estimates, 1-sigma std (from J'J), fit metrics and the fitted Building."""
    groups = groups or [[i] for i in range(7)]
    i0 = int(skip * FS)
    meas = {c: getattr(ev, c)[i0:] for c in channels}
    w = {c: 1 / np.sqrt(np.mean(meas[c] ** 2)) for c in channels}
    names = []
    th0 = []
    if "k" in free:
        for g in groups:
            names.append("k" + "".join(str(i + 1) for i in g)); th0.append(np.log(np.mean(base.k[g])))
    if "zeta" in free:
        names.append("zeta"); th0.append(np.log(base.zeta))
    if "eta1" in free:
        names.append("eta1"); th0.append(np.log(0.3))
    if "eta_up" in free:
        names.append("eta_up"); th0.append(np.log(1.0))
    if "sk" in free:
        names.append("sk"); th0.append(0.0)
    th0 = np.array(th0)
    for nm, val in (init or {}).items():
        th0[names.index(nm)] = np.log(val)

    def build(th):
        b = replace(base, k=base.k.copy(), nd=base.nd.copy())
        j = 0
        if "k" in free:
            for g in groups:
                b.k[g] = np.exp(th[j]); j += 1
        if "zeta" in free:
            b.zeta = np.exp(th[j]); j += 1
        if "eta1" in free:
            b.nd[0] = base.nd[0] * np.exp(th[j]); j += 1
        if "eta_up" in free:
            b.nd[1:] = base.nd[1:] * np.exp(th[j]); j += 1
        if "sk" in free:
            b.k = b.k * np.exp(th[j]); j += 1
        return b

    def resid(th):
        p = predict(build(th), ev)
        return np.concatenate([w[c] * (p[c][i0:] - meas[c]) for c in channels])

    sol = optimize.least_squares(resid, th0, method="trf", x_scale="jac", max_nfev=400)
    J = sol.jac
    r = sol.fun
    dof = max(len(r) - len(th0), 1)
    # effective number of independent samples (band-limited, correlated residuals): N_eff ~ 2*B*T
    neff = 2 * 10.0 * (len(meas[channels[0]]) / FS) * len(channels)
    s2 = (r @ r) / dof * (len(r) / neff)
    cov = s2 * np.linalg.pinv(J.T @ J)
    est = np.exp(sol.x)
    std = est * np.sqrt(np.diag(cov))   # delta method on log-parameters
    b = build(sol.x)
    p = predict(b, ev)
    fit = {c: {"nrmse": nrmse(meas[c], p[c][i0:]),
               "peak_err": (np.abs(p[c][i0:]).max() - np.abs(meas[c]).max()) / np.abs(meas[c]).max()}
           for c in channels}
    cor = cov / np.sqrt(np.outer(np.diag(cov), np.diag(cov)))
    return {"names": names, "est": est, "std": std, "cov_log": cov, "corr": cor, "building": b,
            "fit": fit, "pred": p, "cost": sol.cost, "theta": sol.x}


# ----------------------------------------------------------------- adaptive EKF
def aekf(base: Building, ev, channels=("a4", "a8", "u1", "u7"), q=1e-9, r_rel=0.05,
         lam_max=1.002, rho=0.95, p0_par=0.5, groups=None, decim=2):
    """Adaptive EKF (strong-tracking fading factor, Zhou & Frank 1996) on the global 7-DOF model.
    State: [u(7), v(7), log k_g, log zeta]. Discrete propagation by ZOH of the linearised
    structural part; parameter Jacobians by finite differences. Measurement noise R is set to
    (r_rel * RMS of each channel)^2, i.e. a 5 % RMS noise level."""
    groups = groups or [[i] for i in range(7)]
    n = 7
    npar = len(groups) + 1
    nx = 2 * n + npar
    fs = FS / decim
    dt = 1 / fs
    sl = slice(None, None, decim)
    y = np.vstack([getattr(ev, c)[sl] for c in channels])
    ag = ev.a0[sl]
    R = np.diag((r_rel * np.sqrt(np.mean(y ** 2, axis=1))) ** 2)
    x = np.zeros(nx)
    x[2 * n:2 * n + len(groups)] = [np.log(np.mean(base.k[g])) for g in groups]
    x[-1] = np.log(base.zeta)
    P = np.diag(np.r_[np.full(2 * n, 1e-6), np.full(npar, p0_par ** 2)])
    Q = np.diag(np.r_[np.full(2 * n, 1e-12), np.full(npar, q)])

    def bld(th):
        b = replace(base, k=base.k.copy())
        for j, g in enumerate(groups):
            b.k[g] = np.exp(th[j])
        b.zeta = np.exp(th[-1])
        return b

    def mats(th):
        A = bld(th).state_matrix()
        Bv = np.r_[np.zeros(n), -np.ones(n)]
        return A, Bv

    def h(xs, A, a_g):
        u, v = xs[:n], xs[n:2 * n]
        acc = A[n:, :n] @ u + A[n:, n:] @ v  # relative acc + (-ag) -> absolute = this
        out = {"a4": acc[1], "a8": acc[5], "u1": u[0], "u7": u[6] - u[5]}
        return np.array([out[c] for c in channels])

    hist = np.zeros((len(ag), nx)); lam_hist = np.ones(len(ag))
    V = None
    eps = 1e-4
    for k in range(len(ag) - 1):
        th = x[2 * n:]
        A, Bv = mats(th)
        Ad = linalg.expm(A * dt)
        Bd = np.linalg.solve(A, (Ad - np.eye(2 * n)) @ Bv)
        xs = x[:2 * n]
        xs_new = Ad @ xs + Bd * ag[k]
        # Jacobian wrt parameters by finite differences
        F = np.eye(nx)
        F[:2 * n, :2 * n] = Ad
        for j in range(npar):
            thp = th.copy(); thp[j] += eps
            Ap, _ = mats(thp)
            Adp = linalg.expm(Ap * dt)
            Bdp = np.linalg.solve(Ap, (Adp - np.eye(2 * n)) @ Bv)
            F[:2 * n, 2 * n + j] = ((Adp @ xs + Bdp * ag[k]) - xs_new) / eps
        xp = np.r_[xs_new, th]
        Ap_, _ = mats(th)
        yp = h(xp, Ap_, ag[k + 1])
        H = np.zeros((len(channels), nx))
        for j in range(nx):
            dx = np.zeros(nx); step = eps if j >= 2 * n else 1e-6
            dx[j] = step
            Aj, _ = mats(xp[2 * n:] + dx[2 * n:]) if j >= 2 * n else (Ap_, None)
            H[:, j] = (h(xp + dx, Aj, ag[k + 1]) - yp) / step
        innov = y[:, k + 1] - yp
        # strong-tracking fading factor
        V = np.outer(innov, innov) if V is None else (rho * V + np.outer(innov, innov)) / (1 + rho)
        Pp0 = F @ P @ F.T
        N = V - H @ Q @ H.T - R
        Mtr = np.trace(H @ Pp0 @ H.T)
        lam = np.clip(np.trace(N) / Mtr if Mtr > 0 else 1.0, 1.0, lam_max)
        Pp = lam * Pp0 + Q
        S = H @ Pp @ H.T + R
        Kk = Pp @ H.T @ np.linalg.inv(S)
        x = xp + Kk @ innov
        IKH = np.eye(nx) - Kk @ H
        P = IKH @ Pp @ IKH.T + Kk @ R @ Kk.T
        hist[k + 1] = x; lam_hist[k + 1] = lam
    th = x[2 * n:]
    std = np.sqrt(np.diag(P)[2 * n:])
    return {"building": bld(th), "theta": th, "std_log": std, "hist": hist, "lambda": lam_hist,
            "fs": fs}
