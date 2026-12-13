"""Figures for the Bayesian extensions (items 1-5).  python figures_v3.py"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG = Path("figures"); RES = Path("results")
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman", "mathtext.it": "Times New Roman:italic", "mathtext.bf": "Times New Roman:bold", "font.size": 9, "axes.grid": True, "grid.linestyle": ":",
                     "savefig.dpi": 300, "savefig.bbox": "tight"})

# also write a vector PDF (TrueType fonts embedded) next to every PNG, as required for journal artwork
import matplotlib.figure as _mf
plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})
_orig_savefig = _mf.Figure.savefig
def _savefig_png_pdf(self, fname, *a, **k):
    _orig_savefig(self, fname, *a, **k)
    if str(fname).endswith(".png"):
        _orig_savefig(self, str(fname)[:-4] + ".pdf", *a, **k)
_mf.Figure.savefig = _savefig_png_pdf
EV = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
COL = {"2003-05-26": "tab:blue", "2005-08-16": "tab:cyan", "2010-06-13": "k", "2011-03-09": "0.45", "2011-03-24": "tab:red", "2011-04-07": "tab:orange", "2012-12-07": "tab:purple"}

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
EVM = [e for e in ["2003-05-26"] + EV if e in M]          # records with model classes (2003 when available)
classes = list(M[EV[0]]["classes"].keys())
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.6, 1, 1]})
w = 0.8 / len(EVM)
for j, e in enumerate(EVM):
    lz = np.array([M[e]["classes"][c]["logZ"] for c in classes])
    d = lz - lz.max()
    ax[0].bar(np.arange(len(classes)) + (j - (len(EVM) - 1) / 2) * w, d, w, color=COL[e], label=e)
ax[0].set_xticks(range(len(classes))); ax[0].set_xticklabels([c.split(" ", 1)[0] for c in classes])
ax[0].set_yscale("symlog", linthresh=10); ax[0].set_ylim(-2000, 0)
ax[0].set_yticks([0, -5, -10, -100, -1000]); ax[0].set_yticklabels(["0", "−5", "−10", "−100", "−1000"])
ax[0].axhline(-5, color="k", lw=0.5, ls=":")
ax[0].set_ylabel("log evidence − best"); ax[0].legend(fontsize=6, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3)
ax[0].set_title("(a) model classes", fontsize=8)
for j, e in enumerate(EVM):
    p = M[e]["classes"]["C4 eta, sk"]["post"]["eta"]
    ax[1].errorbar(j, p["mean"], yerr=[[p["mean"] - p["q05"]], [p["q95"] - p["mean"]]], fmt="o", color=COL[e], capsize=3)
ax[1].axhline(1, color="k", lw=0.6, ls="--"); ax[1].axhline(0, color="k", lw=0.6)
ax[1].set_xticks(range(len(EVM))); ax[1].set_xticklabels([e[2:] for e in EVM], rotation=40, fontsize=7)
ax[1].set_ylabel("1F damper efficiency η (C4)"); ax[1].set_title("(b) η, 90% CI", fontsize=8)
for j, e in enumerate(EVM):
    c5 = M[e]["classes"]["C5 eta, sL, sU"]["post"]
    up = M[e]["upper"]
    ax[2].errorbar(j - 0.15, c5["sL"]["mean"], yerr=[[c5["sL"]["mean"] - c5["sL"]["q05"]], [c5["sL"]["q95"] - c5["sL"]["mean"]]],
                   fmt="s", color="tab:blue", ms=4, label="stories 1–2 ($s_L$, full model)" if j == 0 else None)
    ax[2].errorbar(j + 0.15, up["sU_mean"], yerr=[[up["sU_mean"] - up["sU_q05"]], [up["sU_q95"] - up["sU_mean"]]],
                   fmt="o", color="tab:green", ms=4, label="stories 3–7 ($s_U$, substructure)" if j == 0 else None)
ax[2].axhline(1, color="k", lw=0.6, ls="--")
ax[2].set_xticks(range(len(EVM))); ax[2].set_xticklabels([e[2:] for e in EVM], rotation=40, fontsize=7)
ax[2].set_ylabel("stiffness factor"); ax[2].set_ylim(0.7, 1.2); ax[2].legend(fontsize=5.5, loc="lower left"); ax[2].set_title("(c) localisation", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_v3_model_classes.png"); plt.close(fig)

# ------------------------------------------------ item 2: hierarchical amplitude model
H = json.load(open(RES / "item2_hier.json")); S = np.load(RES / "item2_hier_samples.npy")
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.6, 1]})
for e in sorted({w["event"] for w in H["windows"]}):
    ws = [w for w in H["windows"] if w["event"] == e]
    ax[0].errorbar([w["A8_rms"] for w in ws], [np.exp(w["log_sk"]) for w in ws], yerr=[2 * np.exp(w["log_sk"]) * w["log_sk_sd"] for w in ws],
                   fmt="o" if ws[0]["status"] == "pre" else "s", color=COL[e], ms=4, label=e)
xa = np.exp(np.linspace(np.log(0.04), np.log(1.5), 50))
for post, c, lab in [(0, "k", "pre-earthquake"), (1, "tab:red", "post-earthquake")]:
    curves = np.exp(S[:, 0][:, None] + S[:, 1][:, None] * np.log(xa)[None] + post * S[:, 2][:, None])
    ax[0].plot(xa, np.median(curves, 0), color=c, lw=1, label=f"{lab} (posterior median)")
    ax[0].fill_between(xa, np.percentile(curves, 2.5, 0), np.percentile(curves, 97.5, 0), color=c, alpha=0.15)
ax[0].set_xscale("log"); ax[0].set_xlabel("8F RMS acceleration in window (m/s²)"); ax[0].set_ylabel("frame-stiffness factor $s_k$")
ax[0].set_ylim(0.55, 1.22); ax[0].legend(fontsize=5.5, ncol=3, loc="lower center"); ax[0].set_title("(a) window estimates and hierarchical fit", fontsize=8)
ax[1].hist(np.exp(S[:, 2]), bins=50, color="tab:red", alpha=0.7, density=True)
ax[1].set_xlabel("post / pre stiffness ratio $\\exp(g)$"); ax[1].set_ylabel("posterior density")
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
    ax[1, 0].set_xlabel("rupture force per device (kN)"); ax[1, 0].set_ylabel("probability density (1/kN)"); ax[1, 0].legend(fontsize=6)
    ax[1, 0].set_title("(c) capacity conditioned on observed damage", fontsize=8)
    if "fragility" in O:
        F = O["fragility"]
        ax[1, 1].plot(F["PGA_gal"], F["P_contact"], "o-", color="tab:blue", label="1F stroke end reached")
        ax[1, 1].plot(F["PGA_gal"], F["P_rupture"], "s-", color="tab:red", label="1F rupture")
        ax[1, 1].plot(F["PGA_gal"], F["P_upper_contact"], "^-", color="tab:green", label="any upper stroke end")
        for pga, lab in [(31, "3/9"), (176, "4/7"), (354, "3/11")]:
            ax[1, 1].axvline(pga, color="0.5", ls=":", lw=0.8); ax[1, 1].text(pga, 1.06, lab, fontsize=6, ha="right" if lab == "3/11" else "center", va="bottom")
        ax[1, 1].set_ylim(-0.05, 1.16)
        ax[1, 1].set_xlabel("base PGA of scaled mainshock (cm/s²)"); ax[1, 1].set_ylabel("probability")
        ax[1, 1].legend(fontsize=6); ax[1, 1].set_title("(d) fragility (mainshock waveform scaled)", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "fig_v3_mainshock.png"); plt.close(fig)
    if (RES / "item4_history.npz").exists() and not (RES / "review_hysteresis.npz").exists():   # else drawn by review_hysteresis.py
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

# ------------------------------------------------ item 6: Kalman tracking
for DIR in ("EW", "NS"):
    pth = RES / f"item6_tracking_{DIR}.json"
    if not pth.exists():
        continue
    T6 = json.load(open(pth))
    fig, ax = plt.subplots(3, 4, figsize=(7.2, 4.6), sharex="col", gridspec_kw={"height_ratios": [1, 1, 0.6]})
    for j, e in enumerate(EV):
        r = T6["events"][e]; t = np.array(r["t"]); lsk = np.array(r["lsk"]); sd = np.array(r["lsk_sd"])
        eta = np.array(r["eta"]); esd = np.array(r["eta_sd"]); env = np.array(r["env8"])
        ax[0, j].fill_between(t, np.exp(lsk - 2 * sd), np.exp(lsk + 2 * sd), color=COL[e], alpha=0.25)
        ax[0, j].plot(t, np.exp(lsk), color=COL[e], lw=0.8)
        ax[0, j].set_ylim(*((0.65, 1.25) if DIR == "EW" else (0.55, 1.3))); ax[0, j].axhline(1, color="k", lw=0.5, ls="--")
        ax[1, j].fill_between(t, eta - 2 * esd, eta + 2 * esd, color=COL[e], alpha=0.25)
        ax[1, j].plot(t, eta, color=COL[e], lw=0.8); ax[1, j].set_ylim(*((-0.3, 1.8) if DIR == "EW" else (-1.0, 3.0)))
        ax[1, j].axhline(1, color="k", lw=0.5, ls="--"); ax[1, j].axhline(0, color="k", lw=0.5)
        ax[2, j].plot(t, env, color="0.4", lw=0.7); ax[2, j].set_xlabel("time (s)")
        ax[0, j].set_title(e, fontsize=8)
    ax[0, 0].set_ylabel("$s_k(t)$"); ax[1, 0].set_ylabel("$\\eta(t)$"); ax[2, 0].set_ylabel("8F RMS (m/s²)")
    fig.tight_layout(); fig.savefig(FIG / f"fig_v4_tracking_{DIR}.png"); plt.close(fig)
    if "synthetic" in T6:
        S6 = T6["synthetic"]
        fig, ax = plt.subplots(2, 4, figsize=(7.2, 3.2), sharex=True)
        t = np.arange(len(S6["constant"]["true_sk"])) / 50.0
        for j, (nm, d) in enumerate(S6.items()):
            ax[0, j].plot(t, d["true_sk"], "k--", lw=0.8, label="true")
            ax[0, j].plot(t, np.exp(d["lsk+eta"]["lsk"]), color="tab:blue", lw=0.8, label="joint EKF+RTS")
            ax[0, j].plot(t, np.exp(d["lsk"]["lsk"]), color="tab:orange", lw=0.8, label="$s_k$ only")
            ax[1, j].plot(t, d["true_eta"], "k--", lw=0.8); ax[1, j].plot(t, d["lsk+eta"]["eta"], color="tab:blue", lw=0.8)
            ax[0, j].set_title(nm, fontsize=8); ax[0, j].set_ylim(0.7, 1.1); ax[1, j].set_ylim(-0.3, 1.4); ax[1, j].set_xlabel("time (s)")
        ax[0, 0].set_ylabel("$s_k$"); ax[1, 0].set_ylabel("η"); ax[0, 0].legend(fontsize=5.5)
        fig.tight_layout(); fig.savefig(FIG / "fig_v4_tracking_synthetic.png"); plt.close(fig)
print("tracking figures done")

# ------------------------------------------------ item 7: validation
if (RES / "item7_validation.json").exists():
    V = json.load(open(RES / "item7_validation.json"))
    fig = plt.figure(figsize=(7.2, 4.7)); gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 0.55], height_ratios=[1, 1])
    ax = [fig.add_subplot(gs[0, :2]), fig.add_subplot(gs[1, :]), fig.add_subplot(gs[0, 2])]
    labs, blind, selfv, infl, wrong = [], [], [], [], []
    for r in V["cross"]:
        SH = {"2003-05-26": "2003", "2005-08-16": "2005", "2010-06-13": "2010", "2011-03-09": "3/9", "2011-03-24": "3/24", "2011-04-07": "4/7", "2012-12-07": "2012"}
        labs.append(f"{SH[r['source']]}→{SH[r['target']]}\n×{r['amp_ratio']:.1f}")
        blind.append(np.mean([r["pred"][c]["nrmse"] for c in ("a4", "a8", "u7")]))
        selfv.append(np.mean(list(r["self_nrmse_target"].values())))
        infl.append(r["inflation_for_90"]); wrong.append(r["wrong_hypothesis"])
    x = np.arange(len(labs))
    ax[0].bar(x - 0.2, selfv, 0.4, color="0.7", label="fit to target (not blind)")
    ax[0].bar(x + 0.2, blind, 0.4, color=["tab:red" if w else "tab:blue" for w in wrong], label="blind prediction")
    ax[0].set_xticks(x); ax[0].set_xticklabels([l.replace("\n", " ") for l in labs], fontsize=6.5, rotation=35, ha="right"); ax[0].set_ylabel("mean NRMSE (a4, a8, u7)")
    ax[0].set_ylim(0, 1.65); ax[0].legend(fontsize=6, loc="upper left", ncol=2); ax[0].set_title("(a) cross-event prediction (red: pre→post)", fontsize=8)
    # (b) calibration of 90 % intervals: current (posterior + source error) vs proposed (embedded variability)
    C13 = []
    for d, suf in (("EW", ""), ("NS", "_NS")):
        f = RES / f"item13_calibrated_v2{suf}.json"
        if f.exists():
            for p in json.load(open(f))["pairs"]:
                C13.append((d, p))
    if C13:
        SH = {"2003-05-26": "2003", "2005-08-16": "2005", "2010-06-13": "2010", "2011-03-09": "3/9", "2011-03-24": "3/24", "2011-04-07": "4/7", "2012-12-07": "2012"}
        C13.sort(key=lambda dp: (dp[1]["wrong_hypothesis"], dp[0]))
        xb = np.arange(len(C13))
        cov = lambda p, m: np.mean([p["scores"][m][c]["cov"] for c in ("a4", "a8", "u7")])
        ax[1].bar(xb - 0.2, [cov(p, "M0") for _, p in C13], 0.4, color="0.65", label="current")
        ax[1].bar(xb + 0.2, [cov(p, "M3") for _, p in C13], 0.4, color=["tab:red" if p["wrong_hypothesis"] else "tab:blue" for _, p in C13], label="embedded variability")
        ax[1].axhline(0.9, color="k", ls="--", lw=0.7)
        ax[1].set_xticks(xb); ax[1].set_xticklabels([f"{d} {SH[p['source']]}→{SH[p['target']]}" for d, p in C13], rotation=60, ha="right", fontsize=6)
        ax[1].set_ylim(0, 1.18); ax[1].set_ylabel("coverage of 90% intervals"); ax[1].legend(fontsize=6, loc="upper left", ncol=2)
        ax[1].set_title("(b) blind interval calibration", fontsize=8)
    L = V["loso"]; ch = list(L.keys())
    ax[2].plot([L[c]["self"] for c in ch], [L[c]["nrmse_heldout"] for c in ch], "o", color="tab:blue")
    for c in ch:
        ax[2].annotate(c, (L[c]["self"], L[c]["nrmse_heldout"]), fontsize=7, xytext=(3, 3), textcoords="offset points")
    lim = [0.1, 0.4]; ax[2].plot(lim, lim, "k--", lw=0.6); ax[2].set_xlim(lim); ax[2].set_ylim(lim)
    ax[2].set_xlabel("NRMSE, channel used"); ax[2].set_ylabel("NRMSE, channel held out"); ax[2].set_title("(c) leave-one-sensor-out, 4/7", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "fig_v4_validation.png"); plt.close(fig)

# ------------------------------------------------ item 8: sensitivity
if (RES / "item8_sensitivity.json").exists():
    Sx = json.load(open(RES / "item8_sensitivity.json"))
    var = ["baseline", "neff_half", "neff_double", "bandwidth", "ar1", "wide_prior"]
    vl = ["baseline", "$N_{eff}$/2", "$N_{eff}$×2", "2BT", "AR(1)", "wide prior"]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.6))
    for k, e in enumerate(["2011-03-24", "2011-04-07"]):
        d1, d2 = [], []
        for v in var:
            lz = {c: Sx[e][v][c]["logZ"] for c in Sx[e][v]}; b = max(lz.values())
            d1.append(b - lz["C1 eta"]); d2.append(b - lz["C2 sk"])
        xx = np.arange(len(var)) + (k - 0.5) * 0.35
        ax[0].bar(xx, d1, 0.17, color="tab:red", alpha=0.5 + 0.4 * k, label=f"C1 damper loss only, {e[5:]}")
        ax[0].bar(xx + 0.17, d2, 0.17, color="tab:blue", alpha=0.5 + 0.4 * k, label=f"C2 frame only, {e[5:]}")
        for v_i, v in enumerate(var):
            p = Sx[e][v]["C5 eta, sL, sU"]["post"]
            ax[1].errorbar(v_i + (k - 0.5) * 0.3, p["eta"]["mean"], yerr=[[p["eta"]["mean"] - p["eta"]["q05"]], [p["eta"]["q95"] - p["eta"]["mean"]]],
                           fmt="o", color=COL[e], ms=3, label=f"η, {e}" if v_i == 0 else None)
            ax[1].plot(v_i + (k - 0.5) * 0.3, p["sU"]["mean"], "s", color=COL[e], mfc="none", ms=4, label=f"$s_U$ {e[5:]}" if v_i == 0 else None)
    ax[0].set_yscale("log"); ax[0].set_xticks(range(len(var))); ax[0].set_xticklabels(vl, fontsize=6, rotation=30)
    ax[0].set_ylabel("log Bayes factor vs best class"); ax[0].set_ylim(50, 3e4); ax[0].legend(fontsize=6, ncol=2, loc="upper left"); ax[0].set_title("(a) rejection of single-cause classes", fontsize=8)
    ax[1].set_xticks(range(len(var))); ax[1].set_xticklabels(vl, fontsize=6, rotation=30); ax[1].axhline(1, color="k", lw=0.5, ls="--")
    ax[1].set_ylabel("η (90% interval) and $s_U$, class C5"); ax[1].set_ylim(-0.05, 1.25); ax[1].legend(fontsize=6, loc="upper center", ncol=4, columnspacing=0.8, handletextpad=0.3); ax[1].set_title("(b) parameters across error models", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "fig_v4_sensitivity.png"); plt.close(fig)

# ------------------------------------------------ item 9: NS vs EW
if (RES / "item15_modelsel_NS.json").exists():
    MN = json.load(open(RES / "item15_modelsel_NS.json")); NSR = json.load(open(RES / "item9_ns.json"))
    HN = json.load(open(RES / "item2_hier_NS.json")); SN = np.load(RES / "item2_hier_samples_NS.npy")
    MR = json.load(open(RES / "results.json"))
    DF = json.load(open(RES / "item10_dampfloor.json")) if (RES / "item10_dampfloor.json").exists() else None
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.5))
    ax[0].plot(range(4), [MR["modal"][e]["f1"] for e in EV], "o-", color="k", label="EW")
    ax[0].plot(range(4), [NSR["events"][e]["f1"] for e in EV], "s--", color="tab:purple", label="NS")
    ax[0].set_xticks(range(4)); ax[0].set_xticklabels([e[2:] for e in EV], rotation=40, fontsize=7); ax[0].set_ylabel("$f_1$ from 8F/1F TF (Hz)")
    ax[0].legend(fontsize=6); ax[0].set_title("(a) fundamental frequency", fontsize=8)
    for j, e in enumerate(EV):
        for d, Mx, mk, c in (("EW", M, "o", "k"), ("NS", MN, "s", "tab:purple")):
            u = Mx[e]["upper"]
            ax[1].errorbar(j + (0.12 if d == "NS" else -0.12), u["sU_mean"], yerr=[[u["sU_mean"] - u["sU_q05"]], [u["sU_q95"] - u["sU_mean"]]],
                           fmt=mk, color=c, ms=4, label=d if j == 0 else None)
    ax[1].axhline(1, color="k", lw=0.5, ls="--"); ax[1].set_xticks(range(len(EVM))); ax[1].set_xticklabels([e[2:] for e in EVM], rotation=40, fontsize=7)
    ax[1].set_ylabel("upper-substructure $s_U$"); ax[1].legend(fontsize=6); ax[1].set_title("(b) stories 3–7, independent of 1F", fontsize=8)
    SE = np.load(RES / "item2_hier_samples.npy")
    ax[2].hist(np.exp(SE[:, 2]), bins=50, density=True, alpha=0.6, color="k", label="EW")
    ax[2].hist(np.exp(SN[:, 2]), bins=50, density=True, alpha=0.6, color="tab:purple", label="NS")
    ax[2].set_xlabel("post/pre stiffness ratio at equal amplitude"); ax[2].legend(fontsize=6); ax[2].set_title("(c) hierarchical model", fontsize=8)
    fig.tight_layout(); fig.savefig(FIG / "fig_v4_ns_vs_ew.png"); plt.close(fig)
print("v4 figures done")

# ------------------------------------------------ model schematic (Figure 5): 7-DOF model and substructure split
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
def spring(ax, x, y0, y1, w=0.12, n=6):
    ys = np.linspace(y0 + 0.12 * (y1 - y0), y1 - 0.12 * (y1 - y0), 2 * n + 1)
    xs = [x] + [x + (w if i % 2 else -w) for i in range(1, len(ys) - 1)] + [x]
    ax.plot([x, x], [y0, ys[0]], "k", lw=0.8); ax.plot(xs, ys, "k", lw=0.8); ax.plot([x, x], [ys[-1], y1], "k", lw=0.8)
def dashpot(ax, x, y0, y1, w=0.13, color="k"):
    ym = 0.5 * (y0 + y1)
    ax.plot([x, x], [y0, ym - 0.12], color=color, lw=0.8)
    ax.plot([x - w, x - w, x + w, x + w], [ym + 0.12, ym - 0.12, ym - 0.12, ym + 0.12], color=color, lw=0.8)
    ax.plot([x - 0.8 * w, x + 0.8 * w], [ym, ym], color=color, lw=1.6); ax.plot([x, x], [ym, y1], color=color, lw=0.8)
def story(ax, xc, y0, y1, label, damper_label):
    spring(ax, xc - 0.35, y0, y1); dashpot(ax, xc + 0.05, y0, y1); dashpot(ax, xc + 0.55, y0, y1, color="tab:blue")
    for yy in (y0, y1):
        ax.plot([xc - 0.35, xc + 0.55], [yy, yy], "k", lw=0.8)
    ax.text(xc - 0.62, 0.5 * (y0 + y1), label, ha="right", va="center", fontsize=7)
    ax.text(xc + 0.75, 0.5 * (y0 + y1), damper_label, ha="left", va="center", fontsize=6.5, color="tab:blue")
def mass(ax, xc, y, label):
    ax.add_patch(Rectangle((xc - 0.55, y), 1.3, 0.28, fc="0.85", ec="k", lw=0.8))
    ax.text(xc + 0.1, y + 0.14, label, ha="center", va="center", fontsize=7)
def ground(ax, xc, y):
    ax.plot([xc - 0.7, xc + 0.9], [y, y], "k", lw=1.2)
    for xx in np.linspace(xc - 0.65, xc + 0.85, 9):
        ax.plot([xx, xx - 0.1], [y, y - 0.12], "k", lw=0.6)
def sensor_acc(ax, x, y, txt):
    ax.add_patch(Polygon([[x, y], [x + 0.18, y + 0.12], [x + 0.18, y - 0.12]], closed=True, fc="tab:red", ec="tab:red"))
    ax.text(x + 0.24, y, txt, va="center", fontsize=6.5, color="tab:red")
fig, ax = plt.subplots(1, 2, figsize=(7.2, 5.0), gridspec_kw={"width_ratios": [1.15, 1]})
floors = ["3F", "4F", "5F", "6F", "7F", "8F", "RF"]
dl = ["$n\\,f_{d,1}$"] + [f"$n\\,f_{{d,{i}}}$" for i in range(2, 8)]
for k_, a in enumerate(ax):
    a.set_xlim(-1.8, 3.4); a.set_ylim(-0.6, 8.6 if k_ == 0 else 8.6); a.axis("off")
xc = 0.4
ground(ax[0], xc, 0.0)
y = 0.0
for i in range(7):
    story(ax[0], xc, y, y + 0.9, f"$k_{i + 1},\\,c_{{f,{i + 1}}}$", dl[i]); y += 0.9
    mass(ax[0], xc, y, f"$m_{i + 1}$ ({floors[i]})"); y += 0.28
sensor_acc(ax[0], xc + 0.85, -0.2, "$\\ddot x_g$ (1F, measured)")
sensor_acc(ax[0], xc + 0.85, 2 * 1.18 - 0.14, "4F acc.")
sensor_acc(ax[0], xc + 0.85, 6 * 1.18 - 0.14, "8F acc.")
ax[0].text(xc + 1.6, -0.55, "1F damper force & def.", fontsize=6, color="tab:blue")
ax[0].text(xc + 1.6, 6 * 1.18 + 0.35, "8F damper\nforce & def.", fontsize=6, color="tab:blue")
ycut = 2 * 1.18 + 0.05
ax[0].plot([-1.7, 3.3], [ycut, ycut], "--", color="tab:green", lw=1.0)
ax[0].text(-1.7, ycut + 0.1, "interface: 4F (instrumented)", fontsize=6.5, color="tab:green")
ax[0].text(xc + 1.6, 1.0, "lower part: stories 1–2\n(base to 4F, $s_L$)", fontsize=6.5, color="tab:green")
ax[0].text(xc + 1.6, 4.3, "upper part: stories 3–7\n(4F to roof, $s_U$)", fontsize=6.5, color="tab:green")
ax[0].set_title("(a) seven-DOF model with explicit dampers", fontsize=8)
# (b) upper substructure
ground(ax[1], xc, 2 * 1.18 + 0.28)
y = 2 * 1.18 + 0.28
for i in range(2, 7):
    story(ax[1], xc, y, y + 0.9, f"$s_U k_{i + 1}$", f"$n\\,f_{{d,{i + 1}}}$"); y += 0.9
    mass(ax[1], xc, y, f"$m_{i + 1}$ ({floors[i]})"); y += 0.28
ax[1].add_patch(FancyArrowPatch((xc - 0.9, 2 * 1.18 + 0.05), (xc + 1.1, 2 * 1.18 + 0.05), arrowstyle="<->", mutation_scale=8, color="tab:red"))
ax[1].text(xc + 0.1, 2 * 1.18 - 0.35, "input: measured 4F acceleration $\\ddot x_4$", ha="center", fontsize=6.5, color="tab:red")
sensor_acc(ax[1], xc + 0.85, 6 * 1.18 - 0.14, "8F acc. (output)")
ax[1].text(xc + 1.6, 6 * 1.18 + 0.35, "8F damper def.\n(output)", fontsize=6, color="tab:blue")
ax[1].set_title("(b) upper substructure (independent of 1F and soil)", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_v4_model.png"); plt.close(fig)
print("model schematic done")
