"""Reproduce every result and figure of the revised paper.

    python run_all.py            # full run (~5 min on 4 cores)

Outputs: results/*.csv, results/results.json, figures/*.png
"""
from __future__ import annotations
import json, time
from dataclasses import replace
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import signal

from bldg.io import load_event, read_mainshock, EVENTS, MASS, FS, bandpass
from bldg.model import Building, simulate, simulate_progressive, drifts, damper_forces, N_DAMPERS_EW
from bldg.ident import fit_kelvin, fit_maxwell, output_error, aekf, GROUPS, nrmse, predict
from bldg.modal import transfer, peak
from bldg.forward import STROKE, F_CAP, peaks, first_exceed, monte_carlo

OUT = Path(__file__).parent / "results"; OUT.mkdir(exist_ok=True)
FIG = Path(__file__).parent / "figures"; FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman", "mathtext.it": "Times New Roman:italic", "mathtext.bf": "Times New Roman:bold", "font.size": 9, "axes.grid": True, "grid.linestyle": ":",
                     "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight"})

# also write a vector PDF (TrueType fonts embedded) next to every PNG, as required for journal artwork
import matplotlib.figure as _mf
plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})
_orig_savefig = _mf.Figure.savefig
def _savefig_png_pdf(self, fname, *a, **k):
    _orig_savefig(self, fname, *a, **k)
    if str(fname).endswith(".png"):
        _orig_savefig(self, str(fname)[:-4] + ".pdf", *a, **k)
_mf.Figure.savefig = _savefig_png_pdf
FLOORS = ["3F", "4F", "5F", "6F", "7F", "8F", "RF"]
STORY = ["1-2F", "3F", "4F", "5F", "6F", "7F", "8F"]
R = {}
t_start = time.time()


def log(*a):
    print(f"[{time.time() - t_start:6.1f}s]", *a, flush=True)


def dbl_int(a, lo=0.2, hi=10.0):
    sos = signal.butter(4, [lo, hi], "band", fs=FS, output="sos")
    v = signal.sosfiltfilt(sos, np.cumsum(signal.sosfiltfilt(sos, a)) / FS)
    return signal.sosfiltfilt(sos, np.cumsum(v) / FS)


# ============================================================ 0. data, sensor forensics
events = {n: load_event(n) for n in EVENTS}
log("events loaded")
rows = []
for n, e in events.items():
    x4 = dbl_int(e.a4 - e.a0)
    u1 = bandpass(e.u1, 0.2, 10)
    rows.append({"event": n, "status": e.status, "PGA_EW_gal": e.peaks["a0_gal"], "a4_gal": e.peaks["a4_gal"],
                 "a8_gal": e.peaks["a8_gal"], "u1_mm": e.peaks["u1_mm"], "F1_kN": e.peaks["F1_kN"],
                 "u7_mm": e.peaks["u7_mm"], "F7_kN": e.peaks["F7_kN"],
                 "u1_offset_mm": -e.offsets["u1_mm"], "F1_offset_kN": e.offsets["F1_kN"],
                 "x4_mm": 1e3 * np.abs(x4).max(), "corr_u1_x4": float(np.corrcoef(u1, x4)[0, 1]),
                 "u1_over_x4": float(u1.std() / x4.std())})
R["events"] = rows

# ============================================================ 1. damper constitutive identification
dampers = {}
for n in ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]:
    e = events[n]
    d = {}
    for loc, u, f in [("1F", e.u1, e.f1), ("8F", e.u7, e.f7)]:
        k = fit_kelvin(u, f)
        m = fit_maxwell(u, f)
        d[loc] = {"cd": k["cd"], "kd": k["kd"], "se_cd": k["se_cd"], "se_kd": k["se_kd"], "r2": k["r2"],
                  "mx_cd": m["cd"], "mx_kb": m["kb"], "mx_r2": m["r2"], "_k": k, "_m": m}
    dampers[n] = d
R["dampers"] = {n: {l: {k: float(v) for k, v in d.items() if not k.startswith("_")} for l, d in dd.items()}
                for n, dd in dampers.items()}
log("dampers identified")


def damper_vectors(ev1, ev7):
    return (np.r_[dampers[ev1]["1F"]["cd"], [dampers[ev7]["8F"]["cd"]] * 6],
            np.r_[dampers[ev1]["1F"]["kd"], [dampers[ev7]["8F"]["kd"]] * 6])


# ============================================================ 2. modal (non-parametric)
modal = {}
for n, e in events.items():
    f, H, C = transfer(e.a0, e.a8, FS, nperseg=4096)
    fp, z, A = peak(f, H)
    modal[n] = {"f1": fp, "zeta_hp": z, "amp": A, "coh": float(np.interp(fp, f, C)), "_f": f, "_H": H}
R["modal"] = {n: {k: float(v) for k, v in d.items() if not k.startswith("_")} for n, d in modal.items()}

# ============================================================ 3. global identification (Stage 1)
ident = {}
for n in ["2010-06-13", "2011-03-09"]:
    e = events[n]
    cd, kd = damper_vectors(n, n)
    b0 = Building(m=MASS.copy(), k=np.full(7, 1.5e8), zeta=0.02, cd=cd, kd=kd)
    r = output_error(b0, e, groups=GROUPS)
    fr, zr = r["building"].complex_modes()
    r["modes"] = (fr, zr)
    ident[n] = r
    log(f"OE {n}:", dict(zip(r["names"], np.round(r["est"], 4))))
cd, kd = damper_vectors("2011-03-09", "2011-03-09")
ra = aekf(Building(m=MASS.copy(), k=np.full(7, 1.5e8), zeta=0.02, cd=cd, kd=kd), events["2011-03-09"],
          groups=GROUPS, decim=4, q=1e-9)
log("AEKF done")
R["ident"] = {n: {"names": r["names"], "est": r["est"].tolist(), "std": r["std"].tolist(),
                  "fit": r["fit"], "f_modes": r["modes"][0][:3].tolist(), "zeta_modes": r["modes"][1][:3].tolist(),
                  "k_story": r["building"].k.tolist()} for n, r in ident.items()}
R["aekf_0309"] = {"est": np.exp(ra["theta"]).tolist(), "std_log": ra["std_log"].tolist(),
                  "lambda_active_frac": float((ra["lambda"] > 1).mean())}
B0309 = ident["2011-03-09"]["building"]
B2010 = ident["2010-06-13"]["building"]

# frequency check: effect of removing the 1F dampers / all dampers from the identified models
fcheck = {}
for n, b in [("2010-06-13", B2010), ("2011-03-09", B0309)]:
    nd0 = b.nd.copy(); nd0[0] = 0
    nd_all = np.zeros(7)
    fcheck[n] = {"intact": b.complex_modes()[0][0],
                 "no_1F_dampers": replace(b, nd=nd0).complex_modes()[0][0],
                 "no_dampers": replace(b, nd=nd_all).complex_modes()[0][0],
                 "zeta_intact": b.complex_modes()[1][0],
                 "zeta_no_1F": replace(b, nd=nd0).complex_modes()[1][0]}
R["freq_check"] = fcheck

# ============================================================ 4. mainshock reconstruction (Stage 2)
ag, dtm = read_mainshock("EW")
u, v, a = simulate(B0309, ag, dtm)
nom = peaks(B0309, u, v, a)
fx = first_exceed(B0309, u, v, dtm)
r0 = ident["2011-03-09"]


def apply(th):
    b = replace(B0309, k=B0309.k.copy())
    for j, g in enumerate(GROUPS):
        b.k[g] = np.exp(th[j])
    b.zeta = np.exp(th[len(GROUPS)])
    return b


th_mean = np.log(r0["est"])
dsamp = []
for lam in np.linspace(0, 1, 11):  # damper properties spanning the two measured pre-event states
    c1 = (1 - lam) * dampers["2010-06-13"]["1F"]["cd"] + lam * dampers["2011-03-09"]["1F"]["cd"]
    k1 = (1 - lam) * dampers["2010-06-13"]["1F"]["kd"] + lam * dampers["2011-03-09"]["1F"]["kd"]
    c7 = (1 - lam) * dampers["2010-06-13"]["8F"]["cd"] + lam * dampers["2011-03-09"]["8F"]["cd"]
    k7 = (1 - lam) * dampers["2010-06-13"]["8F"]["kd"] + lam * dampers["2011-03-09"]["8F"]["kd"]
    dsamp.append(((c1, k1), (c7, k7)))
# identification covariance is inflated x4 (std x2) to account for model-form error
mc = monte_carlo(B0309, th_mean, 4 * r0["cov_log"], apply, ag, dtm, dsamp, n=300)
# alternative baseline: model identified from the independent 2010 event
u2, v2, a2 = simulate(B2010, ag, dtm)
nom2010 = peaks(B2010, u2, v2, a2)
# progressive-failure model: 1F dampers rupture when their stroke capacity is reached
up, vp, ap, fail = simulate_progressive(B0309, ag, dtm, STROKE, story_fail=(0,), residual=0.0)
bfail = replace(B0309, nd=B0309.nd.copy()); bfail.nd[0] = 0
prog = peaks(B0309, up, vp, ap)
log("mainshock done; 1F rupture at", fail)
R["mainshock"] = {
    "PGA_gal": float(100 * np.abs(ag).max()),
    "nominal": {k: v.tolist() for k, v in nom.items()},
    "nominal_2010model": {k: v.tolist() for k, v in nom2010.items()},
    "mc_p05": {k: np.percentile(v, 5, axis=0).tolist() for k, v in mc.items()},
    "mc_p50": {k: np.percentile(v, 50, axis=0).tolist() for k, v in mc.items()},
    "mc_p95": {k: np.percentile(v, 95, axis=0).tolist() for k, v in mc.items()},
    "P_exceed_stroke": (mc["drift"] > STROKE).mean(0).tolist(),
    "P_exceed_force": (mc["force"] > F_CAP).mean(0).tolist(),
    "P_exceed_both": ((mc["drift"] > STROKE) & (mc["force"] > F_CAP)).mean(0).tolist(),
    "first_exceed_time_s": fx.tolist(),
    "progressive": {"fail_time_s": {str(k): v for k, v in fail.items()}, **{k: v.tolist() for k, v in prog.items()}},
}

# ============================================================ 5. post-earthquake evaluation (Stage 3)
post = {}
cases = [("2011-03-09", "2010-06-13", "validation (pre-event, intact dampers)"),
         ("2011-03-24", "2010-06-13", "post-event, equal input amplitude (~30 gal)"),
         ("2011-04-07", "2011-03-09", "post-event, strong aftershock (176 gal)")]
for ev_name, ref, label in cases:
    e = events[ev_name]
    bref = ident[ref]["building"]
    cd1, kd1 = dampers[ref]["1F"]["cd"], dampers[ref]["1F"]["kd"]
    cd7, kd7 = dampers[ev_name]["8F"]["cd"], dampers[ev_name]["8F"]["kd"]   # measured in the same event
    base = replace(bref, cd=np.r_[cd1, [cd7] * 6], kd=np.r_[kd1, [kd7] * 6], nd=bref.nd.copy())
    ch = ("a4", "a8", "u7")
    out = {"label": label, "reference": ref}
    for hyp, free, nd1 in [("H0 intact", (), 1.0), ("H1 1F dampers lost", (), 0.0)]:
        b = replace(base, nd=base.nd.copy()); b.nd[0] = N_DAMPERS_EW * nd1
        p = predict(b, e)
        i0 = int(2 * FS)
        out[hyp] = {c: nrmse(getattr(e, c)[i0:], p[c][i0:]) for c in ch}
        out[hyp]["f1"] = b.complex_modes()[0][0]
    # coarse grid over (eta, frame-stiffness scale) to locate the global basin of the cost
    etas_g = np.linspace(0, 1.5, 7); sks_g = np.linspace(0.6, 1.1, 11)
    grid = np.zeros((len(sks_g), len(etas_g)))
    for a_, sk in enumerate(sks_g):
        for b_, eta in enumerate(etas_g):
            bg = replace(base, k=base.k * sk, nd=base.nd.copy()); bg.nd[0] = N_DAMPERS_EW * eta
            pg = predict(bg, e)
            grid[a_, b_] = np.mean([nrmse(getattr(e, c)[int(2 * FS):], pg[c][int(2 * FS):]) for c in ch])
    ia, ib = np.unravel_index(np.argmin(grid), grid.shape)
    out["grid_eta"] = etas_g.tolist(); out["grid_sk"] = sks_g.tolist(); out["grid_nrmse"] = grid.tolist()
    rH2 = output_error(base, e, free=("eta1",), channels=ch, init={"eta1": max(etas_g[ib], 0.05)})
    out["H2 eta free"] = {**{c: rH2["fit"][c]["nrmse"] for c in ch}, "eta1": float(rH2["est"][0]),
                          "eta1_std": float(rH2["std"][0]), "f1": rH2["building"].complex_modes()[0][0]}
    rH3 = output_error(base, e, free=("eta1", "sk"), channels=ch,
                       init={"eta1": max(etas_g[ib], 0.05), "sk": sks_g[ia]})
    out["H3 eta + frame scale"] = {**{c: rH3["fit"][c]["nrmse"] for c in ch}, "eta1": float(rH3["est"][0]),
                                   "eta1_std": float(rH3["std"][0]), "sk": float(rH3["est"][1]),
                                   "sk_std": float(rH3["std"][1]), "f1": rH3["building"].complex_modes()[0][0]}
    out["_pred_H3"] = rH3["pred"]
    # profile of the cost versus eta, frame-stiffness scale re-optimised at each eta
    from scipy.optimize import minimize_scalar
    etas = np.linspace(0, 1.5, 13)
    prof, prof_sk = [], []
    def cost_eta_sk(eta, sk):
        bq = replace(base, k=base.k * sk, nd=base.nd.copy()); bq.nd[0] = N_DAMPERS_EW * eta
        pq = predict(bq, e)
        return np.mean([nrmse(getattr(e, c)[int(2 * FS):], pq[c][int(2 * FS):]) for c in ch])
    for eta in etas:
        rs = minimize_scalar(lambda sk: cost_eta_sk(eta, sk), bounds=(0.55, 1.15), method="bounded",
                             options={"xatol": 1e-3})
        prof.append(float(rs.fun)); prof_sk.append(float(rs.x))
    out["profile_eta"] = etas.tolist(); out["profile_nrmse"] = prof; out["profile_sk"] = prof_sk
    out["_pred_H0"] = predict(replace(base), e)
    b1 = replace(base, nd=base.nd.copy()); b1.nd[0] = 0
    out["_pred_H1"] = predict(b1, e)
    post[ev_name] = out
    log("post", ev_name, {k: v for k, v in out["H3 eta + frame scale"].items()})
R["post"] = {n: {k: v for k, v in d.items() if not k.startswith("_")} for n, d in post.items()}


# ============================================================ tables
def to_csv(path, header, rows):
    with open(path, "w") as f:
        f.write(",".join(header) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


to_csv(OUT / "table_events.csv", list(rows[0].keys()), [[round(v, 4) if isinstance(v, float) else v for v in r.values()] for r in rows])
to_csv(OUT / "table_dampers.csv", ["event", "loc", "cd_kNs_m", "se", "kd_kN_m", "se", "R2_kelvin", "maxwell_cd", "maxwell_kb", "R2_maxwell"],
       [[n, l, round(d["cd"] / 1e3, 1), round(d["se_cd"] / 1e3, 1), round(d["kd"] / 1e3, 1), round(d["se_kd"] / 1e3, 1),
         round(d["r2"], 3), round(d["mx_cd"] / 1e3, 1), round(d["mx_kb"] / 1e3, 1), round(d["mx_r2"], 3)]
        for n, dd in R["dampers"].items() for l, d in dd.items()])
to_csv(OUT / "table_modal.csv", ["event", "PGA_gal", "f1_Hz", "zeta_halfpower", "coherence"],
       [[n, round(events[n].peaks["a0_gal"], 1), round(d["f1"], 3), round(d["zeta_hp"], 3), round(d["coh"], 2)] for n, d in R["modal"].items()])
to_csv(OUT / "table_mainshock.csv", ["story", "drift_nom_mm", "drift_p05", "drift_p50", "drift_p95", "stroke_mm", "P_exc_stroke",
                                     "force_nom_kN", "force_p05", "force_p50", "force_p95", "cap_kN", "P_exc_force", "drift_2010model_mm",
                                     "drift_progressive_mm"],
       [[STORY[s], round(1e3 * nom["drift"][s], 1), round(1e3 * R["mainshock"]["mc_p05"]["drift"][s], 1),
         round(1e3 * R["mainshock"]["mc_p50"]["drift"][s], 1), round(1e3 * R["mainshock"]["mc_p95"]["drift"][s], 1),
         1e3 * STROKE[s], round(R["mainshock"]["P_exceed_stroke"][s], 3), round(nom["force"][s] / 1e3, 1),
         round(R["mainshock"]["mc_p05"]["force"][s] / 1e3, 1), round(R["mainshock"]["mc_p50"]["force"][s] / 1e3, 1),
         round(R["mainshock"]["mc_p95"]["force"][s] / 1e3, 1), F_CAP[s] / 1e3, round(R["mainshock"]["P_exceed_force"][s], 3),
         round(1e3 * nom2010["drift"][s], 1), round(1e3 * prog["drift"][s], 1)] for s in range(7)])

# ============================================================ figures
# Fig A: sensor forensics
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.3))
for i, n in enumerate(["2011-03-09", "2011-04-07"]):
    e = events[n]; x4 = dbl_int(e.a4 - e.a0); u1 = bandpass(e.u1, 0.2, 10)
    ax[i].plot(1e3 * x4, 1e3 * u1, lw=0.3, color="k")
    ax[i].set_xlabel("4F displacement rel. to base (mm)"); ax[i].set_ylabel("1F damper deformation (mm)")
    ax[i].set_title(f"({'ab'[i]}) {n}, r = {np.corrcoef(u1, x4)[0, 1]:.2f}", fontsize=8)
yrs = [r["event"] for r in rows]
ax[2].plot(range(len(yrs)), [r["u1_offset_mm"] for r in rows], "o-k", ms=3, label="1F damper residual deformation (mm)")
ax[2].plot(range(len(yrs)), [r["F1_offset_kN"] for r in rows], "s--", color="tab:red", ms=3, label="1F force-channel offset (kN)")
_i311 = sum(1 for n in events if n < "2011-03-11") - 0.5
ax[2].axvline(_i311, color="gray", ls=":"); ax[2].text(_i311 + 0.05, -150, "3/11", fontsize=7)
ax[2].set_xticks(range(len(yrs))); ax[2].set_xticklabels([y[2:] for y in yrs], rotation=60, fontsize=6)
ax[2].set_ylabel("offset (mm or kN)")
ax[2].legend(fontsize=5.5, loc="lower left"); ax[2].set_title("(c) static sensor offsets", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_sensor_forensics.png"); plt.close(fig)

# Fig B: damper hysteresis
fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.0))
for i, (n, loc) in enumerate([("2010-06-13", "1F"), ("2011-03-09", "1F"), ("2011-03-09", "8F"), ("2011-04-07", "8F")]):
    e = events[n]; ud = e.u1 if loc == "1F" else e.u7; fd = e.f1 if loc == "1F" else e.f7
    d = dampers[n][loc]
    s = slice(int(20 * FS), int(60 * FS))
    ax[i].plot(1e3 * ud[s], fd[s] / 1e3, color="0.6", lw=0.4, label="measured")
    ax[i].plot(1e3 * ud[s], d["_k"]["fit"][s] / 1e3, color="tab:blue", lw=0.4, label="Kelvin")
    ax[i].set_title(f"{loc} {n}\nR²={d['r2']:.2f}", fontsize=7)
    ax[i].set_xlabel("deformation (mm)")
ax[0].set_ylabel("force (kN)"); ax[0].legend(fontsize=6)
fig.tight_layout(); fig.savefig(FIG / "fig_damper_hysteresis.png"); plt.close(fig)

# Fig C: transfer functions
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.4))
for i, pair in enumerate([("2010-06-13", "2011-03-24"), ("2011-03-09", "2011-04-07")]):
    for n, c in zip(pair, ["k", "tab:red"]):
        d = modal[n]
        ax[i].plot(d["_f"], np.abs(d["_H"]), color=c, lw=0.8,
                   label=f"{n} ({events[n].peaks['a0_gal']:.0f} cm/s²): {d['f1']:.3f} Hz")
    ax[i].set_xlim(0.3, 3); ax[i].set_xlabel("frequency (Hz)"); ax[i].set_ylabel("|H| 8F/1F")
    ax[i].legend(fontsize=6); ax[i].set_title(["(a) equal input amplitude", "(b) foreshock vs aftershock"][i])
fig.tight_layout(); fig.savefig(FIG / "fig_transfer_functions.png"); plt.close(fig)

# Fig D: output-error fit (0309)
r = ident["2011-03-09"]; e = events["2011-03-09"]; t = e.t
fig, ax = plt.subplots(4, 1, figsize=(7.2, 5.2), sharex=True)
for i, (c, sc, unit) in enumerate([("a4", 1, "m/s²"), ("a8", 1, "m/s²"), ("u1", 1e3, "mm"), ("u7", 1e3, "mm")]):
    ax[i].plot(t, sc * getattr(e, c), color="0.5", lw=0.6, label="measured")
    ax[i].plot(t, sc * r["pred"][c], color="tab:red", lw=0.5, ls="--", label="identified model")
    ax[i].set_ylabel({"a4": "4F acc", "a8": "8F acc", "u1": "1F damper def.", "u7": "8F damper def."}[c] + f"\n({unit})")
    ax[i].text(0.99, 0.85, f"NRMSE = {r['fit'][c]['nrmse']:.2f}", transform=ax[i].transAxes, ha="right", fontsize=7)
ax[0].legend(fontsize=7, ncol=2, loc="upper left"); ax[-1].set_xlabel("time (s)")
fig.tight_layout(); fig.savefig(FIG / "fig_ident_fit_0309.png"); plt.close(fig)

# Fig E: mainshock demand profiles
fig, ax = plt.subplots(1, 3, figsize=(7.2, 3.0))
y = np.arange(1, 8)
ms = R["mainshock"]
for j, (key, sc, cap, xl) in enumerate([("drift", 1e3, 1e3 * STROKE, "peak damper deformation (mm)"),
                                        ("force", 1e-3, F_CAP / 1e3, "peak force per damper (kN)")]):
    lo_, hi_ = sc * np.array(ms["mc_p05"][key]), sc * np.array(ms["mc_p95"][key])
    for s_ in range(7):
        ax[j].plot([lo_[s_], hi_[s_]], [y[s_]] * 2, color="tab:blue", lw=5, alpha=0.3, solid_capstyle="butt",
                   label="5-95% (MC)" if s_ == 0 else None)
        ax[j].plot([cap[s_]] * 2, [y[s_] - 0.4, y[s_] + 0.4], color="k", lw=1.2, label="capacity" if s_ == 0 else None)
    ax[j].plot(sc * nom[key], y, "o-", color="tab:blue", ms=3, label="intact, 3/9 baseline")
    ax[j].plot(sc * nom2010[key], y, "^:", color="tab:green", ms=3, label="intact, 2010 baseline")
    if key == "drift":
        ax[j].plot(sc * prog[key], y, "s--", color="tab:red", ms=3, label="1F dampers rupture")
    ax[j].set_yticks(y); ax[j].set_yticklabels(STORY); ax[j].set_xlabel(xl); ax[j].set_xlim(left=0)
    ax[j].set_title("(" + "ab"[j] + ")", fontsize=8)
ax[0].set_ylabel("story"); ax[0].legend(fontsize=6, loc="upper right")
f1t = damper_forces(B0309, u, v)[0]
ax[2].plot(1e3 * drifts(u)[0], f1t / 1e3, color="tab:blue", lw=0.3)
ax[2].add_patch(plt.Rectangle((-24, -200), 48, 400, fill=False, ls="--", color="k"))
ax[2].set_xlabel("1F damper deformation (mm)"); ax[2].set_ylabel("force (kN)"); ax[2].set_title("(c) 1F damper, intact model", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_mainshock_demand.png"); plt.close(fig)

# Fig F: progressive failure time history
tt = np.arange(len(ag)) * dtm
fig, ax = plt.subplots(3, 1, figsize=(7.2, 4.2), sharex=True)
ax[0].plot(tt, 100 * ag, color="0.4", lw=0.4); ax[0].set_ylabel("1F acc (cm/s²)")
ax[1].plot(tt, 1e3 * drifts(u)[0], color="tab:blue", lw=0.5, label="intact dampers")
ax[1].plot(tt, 1e3 * drifts(up)[0], color="tab:red", lw=0.5, label="1F dampers rupture")
for sgn in (1, -1):
    ax[1].axhline(sgn * 24, color="k", ls="--", lw=0.7)
ax[1].set_ylabel("1F drift (mm)"); ax[1].legend(fontsize=7, loc="upper right")
ax[2].plot(tt, 1e3 * drifts(u)[2], color="tab:blue", lw=0.5); ax[2].plot(tt, 1e3 * drifts(up)[2], color="tab:red", lw=0.5)
for sgn in (1, -1):
    ax[2].axhline(sgn * 13, color="k", ls="--", lw=0.7)
ax[2].set_ylabel("4F drift (mm)"); ax[2].set_xlabel("time (s)")
if 0 in fail:
    for a_ in ax:
        a_.axvline(fail[0], color="tab:red", ls=":", lw=0.8)
ax[2].set_xlim(0, 200)
fig.tight_layout(); fig.savefig(FIG / "fig_mainshock_progressive.png"); plt.close(fig)

# Fig G: post-event hypothesis test
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.4))
for i, (ev_name, _, label) in enumerate(cases):
    o = post[ev_name]
    ax[0].plot(o["profile_eta"], o["profile_nrmse"], "o-", ms=2, label=f"{ev_name}")
ax[0].set_xlabel("1F damper efficiency η"); ax[0].set_ylabel("profile NRMSE (a4, a8, u7)"); ax[0].legend(fontsize=6)
ax[0].set_title("(a) profile over η ($s_k$ re-optimised)", fontsize=8)
for i, ev_name in enumerate(["2011-03-24", "2011-04-07"]):
    o = post[ev_name]; e = events[ev_name]
    s = slice(int(20 * FS), int(45 * FS))
    ax[i + 1].plot(e.t[s], e.a8[s], color="0.5", lw=0.6, label="measured")
    ax[i + 1].plot(e.t[s], o["_pred_H0"]["a8"][s], color="tab:blue", lw=0.5, label="H0: pre-event model")
    h3 = o["H3 eta + frame scale"]
    ax[i + 1].plot(e.t[s], o["_pred_H3"]["a8"][s], color="tab:red", lw=0.5, ls="--",
                   label=f"H3: η={h3['eta1']:.2f}, $s_k$={h3['sk']:.2f}")
    ax[i + 1].set_title(f"({'bc'[i]}) 8F acc, {ev_name}", fontsize=8); ax[i + 1].set_xlabel("time (s)")
    ax[i + 1].legend(fontsize=5.5, loc="lower left")
fig.tight_layout(); fig.savefig(FIG / "fig_post_hypothesis.png"); plt.close(fig)

# Fig G2: cost maps
fig, ax = plt.subplots(1, 3, figsize=(7.6, 2.4), sharey=True)
for i, (ev_name, _, label) in enumerate(cases):
    o = post[ev_name]
    cs = ax[i].contourf(o["grid_eta"], o["grid_sk"], np.log10(o["grid_nrmse"]), levels=20, cmap="viridis_r")
    h3 = o["H3 eta + frame scale"]
    ax[i].plot(min(h3["eta1"], 1.5), h3["sk"], "r*", ms=8)
    ax[i].set_xlabel("1F damper efficiency η"); ax[i].set_title(f"{ev_name}", fontsize=8)
ax[0].set_ylabel("frame stiffness scale $s_k$")
fig.colorbar(cs, ax=ax, label="log10 NRMSE", shrink=0.8)
fig.savefig(FIG / "fig_post_costmap.png"); plt.close(fig)

# Fig H: frequency vs amplitude
fig, ax = plt.subplots(figsize=(3.5, 2.6))
for n, d in modal.items():
    if d["coh"] < 0.5:
        continue
    pre = events[n].status == "pre"
    ax.plot(events[n].peaks["a8_gal"], d["f1"], "o" if pre else "s", color="k" if pre else "tab:red", mfc="none" if pre else "tab:red")
    ax.annotate(n[2:], (events[n].peaks["a8_gal"], d["f1"]), fontsize=6, xytext=(3, 2), textcoords="offset points")
ax.axhline(fcheck["2010-06-13"]["no_1F_dampers"], color="tab:blue", ls=":", lw=0.8)
ax.text(5, fcheck["2010-06-13"]["no_1F_dampers"] + 0.004, "2010 model without 1F dampers", fontsize=6, color="tab:blue")
ax.set_xscale("log"); ax.set_xlabel("8F peak acceleration (cm/s²)"); ax.set_ylabel("fundamental frequency (Hz)")
fig.tight_layout(); fig.savefig(FIG / "fig_frequency_amplitude.png"); plt.close(fig)


# ============================================================ save
def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.ndarray):
        return o.tolist()
    return o


json.dump(clean(R), open(OUT / "results.json", "w"), indent=1)
log("done")
