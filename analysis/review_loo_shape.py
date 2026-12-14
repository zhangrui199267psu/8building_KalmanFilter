"""Review check: target independence of the shared frame shape for every EW pair whose target is the
2011-03-09 record (the shape reference). Each such pair is re-run with the shape identified on 2010-06-13
instead, and compared with the standard run.
    python review_loo_shape.py -> results/review_loo_shape.json"""
import json
import numpy as np
from multiprocessing import Pool
import review_calibration as RC

SRC = ["2003-05-26", "2005-08-16", "2010-06-13"]


def job(src):
    S, names, lz = RC.loo_samples(src, RC.K_2010)
    alt = RC.run_pair(src, "2011-03-09", kref=RC.K_2010, override=(S, names))
    std = RC.run_pair(src, "2011-03-09")
    m = lambda r, mode, k: float(np.mean([r["scores"][mode][c][k] for c in RC.I.CH]))
    return src, {mode: {"shape_2010": {k: m(alt, mode, k) for k in ("cov", "nrmse", "iscore")},
                        "shape_0309": {k: m(std, mode, k) for k in ("cov", "nrmse", "iscore")}} for mode in ("M0", "M3")}


if __name__ == "__main__":
    with Pool(3) as p:
        res = dict(p.map(job, SRC))
    json.dump(res, open("results/review_loo_shape.json", "w"), indent=1)
    for s, r in res.items():
        print(s, json.dumps(r))
