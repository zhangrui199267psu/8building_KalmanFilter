"""Item 13b: hierarchical stiffness model with status-specific amplitude slopes, all windows (EW and NS).
    python item13_hier_status.py -> results/item13_hier_status.json"""
import json
import numpy as np
from bldg.hier import hierarchical_status

out = {}
for d, suf in (("EW", ""), ("NS", "_NS")):
    W = json.load(open(f"results/item2_hier{suf}.json"))["windows"]
    y = np.array([r["log_sk"] for r in W]); s = np.array([r["log_sk_sd"] for r in W])
    x = np.log([r["A8_rms"] for r in W]); post = np.array([r["status"] == "post" for r in W], float)
    ev = np.array([r["event"] for r in W])
    h = hierarchical_status(y, s, x, post, ev, n_iter=40000, seed=0)
    S = h["samples"]
    out[d] = {n: {"mean": float(S[:, i].mean()), "q025": float(np.percentile(S[:, i], 2.5)), "q975": float(np.percentile(S[:, i], 97.5)),
                  "P_neg": float((S[:, i] < 0).mean())} for i, n in enumerate(h["names"])}
    out[d]["x_range"] = h["x_range"]
    print(d, {n: (round(out[d][n]["mean"], 3), round(out[d][n]["q025"], 3), round(out[d][n]["q975"], 3), round(out[d][n]["P_neg"], 2)) for n in ("b_pre", "b_post", "g", "tau", "sig")})
json.dump(out, open("results/item13_hier_status.json", "w"), indent=1)
