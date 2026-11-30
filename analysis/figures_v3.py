"""Figures for the Bayesian extensions (items 1-5).  python figures_v3.py"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG = Path("figures"); RES = Path("results")
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.grid": True, "grid.linestyle": ":",
                     "savefig.dpi": 300, "savefig.bbox": "tight"})
EV = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
COL = {"2010-06-13": "k", "2011-03-09": "0.45", "2011-03-24": "tab:red", "2011-04-07": "tab:orange"}

# ------------------------------------------------ item 3: damper laws
D = json.load(open(RES / "item3_damperlaw.json"))
laws = ["K", "PK", "M", "MP", "SLS"]
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.5))
for i, loc in enumerate(["1F", "8F"]):
    sh = np.array([D[f"{loc}_{l}"]["shared"]["logZ"] for l in laws if f"{loc}_{l}" in D])
    se = np.array([D[f"{loc}_{l}"]["separate"]["logZ"] for l in laws if f"{loc}_{l}" in D])
    ref = max(se.max(), sh.max())
    x = np.arange(len(sh))
    ax[i].bar(x - 0.2, sh - ref, 0.4, label="one law for all records", color="0.6")
    ax[i].bar(x + 0.2, se - ref, 0.4, label="record-specific parameters", color="tab:blue")
    if loc == "8F":
        pp = np.array([D[f"{loc}_{l}"]["prepost"]["logZ"] for l in laws if f"{loc}_{l}" in D])
        ax[i].plot(x, pp - ref, "r_", ms=14, mew=2, label="pre / post groups")
    ax[i].set_xticks(x); ax[i].set_xticklabels([l for l in laws if f"{loc}_{l}" in D])
    ax[i].set_ylabel("log evidence − best"); ax[i].set_title(f"({'ab'[i]}) {loc} damper", fontsize=8)
ax[0].legend(fontsize=6)
ax[1].legend(fontsize=6)
fig.tight_layout(); fig.savefig(FIG / "fig_v3_damper_laws.png"); plt.close(fig)

# ------------------------------------------------ items 1 & 5: model classes and substructures
M = json.load(open(RES / "item15_modelsel.json"))
classes = list(M[EV[0]]["classes"].keys())
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.6, 1, 1]})
w = 0.2
for j, e in enumerate(EV):
    lz = np.array([M[e]["classes"][c]["logZ"] for c in classes])
    d = np.clip(lz - lz.max(), -60, 0)
    ax[0].bar(np.arange(len(classes)) + (j - 1.5) * w, d, w, color=COL[e], label=e)
ax[0].set_xticks(range(len(classes))); ax[0].set_xticklabels([c.split(" ", 1)[0] for c in classes])
ax[0].set_ylabel("log evidence − best (clipped at −60)"); ax[0].legend(fontsize=6, loc="lower left")
ax[0].set_title("(a) model classes", fontsize=8)
for j, e in enumerate(EV):
    p = M[e]["classes"]["C4 eta, sk"]["post"]["eta"]
    ax[1].errorbar(j, p["mean"], yerr=[[p["mean"] - p["q05"]], [p["q95"] - p["mean"]]], fmt="o", color=COL[e], capsize=3)
ax[1].axhline(1, color="k", lw=0.6, ls="--"); ax[1].axhline(0, color="k", lw=0.6)
ax[1].set_xticks(range(4)); ax[1].set_xticklabels([e[2:] for e in EV], rotation=40, fontsize=7)
ax[1].set_ylabel("1F damper efficiency η (C4)"); ax[1].set_title("(b) η, 90% CI", fontsize=8)
for j, e in enumerate(EV):
    c5 = M[e]["classes"]["C5 eta, sL, sU"]["post"]
    up = M[e]["upper"]
    ax[2].errorbar(j - 0.15, c5["sL"]["mean"], yerr=[[c5["sL"]["mean"] - c5["sL"]["q05"]], [c5["sL"]["q95"] - c5["sL"]["mean"]]],
                   fmt="s", color="tab:blue", ms=4, label="stories 1-2 ($s_L$, full model)" if j == 0 else None)
    ax[2].errorbar(j + 0.15, up["sU_mean"], yerr=[[up["sU_mean"] - up["sU_q05"]], [up["sU_q95"] - up["sU_mean"]]],
                   fmt="o", color="tab:green", ms=4, label="stories 3-8 ($s_U$, substructure)" if j == 0 else None)
ax[2].axhline(1, color="k", lw=0.6, ls="--")
ax[2].set_xticks(range(4)); ax[2].set_xticklabels([e[2:] for e in EV], rotation=40, fontsize=7)
ax[2].set_ylabel("stiffness factor"); ax[2].set_ylim(0.7, 1.17); ax[2].legend(fontsize=5.5, loc="upper right"); ax[2].set_title("(c) localisation", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_v3_model_classes.png"); plt.close(fig)

# ------------------------------------------------ item 2: hierarchical amplitude model
H = json.load(open(RES / "item2_hier.json")); S = np.load(RES / "item2_hier_samples.npy")
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.6, 1]})
for e in EV:
    ws = [w for w in H["windows"] if w["event"] == e]
    ax[0].errorbar([w["A8_rms"] for w in ws], [np.exp(w["log_sk"]) for w in ws], yerr=[2 * np.exp(w["log_sk"]) * w["log_sk_sd"] for w in ws],
                   fmt="o" if ws[0]["status"] == "pre" else "s", color=COL[e], ms=4, label=e)
xa = np.exp(np.linspace(np.log(0.04), np.log(1.5), 50))
for post, c, lab in [(0, "k", "pre-earthquake"), (1, "tab:red", "post-earthquake")]:
    curves = np.exp(S[:, 0][:, None] + S[:, 1][:, None] * np.log(xa)[None] + post * S[:, 2][:, None])
    ax[0].plot(xa, np.median(curves, 0), color=c, lw=1, label=f"{lab} (posterior median)")
    ax[0].fill_between(xa, np.percentile(curves, 2.5, 0), np.percentile(curves, 97.5, 0), color=c, alpha=0.15)
ax[0].set_xscale("log"); ax[0].set_xlabel("8F RMS acceleration in window (m/s²)"); ax[0].set_ylabel("frame-stiffness factor $s_k$")
ax[0].legend(fontsize=5.5, ncol=2); ax[0].set_title("(a) window estimates and hierarchical fit", fontsize=8)
ax[1].hist(np.exp(S[:, 2]), bins=50, color="tab:red", alpha=0.7, density=True)
ax[1].set_xlabel("post / pre stiffness ratio $e^{g}$"); ax[1].set_ylabel("posterior density")
ax[1].set_title("(b) shift at equal amplitude", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_v3_hierarchical.png"); plt.close(fig)

# ------------------------------------------------ item 4: posterior-predictive mainshock
if (RES / "item4_mainshock.json").exists():
    O = json.load(open(RES / "item4_mainshock.json")); Z = np.load(RES / "item4_mainshock_samples.npz")
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.0))
    y = np.arange(1, 8); stories = ["1-2F", "3F", "4F", "5F", "6F", "7F", "8F"]
    allow = np.r_[24, [13] * 6]
    bp = ax[0, 0].boxplot([1e3 * Z["peak_xp_free"][:, s] for s in range(7)], orientation="horizontal", positions=y, widths=0.5,
                          showfliers=False, patch_artist=True)
    for b in bp["boxes"]:
        b.set_facecolor("tab:blue"); b.set_alpha(0.4)
    for s in range(7):
        ax[0, 0].plot([allow[s]] * 2, [y[s] - 0.4, y[s] + 0.4], "k-", lw=1.5)
    ax[0, 0].set_yticks(y); ax[0, 0].set_yticklabels(stories); ax[0, 0].set_xlabel("peak piston travel, no stroke limit (mm)")
    ax[0, 0].set_title("(a) unconstrained demand vs allowable travel", fontsize=8)
    ok = Z["ok"]
    tr = Z["t_rup"][ok, 0]
    tc = Z["t_contact"][:, 0]
    bins = np.arange(35, 95, 1.0)
    ax[0, 1].hist(tc[~np.isnan(tc)], bins=bins, color="tab:blue", alpha=0.5, label="1F first contact (all samples)")
    ax[0, 1].hist(tr, bins=bins, color="tab:red", alpha=0.9, label=f"1F rupture (consistent samples, n={ok.sum()})")
    ax[0, 1].set_yscale("log")
    ax[0, 1].set_xlabel("time in record (s)"); ax[0, 1].set_ylabel("samples"); ax[0, 1].legend(fontsize=6)
    ax[0, 1].set_title(f"(b) timing (samples consistent with damage: {ok.mean():.0%})", fontsize=8)
    fr = Z["f_rup"]
    ax[1, 0].hist(fr[:, 0] / 1e3, bins=20, range=(200, 600), color="0.7", label="prior", density=True)
    ax[1, 0].hist(fr[ok, 0] / 1e3, bins=20, range=(200, 600), color="tab:red", alpha=0.6, label="posterior (1F)", density=True)
    ax[1, 0].hist(fr[ok, 1] / 1e3, bins=20, range=(100, 400), color="tab:green", alpha=0.6, label="posterior (upper)", density=True)
    ax[1, 0].set_xlabel("rupture force per device (kN)"); ax[1, 0].legend(fontsize=6)
    ax[1, 0].set_title("(c) capacity conditioned on observed damage", fontsize=8)
    if "fragility" in O:
        F = O["fragility"]
        ax[1, 1].plot(F["PGA_gal"], F["P_contact"], "o-", color="tab:blue", label="1F stroke end reached")
        ax[1, 1].plot(F["PGA_gal"], F["P_rupture"], "s-", color="tab:red", label="1F rupture")
        ax[1, 1].plot(F["PGA_gal"], F["P_upper_contact"], "^-", color="tab:green", label="any upper stroke end")
        for pga, lab in [(31, "3/9"), (176, "4/7"), (354, "3/11")]:
            ax[1, 1].axvline(pga, color="0.5", ls=":", lw=0.8); ax[1, 1].text(pga, 1.02, lab, fontsize=6, ha="center")
        ax[1, 1].set_xlabel("base PGA of scaled mainshock (cm/s²)"); ax[1, 1].set_ylabel("probability")
        ax[1, 1].legend(fontsize=6); ax[1, 1].set_title("(d) fragility (mainshock waveform scaled)", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "fig_v3_mainshock.png"); plt.close(fig)
    if (RES / "item4_history.npz").exists():
        Hh = dict(np.load(RES / "item4_history.npz"))
        for key in ("drift_free", "drift_cr", "F_free", "F_cr"):
            if Hh[key].ndim == 2:
                Hh[key] = Hh[key][:, 0]          # first story
        fig, ax = plt.subplots(2, 1, figsize=(7.2, 3.6), sharex=True)
        ax[0].plot(Hh["t"], 1e3 * Hh["drift_free"], color="tab:blue", lw=0.5, label="no stroke limit")
        ax[0].plot(Hh["t"], 1e3 * Hh["drift_cr"], color="tab:red", lw=0.5, label="contact and rupture")
        ax[0].set_ylabel("1F drift (mm)"); ax[0].legend(fontsize=6)
        ax[1].plot(Hh["t"], Hh["F_free"] / 1e3, color="tab:blue", lw=0.5)
        ax[1].plot(Hh["t"], Hh["F_cr"] / 1e3, color="tab:red", lw=0.5)
        ax[1].set_ylabel("1F force per device (kN)"); ax[1].set_xlabel("time (s)")
        tr0 = float(np.ravel(Hh["t_rup"])[0])
        if np.isfinite(tr0):
            for a in ax:
                a.axvline(tr0, color="tab:red", ls=":", lw=0.8)
        ax[1].set_xlim(0, 200)
        fig.tight_layout(); fig.savefig(FIG / "fig_v3_mainshock_history.png"); plt.close(fig)
print("figures written")
