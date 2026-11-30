"""Items 1 and 5: Bayesian model-class selection and substructure identification.
    python items15.py      (~30 min on 4 cores)  -> results/item15_modelsel.json"""
import json, sys, time
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.modelsel import Problem, UpperProblem, run_class, run_upper, CLASSES

DIR = sys.argv[1] if len(sys.argv) > 1 else "EW"
SUF = "" if DIR == "EW" else "_NS"
R = json.load(open("results/results.json"))
if DIR == "EW":
    K_REF = np.array(R["ident"]["2011-03-09"]["k_story"]); Z_REF = R["ident"]["2011-03-09"]["est"][-1]
else:
    NSR = json.load(open("results/item9_ns.json")); K_REF = np.array(NSR["k_ref"]); Z_REF = NSR["zeta_ref"]
# amplitude-matched source of the 1F Kelvin law (1F damper not measurable after 3/11)
REF1F = {"2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}


def one_event(name):
    t0 = time.time()
    e = load_event(name, direction=DIR)
    er = load_event(REF1F[name], direction=DIR)
    d1 = fit_kelvin(er.u1, er.f1)
    d7 = fit_kelvin(e.u7, e.f7)
    P = Problem(e, K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    # pilot: C4 with bandwidth-based N_eff, then calibrate N_eff from residual autocorrelation
    pilot = run_class(P, "C4 eta, sk", n=300, seed=1)
    pp = pilot["post"]
    taus = P.calibrate_neff(pp["eta"]["mean"], pp["sk"]["mean"], pp["sk"]["mean"], pp["z"]["mean"])
    out = {"event": name, "ref_1F": REF1F[name], "tau": taus.tolist(), "n_eff": P.n_eff.tolist(), "n_obs": P.n_obs, "classes": {}}
    samples = {}
    for cls in CLASSES:
        r = run_class(P, cls, n=500, seed=2)
        samples[cls] = r.pop("samples")
        out["classes"][cls] = r
    # item 5: upper substructure (stories 3-7 driven by measured 4F acceleration)
    U = UpperProblem(e, K_REF, d7["kd"], d7["cd"])
    ru = run_upper(U, n=300, seed=1)
    U.calibrate_neff(ru["sU_mean"], Z_REF)
    ru = run_upper(U, n=500, seed=2)
    samples["upper"] = ru.pop("samples")
    out["upper"] = ru
    np.savez(f"results/item15_samples{SUF}_{name}.npz", **{k.replace(" ", "_").replace(",", "").replace("=", ""): v for k, v in samples.items()})
    out["time_s"] = time.time() - t0
    return out


if __name__ == "__main__":
    events = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    with Pool(4) as pool:
        res = pool.map(one_event, events)
    json.dump({r["event"]: r for r in res}, open(f"results/item15_modelsel{SUF}.json", "w"), indent=1)
    for r in res:
        print(r["event"], "tau", np.round(r["tau"], 1), "time %.0f s" % r["time_s"])
        lz = {c: v["logZ"] for c, v in r["classes"].items()}
        best = max(lz, key=lz.get)
        for c, v in r["classes"].items():
            print("   %-18s logZ-best %9.1f  " % (c, v["logZ"] - lz[best]), {k: (round(x["mean"], 3), round(x["sd"], 3)) for k, x in v["post"].items()})
        print("   upper sU %.3f +- %.3f" % (r["upper"]["sU_mean"], r["upper"]["sU_sd"]))
