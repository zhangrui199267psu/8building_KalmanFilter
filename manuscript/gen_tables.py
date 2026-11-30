"""Generate markdown tables from analysis/results/results.json (no hand-copied numbers)."""
import json
from pathlib import Path
R = json.load(open(Path(__file__).parent.parent / "analysis/results/results.json"))
T = {}
rows = []
for r in R["events"]:
    ok1 = r["corr_u1_x4"] > 0.5
    rows.append(f"| {r['event']} | {r['status']} | {r['PGA_EW_gal']:.1f} | {r['a4_gal']:.1f} | {r['a8_gal']:.1f} | "
                + (f"{r['u1_mm']:.1f} | {r['F1_kN']:.1f}" if ok1 else "– (sensor/device) | –") +
                f" | {r['u7_mm']:.2f} | {r['F7_kN']:.2f} |")
T["TABLE2ROWS"] = "\n".join(rows)

rows = ["| Event | Location | $c_d$ (kN·s/m) | $k_d$ (kN/m) | $R^2$ Kelvin | $c_d$ Maxwell (kN·s/m) | $k_b$ (kN/m) | $R^2$ Maxwell |",
        "|---|---|---|---|---|---|---|---|"]
for n, dd in R["dampers"].items():
    for l, d in dd.items():
        if d["r2"] < 0.2:
            rows.append(f"| {n} | {l} | – | – | {d['r2']:.2f} | – | – | {d['mx_r2']:.2f} |")
        else:
            rows.append(f"| {n} | {l} | {d['cd']/1e3:.0f} | {d['kd']/1e3:.0f} | {d['r2']:.2f} | {d['mx_cd']/1e3:.0f} | {d['mx_kb']/1e3:.0f} | {d['mx_r2']:.2f} |")
T["TABLE_DAMPERS"] = "\n".join(rows)

m = [233470, 173638, 168178, 166590, 166590, 164979, 158131]
i10, i09, ae = R["ident"]["2010-06-13"], R["ident"]["2011-03-09"], R["aekf_0309"]
names = ["$k_1$ (1–2F)", "$k_2$ (3F)", "$k_{3}=k_4$ (4F–5F)", "$k_5=k_6$ (6F–7F)", "$k_7$ (8F)", "$\\zeta_f$"]
rows = ["| Parameter | 2010-06-13 (OE) | 2011-03-09 (OE) | 2011-03-09 (AEKF) |", "|---|---|---|---|"]
for j, nm in enumerate(names):
    if j < 5:
        f = lambda v: f"{v/1e8:.2f}"
        rows.append(f"| {nm} [×10⁸ N/m] | {f(i10['est'][j])} ± {i10['std'][j]/1e8:.2f} | {f(i09['est'][j])} ± {i09['std'][j]/1e8:.2f} | {f(ae['est'][j])} |")
    else:
        rows.append(f"| {nm} [%] | {100*i10['est'][j]:.2f} ± {100*i10['std'][j]:.2f} | {100*i09['est'][j]:.2f} ± {100*i09['std'][j]:.2f} | {100*ae['est'][j]:.2f} |")
rows.append(f"| $f_1$ of model [Hz] / measured | {i10['f_modes'][0]:.3f} / {R['modal']['2010-06-13']['f1']:.3f} | {i09['f_modes'][0]:.3f} / {R['modal']['2011-03-09']['f1']:.3f} | |")
rows.append(f"| $\\zeta_1$ of model [%] | {100*i10['zeta_modes'][0]:.1f} | {100*i09['zeta_modes'][0]:.1f} | |")
for c, lab in [("a4", "NRMSE 4F acc."), ("a8", "NRMSE 8F acc."), ("u1", "NRMSE 1F damper def."), ("u7", "NRMSE 8F damper def.")]:
    rows.append(f"| {lab} | {i10['fit'][c]['nrmse']:.2f} | {i09['fit'][c]['nrmse']:.2f} | |")
T["TABLE_IDENT"] = "\n".join(rows)

ms = R["mainshock"]
story = ["1–2F", "3F", "4F", "5F", "6F", "7F", "8F"]
cap_u = [24] + [13] * 6; cap_f = [200] + [100] * 6
rows = ["| Story | Def. (mm) | 5–95% | 2010 model | 1F rupture | Cap. (mm) | $P_u$ | Force (kN) | 5–95% | Cap. (kN) | $P_f$ |",
        "|---|---|---|---|---|---|---|---|---|---|---|"]
for s in range(7):
    rows.append(f"| {story[s]} | {1e3*ms['nominal']['drift'][s]:.0f} | {1e3*ms['mc_p05']['drift'][s]:.0f}–{1e3*ms['mc_p95']['drift'][s]:.0f} | "
                f"{1e3*ms['nominal_2010model']['drift'][s]:.0f} | {1e3*ms['progressive']['drift'][s]:.0f} | {cap_u[s]} | {ms['P_exceed_stroke'][s]:.2f} | "
                f"{ms['nominal']['force'][s]/1e3:.0f} | {ms['mc_p05']['force'][s]/1e3:.0f}–{ms['mc_p95']['force'][s]/1e3:.0f} | {cap_f[s]} | {ms['P_exceed_force'][s]:.2f} |")
T["TABLE_MAIN"] = "\n".join(rows)

rows = ["| Record (reference) | Hypothesis | NRMSE 4F | NRMSE 8F | NRMSE 8F damper | $\\eta$ | $s_k$ | $f_1$ model (Hz) |", "|---|---|---|---|---|---|---|---|"]
for n, o in R["post"].items():
    for h, lab in [("H0 intact", "H0 intact (η=1, $s_k$=1)"), ("H1 1F dampers lost", "H1 lost (η=0, $s_k$=1)"),
                   ("H3 eta + frame scale", "H3 η and $s_k$ estimated")]:
        d = o[h]
        eta = d.get("eta1", 1.0 if "H0" in h else 0.0); sk = d.get("sk", 1.0)
        rows.append(f"| {n} ({o['reference']}) | {lab} | {d['a4']:.2f} | {d['a8']:.2f} | {d['u7']:.2f} | {eta:.2f} | {sk:.2f} | {d['f1']:.3f} |")
T["TABLE_POST"] = "\n".join(rows)
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
print("\n\n".join(T.values()))

# ======================================================== v3: Bayesian extensions
A = Path(__file__).parent.parent / "analysis/results"
import numpy as np
# --- item 3: damper laws
D3 = json.load(open(A / "item3_damperlaw.json"))
laws = ["K", "PK", "M", "MP", "SLS"]
rows = ["| Damper | Variant | " + " | ".join(laws) + " |", "|---|---|" + "---|" * len(laws)]
for loc in ["1F", "8F"]:
    vals = {v: [D3[f"{loc}_{l}"][v]["logZ"] for l in laws] for v in (["shared", "separate"] + (["prepost"] if loc == "8F" else []))}
    best = max(max(x) for x in vals.values())
    for v, xs in vals.items():
        lab = {"shared": "shared", "separate": "separate", "prepost": "pre/post groups"}[v]
        rows.append(f"| {loc} | {lab} | " + " | ".join(f"{x - best:.0f}" for x in xs) + " |")
T["TABLE_LAWS"] = "\n".join(rows)
# --- items 1, 5
M = json.load(open(A / "item15_modelsel.json"))
EV = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
cls = list(M[EV[0]]["classes"].keys())
rows = ["| Class | Free parameters | " + " | ".join(EV) + " |", "|---|---|" + "---|" * 4]
desc = {"C0 no change": "–", "C1 eta": "η", "C2 sk": "$s_k$", "C3 eta=0, sk": "$s_k$ (η = 0)", "C4 eta, sk": "η, $s_k$",
        "C5 eta, sL, sU": "η, $s_L$, $s_U$", "C6 eta=0, sL, sU": "$s_L$, $s_U$ (η = 0)"}
for c in cls:
    cells = []
    for e in EV:
        lz = {k: v["logZ"] for k, v in M[e]["classes"].items()}
        cells.append(f"{lz[c] - max(lz.values()):.1f}")
    rows.append(f"| {c.split(' ')[0]} | {desc[c]} | " + " | ".join(cells) + " |")
def pm(e, c, p):
    x = M[e]["classes"][c]["post"][p]; return f"{x['mean']:.2f} [{x['q05']:.2f}, {x['q95']:.2f}]"
rows.append("| η (C4) | posterior mean [90%] | " + " | ".join(pm(e, "C4 eta, sk", "eta") for e in EV) + " |")
rows.append("| $s_k$ (C4) | | " + " | ".join(pm(e, "C4 eta, sk", "sk") for e in EV) + " |")
rows.append("| $s_L$ (C5) | | " + " | ".join(pm(e, "C5 eta, sL, sU", "sL") for e in EV) + " |")
rows.append("| $s_U$ (substructure) | | " + " | ".join(f"{M[e]['upper']['sU_mean']:.2f} [{M[e]['upper']['sU_q05']:.2f}, {M[e]['upper']['sU_q95']:.2f}]" for e in EV) + " |")
rows.append("| $N_{\\mathrm{eff}}$ / $N$ | (a4, a8, u7) | " + " | ".join("/".join(f"{1/t:.2f}" for t in M[e]["tau"]) for e in EV) + " |")
T["TABLE_CLASSES"] = "\n".join(rows)
# --- item 2
H = json.load(open(A / "item2_hier.json"))["posterior"]
T["HIER_RATIO"] = f"{H['stiffness_ratio_post_vs_pre']['mean']:.2f}"
T["HIER_Q025"] = f"{H['stiffness_ratio_post_vs_pre']['q025']:.2f}"
T["HIER_Q975"] = f"{H['stiffness_ratio_post_vs_pre']['q975']:.2f}"
T["HIER_B_LO"] = f"{100 * H['b']['q025']:.1f}"; T["HIER_B_HI"] = f"{100 * H['b']['q975']:.1f}"
T["HIER_B"] = f"{100 * H['b']['mean']:.1f}"
T["HIER_TAU"] = f"{H['tau']['mean']:.3f}"
# --- item 4
if (A / "item4_mainshock.json").exists():
    O = json.load(open(A / "item4_mainshock.json"))
    fr_ = O["free"]
    T["I4_XP1_MED"] = f"{1e3 * fr_['xp']['p50'][0]:.0f}"; T["I4_XP1_Q05"] = f"{1e3 * fr_['xp']['p05'][0]:.0f}"; T["I4_XP1_Q95"] = f"{1e3 * fr_['xp']['p95'][0]:.0f}"
    T["I4_RATIO"] = f"{fr_['xp']['p50'][0] / 0.024:.1f}"
    T["I4_F1_MED"] = f"{fr_['F']['p50'][0] / 1e3:.0f}"; T["I4_F1_Q05"] = f"{fr_['F']['p05'][0] / 1e3:.0f}"; T["I4_F1_Q95"] = f"{fr_['F']['p95'][0] / 1e3:.0f}"
    pct = lambda x: f"{100 * x:.0f}%"
    T["I4_PSTROKE1"] = pct(O["P_exceed_stroke_free"][0]); T["I4_PFORCE1"] = pct(O["P_exceed_force_free"][0])
    tc = O["t_contact"]
    T["I4_PC1"] = pct(tc["P"][0]); T["I4_TC1_MED"] = f"{tc['median'][0]:.0f}"; T["I4_TC1_Q05"] = f"{tc['p05'][0]:.0f}"; T["I4_TC1_Q95"] = f"{tc['p95'][0]:.0f}"
    T["I4_PRUP1"] = pct(O["P_rupture_prior_predictive"][0]); T["I4_PRUPU"] = pct(1 - np.prod([1 - p for p in O["P_rupture_prior_predictive"][1:]])) if False else pct(max(O["P_rupture_prior_predictive"][1:]))
    T["I4_PCONS"] = pct(O["P_consistent"]).capitalize(); T["I4_PCONS_LOWER"] = pct(O["P_consistent"]); T["I4_NCONS"] = str(O["conditional"]["n"])
    C = O["conditional"]
    T["I4_TR_MED"] = f"{C['t_rup_1F']['median']:.0f}"; T["I4_TR_Q05"] = f"{C['t_rup_1F']['p05']:.0f}"; T["I4_TR_Q95"] = f"{C['t_rup_1F']['p95']:.0f}"
    T["I4_FR1_POST"] = f"{C['F_rup_1F_kN']['post_mean']:.0f}"; T["I4_FR1_Q05"] = f"{C['F_rup_1F_kN']['post_q05']:.0f}"; T["I4_FR1_Q95"] = f"{C['F_rup_1F_kN']['post_q95']:.0f}"
    T["I4_FRU_POST"] = f"{C['F_rup_up_kN']['post_mean']:.0f}"; T["I4_FRU_Q05"] = f"{C['F_rup_up_kN']['post_q05']:.0f}"; T["I4_FRU_Q95"] = f"{C['F_rup_up_kN']['post_q95']:.0f}"
    T["I4_DRIFT1_POST"] = f"{1e3 * C['drift_p50'][0]:.0f}"
    Fg = O.get("fragility")
    if Fg:
        pga = np.array(Fg["PGA_gal"])
        def p50(P):
            P = np.array(P)
            return float(np.interp(0.5, P, pga)) if P.max() >= 0.5 else float("nan")
        T["I4_PGA50_CONTACT"] = f"{p50(Fg['P_contact']):.0f}"; T["I4_PGA50_RUPT"] = f"{p50(Fg['P_rupture']):.0f}"
        T["I4_PGA_FRAC"] = f"{p50(Fg['P_contact']) / pga.max() * 100:.0f}%"
        T["I4_P_AFTERSHOCK"] = f"{np.interp(176, pga, Fg['P_contact']):.2f}"
    B_ = O["baseline"]
    T["I4_BASE_MAXCOV"] = f"{100 * max(B_['sd_log']):.0f}"
    T["I4_TAU"] = "–".join(f"{t:.0f}" for t in (min(B_['tau']), max(B_['tau'])))
    # combined mainshock table
    story = ["1–2F", "3F", "4F", "5F", "6F", "7F", "8F"]; cap_u = [24] + [13] * 6; cap_f = [200] + [100] * 6
    rows = ["| Story | Allowable (mm) | Kelvin def. (mm) | Kelvin 5–95% | Maxwell travel median (mm) | 5–95% | P(stroke end) | Maxwell force median (kN) | Rated (kN) | P(force > rated) |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for s_ in range(7):
        rows.append(f"| {story[s_]} | {cap_u[s_]} | {1e3*ms['nominal']['drift'][s_]:.0f} | {1e3*ms['mc_p05']['drift'][s_]:.0f}–{1e3*ms['mc_p95']['drift'][s_]:.0f} | "
                    f"{1e3*fr_['xp']['p50'][s_]:.0f} | {1e3*fr_['xp']['p05'][s_]:.0f}–{1e3*fr_['xp']['p95'][s_]:.0f} | {O['P_exceed_stroke_free'][s_]:.2f} | "
                    f"{fr_['F']['p50'][s_]/1e3:.0f} | {cap_f[s_]} | {O['P_exceed_force_free'][s_]:.2f} |")
    T["TABLE_MAIN"] = "\n".join(rows)
    # add TMCMC column to identification table
    lines = T["TABLE_IDENT"].split("\n")
    lines[0] += " 2011-03-09 (TMCMC, SLS) |"; lines[1] += "---|"
    for j in range(6):
        mval, q05, q95 = B_["mean"][j], B_["q05"][j], B_["q95"][j]
        if j < 5:
            lines[2 + j] += f" {mval/1e8:.2f} [{q05/1e8:.2f}, {q95/1e8:.2f}] |"
        else:
            lines[2 + j] += f" {100*mval:.2f} [{100*q05:.2f}, {100*q95:.2f}] |"
    for j in range(8, len(lines)):
        lines[j] += " |"
    lab = {"NRMSE 4F acc.": 0, "NRMSE 8F acc.": 1, "NRMSE 1F damper def.": 2, "NRMSE 8F damper def.": 3}
    for j in range(len(lines)):
        for k_, i_ in lab.items():
            if lines[j].startswith(f"| {k_}"):
                lines[j] = lines[j][:-2] + f" {B_['nrmse'][i_]:.2f} |"
    T["TABLE_IDENT"] = "\n".join(lines)
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
