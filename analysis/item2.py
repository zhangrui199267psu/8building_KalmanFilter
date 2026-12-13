"""Item 2: windowed stiffness estimates + hierarchical amplitude-dependent model.
    python item2.py  -> results/item2_hier.json"""
import json, sys
import numpy as np
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.hier import window_estimates, hierarchical

DIR = sys.argv[1] if len(sys.argv) > 1 else "EW"
SUF = "" if DIR == "EW" else "_NS"
R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"]) if DIR == "EW" else np.array(json.load(open("results/item9_ns.json"))["k_ref"])
EVENTS = {"2003-05-26": "pre", "2005-08-16": "pre", "2010-06-13": "pre", "2011-03-09": "pre", "2011-03-24": "post", "2011-04-07": "post", "2012-12-07": "post"}
rows = []
for name, st in EVENTS.items():
    e = load_event(name, direction=DIR)
    d7 = fit_kelvin(e.u7, e.f7)
    if st == "pre":
        d1 = fit_kelvin(e.u1, e.f1); kd1, cd1 = d1["kd"], d1["cd"]
    else:
        kd1 = cd1 = 0.0                                 # 1F dampers lost (Stage 3 / item 1)
    kd = np.r_[kd1, [d7["kd"]] * 6] * 4
    cd = np.r_[cd1, [d7["cd"]] * 6] * 4
    for w in window_estimates(e, K_REF, kd, cd):
        rows.append({"event": name, "status": st, **w})
        print(name, round(w["t0"]), "A8 %.3f sk %.3f sd %.3f" % (w["A8_rms"], np.exp(w["log_sk"]), w["log_sk_sd"]), np.round(w["fit_r2"], 2), flush=True)
y = np.array([r["log_sk"] for r in rows]); s = np.array([r["log_sk_sd"] for r in rows])
A = np.array([r["A8_rms"] for r in rows]); A_ref = 1.0                  # 1 m/s2 RMS at 8F
x = np.log(A / A_ref); post = np.array([1.0 if r["status"] == "post" else 0.0 for r in rows])
ev = np.array([r["event"] for r in rows])
h = hierarchical(y, s, x, post, ev)
S = h["samples"]
summ = {n: {"mean": float(S[:, i].mean()), "sd": float(S[:, i].std()), "q025": float(np.percentile(S[:, i], 2.5)),
            "q975": float(np.percentile(S[:, i], 97.5))} for i, n in enumerate(h["names"])}
g = S[:, 2]
summ["stiffness_ratio_post_vs_pre"] = {"mean": float(np.exp(g).mean()), "q025": float(np.percentile(np.exp(g), 2.5)),
                                       "q975": float(np.percentile(np.exp(g), 97.5)), "P(g<0)": float((g < 0).mean())}
json.dump({"windows": rows, "A_ref": A_ref, "posterior": summ}, open(f"results/item2_hier{SUF}.json", "w"), indent=1)
np.save(f"results/item2_hier_samples{SUF}.npy", S)
print(json.dumps(summ, indent=1))
