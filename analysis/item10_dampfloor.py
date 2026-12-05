"""Item 10: identifiability check of the 1F damper efficiency against frame damping.
Post-earthquake model classes re-run with the frame damping ratio bounded below by 80% of its
pre-earthquake (2011-03-09) estimate, since damage is not expected to reduce inherent damping.
    python item10_dampfloor.py -> results/item10_dampfloor.json"""
import json
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg import modelsel as MS
from bldg.modelsel import Problem, run_class

R = json.load(open("results/results.json"))
NSR = json.load(open("results/item9_ns.json"))
M = {"EW": json.load(open("results/item15_modelsel.json")), "NS": json.load(open("results/item15_modelsel_NS.json"))}
KREF = {"EW": np.array(R["ident"]["2011-03-09"]["k_story"]), "NS": np.array(NSR["k_ref"])}
REF1F = {"2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
CLASSES = ["C3 eta=0, sk", "C4 eta, sk", "C5 eta, sL, sU", "C6 eta=0, sL, sU"]


def job(args):
    d, ev_name = args
    z_pre = M[d]["2011-03-09"]["classes"]["C1 eta"]["post"]["z"]["mean"]
    MS.BOUNDS["z"] = (np.log(0.8 * z_pre), np.log(0.06))
    e = load_event(ev_name, direction=d); er = load_event(REF1F[ev_name], direction=d)
    d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
    P = Problem(e, KREF[d], d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    P.n_eff = np.array(M[d][ev_name]["n_eff"])
    out = {"z_floor": 0.8 * z_pre}
    for c in CLASSES:
        r = run_class(P, c, n=400, seed=2)
        out[c] = {"logZ": r["logZ"], "post": r["post"]}
    return d, ev_name, out


if __name__ == "__main__":
    jobs = [(d, e) for d in ("EW", "NS") for e in REF1F]
    with Pool(4) as pool:
        res = pool.map(job, jobs)
    out = {}
    for d, e, o in res:
        out.setdefault(d, {})[e] = o
        lz = {c: o[c]["logZ"] for c in CLASSES}; best = max(lz, key=lz.get)
        print(d, e, "z_floor %.4f" % o["z_floor"], "best", best, " ".join(f"{c.split()[0]}:{lz[c] - lz[best]:.1f}" for c in CLASSES),
              "eta C5 %.2f [%.2f,%.2f]" % (o["C5 eta, sL, sU"]["post"]["eta"]["mean"], o["C5 eta, sL, sU"]["post"]["eta"]["q05"], o["C5 eta, sL, sU"]["post"]["eta"]["q95"]),
              "z C5 %.4f" % o["C5 eta, sL, sU"]["post"]["z"]["mean"], flush=True)
    json.dump(out, open("results/item10_dampfloor.json", "w"), indent=1)
