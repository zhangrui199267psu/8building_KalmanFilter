"""Item 7: blind validation of the identified models.
 (a) cross-event prediction: posterior of the best class identified on a SOURCE record predicts a
     TARGET record from its base acceleration only (no target response data used), including
     amplitude extrapolation (2010 -> 3/9: x3.5 response; 3/24 -> 4/7: x4.6);
 (b) predictive-interval calibration: empirical coverage of 90% intervals (parameter posterior +
     prediction error scaled with the source NRMSE);
 (c) wrong-hypothesis control: the pre-earthquake model predicting the post-earthquake records;
 (d) leave-one-sensor-out on 2011-04-07: identify on two channels, predict the third.
    python item7_validation.py -> results/item7_validation.json"""
import json
import numpy as np
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.modelsel import Problem, run_class

R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"])
M = json.load(open("results/item15_modelsel.json"))
REF1F = {"2003-05-26": "2003-05-26", "2005-08-16": "2005-08-16", "2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09",
         "2012-12-07": "2010-06-13"}
EV = {n: load_event(n) for n in REF1F}
K1 = {n: fit_kelvin(EV[n].u1, EV[n].f1) for n in ["2003-05-26", "2005-08-16", "2010-06-13", "2011-03-09"]}
K7 = {n: fit_kelvin(EV[n].u7, EV[n].f7) for n in EV}
CH = ("a4", "a8", "u7")
rng = np.random.default_rng(5)


def key(c):
    return c.replace(" ", "_").replace(",", "").replace("=", "")


def samples(src, cls, n=200):
    S = np.load(f"results/item15_samples_{src}.npz")[key(cls)]
    names = M[src]["classes"][cls]["names"]
    S = S[rng.integers(len(S), size=n)]
    p = dict(zip(names, S.T))
    eta = p["eta"] if "eta" in p else np.full(n, 0.0 if "eta=0" in cls else 1.0)
    sk = np.exp(p.get("sk", np.zeros(n)))
    sL = np.exp(p["sL"]) if "sL" in p else sk
    sU = np.exp(p["sU"]) if "sU" in p else sk
    return eta, sL, sU, np.exp(p["z"])


def predict(src, tgt, cls, eta_override=None):
    """Blind: target base input; parameters, upper-damper law and error level from the source."""
    d1 = K1[REF1F[src]]; d7 = K7[src]                     # all damper laws from the source record (fully blind)
    P = Problem(EV[tgt], K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    eta, sL, sU, z = samples(src, cls)
    if eta_override is not None:
        eta = np.full_like(eta, eta_override)
    Y = P.simulate(eta, sL, sU, z)[:, :, P.i0:]
    med = np.median(Y, 0)
    nr_src = {c: M[src]["classes"][cls]["mean_loglik"] for c in CH}
    out = {}
    for j, c in enumerate(CH):
        y = P.y[j]
        nrmse = float(np.sqrt(np.mean((y - med[j]) ** 2) / np.mean(y ** 2)))
        out[c] = {"nrmse": nrmse, "peak_ratio": float(np.abs(med[j]).max() / np.abs(y).max())}
    return out, Y, P


def coverage(Y, P, nrmse_src, infl=1.0):
    """90% predictive interval: parameter samples + Gaussian error with sd = infl * nrmse_src * RMS(prediction)."""
    cov = {}
    for j, c in enumerate(CH):
        sd = infl * nrmse_src[c] * np.sqrt(np.mean(np.median(Y[:, j], 0) ** 2))
        draws = Y[:, j] + sd * np.random.default_rng(11).standard_normal(Y[:, j].shape)
        lo, hi = np.percentile(draws, 5, 0), np.percentile(draws, 95, 0)
        cov[c] = float(np.mean((P.y[j] >= lo) & (P.y[j] <= hi)))
    return cov


def inflation_for_90(Y, P, nrmse_src):
    lo, hi = 0.5, 20.0
    for _ in range(25):
        mid = np.sqrt(lo * hi)
        if np.mean(list(coverage(Y, P, nrmse_src, mid).values())) < 0.9:
            lo = mid
        else:
            hi = mid
    return float(hi)


def self_nrmse(ev_name, cls):
    out, Y, P = predict(ev_name, ev_name, cls)
    return {c: out[c]["nrmse"] for c in CH}


res = {"cross": [], "loso": {}}
best = {"2010-06-13": "C5 eta, sL, sU", "2011-03-09": "C1 eta", "2011-03-24": "C6 eta=0, sL, sU", "2011-04-07": "C5 eta, sL, sU"}
for _e in ("2003-05-26", "2005-08-16", "2012-12-07"):
    best[_e] = max(M[_e]["classes"], key=lambda c: M[_e]["classes"][c]["logZ"])
pairs = [("2003-05-26", "2011-03-09"), ("2011-03-09", "2003-05-26"), ("2003-05-26", "2010-06-13"), ("2003-05-26", "2011-04-07"),
         ("2010-06-13", "2011-03-09"), ("2011-03-09", "2010-06-13"), ("2011-03-24", "2011-04-07"), ("2011-04-07", "2011-03-24"),
         ("2011-03-09", "2011-04-07"), ("2010-06-13", "2011-03-24")]          # last two: pre-model -> post record (wrong hypothesis)
# pairs with the 2005-08-16 record (pre) and the 2012-12-07 record (post, first-story devices removed)
pairs += [("2005-08-16", "2003-05-26"), ("2003-05-26", "2005-08-16"), ("2005-08-16", "2011-03-09"),
          ("2011-03-24", "2012-12-07"), ("2011-04-07", "2012-12-07"), ("2012-12-07", "2011-03-24"),
          ("2005-08-16", "2011-04-07"), ("2010-06-13", "2012-12-07")]          # last two: wrong-hypothesis controls
self_fit = {n: self_nrmse(n, best[n]) for n in EV}
for src, tgt in pairs:
    cls = best[src]
    out, Y, P = predict(src, tgt, cls)
    cov = coverage(Y, P, self_fit[src])
    infl = inflation_for_90(Y, P, self_fit[src])
    amp = EV[tgt].peaks["a8_gal"] / EV[src].peaks["a8_gal"]
    row = {"source": src, "target": tgt, "class": cls, "amp_ratio": amp, "pred": out, "coverage90": cov, "inflation_for_90": infl,
           "self_nrmse_target": self_fit[tgt], "wrong_hypothesis": (src < "2011-03-11") != (tgt < "2011-03-11")}
    res["cross"].append(row)
    print(f"{src} -> {tgt} (x{amp:.1f})", {c: round(out[c]["nrmse"], 2) for c in CH}, "self", {c: round(v, 2) for c, v in self_fit[tgt].items()},
          "cov90", {c: round(v, 2) for c, v in cov.items()}, "infl %.2f" % infl, flush=True)
# (d) leave-one-sensor-out on 2011-04-07 with class C6
d1 = K1["2011-03-09"]; d7 = K7["2011-04-07"]
for held in CH:
    use = tuple(c for c in CH if c != held)
    Pt = Problem(EV["2011-04-07"], K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"], channels=use)
    pil = run_class(Pt, "C6 eta=0, sL, sU", n=300, seed=1)
    pp = pil["post"]
    Pt.calibrate_neff(0.0, pp["sL"]["mean"], pp["sU"]["mean"], pp["z"]["mean"])
    r = run_class(Pt, "C6 eta=0, sL, sU", n=400, seed=2)
    S = r["samples"][rng.integers(len(r["samples"]), size=200)]
    Pf = Problem(EV["2011-04-07"], K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"], channels=CH)
    Y = Pf.simulate(np.zeros(200), np.exp(S[:, 0]), np.exp(S[:, 1]), np.exp(S[:, 2]))[:, :, Pf.i0:]
    j = CH.index(held); med = np.median(Y[:, j], 0); y = Pf.y[j]
    res["loso"][held] = {"nrmse_heldout": float(np.sqrt(np.mean((y - med) ** 2) / np.mean(y ** 2))), "self": self_fit["2011-04-07"][held],
                         "sL": r["post"]["sL"], "sU": r["post"]["sU"]}
    print("LOSO 0407 held", held, round(res["loso"][held]["nrmse_heldout"], 3), "self", round(self_fit["2011-04-07"][held], 3),
          "sL %.3f sU %.3f" % (r["post"]["sL"]["mean"], r["post"]["sU"]["mean"]), flush=True)
json.dump(res, open("results/item7_validation.json", "w"), indent=1)
