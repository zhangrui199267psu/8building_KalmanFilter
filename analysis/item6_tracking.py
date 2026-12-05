"""Item 6: within-record Kalman tracking (joint EKF + RTS smoother) of frame stiffness and 1F damper
efficiency; synthetic validation; noise intensities by maximum innovation likelihood.
    python item6_tracking.py [EW|NS]  -> results/item6_tracking_<dir>.json/.npz"""
import json, sys, time
import numpy as np
from scipy import linalg
from multiprocessing import Pool
from bldg.io import load_event, MASS
from bldg.ident import fit_kelvin
from bldg.modelsel import prep, FSd
from bldg.batch import state_matrices, frame_damping
from bldg.tracking import Tracker

DIR = sys.argv[1] if len(sys.argv) > 1 else "EW"
R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"]) if DIR == "EW" else np.array(json.load(open("results/item9_ns.json"))["k_ref"])
REF1F = {"2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
QS = [1e-5, 1e-4, 1e-3]; RS = [0.1, 0.2, 0.3]
dt = 1 / FSd


def laws(name):
    e = load_event(name, direction=DIR); er = load_event(REF1F[name], direction=DIR)
    d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
    return e, np.r_[d1["kd"], [d7["kd"]] * 6] * 4, np.r_[d1["cd"], [d7["cd"]] * 6] * 4


def run_event(name):
    e, kd, cd = laws(name)
    y = np.vstack([prep(e.a4), prep(e.a8), prep(e.u7)]); ag = prep(e.a0)
    tr = Tracker(K_REF, kd, cd, y, ag, dt, 0.005)
    best = None; grid = []
    for q in QS:
        for r in RS:
            o = tr.run(np.array([0.0, 1.0]), np.array([0.1, 0.25]), q, [r] * 3)
            grid.append((q, r, o["loglik"]))
            if best is None or o["loglik"] > best[2]["loglik"]:
                best = (q, r, o)
    q, r, o = best
    env = np.sqrt(np.convolve(y[1] ** 2, np.ones(int(5 / dt)) / int(5 / dt), "same"))   # 5-s RMS envelope at 8F
    # responses reconstructed with the smoothed state
    return {"event": name, "q": q, "r": r, "grid": grid, "t": (np.arange(y.shape[1]) * dt).tolist(),
            "lsk": o["smooth"][:, 0].tolist(), "lsk_sd": o["smooth_sd"][:, 0].tolist(),
            "eta": o["smooth"][:, 1].tolist(), "eta_sd": o["smooth_sd"][:, 1].tolist(), "env8": env.tolist()}


def synthetic():
    e, kd, cd = laws("2011-04-07")
    ag = prep(e.a0); N = len(ag); t = np.arange(N) * dt
    out = {}
    cases = {"constant": (np.ones(N), np.ones(N)), "stiffness step": (np.where(t < 40, 1, 0.8), np.ones(N)),
             "damper loss": (np.ones(N), np.where(t < 40, 1.0, 0.0)), "both": (np.where(t < 40, 1, 0.8), np.where(t < 40, 1.0, 0.0))}
    for name, (sk, eta) in cases.items():
        x = np.zeros(14); Y = np.zeros((3, N)); last = None
        for k in range(N):
            key = (sk[k], eta[k])
            if key != last:
                kk = (K_REF * sk[k])[None]; cf = frame_damping(MASS, kk, np.array([0.005])); sc = np.ones(7); sc[0] = eta[k]
                A = state_matrices(MASS, kk + sc * kd, cf + sc * cd)[0]; Ad = linalg.expm(A * dt)
                Bd = np.linalg.solve(A, (Ad - np.eye(14)) @ np.r_[np.zeros(7), -np.ones(7)]); last = key
            Y[:, k] = [A[8] @ x, A[12] @ x, x[6] - x[5]]; x = Ad @ x + Bd * ag[k]
        Y += 0.05 * Y.std(1)[:, None] * np.random.default_rng(0).standard_normal(Y.shape)
        res = {}
        for params in [("lsk",), ("lsk", "eta")]:
            tr = Tracker(K_REF, kd, cd, Y, ag, dt, 0.005, params=params)
            best = None
            for q in QS:
                o = tr.run(np.array([0.0, 1.0][:len(params)]), np.array([0.1, 0.25][:len(params)]), q, [0.05] * 3)
                if best is None or o["loglik"] > best[1]["loglik"]:
                    best = (q, o)
            res["+".join(params)] = {"q": best[0], "lsk": best[1]["smooth"][:, 0].tolist(),
                                     "eta": best[1]["smooth"][:, 1].tolist() if len(params) > 1 else None}
        out[name] = {"true_sk": sk.tolist(), "true_eta": eta.tolist(), **res}
    return out


if __name__ == "__main__":
    t0 = time.time()
    events = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    with Pool(4) as pool:
        res = pool.map(run_event, events)
    out = {"events": {r["event"]: r for r in res}}
    if DIR == "EW":
        out["synthetic"] = synthetic()
    json.dump(out, open(f"results/item6_tracking_{DIR}.json", "w"))
    for r in res:
        lsk = np.array(r["lsk"]); eta = np.array(r["eta"]); env = np.array(r["env8"])
        strong = env > 0.5 * env.max()
        print(r["event"], "q*", r["q"], "r*", r["r"], "sk median %.3f strong %.3f quiet %.3f" % (np.exp(np.median(lsk)), np.exp(np.median(lsk[strong])), np.exp(np.median(lsk[~strong]))),
              "eta median %.2f" % np.median(eta), "corr(lnsk, ln env) %.2f" % np.corrcoef(lsk[env > 0], np.log(env[env > 0]))[0, 1])
    print("time %.0f s" % (time.time() - t0))
