"""Stage 3 for the 2003-05-26 record (third pre-earthquake record): model classes C0-C6 and the upper
substructure, merged into results/item15_modelsel[_NS].json; samples saved as for the other records.
    python item17_2003.py [EW|NS]"""
import json, sys
import numpy as np
import items15

if __name__ == "__main__":
    items15.REF1F["2003-05-26"] = "2003-05-26"
    r = items15.one_event("2003-05-26")
    path = f"results/item15_modelsel{items15.SUF}.json"
    M = json.load(open(path)); M["2003-05-26"] = r
    json.dump(M, open(path, "w"), indent=1)
    lz = {c: v["logZ"] for c, v in r["classes"].items()}; best = max(lz, key=lz.get)
    print(items15.DIR, "2003 tau", np.round(r["tau"], 1), "time %.0f s" % r["time_s"])
    for c, v in r["classes"].items():
        print("   %-18s logZ-best %9.1f  " % (c, v["logZ"] - lz[best]), {k: (round(x["mean"], 3), round(x["sd"], 3)) for k, x in v["post"].items()})
    print("   upper sU %.3f +- %.3f" % (r["upper"]["sU_mean"], r["upper"]["sU_sd"]))
