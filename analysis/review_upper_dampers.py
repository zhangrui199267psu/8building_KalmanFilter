"""Review check (point 1): could degraded upper-story dampers explain part of the post-earthquake
"frame" softening?  The upper dampers (stories 2-7, floor labels 3F-8F) normally use the Kelvin law
of the 8F damper in the same record.  Here their contribution is scaled per story:

  base        all upper dampers as measured at 8F (manuscript setting)
  no_3F5F     dampers of stories 2-4 (3F, 4F, 5F: stroke end in the mainshock, seal leakage) removed
  half        all upper dampers at 50 %
  none        all upper dampers removed
  free        one efficiency factor eta_U for all upper dampers, free in [0, 1.5]

Full model: class C5 (eta, sL, sU) with these settings.  Substructure (stories 3-7, driven by the
measured 4F acceleration): the same scale on its dampers.  N_eff is calibrated once per record
(base setting) and reused for every variant, so the evidences are comparable.
    python review_upper_dampers.py  -> results/review_upper_dampers.json"""
import json
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event, MASS
from bldg.ident import fit_kelvin
from bldg.batch import linear_batch, frame_damping
from bldg.bayes import UniformPrior, tmcmc
from bldg import modelsel as MS
from bldg.modelsel import Problem, UpperProblem, run_class

R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"]); Z_REF = R["ident"]["2011-03-09"]["est"][-1]
REF1F = {"2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
# scale of dampers in stories 2..7 (index 1..6 of the 7-story model)
VAR = {"base": [1, 1, 1, 1, 1, 1], "no_3F5F": [0, 0, 0, 1, 1, 1], "half": [.5] * 6, "none": [0] * 6}


class ScaledProblem(Problem):
    up = np.ones(6)
    free_up = False

    def simulate(self, eta, sL, sU, z, etaU=None):
        B = len(eta)
        k = np.tile(self.k_ref, (B, 1)); k[:, :2] *= sL[:, None]; k[:, 2:] *= sU[:, None]
        cf = frame_damping(MASS, k, z)
        scale = np.ones((B, 7)); scale[:, 0] = eta; scale[:, 1:] = self.up[None]
        if etaU is not None:
            scale[:, 1:] *= etaU[:, None]
        return linear_batch(MASS, k + scale * self.kd, cf + scale * self.cd, self.ag, 1 / MS.FSd, self.rows)

    def loglik_free(self, th):
        eta, sL, sU, etaU, z = th[:, 0], np.exp(th[:, 1]), np.exp(th[:, 2]), th[:, 3], np.exp(th[:, 4])
        Y = self.simulate(eta, sL, sU, z, etaU)[:, :, self.i0:]
        sse = np.sum((Y - self.y[None]) ** 2, axis=2)
        return np.sum(-0.5 * self.n_eff[None] * np.log(sse / self.n_obs), axis=1)


class ScaledUpper(UpperProblem):
    def set_scale(self, s, base_kd, base_cd):
        self.kd = base_kd * np.asarray(s); self.cd = base_cd * np.asarray(s)

    def loglik_free(self, th):
        sU, etaU, z = np.exp(th[:, 0]), th[:, 1], np.exp(th[:, 2])
        k = self.k_ref[None] * sU[:, None]
        cf = frame_damping(self.m, k, z)
        Y = linear_batch(self.m, k + etaU[:, None] * self.kd, cf + etaU[:, None] * self.cd, self.ag, 1 / MS.FSd,
                         [("acc", 3), ("drift", 4)])[:, :, self.i0:]
        sse = np.sum((Y - self.y[None]) ** 2, axis=2)
        return np.sum(-0.5 * self.n_eff[None] * np.log(sse / self.n_obs), axis=1)


def summ(x):
    return {"mean": float(x.mean()), "q05": float(np.percentile(x, 5)), "q95": float(np.percentile(x, 95))}


def one(name):
    import os
    cache = f"results/review_upper_dampers_{name}.json"
    if os.path.exists(cache):
        return name, json.load(open(cache))
    log = lambda *a: print(name, *a, flush=True)
    e = load_event(name); er = load_event(REF1F[name])
    d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
    P = ScaledProblem(e, K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    pil = run_class(P, "C4 eta, sk", n=300, seed=1)["post"]
    P.calibrate_neff(pil["eta"]["mean"], pil["sk"]["mean"], pil["sk"]["mean"], pil["z"]["mean"])
    out = {"full": {}, "upper": {}}
    for v, s in VAR.items():
        P.up = np.array(s, float)
        r = run_class(P, "C5 eta, sL, sU", n=500, seed=2)
        out["full"][v] = {"logZ": r["logZ"], **{k: r["post"][k] for k in ("eta", "sL", "sU", "z")}}
        log("full", v, round(r["logZ"], 1), "sL %.3f sU %.3f" % (r["post"]["sL"]["mean"], r["post"]["sU"]["mean"]))
    P.up = np.ones(6)
    names = ["eta", "sL", "sU", "etaU", "z"]
    lo = [0, MS.BOUNDS["sL"][0], MS.BOUNDS["sU"][0], 0, MS.BOUNDS["z"][0]]
    hi = [1.5, MS.BOUNDS["sL"][1], MS.BOUNDS["sU"][1], 1.5, MS.BOUNDS["z"][1]]
    r = tmcmc(UniformPrior(names, lo, hi), P.loglik_free, n=500, seed=2); S = r["samples"]
    out["full"]["free"] = {"logZ": float(r["logZ"]), "eta": summ(S[:, 0]), "sL": summ(np.exp(S[:, 1])),
                           "sU": summ(np.exp(S[:, 2])), "etaU": summ(S[:, 3]), "z": summ(np.exp(S[:, 4])),
                           "corr_sU_etaU": float(np.corrcoef(S[:, 2], S[:, 3])[0, 1]),
                           "corr_sL_etaU": float(np.corrcoef(S[:, 1], S[:, 3])[0, 1])}
    # substructure: stories 3-7 (model index 2..6) -> scale entries 1..5 of VAR (stories 3..7)
    U = ScaledUpper(e, K_REF, d7["kd"], d7["cd"]); kd0, cd0 = U.kd.copy(), U.cd.copy()
    ru = MS.run_upper(U, n=300, seed=1); U.calibrate_neff(ru["sU_mean"], Z_REF)
    for v, s in VAR.items():
        U.set_scale(s[1:], kd0, cd0)
        ru = MS.run_upper(U, n=500, seed=2); ru.pop("samples")
        out["upper"][v] = ru
        log("sub", v, round(ru["logZ"], 1), "sU %.3f" % ru["sU_mean"])
    U.set_scale([1] * 5, kd0, cd0)
    r = tmcmc(UniformPrior(["sU", "etaU", "z"], [MS.BOUNDS["sU"][0], 0, MS.BOUNDS["z"][0]], [MS.BOUNDS["sU"][1], 1.5, MS.BOUNDS["z"][1]]),
              U.loglik_free, n=500, seed=2); S = r["samples"]
    out["upper"]["free"] = {"logZ": float(r["logZ"]), "sU": summ(np.exp(S[:, 0])), "etaU": summ(S[:, 1]),
                            "corr_sU_etaU": float(np.corrcoef(S[:, 0], S[:, 1])[0, 1])}
    # contribution of the upper dampers to the first frequency (pre-earthquake reference model)
    json.dump(out, open(cache, "w"), indent=1)
    log("done")
    return name, out


if __name__ == "__main__":
    ev = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    with Pool(4) as pool:
        res = dict(pool.map(one, ev))
    json.dump(res, open("results/review_upper_dampers.json", "w"), indent=1)
    for n, o in res.items():
        print(n)
        for v, r in o["full"].items():
            print("  full %-8s logZ %9.1f  eta %.2f  sL %.3f  sU %.3f" % (v, r["logZ"], r["eta"]["mean"], r["sL"]["mean"], r["sU"]["mean"]),
                  ("etaU %.2f [%.2f,%.2f]" % (r["etaU"]["mean"], r["etaU"]["q05"], r["etaU"]["q95"]) if "etaU" in r else ""))
        for v, r in o["upper"].items():
            sU = r["sU"]["mean"] if v == "free" else r["sU_mean"]
            print("  sub  %-8s logZ %9.1f  sU %.3f" % (v, r["logZ"], sU), ("etaU %.2f [%.2f,%.2f]" % (r["etaU"]["mean"], r["etaU"]["q05"], r["etaU"]["q95"]) if v == "free" else ""))
