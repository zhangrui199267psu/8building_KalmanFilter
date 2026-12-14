"""Item 8: sensitivity of the model-class selection to the prediction-error model and the priors.
Variants: baseline (N_eff = N/tau), N_eff/2, N_eff x2, bandwidth N_eff = 2BT, AR(1) whitened likelihood,
and doubled prior ranges.  python item8_sensitivity.py -> results/item8_sensitivity.json"""
import json, copy
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg import modelsel as MS
from bldg.modelsel import Problem, run_class

R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"])
REF1F = {"2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
CLASSES = ["C1 eta", "C2 sk", "C3 eta=0, sk", "C5 eta, sL, sU", "C6 eta=0, sL, sU"]
VARIANTS = ["baseline", "neff_half", "neff_double", "bandwidth", "ar1", "wide_prior"]


class AR1Problem(Problem):
    def set_rho(self, rho):
        self.rho = rho

    def loglik_fn(self, names, eta_fixed):
        base = super().loglik_fn(names, eta_fixed)
        if getattr(self, "rho", None) is None:          # pilot run: standard likelihood
            return base
        def ll(th):
            p = dict(zip(names, th.T)); B = th.shape[0]
            eta = p["eta"] if "eta" in p else np.full(B, eta_fixed)
            sk = np.exp(p.get("sk", np.zeros(B)))
            sL = np.exp(p["sL"]) if "sL" in p else sk
            sU = np.exp(p["sU"]) if "sU" in p else sk
            Y = self.simulate(eta, sL, sU, np.exp(p["z"]))[:, :, self.i0:]
            E = Y - self.y[None]
            W = E[:, :, 1:] - self.rho[None, :, None] * E[:, :, :-1]
            sse = np.sum(W ** 2, axis=2)
            n = W.shape[2]
            return np.sum(-0.5 * n * np.log(sse / n), axis=1)
        return ll


def job(args):
    ev_name, variant = args
    e = load_event(ev_name); er = load_event(REF1F[ev_name])
    d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
    cls_P = AR1Problem if variant == "ar1" else Problem
    P = cls_P(e, K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    bounds0 = copy.deepcopy(MS.BOUNDS)
    if variant == "wide_prior":
        MS.BOUNDS.update({"eta": (0.0, 3.0), "sk": (np.log(0.3), np.log(1.6)), "sL": (np.log(0.25), np.log(2.0)), "sU": (np.log(0.25), np.log(2.0))})
    pil = run_class(P, "C5 eta, sL, sU", n=300, seed=1)
    pp = pil["post"]
    taus = P.calibrate_neff(pp["eta"]["mean"], pp["sL"]["mean"], pp["sU"]["mean"], pp["z"]["mean"])
    if variant == "neff_half":
        P.n_eff = P.n_eff / 2
    elif variant == "neff_double":
        P.n_eff = P.n_eff * 2
    elif variant == "bandwidth":
        P.n_eff = np.full(3, 2 * MS.BAND[1] * P.n_obs / MS.FSd)
    elif variant == "ar1":
        Yp = P.simulate(np.array([pp["eta"]["mean"]]), np.array([pp["sL"]["mean"]]), np.array([pp["sU"]["mean"]]), np.array([pp["z"]["mean"]]))[0, :, P.i0:]
        E = P.y - Yp
        rho = np.array([np.sum(E[j, 1:] * E[j, :-1]) / np.sum(E[j, :-1] ** 2) for j in range(3)])
        P.set_rho(rho)
    out = {}
    for c in CLASSES:
        r = run_class(P, c, n=400, seed=2)
        out[c] = {"logZ": r["logZ"], "post": r["post"]}
    MS.BOUNDS.clear(); MS.BOUNDS.update(bounds0)
    return ev_name, variant, out


if __name__ == "__main__":
    jobs = [(e, v) for e in REF1F for v in VARIANTS]
    with Pool(3) as pool:
        res = pool.map(job, jobs)
    out = {}
    for e, v, o in res:
        out.setdefault(e, {})[v] = o
        lz = {c: o[c]["logZ"] for c in o}; best = max(lz, key=lz.get)
        print(e, f"{v:12s}", "best", best.split()[0], " ".join(f"{c.split()[0]}:{lz[c] - lz[best]:.0f}" for c in CLASSES),
              "eta(C5)=%.2f sL=%.2f sU=%.2f" % (o["C5 eta, sL, sU"]["post"]["eta"]["mean"], o["C5 eta, sL, sU"]["post"]["sL"]["mean"], o["C5 eta, sL, sU"]["post"]["sU"]["mean"]), flush=True)
    json.dump(out, open("results/item8_sensitivity.json", "w"), indent=1)
