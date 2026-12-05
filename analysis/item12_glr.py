"""Item 12: proposed GLR-gated adaptive Kalman filter-smoother vs EKF+RTS (likelihood-tuned q) and the
strong-tracking AEKF. (a) synthetic records with known changes; (b) measured records: leave-one-channel-out
prediction (track with two channels, predict the third from the smoothed states and parameters).
    python item12_glr.py [EW|NS] -> results/item12_glr_<dir>.json"""
import json, sys, time
import numpy as np
from multiprocessing import Pool
import item6_tracking as I6
import item11_aekf_tracking as M
from bldg.modelsel import prep
from bldg.tracking import Tracker, detect_and_smooth

DIR = I6.DIR
dt = I6.dt
QS = [1e-6, 1e-5, 1e-4, 1e-3]; RS = [0.1, 0.2, 0.3]; LAMS = [1.002, 1.01, 1.05]
Q_BASE = 1e-5; THR = 30.0
TH0, P0 = np.array([0.0, 1.0]), np.array([0.1, 0.25])


def safe(tr, **kw):
    try:
        o = tr.run(TH0, P0, **kw)
        return o if np.isfinite(o["loglik"]) and np.all(np.isfinite(o["smooth"])) else None
    except (np.linalg.LinAlgError, ValueError, FloatingPointError):
        return None


def fit(tr, method, rs):
    """Tune each method on the data it sees (innovation likelihood); return best output and settings."""
    c = []
    for r in rs:
        if method == "EKF":
            c += [((q, r), safe(tr, q=q, r_rel=[r] * len(tr.chans))) for q in QS]
        elif method == "AEKF":
            c += [((lm, r), safe(tr, q=1e-6, r_rel=[r] * len(tr.chans), lam_max=lm)) for lm in LAMS]
        else:
            try:
                o = detect_and_smooth(tr, TH0, P0, Q_BASE, [r] * len(tr.chans), threshold=THR)
            except (np.linalg.LinAlgError, ValueError):
                o = None
            c.append(((THR, r), o if o is not None and np.all(np.isfinite(o["smooth"])) else None))
    c = [x for x in c if x[1] is not None]
    return max(c, key=lambda x: x[1]["loglik"]) if c else (None, None)


def synth_job(arg):
    scen, method, seed = arg
    e, kd, cd = I6.laws("2011-04-07"); ag = prep(e.a0); t = np.arange(len(ag)) * dt
    sk, eta = M.scenarios(t)[scen]; Y = M.simulate(sk, eta, kd, cd, ag, seed)
    tr = Tracker(I6.K_REF, kd, cd, Y, ag, dt, 0.005)
    sel, o = fit(tr, method, [0.05])
    res = {"scenario": scen, "method": method, "seed": seed, "sel": sel}
    for mode in ("filt", "smooth"):
        ske = np.exp(o[mode][:, 0]); ete = o[mode][:, 1]
        res[mode] = {"sk": M.metrics(ske, sk, t, o[mode + "_sd"][:, 0] * ske), "eta": M.metrics(ete, eta, t, o[mode + "_sd"][:, 1])}
    if method == "GLR":
        res["detections"] = [{"t0": float(t[d["k0"]]), "t_det": float(t[d["k"]]), "nu": d["nu"], "sd": d["sd"], "T": d["T"]} for d in o["detections"]]
    if seed == 0:
        res["trace"] = {"t": t[::5].tolist(), "true_sk": sk[::5].tolist(), "true_eta": eta[::5].tolist(),
                        "sk": np.exp(o["smooth"][::5, 0]).tolist(), "eta": o["smooth"][::5, 1].tolist(),
                        "sk_sd": o["smooth_sd"][::5, 0].tolist(), "eta_sd": o["smooth_sd"][::5, 1].tolist()}
    return res


def dispatch(j):
    return j[0], (synth_job(j[1]) if j[0] == "S" else real_job(j[1]))


def real_job(arg):
    name, method, held = arg
    e, kd, cd = I6.laws(name)
    Y = np.vstack([prep(e.a4), prep(e.a8), prep(e.u7)]); ag = prep(e.a0)
    t = np.arange(Y.shape[1]) * dt
    chans = [c for c in range(3) if c != held]
    tr = Tracker(I6.K_REF, kd, cd, Y[chans], ag, dt, 0.005, chans=chans)
    sel, o = fit(tr, method, I6.RS)
    if o is None:
        return {"event": name, "method": method, "held": held, "failed": True}
    th = np.c_[o["smooth"]]; x = o["x_smooth"]
    tr_full = Tracker(I6.K_REF, kd, cd, Y, ag, dt, 0.005)
    yp = tr_full.predict_channels(th, x)
    m = t > 5
    nrmse = float(np.sqrt(np.mean((Y[held, m] - yp[held, m]) ** 2)) / np.sqrt(np.mean(Y[held, m] ** 2)))
    fitn = [float(np.sqrt(np.mean((Y[c, m] - yp[c, m]) ** 2)) / np.sqrt(np.mean(Y[c, m] ** 2))) for c in chans]
    res = {"event": name, "method": method, "held": held, "sel": sel, "nrmse_held": nrmse, "nrmse_fit": fitn,
           "loglik": float(o["loglik"]), "sk_med": float(np.exp(np.median(th[:, 0]))), "eta_med": float(np.median(th[:, 1]))}
    if method == "GLR":
        res["detections"] = [{"t0": float(t[d["k0"]]), "nu": d["nu"], "sd": d["sd"], "T": d["T"]} for d in o["detections"]]
    return res


if __name__ == "__main__":
    t0 = time.time()
    events = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    jobs = []
    if DIR == "EW":
        jobs += [("S", (s, m, sd)) for s in ["damper rupture", "stiffness drop", "rupture + drop", "reversible softening", "constant"]
                 for m in ("EKF", "GLR") for sd in (0, 1, 2)]
    jobs += [("R", (ev, m, h)) for ev in events for m in ("EKF", "AEKF", "GLR") for h in (0, 1, 2)]
    out = {"synthetic": [], "real": []}
    cache = f"results/item12_cache_{DIR}.jsonl"
    done = {}
    try:
        for line in open(cache):
            kind, key, r = json.loads(line); done[key] = (kind, r)
    except FileNotFoundError:
        pass
    keyf = lambda j: j[0] + "|" + "|".join(map(str, j[1]))
    for j in jobs:
        if keyf(j) in done:
            kind, r = done[keyf(j)]; out["synthetic" if kind == "S" else "real"].append(r)
    todo = [j for j in jobs if keyf(j) not in done]
    with Pool(4) as pool, open(cache, "a") as fc:
        for (kind, r), j in zip(pool.imap(dispatch, todo), todo):
            fc.write(json.dumps([kind, keyf(j), r]) + "\n"); fc.flush()
            out["synthetic" if kind == "S" else "real"].append(r)
            print("done", kind, r.get("scenario", r.get("event")), r["method"], r.get("seed", r.get("held")), "%.0f s" % (time.time() - t0), flush=True)
    json.dump(out, open(f"results/item12_glr_{DIR}.json", "w"))
    print("time %.0f s" % (time.time() - t0))
