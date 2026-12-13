"""Item 10 applied to the 2012-12-07 record (no first-story devices): model classes with the frame damping bounded
below by 80% of its 2011-03-09 estimate; merged into results/item10_dampfloor.json.
    python item10_dampfloor_2012.py"""
import json
from multiprocessing import Pool
import item10_dampfloor as D

D.REF1F["2012-12-07"] = "2010-06-13"
if __name__ == "__main__":
    with Pool(2) as pool:
        res = pool.map(D.job, [("EW", "2012-12-07"), ("NS", "2012-12-07")])
    out = json.load(open("results/item10_dampfloor.json"))
    for d, e, o in res:
        out[d][e] = o
        lz = {c: o[c]["logZ"] for c in D.CLASSES}; best = max(lz, key=lz.get)
        print(d, e, "z_floor %.4f" % o["z_floor"], "best", best, " ".join(f"{c.split()[0]}:{lz[c] - lz[best]:.1f}" for c in D.CLASSES),
              "eta C5 %.2f [%.2f,%.2f]" % tuple(o["C5 eta, sL, sU"]["post"]["eta"][k] for k in ("mean", "q05", "q95")), flush=True)
    json.dump(out, open("results/item10_dampfloor.json", "w"), indent=1)
