"""Review point 10: joint EKF-RTS tracker with an extended (q, r) grid (EW).
    python review_tracker_grid.py -> results/review_tracker_grid.json"""
import json, time
import numpy as np
from multiprocessing import Pool
import item6_tracking as T
from bldg.modelsel import prep
from bldg.tracking import Tracker

QS = [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1]
RS = [0.03, 0.05, 0.1, 0.2, 0.3]


def summary(o, env):
    lsk = o["smooth"][:, 0]; eta = o["smooth"][:, 1]; strong = env > 0.5 * env.max()
    return {"sk_strong": float(np.exp(np.median(lsk[strong]))), "sk_quiet": float(np.exp(np.median(lsk[~strong]))),
            "eta_strong": float(np.median(eta[strong])),
            "corr": float(np.corrcoef(lsk[env > 0], np.log(env[env > 0]))[0, 1])}


def job(args):
    name, q, r = args
    e, kd, cd = T.laws(name)
    y = np.vstack([prep(e.a4), prep(e.a8), prep(e.u7)]); ag = prep(e.a0)
    tr = Tracker(T.K_REF, kd, cd, y, ag, T.dt, 0.005)
    o = tr.run(np.array([0.0, 1.0]), np.array([0.1, 0.25]), q, [r] * 3)
    env = np.sqrt(np.convolve(y[1] ** 2, np.ones(int(5 / T.dt)) / int(5 / T.dt), "same"))
    return {"event": name, "q": q, "r": r, "loglik": float(o["loglik"]), **summary(o, env)}


if __name__ == "__main__":
    t0 = time.time()
    ev = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    jobs = [(n, q, r) for n in ev for q in QS for r in RS]
    with Pool(4) as p:
        res = p.map(job, jobs, chunksize=1)
    out = {}
    for n in ev:
        g = [x for x in res if x["event"] == n]
        b = max(g, key=lambda x: x["loglik"])
        out[n] = {"grid": g, "best": b}
        print(n, "best q", b["q"], "r", b["r"], {k: round(v, 3) for k, v in b.items() if k in ("sk_strong", "sk_quiet", "eta_strong", "corr")}, flush=True)
    json.dump(out, open("results/review_tracker_grid.json", "w"), indent=1)
    print("time %.0f s" % (time.time() - t0))
