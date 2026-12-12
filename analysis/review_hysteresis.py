"""Review point 5: force-deformation and energy histories of the first-story damper for one accepted
posterior-predictive sample with repeated stroke-end contact, at 2, 4 and 8 RK4 substeps per sample.
    python review_hysteresis.py -> results/review_hysteresis.npz/.json, figures/fig_v3_mainshock_history.png"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import review_mainshock as RM
from bldg.mainshock_bayes import build, ALLOW

c = dict(np.load(f"{RM.CACHE}/base_cr_{RM.N}_2.npz"))
rup = ~c["alive"].astype(bool); ok = np.nonzero(rup[:, 0] & ~rup[:, 1:].any(1))[0]
# accepted sample whose 1F rupture time is closest to the median
tc = c["t_contact"][ok, 0]; typ = ok[np.abs(tc - np.nanmedian(tc)) < 1.0]      # first contact near its median
j = typ[np.argmin(np.abs(c["t_rup"][typ, 0] - np.median(c["t_rup"][ok, 0])))]
th, s1, sU, alpha, f_rup, kctf, xp0, lam = RM.draw("base", RM.N, 11)
pick = lambda d: {k: np.atleast_1d(v)[[j]] if np.ndim(v) else v for k, v in d.items()}
out, H = {"index": int(j), "kappa": float(kctf[j]), "Frup1_kN": float(f_rup[j, 0] / 1e3), "lam": float(lam[j])}, {}
for sub in (2, 4, 8):
    for mode in ("free", "cr"):
        m = build(th[[j]], pick(s1), pick(sU), stroke=ALLOW[None] if mode == "cr" else np.full((1, 7), 1e3),
                  f_rup=f_rup[[j]] if mode == "cr" else np.full((1, 7), 1e12), xp0=xp0[[j]])
        m.alpha = alpha[[j]]; m.kct = m.kb * kctf[j]
        o = m.run(RM.ag, RM.dt, sub=sub, record_every=1)
        d, F, xp = o["rec"]["drift"][:, 0, 0], o["rec"]["F"][:, 0, 0], o["rec"]["xp"][:, 0, 0]
        E = np.r_[0, np.cumsum(0.5 * (F[1:] + F[:-1]) * np.diff(d))]        # work on one device (J)
        H[f"{mode}{sub}"] = dict(d=d, F=F, xp=xp, E=E)
        out[f"{mode}_sub{sub}"] = {"t_rup1": float(o["t_rup"][0, 0]), "t_contact1": float(o["t_contact"][0, 0]),
                                   "peak_drift1_mm": float(1e3 * np.abs(d).max()), "E_end_kJ": float(E[-1] / 1e3),
                                   "n_contact_episodes": int(np.sum(np.diff((np.abs(xp) >= ALLOW[0] - 1e-9).astype(int)) == 1))}
        print(mode, sub, out[f"{mode}_sub{sub}"], flush=True)
json.dump(out, open("results/review_hysteresis.json", "w"), indent=1)
np.savez("results/review_hysteresis.npz", t=np.arange(len(RM.ag)) * RM.dt, **{f"{k}_{q}": v[q] for k, v in H.items() for q in v})

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 8, "mathtext.fontset": "stix"})
t = np.arange(len(RM.ag)) * RM.dt; tr = out["cr_sub8"]["t_rup1"]
fig, ax = plt.subplots(2, 2, figsize=(7.2, 4.6))
a = ax[0, 0]
a.plot(t, 1e3 * H["free8"]["d"], color="tab:blue", lw=0.5, label="no stroke limit")
a.plot(t, 1e3 * H["cr8"]["d"], color="tab:red", lw=0.5, label="contact and rupture")
a.set_ylabel("1F drift (mm)"); a.set_xlim(0, 200); a.legend(fontsize=7, loc="upper right"); a.set_title("(a) first-story drift", fontsize=8)
a = ax[1, 0]
mr = t < tr
a.plot(t[mr], 1e3 * H["cr8"]["xp"][mr], color="tab:red", lw=0.6); a.axvline(tr, color="k", ls=":", lw=0.6)
for s_ in (1, -1):
    a.axhline(s_ * 1e3 * ALLOW[0], color="k", ls="--", lw=0.6)
a.set_ylabel("1F piston travel (mm)"); a.set_xlabel("time (s)"); a.set_xlim(0, 200); a.set_title("(c) piston travel up to rupture (stroke limit ±24 mm)", fontsize=8)
a = ax[0, 1]
m_ = t < tr
a.plot(1e3 * H["free8"]["d"], H["free8"]["F"] / 1e3, color="tab:blue", lw=0.3, alpha=0.6, label="no stroke limit")
a.plot(1e3 * H["cr8"]["d"][m_], H["cr8"]["F"][m_] / 1e3, color="tab:red", lw=0.4, label="contact, up to rupture")
a.axhline(out["Frup1_kN"], color="k", ls=":", lw=0.6); a.axhline(-out["Frup1_kN"], color="k", ls=":", lw=0.6)
a.set_xlabel("1F drift (mm)"); a.set_ylabel("Maxwell force per device (kN)"); a.legend(fontsize=7, loc="lower right")
a.set_title("(b) force–deformation (dotted: rupture capacity)", fontsize=8)
a = ax[1, 1]
for sub, ls in ((2, "-"), (4, "--"), (8, ":")):
    a.plot(t, H[f"cr{sub}"]["E"] / 1e3, color="tab:red", ls=ls, lw=0.8, label=f"contact, {sub} substeps")
a.plot(t, H["free8"]["E"] / 1e3, color="tab:blue", lw=0.8, label="no stroke limit")
a.axvline(tr, color="k", ls=":", lw=0.6)
a.set_xlabel("time (s)"); a.set_ylabel("work on one device (kJ)"); a.set_xlim(0, 200); a.legend(fontsize=7, loc="upper left")
a.set_title("(d) cumulative work and time-step check", fontsize=8)
fig.tight_layout(); fig.savefig("figures/fig_v3_mainshock_history.png", dpi=300); fig.savefig("figures/fig_v3_mainshock_history.pdf"); plt.close(fig)
print("figure written")
