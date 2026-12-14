"""Review check (point 7): sensitivity of the hierarchical amplitude-dependent stiffness model (item 2, EW).
Window settings: 20 s / 10 s step (manuscript, 50% overlap), 20 s non-overlapping, 10 s and 30 s
non-overlapping.  Hyperpriors: half-normal scales of tau and sigma 0.05 / 0.1 / 0.3.  Leave one
earthquake out.  Both the pooled-slope model and the state-specific-slope model are reported.
    python review_hier.py -> results/review_hier.json"""
import json
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.hier import window_estimates, hierarchical, hierarchical_status

R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"])
EVENTS = {"2003-05-26": "pre", "2005-08-16": "pre", "2010-06-13": "pre", "2011-03-09": "pre", "2011-03-24": "post", "2011-04-07": "post", "2012-12-07": "post"}
WIN = {"20s_overlap": (20.0, 10.0), "20s_nonoverlap": (20.0, 20.0), "10s_nonoverlap": (10.0, 10.0), "30s_nonoverlap": (30.0, 30.0)}


def windows(args):
    name, wk = args
    win, step = WIN[wk]
    e = load_event(name); d7 = fit_kelvin(e.u7, e.f7)
    if EVENTS[name] == "pre":
        d1 = fit_kelvin(e.u1, e.f1); kd1, cd1 = d1["kd"], d1["cd"]
    else:
        kd1 = cd1 = 0.0
    kd = np.r_[kd1, [d7["kd"]] * 6] * 4; cd = np.r_[cd1, [d7["cd"]] * 6] * 4
    return name, wk, [{"event": name, "status": EVENTS[name], **w} for w in window_estimates(e, K_REF, kd, cd, win=win, step=step)]


def fit(rows, tau_scale=0.1, sig_scale=0.1, status=False):
    y = np.array([r["log_sk"] for r in rows]); s = np.array([r["log_sk_sd"] for r in rows])
    x = np.log(np.array([r["A8_rms"] for r in rows])); post = np.array([1.0 if r["status"] == "post" else 0.0 for r in rows])
    ev = np.array([r["event"] for r in rows])
    if status:
        h = hierarchical_status(y, s, x, post, ev, tau_scale=tau_scale, sig_scale=sig_scale)
    else:
        h = hierarchical(y, s, x, post, ev, tau_scale=tau_scale, sig_scale=sig_scale)
    S = h["samples"]; nm = h["names"]
    q = lambda v: [float(np.percentile(v, 2.5)), float(np.median(v)), float(np.percentile(v, 97.5))]
    o = {"n_windows": len(rows), "windows_per_record": {e: int((ev == e).sum()) for e in EVENTS if (ev == e).any()},
         "ratio": q(np.exp(S[:, nm.index("g")])), "tau": q(S[:, nm.index("tau")]), "sig": q(S[:, nm.index("sig")])}
    if status:
        o["b_pre"] = q(S[:, nm.index("b_pre")]); o["b_post"] = q(S[:, nm.index("b_post")])
    else:
        o["b"] = q(S[:, nm.index("b")])
    return o


if __name__ == "__main__":
    jobs = [(n, w) for w in WIN for n in EVENTS]
    with Pool(4) as pool:
        res = pool.map(windows, jobs)
    W = {w: [] for w in WIN}
    for n, w, rows in res:
        W[w] += rows
    out = {"windows": {}, "hyperprior": {}, "leave_one_out": {}}
    for w, rows in W.items():
        out["windows"][w] = {"pooled": fit(rows), "state_slopes": fit(rows, status=True)}
        print(w, json.dumps(out["windows"][w]), flush=True)
    base = W["20s_overlap"]
    for ts in (0.05, 0.1, 0.3):
        for ss in (0.05, 0.3):
            out["hyperprior"][f"tau{ts}_sig{ss}"] = {"pooled": fit(base, ts, ss), "state_slopes": fit(base, ts, ss, status=True)}
    for drop in EVENTS:
        for w in ("20s_overlap", "20s_nonoverlap"):
            rows = [r for r in W[w] if r["event"] != drop]
            out["leave_one_out"][f"{w} without {drop}"] = {"pooled": fit(rows), "state_slopes": fit(rows, status=True)}
    json.dump(out, open("results/review_hier.json", "w"), indent=1)
    for k in ("hyperprior", "leave_one_out"):
        for v, o in out[k].items():
            print(k, v, "ratio", np.round(o["pooled"]["ratio"], 3), "b", np.round(o["pooled"]["b"], 3),
                  "b_post", np.round(o["state_slopes"]["b_post"], 3), "tau", np.round(o["pooled"]["tau"], 3))
