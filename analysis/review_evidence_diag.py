"""Review check (point 6): diagnostics of the model-class selection.
 (a) residual autocorrelation times and cross-correlations between channels at the posterior mean of the
     best class of each record (EW and NS);
 (b) joint posterior of the 1F damper efficiency eta and the frame damping ratio zeta_f (class C5), EW and NS;
 (c) run-to-run spread of the log-evidence of the closely ranked classes C3-C6 for the post-earthquake
     records (three independent TMCMC runs with different seeds, same N_eff).
    python review_evidence_diag.py [--no-spread] -> results/review_evidence_diag.json, figures/fig_review_eta_zeta.png"""
import json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from multiprocessing import Pool
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.bayes import integrated_autocorr_time
from bldg.modelsel import Problem, run_class, FSd

R = json.load(open("results/results.json")); NSR = json.load(open("results/item9_ns.json"))
KREF = {"EW": np.array(R["ident"]["2011-03-09"]["k_story"]), "NS": np.array(NSR["k_ref"])}
M = {"EW": json.load(open("results/item15_modelsel.json")), "NS": json.load(open("results/item15_modelsel_NS.json"))}
REF1F = {"2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
EV = list(REF1F)
KEY = {"C0 no change": "C0_no_change", "C1 eta": "C1_eta", "C2 sk": "C2_sk", "C3 eta=0, sk": "C3_eta0_sk", "C4 eta, sk": "C4_eta_sk",
       "C5 eta, sL, sU": "C5_eta_sL_sU", "C6 eta=0, sL, sU": "C6_eta0_sL_sU"}


def problem(d, ev):
    e = load_event(ev, direction=d); er = load_event(REF1F[ev], direction=d)
    d1 = fit_kelvin(er.u1, er.f1); d7 = fit_kelvin(e.u7, e.f7)
    P = Problem(e, KREF[d], d1["kd"], d1["cd"], d7["kd"], d7["cd"]); P.n_eff = np.array(M[d][ev]["n_eff"])
    return P


def residual_diag(d, ev):
    P = problem(d, ev); cls = M[d][ev]["classes"]
    best = max(cls, key=lambda c: cls[c]["logZ"]); post = cls[best]["post"]
    g = lambda k, dflt: np.array([post[k]["mean"] if k in post else dflt])
    eta = g("eta", 0.0 if "eta=0" in best else 1.0); sk = g("sk", 1.0)
    sL = g("sL", sk[0]); sU = g("sU", sk[0]); z = g("z", 0.02)
    Y = P.simulate(eta, sL, sU, z)[0, :, P.i0:]
    E = P.y - Y
    taus = [float(integrated_autocorr_time(E[j])) for j in range(3)]
    En = (E - E.mean(1, keepdims=True)) / E.std(1, keepdims=True)
    lag = int(2 * FSd); cc0 = np.corrcoef(En); ccmax = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                x = np.correlate(En[i], En[j], "full") / En.shape[1]; mid = len(x) // 2
                ccmax[i, j] = np.abs(x[mid - lag:mid + lag + 1]).max()
    return {"best": best, "tau": taus, "corr_lag0": cc0.tolist(), "max_abs_xcorr_2s": ccmax.tolist(),
            "channels": list(P.channels)}


def spread_job(args):
    ev, cls, seed = args
    r = run_class(problem("EW", ev), cls, n=500, seed=seed)
    return ev, cls, seed, r["logZ"]


if __name__ == "__main__":
    out = {"residuals": {d: {ev: residual_diag(d, ev) for ev in EV} for d in ("EW", "NS")}, "eta_zeta": {}}
    plt.rcParams.update({"font.family": "Times New Roman", "font.size": 9, "mathtext.fontset": "stix"})
    fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.3), sharey=True)
    for k, (d, ev) in enumerate([(d, ev) for d in ("EW", "NS") for ev in ("2011-03-24", "2011-04-07")]):
        S = np.load(f"results/item15_samples{'' if d == 'EW' else '_NS'}_{ev}.npz")["C5_eta_sL_sU"]
        eta, z = S[:, 0], 100 * np.exp(S[:, 3])
        out["eta_zeta"][f"{d} {ev}"] = {"corr": float(np.corrcoef(eta, np.log(z))[0, 1]), "eta_mean": float(eta.mean()),
                                        "z_mean_pct": float(z.mean()), "z_q05_pct": float(np.percentile(z, 5))}
        ax[k].plot(z, eta, ".", ms=1.5, color="tab:blue")
        ax[k].set_xscale("log"); ax[k].set_xlabel("$\\zeta_f$ (%)"); ax[k].set_title(f"({'abcd'[k]}) {d}, {ev}", fontsize=9)
        ax[k].set_ylim(0, 1.5)
        ax[k].xaxis.set_minor_formatter(mticker.NullFormatter())
        ax[k].xaxis.set_major_locator(mticker.LogLocator(base=10, numticks=10))
        ax[k].set_xticks([0.1, 0.2, 0.5, 1.0]); ax[k].set_xticklabels(["0.1", "0.2", "0.5", "1"])
        ax[k].set_xlim(min(0.09, z.min() * 0.9), max(1.1, z.max() * 1.1))
    ax[0].set_ylabel("1F efficiency $\\eta$")
    fig.tight_layout(); fig.savefig("figures/fig_review_eta_zeta.png", dpi=300); fig.savefig("figures/fig_review_eta_zeta.pdf"); plt.close(fig)
    if "--no-spread" not in sys.argv:
        jobs = [(ev, c, s) for ev in ("2011-03-24", "2011-04-07") for c in ("C3 eta=0, sk", "C4 eta, sk", "C5 eta, sL, sU", "C6 eta=0, sL, sU")
                for s in (21, 22, 23)]
        with Pool(4) as pool:
            res = pool.map(spread_job, jobs)
        sp = {}
        for ev, c, s, lz in res:
            sp.setdefault(ev, {}).setdefault(c, {"original": M["EW"][ev]["classes"][c]["logZ"], "reruns": []})["reruns"].append(lz)
        for ev in sp:
            for c in sp[ev]:
                a = np.r_[sp[ev][c]["original"], sp[ev][c]["reruns"]]; sp[ev][c]["sd"] = float(a.std(ddof=1)); sp[ev][c]["range"] = float(a.max() - a.min())
        out["evidence_spread"] = sp
    json.dump(out, open("results/review_evidence_diag.json", "w"), indent=1)
    print(json.dumps(out["eta_zeta"], indent=1))
    for d in out["residuals"]:
        for ev, r in out["residuals"][d].items():
            print(d, ev, r["best"], "tau", np.round(r["tau"], 1), "max|xcorr|", np.round(np.max(r["max_abs_xcorr_2s"]), 2), "lag0", np.round(np.array(r["corr_lag0"])[np.triu_indices(3, 1)], 2))
