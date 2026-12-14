"""Stage 3 for the 2005-08-16 (pre-earthquake, intact dampers) and 2012-12-07 (no first-story devices: dampers
removed during the repair, bearings not yet installed) records: model classes C0-C6 and the upper substructure,
merged into results/item15_modelsel[_NS].json.  The 2012 record is a blind test of the eta = 0 classes.
    python item18_2005_2012.py [EW|NS]"""
import json
import numpy as np
from multiprocessing import Pool
import items15

items15.REF1F["2005-08-16"] = "2005-08-16"
items15.REF1F["2012-12-07"] = "2010-06-13"     # amplitude-matched pre-event law (1F channels dead in 2012)

if __name__ == "__main__":
    with Pool(2) as pool:
        res = pool.map(items15.one_event, ["2005-08-16", "2012-12-07"])
    path = f"results/item15_modelsel{items15.SUF}.json"
    M = json.load(open(path))
    for r in res:
        M[r["event"]] = r
    json.dump(M, open(path, "w"), indent=1)
    for r in res:
        lz = {c: v["logZ"] for c, v in r["classes"].items()}; best = max(lz, key=lz.get)
        print(items15.DIR, r["event"], "tau", np.round(r["tau"], 1), "time %.0f s" % r["time_s"])
        for c, v in r["classes"].items():
            print("   %-18s logZ-best %9.1f  " % (c, v["logZ"] - lz[best]), {k: (round(x["mean"], 3), round(x["sd"], 3)) for k, x in v["post"].items()})
        print("   upper sU %.3f +- %.3f" % (r["upper"]["sU_mean"], r["upper"]["sU_sd"]))
