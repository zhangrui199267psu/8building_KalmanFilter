"""Item 11: adaptive (strong-tracking) vs standard joint EKF for within-record tracking.
Synthetic records with known abrupt and reversible changes, driven by the measured 2011-04-07 base
motion (EW); filters compared on tracking error, delay and steady-state scatter; then both applied
to the measured records.   python item11_aekf_tracking.py  -> results/item11_aekf.json"""
import json, sys, time
import numpy as np
from scipy import linalg
from multiprocessing import Pool
from bldg.io import MASS
from bldg.modelsel import prep, FSd
from bldg.batch import state_matrices, frame_damping
from bldg.tracking import Tracker
import item6_tracking as I6

dt = 1 / FSd
QS = [1e-6, 1e-5, 1e-4, 1e-3]          # EKF random-walk intensities (selected by innovation likelihood)
LAMS = [1.01, 1.05, 1.2]               # AEKF fading-factor bounds
Q_AEKF = 1e-6


def simulate(sk, eta, kd, cd, ag, seed=0, noise=0.05):
    N = len(ag); x = np.zeros(14); Y = np.zeros((3, N)); last = None
    for k in range(N):
        key = (round(sk[k], 6), round(eta[k], 6))
        if key != last:
            kk = (I6.K_REF * sk[k])[None]; cf = frame_damping(MASS, kk, np.array([0.005])); sc = np.ones(7); sc[0] = eta[k]
            A = state_matrices(MASS, kk + sc * kd, cf + sc * cd)[0]; Ad = linalg.expm(A * dt)
            Bd = np.linalg.solve(A, (Ad - np.eye(14)) @ np.r_[np.zeros(7), -np.ones(7)]); last = key
        Y[:, k] = [A[8] @ x, A[12] @ x, x[6] - x[5]]; x = Ad @ x + Bd * ag[k]
    return Y + noise * Y.std(1)[:, None] * np.random.default_rng(seed).standard_normal(Y.shape)


def scenarios(t):
    T0 = 40.0
    ramp = lambda a, b: np.clip((t - a) / (b - a), 0, 1)
    return {
        "damper rupture": (np.ones_like(t), 1 - ramp(T0, T0 + 0.5)),
        "stiffness drop": (1 - 0.2 * ramp(T0, T0 + 0.5), np.ones_like(t)),
        "rupture + drop": (1 - 0.2 * ramp(T0, T0 + 0.5), 1 - ramp(T0, T0 + 0.5)),
        "reversible softening": (1 - 0.15 * (ramp(30, 32) - ramp(50, 55)), np.ones_like(t)),
        "constant": (np.ones_like(t), np.ones_like(t)),
    }


def metrics(est, true, t, sd=None):
    e = est - true
    jump = np.abs(np.diff(true)).max() > 1e-3
    out = {"rmse": float(np.sqrt(np.mean(e[t > 5] ** 2)))}
    if jump:
        i0 = np.argmax(np.abs(np.diff(true)) > 0); a, b = true[0], true[-1] if abs(true[-1]-true[0]) > 1e-3 else true[np.argmax(np.abs(true - true[0]))]
        half = a + 0.5 * (b - a)
        idx = np.where((t > t[i0] - 10) & (np.sign(est - half) == np.sign(b - half)))[0]
        out["t50"] = float(t[idx[0]] - t[i0]) if len(idx) else None   # <0: smoother anticipates
    calm = (t > 5) & (np.abs(true - true[0]) < 1e-6) & (t < 25)
    out["sd_pre"] = float(np.std(est[calm])) if calm.any() else None
    if sd is not None:
        out["cover90"] = float(np.mean(np.abs(e[t > 5]) < 1.645 * sd[t > 5]))
    return out


def run_case(arg):
    name, kind, par, seed = arg
    e, kd, cd = I6.laws("2011-04-07")
    ag = prep(e.a0); t = np.arange(len(ag)) * dt
    sk, eta = scenarios(t)[name]
    Y = simulate(sk, eta, kd, cd, ag, seed)
    tr = Tracker(I6.K_REF, kd, cd, Y, ag, dt, 0.005)
    th0, P0 = np.array([0.0, 1.0]), np.array([0.1, 0.25])
    def safe(**kw):
        try:
            o = tr.run(th0, P0, **kw)
            return o if np.isfinite(o["loglik"]) else None
        except (np.linalg.LinAlgError, ValueError, FloatingPointError):
            return None
    if kind == "EKF":
        cands = [(q, safe(q=q, r_rel=[0.05] * 3)) for q in QS]
    else:
        cands = [(lm, safe(q=Q_AEKF, r_rel=[0.05] * 3, lam_max=lm)) for lm in LAMS]
    cands = [c for c in cands if c[1] is not None]
    sel, o = max(cands, key=lambda c: c[1]["loglik"])
    res = {"scenario": name, "filter": kind, "seed": seed, "selected": sel, "loglik": float(o["loglik"])}
    for mode in ("filt", "smooth"):
        sk_est = np.exp(o[mode][:, 0]); eta_est = o[mode][:, 1]
        sdk = o[mode + "_sd"][:, 0] * sk_est; sde = o[mode + "_sd"][:, 1]
        res[mode] = {"sk": metrics(sk_est, sk, t, sdk), "eta": metrics(eta_est, eta, t, sde)}
    if seed == 0:
        res["trace"] = {"t": t[::5].tolist(), "true_sk": sk[::5].tolist(), "true_eta": eta[::5].tolist(),
                        "sk_f": np.exp(o["filt"][::5, 0]).tolist(), "eta_f": o["filt"][::5, 1].tolist(),
                        "sk_s": np.exp(o["smooth"][::5, 0]).tolist(), "eta_s": o["smooth"][::5, 1].tolist(),
                        "lam": o["lam"][::5].tolist()}
    return res


if __name__ == "__main__":
    t0 = time.time()
    seeds = [0, 1, 2] if len(sys.argv) < 2 else list(range(int(sys.argv[1])))
    jobs = [(s, k, None, sd) for s in ["damper rupture", "stiffness drop", "rupture + drop", "reversible softening", "constant"]
            for k in ("EKF", "AEKF") for sd in seeds]
    res = []
    with Pool(4) as pool:
        for r in pool.imap_unordered(run_case, jobs):
            res.append(r)
            print("done", r["scenario"], r["filter"], r["seed"], "%.0f s" % (time.time() - t0), flush=True)
    json.dump({"synthetic": res}, open("results/item11_aekf.json", "w"))
    for r in res:
        if r["seed"] == 0 or True:
            f, s = r["filt"], r["smooth"]
            print("%-21s %-4s s%d sel=%-7g | filt eta rmse %.3f t50 %s sk rmse %.4f t50 %s | smooth eta rmse %.3f sk rmse %.4f cov %.2f/%.2f sdpre %.4f" % (
                r["scenario"], r["filter"], r["seed"], r["selected"], f["eta"]["rmse"], f["eta"].get("t50"), f["sk"]["rmse"], f["sk"].get("t50"),
                s["eta"]["rmse"], s["sk"]["rmse"], s["eta"]["cover90"], s["sk"]["cover90"], s["sk"]["sd_pre"] or -1))
    print("time %.0f s" % (time.time() - t0))
