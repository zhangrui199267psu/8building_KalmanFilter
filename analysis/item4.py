"""Item 4: posterior-predictive mainshock reconstruction with stroke-end contact and rupture.
    python item4.py  -> results/item4_mainshock.json, results/item4_*.npz"""
import json, os, sys, time
import numpy as np
from scipy import signal
from bldg.io import load_event, read_mainshock
from bldg import damperlaw as DL
from bldg.bayes import tmcmc
from bldg.mainshock_bayes import Baseline, prior_baseline, build, ALLOW

T0 = time.time()
log = lambda *a: print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)
rng = np.random.default_rng(7)
sl = slice(2000, 12000)
E = {n: load_event(n) for n in ["2010-06-13", "2011-03-09"]}
X8 = {**DL.X0, "c": 1.5e5, "kb": 2e6, "ke": 3e5}
law = {n: {"1F": DL.fit("SLS", [(E[n].u1[sl], E[n].f1[sl])])["params"],
           "8F": DL.fit("SLS", [(E[n].u7[sl], E[n].f7[sl])], X8)["params"]} for n in E}
log("SLS laws", {n: {k: {kk: float(f"{vv:.4g}") for kk, vv in v.items()} for k, v in d.items()} for n, d in law.items()})

# ---------------- baseline posterior (2011-03-09) with the SLS dampers
B = Baseline(E["2011-03-09"], law["2011-03-09"]["1F"], law["2011-03-09"]["8F"])
pr = prior_baseline()
NSAMP = int(sys.argv[1]) if len(sys.argv) > 1 else 500
if os.path.exists("results/item4_baseline.npz"):                       # reuse the baseline posterior
    bz = np.load("results/item4_baseline.npz"); S = bz["S"]; taus = bz["taus"]
    B.calibrate(S.mean(0)); res = {"logZ": float(bz["logZ"])}
else:
    pilot = tmcmc(pr, B.loglik, n=300, seed=1)
    th_mean = pilot["samples"].mean(0)
    taus = B.calibrate(th_mean)
    res = tmcmc(pr, B.loglik, n=500, seed=2)
    S = res["samples"]
    np.savez("results/item4_baseline.npz", S=S, taus=taus, logZ=res["logZ"])
Yhat = B.predict(S.mean(0)[None])[0]
fit = [float(np.sqrt(np.sum((B.y[j] - Yhat[j]) ** 2) / np.sum(B.y[j] ** 2))) for j in range(4)]
log("baseline done; tau", taus.round(1), "nrmse", np.round(fit, 3))

# ---------------- mainshock posterior predictive
ag, dt = read_mainshock("EW")
ag = signal.sosfiltfilt(signal.butter(4, [0.1, 20], "band", fs=100, output="sos"), ag)
N = NSAMP


def draw(n):
    idx = rng.integers(len(S), size=n)
    lam = rng.random(n)                     # damper properties between the 2010 and 3/9 states
    li = lambda a, b: np.exp((1 - lam) * np.log(max(a, 1e3)) + lam * np.log(max(b, 1e3)))
    s1 = {k: li(law["2010-06-13"]["1F"][k], law["2011-03-09"]["1F"][k]) for k in ("c", "kb", "ke")}
    sU = {k: li(law["2010-06-13"]["8F"][k], law["2011-03-09"]["8F"][k]) for k in ("c", "kb", "ke")}
    f_rup = np.c_[rng.uniform(200e3, 600e3, n)[:, None], np.repeat(rng.uniform(100e3, 400e3, n)[:, None], 6, 1)]
    kct_fac = np.exp(rng.uniform(0, np.log(10), n))[:, None]
    xp0 = np.zeros((n, 7)); xp0[:, 0] = -0.0022            # piston offset before the mainshock
    return S[idx], s1, sU, f_rup, kct_fac, xp0, lam


def simulate(theta, s1, sU, f_rup, kct_fac, xp0, acc, contact=True, record=False):
    n = len(theta)
    stroke = np.tile(ALLOW, (n, 1)) if contact else np.full((n, 7), 1e3)
    m = build(theta, s1, sU, stroke=stroke, f_rup=f_rup if contact else np.full((n, 7), 1e12), xp0=xp0)
    m.kct = m.kb * kct_fac
    return m.run(acc, dt, sub=2, record_every=10 if record else 10 ** 9)


draws = draw(N)
th, s1, sU, f_rup, kctf, xp0, lam = draws
log("mainshock: running", N, "samples (no contact)")
def batched(contact, bs=500):
    outs = []
    for i in range(0, N, bs):
        sl_ = slice(i, i + bs)
        outs.append(simulate(th[sl_], {k: v[sl_] for k, v in s1.items()}, {k: v[sl_] for k, v in sU.items()},
                             f_rup[sl_], kctf[sl_], xp0[sl_], ag, contact=contact))
        log("  batch", i)
    return {"peak": {k: np.concatenate([o["peak"][k] for o in outs]) for k in outs[0]["peak"]},
            "t_rup": np.concatenate([o["t_rup"] for o in outs]), "t_contact": np.concatenate([o["t_contact"] for o in outs]),
            "alive": np.concatenate([o["alive"] for o in outs])}


free = batched(False)
log("mainshock: contact + rupture")
cr = batched(True)
rup = ~cr["alive"]
acc_ok = rup[:, 0] & ~rup[:, 1:].any(1)        # consistent with the observed damage
log("P(1F rupture)", rup[:, 0].mean(), "P(any upper rupture)", rup[:, 1:].any(1).mean(), "P(consistent)", acc_ok.mean())

out = {"baseline": {"names": pr.names, "mean": np.exp(S.mean(0)).tolist(), "sd_log": S.std(0).tolist(),
                    "q05": np.exp(np.percentile(S, 5, 0)).tolist(), "q95": np.exp(np.percentile(S, 95, 0)).tolist(),
                    "tau": taus.tolist(), "nrmse": fit, "logZ": res["logZ"]},
       "laws": law,
       "free": {k: {"p05": np.percentile(v, 5, 0).tolist(), "p50": np.percentile(v, 50, 0).tolist(),
                    "p95": np.percentile(v, 95, 0).tolist()} for k, v in free["peak"].items()},
       "P_exceed_stroke_free": (free["peak"]["xp"] >= ALLOW).mean(0).tolist(),
       "P_exceed_force_free": (free["peak"]["F"] >= np.r_[200e3, [100e3] * 6]).mean(0).tolist(),
       "t_contact": {"median": np.nanmedian(cr["t_contact"], 0).tolist(), "p05": np.nanpercentile(cr["t_contact"], 5, 0).tolist(),
                     "p95": np.nanpercentile(cr["t_contact"], 95, 0).tolist(), "P": (~np.isnan(cr["t_contact"])).mean(0).tolist()},
       "P_rupture_prior_predictive": rup.mean(0).tolist(),
       "P_consistent": float(acc_ok.mean()),
       "conditional": {
           "n": int(acc_ok.sum()),
           "t_rup_1F": {"median": float(np.nanmedian(cr["t_rup"][acc_ok, 0])), "p05": float(np.nanpercentile(cr["t_rup"][acc_ok, 0], 5)),
                        "p95": float(np.nanpercentile(cr["t_rup"][acc_ok, 0], 95))},
           "F_rup_1F_kN": {"prior_mean": float(f_rup[:, 0].mean() / 1e3), "post_mean": float(f_rup[acc_ok, 0].mean() / 1e3),
                           "post_q05": float(np.percentile(f_rup[acc_ok, 0], 5) / 1e3), "post_q95": float(np.percentile(f_rup[acc_ok, 0], 95) / 1e3)},
           "F_rup_up_kN": {"prior_mean": float(f_rup[:, 1].mean() / 1e3), "post_mean": float(f_rup[acc_ok, 1].mean() / 1e3),
                           "post_q05": float(np.percentile(f_rup[acc_ok, 1], 5) / 1e3), "post_q95": float(np.percentile(f_rup[acc_ok, 1], 95) / 1e3)},
           "drift_p50": np.percentile(cr["peak"]["drift"][acc_ok], 50, 0).tolist(),
           "drift_p05": np.percentile(cr["peak"]["drift"][acc_ok], 5, 0).tolist(),
           "drift_p95": np.percentile(cr["peak"]["drift"][acc_ok], 95, 0).tolist(),
           "force_p50": np.percentile(cr["peak"]["F"][acc_ok], 50, 0).tolist(),
           "force_p95": np.percentile(cr["peak"]["F"][acc_ok], 95, 0).tolist(),
           "acc_p50": np.percentile(cr["peak"]["acc"][acc_ok], 50, 0).tolist()}}
np.savez("results/item4_mainshock_samples.npz", theta=th, lam=lam, f_rup=f_rup, kctf=kctf, t_rup=cr["t_rup"], t_contact=cr["t_contact"],
         peak_drift_free=free["peak"]["drift"], peak_xp_free=free["peak"]["xp"], peak_F_free=free["peak"]["F"],
         peak_drift_cr=cr["peak"]["drift"], peak_F_cr=cr["peak"]["F"], ok=acc_ok, baseline=S)
json.dump(out, open("results/item4_mainshock.json", "w"), indent=1, default=float)
log("saved main results")

# representative time histories (posterior-mean sample, intact vs contact/rupture)
j = np.nonzero(acc_ok)[0][:1] if acc_ok.any() else np.array([0])
sub = tuple(a[j] if isinstance(a, np.ndarray) and a.shape[:1] == (N,) else ({k: v[j] for k, v in a.items()} if isinstance(a, dict) else a) for a in draws)
h_free = simulate(*sub[:6], ag, contact=False, record=True)
h_cr = simulate(*sub[:6], ag, contact=True, record=True)
np.savez("results/item4_history.npz", t=np.arange(h_free["rec"]["drift"].shape[0]) * h_free["dt_rec"],
         drift_free=h_free["rec"]["drift"][:, 0], drift_cr=h_cr["rec"]["drift"][:, 0], F_free=h_free["rec"]["F"][:, 0],
         F_cr=h_cr["rec"]["F"][:, 0], xp_cr=h_cr["rec"]["xp"][:, 0], t_rup=h_cr["t_rup"][0])
log("histories saved")

# ---------------- fragility: scaled mainshock
scales = [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0]
nf = 200
fr = {"scale": scales, "PGA_gal": [float(100 * s * np.abs(ag).max()) for s in scales], "P_contact": [], "P_rupture": [], "P_upper_contact": []}
dfr = draw(nf)
for s_ in scales:
    o = simulate(*dfr[:6], s_ * ag, contact=True)
    fr["P_contact"].append(float((~np.isnan(o["t_contact"][:, 0])).mean()))
    fr["P_rupture"].append(float((~o["alive"][:, 0]).mean()))
    fr["P_upper_contact"].append(float((~np.isnan(o["t_contact"][:, 1:])).any(1).mean()))
    log("scale", s_, fr["P_contact"][-1], fr["P_rupture"][-1], fr["P_upper_contact"][-1])
out["fragility"] = fr
json.dump(out, open("results/item4_mainshock.json", "w"), indent=1, default=float)
log("done")
