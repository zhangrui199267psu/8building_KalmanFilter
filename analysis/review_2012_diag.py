"""2012-12-07 diagnostic: the record has no first-story devices, yet class C5 (eta free) is preferred over C6 (eta = 0).
Alternative explanations tested with extra classes, each with eta = 0 in the first story:
  C7  e34, sL, sU : free factor on the refurbished third- and fourth-story dampers (reinstalled Sep 2012),
  C8  eU, sL, sU  : free factor on all upper-story dampers,
  C9  d1, sL, sU  : a first-story dashpot only (no stiffness), i.e. extra damping localized in the first story;
and C10 (eta, e34, sL, sU): whether a first-story device is still supported once the 3F-4F factor is free.
    python review_2012_diag.py [EW|NS] -> results/review_2012_diag[_NS].json"""
import json, sys
import numpy as np
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.batch import linear_batch, frame_damping
from bldg.bayes import UniformPrior, tmcmc
from bldg.modelsel import Problem, BOUNDS, run_class, FSd
from bldg.io import MASS

DIR = sys.argv[1] if len(sys.argv) > 1 else "EW"
SUF = "" if DIR == "EW" else "_NS"
R = json.load(open("results/results.json"))
if DIR == "EW":
    K_REF = np.array(R["ident"]["2011-03-09"]["k_story"])
else:
    K_REF = np.array(json.load(open("results/item9_ns.json"))["k_ref"])
e = load_event("2012-12-07", direction=DIR); er = load_event("2010-06-13", direction=DIR)
d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
P = Problem(e, K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
M = json.load(open(f"results/item15_modelsel{SUF}.json"))["2012-12-07"]
P.n_eff = P.n_obs / np.array(M["tau"])          # same N_eff as the main run


def make(names):
    def ll(th):
        p = dict(zip(names, th.T)); B = th.shape[0]
        k = np.tile(P.k_ref, (B, 1)); k[:, :2] *= np.exp(p["sL"])[:, None]; k[:, 2:] *= np.exp(p["sU"])[:, None]
        cf = frame_damping(MASS, k, np.exp(p["z"]))
        sk_ = np.ones((B, 7)); sc_ = np.ones((B, 7)); sk_[:, 0] = sc_[:, 0] = 0.0
        cd_extra = np.zeros((B, 7))
        if "eta" in p: sk_[:, 0] = sc_[:, 0] = p["eta"]
        if "e34" in p: sk_[:, 1:3] = sc_[:, 1:3] = p["e34"][:, None]
        if "eU" in p: sk_[:, 1:] = sc_[:, 1:] = p["eU"][:, None]
        if "d1" in p: cd_extra[:, 0] = p["d1"] * P.cd[0]
        Y = linear_batch(MASS, k + sk_ * P.kd, cf + sc_ * P.cd + cd_extra, P.ag, 1 / FSd, P.rows)[:, :, P.i0:]
        sse = np.sum((Y - P.y[None]) ** 2, axis=2)
        return np.sum(-0.5 * P.n_eff[None] * np.log(sse / P.n_obs), axis=1)
    return ll


EXTRA = {"e34": (0.0, 3.0), "eU": (0.0, 3.0), "d1": (0.0, 1.5), "eta": (0.0, 1.5)}
out = {"tau": M["tau"]}
for cls, names in (("C5 eta, sL, sU", None), ("C6 eta=0, sL, sU", None),
                   ("C7 e34, sL, sU", ["e34", "sL", "sU", "z"]), ("C8 eU, sL, sU", ["eU", "sL", "sU", "z"]),
                   ("C9 d1, sL, sU", ["d1", "sL", "sU", "z"]), ("C10 eta, e34, sL, sU", ["eta", "e34", "sL", "sU", "z"])):
    if names is None:
        r = run_class(P, cls, n=500, seed=2); r.pop("samples")
        out[cls] = {"logZ": r["logZ"], "post": r["post"]}
    else:
        lo = [EXTRA.get(s, BOUNDS.get(s))[0] for s in names]; hi = [EXTRA.get(s, BOUNDS.get(s))[1] for s in names]
        r = tmcmc(UniformPrior(names, lo, hi), make(names), n=500, seed=2)
        S = r["samples"]
        out[cls] = {"logZ": float(r["logZ"]), "post": {nm: {"mean": float((S[:, j] if nm in EXTRA else np.exp(S[:, j])).mean()),
                                                           "sd": float((S[:, j] if nm in EXTRA else np.exp(S[:, j])).std())} for j, nm in enumerate(names)}}
    print(DIR, cls, "logZ %.1f" % out[cls]["logZ"], {k: (round(v["mean"], 3), round(v["sd"], 3)) for k, v in out[cls]["post"].items()}, flush=True)
json.dump(out, open(f"results/review_2012_diag{SUF}.json", "w"), indent=1)
