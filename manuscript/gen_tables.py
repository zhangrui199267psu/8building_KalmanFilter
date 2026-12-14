"""Generate markdown tables from analysis/results/results.json (no hand-copied numbers)."""
import json
from pathlib import Path
R = json.load(open(Path(__file__).parent.parent / "analysis/results/results.json"))
T = {}
rows = []
for r in R["events"]:
    ok1 = r["corr_u1_x4"] > 0.5
    rows.append(f"| {r['event']} | {r['status']} | {r['PGA_EW_gal']:.1f} | {r['a4_gal']:.1f} | {r['a8_gal']:.1f} | "
                + (f"{r['u1_mm']:.1f} | {r['F1_kN']:.1f}" if ok1 else "– | –") +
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
names = ["$k_1$ (1–2F)", "$k_2$ (3F)", "$k_{34}$ (4F–5F)", "$k_{56}$ (6F–7F)", "$k_7$ (8F)", "$\\zeta_f$"]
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
# --- Table 4: Kelvin columns from the force-deformation fit, SLS columns from the law comparison (record-specific)
EVD = {"2010-06-13": 0, "2011-03-09": 1, "2011-03-24": 2, "2011-04-07": 3}
rows = ["| Event | Location | $c_d$ (kN·s/m) | $k_d$ (kN/m) | $R^2$ Kelvin | $c$ SLS (kN·s/m) | $k_b$ (kN/m) | $k_e$ (kN/m) | $R^2$ SLS |",
        "|---|---|---|---|---|---|---|---|---|"]
for n, dd in R["dampers"].items():
    for l, d in dd.items():
        if d["r2"] < 0.2:
            rows.append(f"| {n} | {l} | – | – | – | – | – | – | – |"); continue
        r = EVD[n]
        s = D3[f"{l}_SLS"]["separate"]["params"][r]; nr = D3[f"{l}_SLS"]["separate"]["nrmse"][r]
        rows.append(f"| {n} | {l} | {d['cd']/1e3:.0f} | {d['kd']/1e3:.0f} | {d['r2']:.2f} | {s['c']/1e3:.0f} | {s['kb']/1e3:.0f} | {s['ke']/1e3:.0f} | {1-nr**2:.2f} |")
for g in ("pre", "post"):
    s = D3["8F_SLS"]["prepost"][g]
    rows.append(f"| {'pre (grouped)' if g=='pre' else 'post (grouped)'} | 8F | – | – | – | {s['c']/1e3:.0f} | {s['kb']/1e3:.0f} | {s['ke']/1e3:.0f} | – |")
T["TABLE_DAMPERS"] = "\n".join(rows)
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
rows.append("| *Posterior mean [90% interval]* | | | | | |")
rows.append("| η | class C4 | " + " | ".join(pm(e, "C4 eta, sk", "eta") for e in EV) + " |")
rows.append("| $s_k$ | class C4 | " + " | ".join(pm(e, "C4 eta, sk", "sk") for e in EV) + " |")
rows.append("| $s_L$ | class C5 | " + " | ".join(pm(e, "C5 eta, sL, sU", "sL") for e in EV) + " |")
rows.append("| $s_U$ | upper substructure | " + " | ".join(f"{M[e]['upper']['sU_mean']:.2f} [{M[e]['upper']['sU_q05']:.2f}, {M[e]['upper']['sU_q95']:.2f}]" for e in EV) + " |")
rows.append("| $N_{\\mathrm{eff}}/N$ | 4F acc. / 8F acc. / 8F def. | " + " | ".join("/".join(f"{1/t:.2f}" for t in M[e]["tau"]) for e in EV) + " |")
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
    T["I4_TR_MED"] = f"{C['t_rup_1F']['median']:.1f}"; T["I4_TR_Q05"] = f"{C['t_rup_1F']['p05']:.1f}"; T["I4_TR_Q95"] = f"{C['t_rup_1F']['p95']:.1f}"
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
    rows = ["| Story | Allowable travel (mm) | Kelvin deformation (mm) | SLS piston travel (mm) | P(stroke end) | SLS force / rated (kN) |",
            "|---|---|---|---|---|---|"]
    for s_ in range(7):
        rows.append(f"| {story[s_]} | {cap_u[s_]} | {1e3*ms['mc_p50']['drift'][s_]:.0f} ({1e3*ms['mc_p05']['drift'][s_]:.0f}–{1e3*ms['mc_p95']['drift'][s_]:.0f}) | "
                    f"{1e3*fr_['xp']['p50'][s_]:.0f} ({1e3*fr_['xp']['p05'][s_]:.0f}–{1e3*fr_['xp']['p95'][s_]:.0f}) | {O['P_exceed_stroke_free'][s_]:.2f} | "
                    f"{fr_['F']['p50'][s_]/1e3:.0f} / {cap_f[s_]} |")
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

# ======================================================== v4: tracking, validation, robustness, NS
T6 = json.load(open(A / "item6_tracking_EW.json"))
cors, strong, quiet = [], {}, {}
for e, r in T6["events"].items():
    lsk = np.array(r["lsk"]); env = np.array(r["env8"]); m = env > 0
    if e != "2010-06-13":
        cors.append(np.corrcoef(lsk[m], np.log(env[m]))[0, 1])
    st = env > 0.5 * env.max()
    strong[e] = np.exp(np.median(lsk[st])); quiet[e] = np.exp(np.median(lsk[(~st) & (np.arange(len(env)) > len(env) // 2)]))
T["TRK_CORR"] = f"{min(cors):.2f} to {max(cors):.2f}"
T["TRK_POST_STRONG"] = f"{min(strong['2011-03-24'], strong['2011-04-07']):.2f}–{max(strong['2011-03-24'], strong['2011-04-07']):.2f}"
T["TRK_PRE_STRONG"] = f"{strong['2011-03-09']:.2f}"
etas = {e: np.median(np.array(T6["events"][e]["eta"])[np.array(T6["events"][e]["env8"]) > 0.5 * max(T6["events"][e]["env8"])]) for e in T6["events"]}
T["TRK_ETA_POST"] = f"{min(etas['2011-03-24'], etas['2011-04-07']):.2f} to {max(etas['2011-03-24'], etas['2011-04-07']):.2f}"
T["TRK_ETA_0309"] = f"{etas['2011-03-09']:.2f}"
V = json.load(open(A / "item7_validation.json"))
def vrow(s, t):
    r = [x for x in V["cross"] if x["source"] == s and x["target"] == t][0]
    return np.mean([r["pred"][c]["nrmse"] for c in ("a4", "a8", "u7")]), np.mean(list(r["self_nrmse_target"].values())), r["inflation_for_90"]
b, s_, i = vrow("2011-03-24", "2011-04-07"); T["VAL_POST_UP"] = f"{b:.2f}"; T["VAL_POST_UP_SELF"] = f"{s_:.2f}"; T["VAL_POST_UP_INFL"] = f"{i:.1f}"
b, s_, i = vrow("2011-04-07", "2011-03-24"); T["VAL_POST_DN"] = f"{b:.2f}"; T["VAL_POST_DN_SELF"] = f"{s_:.2f}"; T["VAL_POST_DN_INFL"] = f"{i:.1f}"
b, s_, i = vrow("2010-06-13", "2011-03-09"); T["VAL_PRE_UP"] = f"{b:.2f}"; T["VAL_PRE_UP_SELF"] = f"{s_:.2f}"; T["VAL_PRE_UP_INFL"] = f"{i:.1f}"
b, s_, i = vrow("2011-03-09", "2010-06-13"); T["VAL_PRE_DN"] = f"{b:.2f}"; T["VAL_PRE_DN_INFL"] = f"{i:.1f}"
w = [vrow("2011-03-09", "2011-04-07"), vrow("2010-06-13", "2011-03-24")]
T["VAL_WRONG"] = f"{min(x[0] for x in w):.2f}–{max(x[0] for x in w):.2f}"; T["VAL_WRONG_INFL"] = f"{min(x[2] for x in w):.1f}–{max(x[2] for x in w):.1f}"
L = V["loso"]
T["VAL_LOSO"] = ", ".join(f"{c}: {L[c]['nrmse_heldout']:.2f} vs {L[c]['self']:.2f}" for c in L)
SX = json.load(open(A / "item8_sensitivity.json"))
c1, c2 = [], []
for e in SX:
    for v in SX[e]:
        lz = {c: SX[e][v][c]["logZ"] for c in SX[e][v]}; bb = max(lz.values())
        c1.append(bb - lz["C1 eta"]); c2.append(bb - lz["C2 sk"])
T["SENS_C1"] = f"{min(c1):.0f}–{max(c1):.0f}"; T["SENS_C2"] = f"{min(c2):.0f}–{max(c2):.0f}"
DF = json.load(open(A / "item10_dampfloor.json"))
MN = json.load(open(A / "item15_modelsel_NS.json")); NSR = json.load(open(A / "item9_ns.json"))
HNS = json.load(open(A / "item2_hier_NS.json"))["posterior"]["stiffness_ratio_post_vs_pre"]
T["NS_RATIO"] = f"{HNS['mean']:.2f}"; T["NS_Q025"] = f"{HNS['q025']:.2f}"; T["NS_Q975"] = f"{HNS['q975']:.2f}"
T["NS_F2010"] = f"{NSR['events']['2010-06-13']['f1']:.3f}"; T["NS_F0324"] = f"{NSR['events']['2011-03-24']['f1']:.3f}"
T["NS_F0309"] = f"{NSR['events']['2011-03-09']['f1']:.3f}"; T["NS_F0407"] = f"{NSR['events']['2011-04-07']['f1']:.3f}"
T["NS_SU_POST"] = f"{MN['2011-03-24']['upper']['sU_mean']:.2f} and {MN['2011-04-07']['upper']['sU_mean']:.2f}"
T["NS_SU_PRE"] = f"{MN['2010-06-13']['upper']['sU_mean']:.2f} and {MN['2011-03-09']['upper']['sU_mean']:.2f}"
lzn = lambda e, c: MN[e]["classes"][c]["logZ"] - max(v["logZ"] for v in MN[e]["classes"].values())
T["NS_C1"] = f"{-max(lzn(e, 'C1 eta') for e in ('2011-03-24', '2011-04-07')):.0f}"
T["NS_C2"] = f"{-max(lzn(e, 'C2 sk') for e in ('2011-03-24', '2011-04-07')):.0f}–{-min(lzn(e, 'C2 sk') for e in ('2011-03-24', '2011-04-07')):.0f}"
T["NS_ETA_FREE"] = f"{min(MN[e]['classes']['C5 eta, sL, sU']['post']['eta']['mean'] for e in ('2011-03-24', '2011-04-07')):.2f}–{max(MN[e]['classes']['C5 eta, sL, sU']['post']['eta']['mean'] for e in ('2011-03-24', '2011-04-07')):.2f}"
E11 = ("2011-03-24", "2011-04-07")
T["NS_ETA_FLOOR"] = f"{max(DF['NS'][e]['C5 eta, sL, sU']['post']['eta']['q95'] for e in E11):.2f}"
T["EW_ETA_FLOOR"] = f"{min(DF['EW'][e]['C5 eta, sL, sU']['post']['eta']['mean'] for e in E11):.2f}–{max(DF['EW'][e]['C5 eta, sL, sU']['post']['eta']['mean'] for e in E11):.2f}"
T["NS_ZFLOOR"] = f"{100 * DF['NS']['2011-03-24']['z_floor']:.1f}"
T6n = json.load(open(A / "item6_tracking_NS.json"))
en = {e: np.median(np.array(T6n["events"][e]["eta"])[np.array(T6n["events"][e]["env8"]) > 0.5 * max(T6n["events"][e]["env8"])]) for e in ("2011-03-24", "2011-04-07")}
T["NS_TRK_ETA"] = f"{min(en.values()):.2f} to {max(en.values()):.2f}"
# robustness table
VN = {"baseline": "baseline ($N/\\tau$)", "neff_half": "$N_{\\mathrm{eff}}/2$", "ar1": "AR(1) errors"}
rows = ["| Record | Variant | ln B (best vs C1) | ln B (best vs C2) | Best class | η (C5) | $s_L$ (C5) | $s_U$ (C5) |", "|---|---|---|---|---|---|---|---|"]
for e in ("2011-03-24", "2011-04-07"):
    for v, lab in VN.items():
        o = SX[e][v]; lz = {c: o[c]["logZ"] for c in o}; bb = max(lz, key=lz.get); p = o["C5 eta, sL, sU"]["post"]
        rows.append(f"| {e} | {lab} | {lz[bb] - lz['C1 eta']:.0f} | {lz[bb] - lz['C2 sk']:.0f} | {bb.split()[0]} | {p['eta']['mean']:.2f} | {p['sL']['mean']:.2f} | {p['sU']['mean']:.2f} |")
    o = DF["EW"][e]; lz = {c: o[c]["logZ"] for c in o if c.startswith("C")}; bb = max(lz, key=lz.get); p = o["C5 eta, sL, sU"]["post"]
    rows.append(f"| {e} | damping floor | – | – | {bb.split()[0]} | {p['eta']['mean']:.2f} | {p['sL']['mean']:.2f} | {p['sU']['mean']:.2f} |")
for e in ("2011-03-24", "2011-04-07"):
    o = DF["NS"][e]; lz = {c: o[c]["logZ"] for c in o if c.startswith("C")}; bb = max(lz, key=lz.get); p = o["C5 eta, sL, sU"]["post"]
    rows.append(f"| {e} (NS) | damping floor | {-lzn(e, 'C1 eta'):.0f}* | {-lzn(e, 'C2 sk'):.0f}* | {bb.split()[0]} | {p['eta']['mean']:.2f} | {p['sL']['mean']:.2f} | {p['sU']['mean']:.2f} |")
T["TABLE_ROBUST"] = "\n".join(rows)
if (A / "item4_mainshock.json").exists():
    T["I4_NTOT"] = str(len(np.load(A / "item4_mainshock_samples.npz")["ok"]))

# ---- item 13: calibrated blind prediction (embedded hierarchical variability)
def _c13(tag):
    rows = []
    for suf in ("", "_NS"):
        f = A / f"item13_calibrated_{tag}{suf}.json"
        if f.exists():
            rows += json.load(open(f))["pairs"]
    return rows
C13 = _c13("v2")
if C13:
    CHN = ("a4", "a8", "u7")
    def agg(rows, m):
        cov = [np.mean([p["scores"][m][c]["cov"] for c in CHN]) for p in rows]
        g = lambda k: float(np.mean([np.mean([p["scores"][m][c][k] for c in CHN]) for p in rows]))
        return {"cov": float(np.mean(cov)), "covmin": float(min(cov)), "width": g("width"), "is": g("iscore"), "nr": g("nrmse")}
    good = [p for p in C13 if not p["wrong_hypothesis"]]; bad = [p for p in C13 if p["wrong_hypothesis"]]
    G = {m: agg(good, m) for m in ("M0", "M1", "M2", "M3", "M4")}; W = {m: agg(bad, m) for m in ("M0", "M1", "M2", "M3", "M4")}
    T["CALB_COV_CURCAL"] = f"{G['M1']['cov']:.2f}"; T["CALB_COV_CUR"] = f"{G['M0']['cov']:.2f}"
    T["CALB_COVMIN_CUR"] = f"{G['M0']['covmin']:.2f}"; T["CALB_COV_PROP"] = f"{G['M3']['cov']:.2f}"; T["CALB_COVMIN_PROP"] = f"{G['M3']['covmin']:.2f}"
    T["CALB_COV_HET"] = f"{G['M2']['cov']:.2f}"; T["CALB_COV_BOTH"] = f"{G['M4']['cov']:.2f}"
    T["CALB_IS_CUR"] = f"{G['M0']['is']:.2f}"; T["CALB_IS_PROP"] = f"{G['M3']['is']:.2f}"; T["CALB_IS_RED"] = f"{100 * (1 - G['M3']['is'] / G['M0']['is']):.0f}"
    T["CALB_NR_CUR"] = f"{G['M0']['nr']:.2f}"; T["CALB_NR_PROP"] = f"{G['M3']['nr']:.2f}"; T["CALB_NR_RED"] = f"{100 * (1 - G['M3']['nr'] / G['M0']['nr']):.0f}"
    T["CALB_WD_CUR"] = f"{G['M0']['width']:.2f}"; T["CALB_WD_PROP"] = f"{G['M3']['width']:.2f}"; T["CALB_WD_PCT"] = f"{100 * (G['M3']['width'] / G['M0']['width'] - 1):.0f}"
    T["CALB_WR_COV"] = f"{W['M3']['cov']:.2f}"; T["CALB_WR_IS"] = f"{W['M3']['is']:.1f}"
    T["CALB_NPAIR"] = str(len(good)); T["CALB_NWRONG"] = str(len(bad))
    SB = _c13("seedB")
    if SB:
        gb = agg([p for p in SB if not p["wrong_hypothesis"]], "M3")
        T["CALB_SEED"] = f"coverage {gb['cov']:.2f}, interval score {gb['is']:.2f}, median NRMSE {gb['nr']:.2f}"
    NM = {"M0": "conventional", "M1": "M0, source-calibrated", "M2": "envelope-scaled error",
          "M3": "embedded variability", "M4": "M3 + envelope error"}
    rows = ["| Construction | Coverage (min) | Width | Interval score | Median NRMSE | Coverage, controls | Interval score, controls |",
            "|-------------------|----------|-------|---------|---------|---------|---------|"]
    NM = {"M0": "Conventional", "M3": "Proposed (embedded variability)"}
    for m in ("M0", "M3"):
        g, w = G[m], W[m]
        rows.append(f"| {NM[m]} | {g['cov']:.2f} ({g['covmin']:.2f}) | {g['width']:.2f} | {g['is']:.2f} | {g['nr']:.2f} | {w['cov']:.2f} | {w['is']:.1f} |")
    T["TABLE_CALIB"] = "\n".join(rows)
# --- 2005/2012 validation pairs ---
def _pp(sel, m, k):
    out = {}
    for suf, d in (("", "EW"), ("_NS", "NS")):
        f = A / f"item13_calibrated_v2{suf}.json"
        if not f.exists(): continue
        v = [float(np.mean([p["scores"][m][c][k] for c in p["scores"][m]])) for p in json.load(open(f))["pairs"] if sel(p)]
        out[d] = f"{min(v):.2f}–{max(v):.2f}" if len(v) > 1 and f"{min(v):.2f}" != f"{max(v):.2f}" else f"{v[0]:.2f}"
    return f"{out['EW']} EW, {out['NS']} NS"
_s12 = lambda p: "2012-12-07" in (p["source"], p["target"]) and not p["wrong_hypothesis"]
_w12 = lambda p: "2012-12-07" in (p["source"], p["target"]) and p["wrong_hypothesis"]
_s35 = lambda p: {p["source"], p["target"]} == {"2003-05-26", "2005-08-16"}
T["V12_NR"] = _pp(_s12, "M0", "nrmse"); T["V12_COV"] = _pp(_s12, "M3", "cov")
T["V12W_NR"] = _pp(_w12, "M0", "nrmse"); T["V12W_COV"] = _pp(_w12, "M3", "cov")
T["V0305_NR"] = _pp(_s35, "M0", "nrmse")
HS = A / "item13_hier_status.json"
if HS.exists():
    H = json.load(open(HS))
    fmt = lambda d, n: f"{H[d][n]['mean']:.3f} (95% interval {H[d][n]['q025']:.3f} to {H[d][n]['q975']:.3f})".replace("-", "−")
    T["HSTAT_EW_BPRE"] = fmt("EW", "b_pre"); T["HSTAT_EW_BPOST"] = fmt("EW", "b_post")
    T["HSTAT_NS_BPRE"] = fmt("NS", "b_pre"); T["HSTAT_NS_BPOST"] = fmt("NS", "b_post")
import re as _re
T["TABLE_IDENT"] = "\n".join(_re.sub(r"\|\s*(?=\|)", "| – ", l) if not l.startswith("|---") else l for l in T["TABLE_IDENT"].split("\n"))
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)

# ======================================================== review: mainshock sensitivity (Table 8)
MSR = json.load(open(A / "review_mainshock.json"))
_TAU = json.load(open(A / "item2_hier.json"))["posterior"]["tau"]
lab = [("base", "Reference"), ("law_0309", "Law 03-09"), ("law_2010", "Law 2010"),
       ("law_MP", "MP law"), ("law_relief", "Dashpot $\\propto v^{0.5}$"), ("law_orifice", "Dashpot $\\propto v^{2}$"),
       ("frame_tau", f"τ = {_TAU['mean']:.3f}"), ("frame_tau_hi", f"τ = {_TAU['q975']:.3f}"),
       ("soft_before", "Soft. 0 s"), ("soft_during", "Soft. 40–90 s"),
       ("prior_wide", "Wide, shared"), ("prior_story", "Wide, per story")]
rows = ["| Variant | 1F travel (mm) | 1F force (kN) | First contact (s) | Accepted | Rupture time (s) |", "|---|---|---|---|---|---|"]
f3 = lambda v, d=0: "–" if v is None else f"{v[1]:.{d}f} ({v[0]:.{d}f}–{v[2]:.{d}f})"
for k, l in lab:
    v = MSR[k]
    rows.append(f"| {l} | {f3(v.get('xp1_mm'))} | {f3(v.get('F1_kN'))} | {('–' if v.get('t_contact1_s') is None else f'{v['t_contact1_s'][1]:.0f}')} | "
                f"{100 * v['P_consistent']:.1f}% | {v['t_rup1_s'][1]:.1f} |")
T["TABLE_MS_SENS"] = "\n".join(rows)
_b, _l = MSR["base"], MSR["lin_ke"]
_tb, _tl = f"{_b['t_rup1_s'][1]:.1f}", f"{_l['t_rup1_s'][1]:.1f}"
T["MS_LIN"] = (f"{_l['xp1_mm'][1]:.1f} mm against {_b['xp1_mm'][1]:.1f} mm, " +
               (f"with the median first-story rupture time unchanged at {_tl} s" if _tl == _tb else f"with first-story rupture at {_tl} s against {_tb} s"))
_S = {d: json.load(open(A / f"review_sls_modelsel{s}.json")) for d, s in (("EW", ""), ("NS", "_NS"))}
def _lz(r): return {c.split()[0]: v["logZ"] for c, v in r["classes"].items()}
_post = [(d, e) for d in _S for e in ("2011-03-24", "2011-04-07")]
_pre = ("2010-06-13", "2011-03-09")
_c1 = [max(_lz(_S[d][e]).values()) - _lz(_S[d][e])["C1"] for d, e in _post]
_c2 = [max(_lz(_S[d][e]).values()) - _lz(_S[d][e])["C2"] for d, e in _post]
T["SLS_C1"] = f"{min(_c1):.0f}"; T["SLS_C2"] = f"{min(_c2):.0f}"
_p5 = lambda d, e, k: _S[d][e]["classes"]["C5 eta, sL, sU"]["post"][k]["mean"]
T["SLS_SL"] = f"{min(_p5(d, e, 'sL') for d, e in _post):.2f}–{max(_p5(d, e, 'sL') for d, e in _post):.2f}"
T["SLS_SU"] = f"{min(_p5(d, e, 'sU') for d, e in _post):.2f}–{max(_p5(d, e, 'sU') for d, e in _post):.2f}"
T["SLS_ETA_EW"] = " and ".join(f"{_p5('EW', e, 'eta'):.2f}" for e in _pre)
T["SLS_ETA_NS"] = " and ".join(f"{_p5('NS', e, 'eta'):.2f}" for e in _pre)
T["SLS_C6NS"] = " and ".join(f"{max(_lz(_S['NS'][e]).values()) - _lz(_S['NS'][e])['C6']:.0f}" for e in _pre)
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)

# ======================================================== 2003 record, damper ageing, long-term frequency
EVR = {r["event"]: r for r in R["events"]}
T["SENS_CORR03"] = f"{EVR['2003-05-26']['corr_u1_x4']:.2f}"
AG = json.load(open(A / "item14_ageing.json"))
E1, E8 = AG["EW_1F"], AG["EW_8F"]
T["AGE_U03"] = f"{E1['peaks']['2003-05-26']['u_mm']:.0f}"; T["AGE_F03"] = f"{E1['peaks']['2003-05-26']['F_kN']:.0f}"
T["AGE_U09"] = f"{E1['peaks']['2011-03-09']['u_mm']:.0f}"; T["AGE_F09"] = f"{E1['peaks']['2011-03-09']['F_kN']:.0f}"
T["AGE_C03"] = f"{E1['kelvin']['2003-05-26']['cd'] / 1e3:.0f}"; T["AGE_C09"] = f"{E1['kelvin']['2011-03-09']['cd'] / 1e3:.0f}"
T["AGE_K03"] = f"{E1['kelvin']['2003-05-26']['kd'] / 1e6:.1f}"; T["AGE_K09"] = f"{E1['kelvin']['2011-03-09']['kd'] / 1e6:.1f}"
T["AGE_C803"] = f"{E8['kelvin']['2003-05-26']['cd'] / 1e3:.0f}"; T["AGE_C809"] = f"{E8['kelvin']['2011-03-09']['cd'] / 1e3:.0f}"
T["AGE_BLIND"] = f"{E1['ageing_SLS']['blind_0309_from_2003_nrmse']:.2f}"; T["AGE_OWN"] = f"{E1['ageing_SLS']['own_0309_nrmse']:.2f}"
T["AGE_LNB"] = f"{E1['ageing_K']['lnB_separate_vs_shared']:.0f}–{E1['ageing_SLS']['lnB_separate_vs_shared']:.0f}"
W1 = [w["kd"] for w in E1["windows"] if w["event"] in ("2003-05-26", "2011-03-09") and w["peak_mm"] >= 5]
T["AGE_KWIN"] = f"{min(W1) / 1e6:.1f}–{max(W1) / 1e6:.1f}"
LM = AG["lost_motion"]
T["LM_GAP"] = f"{LM['NS_2011-03-09_22-70s']['g_mm']:.0f}"
T["LM_NR"] = f"{LM['NS_2011-03-09_22-70s']['nrmse_gap']:.2f}"; T["LM_NR0"] = f"{LM['NS_2011-03-09_22-70s']['nrmse_nogap']:.2f}"
H2 = json.load(open(A / "item2_hier.json"))
P2 = H2["posterior"]
T["HIER_NWIN"] = str(len(H2["windows"]))
for n, k in (("2003-05-26", "HIER_U03"), ("2010-06-13", "HIER_U10"), ("2011-03-09", "HIER_U09")):
    T[k] = f"{100 * P2['u_' + n]['mean']:+.1f}".replace("-", "−")
S2 = np.load(A / "item2_hier_samples.npy")
_b, _g = S2[:, 1], S2[:, 2]
pc = lambda v: [float(np.percentile(v, q)) for q in (50, 2.5, 97.5)]
fd = pc(100 * (1 - np.sqrt(np.exp(_g))))
fa = pc(100 * (1 - np.exp(_b * np.log(1.9))))
ft = pc(100 * (1 - np.sqrt(np.exp(_g + _b * np.log(1.9))) * (1 - 0.018)))
T["HIER_FD"] = f"{fd[0]:.0f}"; T["HIER_FD_LO"] = f"{fd[1]:.0f}"; T["HIER_FD_HI"] = f"{fd[2]:.0f}"
T["HIER_AMPK"] = f"{fa[0]:.0f}"; T["HIER_AMPF"] = f"{fa[0] / 2:.1f}"
T["HIER_FT"] = f"{ft[0]:.0f}"; T["HIER_FT_LO"] = f"{ft[1]:.0f}"; T["HIER_FT_HI"] = f"{ft[2]:.0f}"
LT = json.load(open(A / "item16_longterm.json"))
F = LT["fits"]
rep = [r for r in LT["rows"] if r["group"] == "repaired" and r["dir"] == "EW"]
T["LT_N"] = str(len(rep)); T["LT_AMIN"] = f"{min(r['a8_gal'] for r in rep):.0f}"; T["LT_AMAX"] = f"{max(r['a8_gal'] for r in rep):.0f}"
T["LT_FPRE"] = f"{F['EW_pre']['f_at_30gal']:.3f}"; T["LT_FAFT"] = f"{F['EW_after_2011']['f_at_30gal']:.3f}"; T["LT_FREP"] = f"{F['EW_repaired']['f_at_30gal']:.3f}"
_rng = np.random.default_rng(0)
def _rec(d, k=""):
    g = lambda n: _rng.normal(F[f"{d}_{n}{k}"]["f_at_30gal"], F[f"{d}_{n}{k}"]["f_at_30gal_sd"], 200000)
    p, a, r = g("pre"), g("after_2011"), g("repaired"); ok = p > a
    return np.percentile(((r - a) / (p - a))[ok], [50, 5, 95]), 100 * (1 - np.median(r / p)), float((r < p).mean())
(rm, rlo, rhi), dfe, pe = _rec("EW"); (rmc, _, _), dfec, _ = _rec("EW", "_coarse"); (_, _, _), dfn, pn = _rec("NS")
T["LT_DEF"] = f"{min(dfe, dfec):.0f}–{max(dfe, dfec):.0f}"; T["LT_PDEF"] = f"{pe:.3f}"
T["LT_REC"] = f"{100 * rm:.0f}"; T["LT_REC_LO"] = f"{100 * rlo:.0f}"; T["LT_REC_HI"] = f"{100 * rhi:.0f}"; T["LT_REC_C"] = f"{100 * rmc:.0f}"
T["LT_DEFNS"] = f"{dfn:.0f}"; T["LT_PNS"] = f"{pn:.2f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
AG = json.load(open(A / "item14_ageing.json"))
EPH = AG["energy_phase"]
T["AGE_E03"] = f"{EPH['EW_1F_2003-05-26']['E_kJ']:.1f}"; T["AGE_E09"] = f"{EPH['EW_1F_2011-03-09']['E_kJ']:.1f}"
T["AGE_PH03"] = f"{EPH['EW_1F_2003-05-26']['phase_deg']:.0f}"; T["AGE_PH09"] = f"{EPH['EW_1F_2011-03-09']['phase_deg']:.0f}"
NB = AG["NS_1F"]["window_bins"]["5-10mm"]
T["NSB_C03"] = f"{NB['2003-05-26']['cd_med'] / 1e3:.0f}"; T["NSB_C10"] = f"{NB['2010-06-13']['cd_med'] / 1e3:.0f}"; T["NSB_N10"] = str(NB['2010-06-13']['n'])
T["NSB_C09"] = f"{NB['2011-03-09']['cd_med'] / 1e3:.0f}"
T["NS_PH03"] = f"{EPH['NS_1F_2003-05-26']['phase_deg']:.0f}"; T["NS_PH10"] = f"{EPH['NS_1F_2010-06-13']['phase_deg']:.0f}"; T["NS_PH09"] = f"{EPH['NS_1F_2011-03-09']['phase_deg']:.0f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
RHJ = json.load(open(A / "review_hier.json"))
_r = lambda L, i: f"{min(x[i] for x in L):.2f}–{max(x[i] for x in L):.2f}"
_W = [RHJ["windows"][w]["pooled"]["ratio"] for w in ("10s_nonoverlap", "20s_nonoverlap", "30s_nonoverlap")]
_H = [v["pooled"]["ratio"] for v in RHJ["hyperprior"].values()]
_L = {k.split(" without ")[1]: v["pooled"]["ratio"] for k, v in RHJ["leave_one_out"].items() if k.startswith("20s_overlap")}
T["RH_WIN"] = _r(_W, 1); T["RH_WIN_UB"] = _r(_W, 2); T["RH_HP"] = _r(_H, 1); T["RH_HP_UB"] = _r(_H, 2)
T["RH_LOO"] = _r(list(_L.values()), 1)
T["RH_LOO_PRE_UB"] = _r([v for k, v in _L.items() if k < "2011-03-11"], 2); T["RH_LOO_POST_UB"] = _r([v for k, v in _L.items() if k > "2011-03-11"], 2)
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)

# --- 2003 model classes (Stage 3) ---
def _ms03(MM):
    c = MM["2003-05-26"]["classes"]; zb = max(v["logZ"] for v in c.values())
    loss = [zb - c[k]["logZ"] for k in c if k.startswith(("C3", "C6"))]
    best = max(c, key=lambda k: c[k]["logZ"])
    return loss, best, c
_l, _b, _c = _ms03(M)
T["MS03_LOSS"] = f"{min(_l):.0f}–{max(_l):.0f}"
T["MS03_BEST"] = _b.split()[0]
T["MS03_SK"] = f"{_c[_b]['post']['sk']['mean']:.2f}" if "sk" in _c[_b]["post"] else "n/a"
T["MS03_SU"] = f"{M['2003-05-26']['upper']['sU_mean']:.2f}"
_l, _b, _c = _ms03(MN)
T["MS03_LOSSNS"] = f"{min(_l):.0f}–{max(_l):.0f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)

# --- 2003 validation pairs ---
_r = lambda L, i: (lambda a, b: a if a == b else f"{a}–{b}")(f"{min(x[i] for x in L):.2f}", f"{max(x[i] for x in L):.2f}")
T["RH_WIN"] = _r(_W, 1); T["RH_WIN_UB"] = _r(_W, 2); T["RH_HP"] = _r(_H, 1); T["RH_HP_UB"] = _r(_H, 2)
def _p03(fn, M):
    P = [p for p in json.load(open(A / fn))["pairs"] if {p["source"], p["target"]} == {"2003-05-26", "2011-03-09"}]
    m = lambda k, q: np.mean([np.mean([p["scores"][q][c][k] for c in ("a4", "a8", "u7")]) for p in P])
    return m("nrmse", M), m("cov", "M0"), m("cov", M), m("iscore", "M0"), m("iscore", M)
_e = _p03("item13_calibrated_v2.json", "M3"); _n = _p03("item13_calibrated_v2_NS.json", "M3")
T["V03_NR"] = f"{_e[0]:.2f}"; T["V03_NRNS"] = f"{_n[0]:.2f}"
T["V03_COV0"] = f"{_e[1]:.2f}"; T["V03_COV"] = f"{_e[2]:.2f}"; T["V03_IS0"] = f"{_e[3]:.1f}"; T["V03_IS"] = f"{_e[4]:.1f}"
T["V03_COVNS"] = f"{_n[2]:.2f}"
T["V03_SELF"] = f"{np.mean(V['cross'][0]['self_nrmse_target'] and [np.mean(list(r['self_nrmse_target'].values())) for r in V['cross'] if r['source']=='2003-05-26' and r['target']=='2011-03-09']):.2f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
T["CALB_WR_RAT"] = f"{float(T['CALB_WR_IS']) / float(T['CALB_IS_PROP']):.1f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)

# --- simpler perturbations (review_calibration) ---
_RC = json.load(open(A / "review_calibration.json"))
_V = [p for p in _RC["pairs"] if not p["wrong_hypothesis"]]
_mm = lambda P, m, k: np.mean([np.mean([p["scores"][m][c][k] for c in ("a4", "a8", "u7")]) for p in P])
T["RC_NV"] = str(len(_V))
for m in ("M0", "M3", "A1", "A2", "A3"):
    T[f"RC_COV_{m}"] = f"{_mm(_V, m, 'cov'):.2f}"; T[f"RC_IS_{m}"] = f"{_mm(_V, m, 'iscore'):.2f}"
_L = [_RC["loo_shape"]]
_B = [p for p in _V if p["source"] == "2010-06-13" and p["target"] == "2011-03-09"]
T["RC_LOO"] = f"{_mm(_L, 'M3', 'cov'):.2f} and {_mm(_L, 'M3', 'nrmse'):.3f} against {_mm(_B, 'M3', 'cov'):.2f} and {_mm(_B, 'M3', 'nrmse'):.3f}"
_LS = json.load(open(A / "review_loo_shape.json"))
_dc = max(abs(r[m]["shape_2010"]["cov"] - r[m]["shape_0309"]["cov"]) for r in _LS.values() for m in ("M0", "M3"))
_dn = max(abs(r[m]["shape_2010"]["nrmse"] - r[m]["shape_0309"]["nrmse"]) for r in _LS.values() for m in ("M0", "M3"))
T["RC_LOO3"] = f"the coverage by at most {_dc:.3f} and the NRMSE by at most {_dn:.3f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
# ======================================================== 2005-08-16 and 2012-12-07 records
AG = json.load(open(A / "item14_ageing.json")); E1, E8 = AG["EW_1F"], AG["EW_8F"]
T["AGE05_U"] = f"{E1['peaks']['2005-08-16']['u_mm']:.0f}"; T["AGE05_F"] = f"{E1['peaks']['2005-08-16']['F_kN']:.0f}"
T["AGE05_C"] = f"{E1['kelvin']['2005-08-16']['cd'] / 1e3:.0f}"; T["AGE05_K"] = f"{E1['kelvin']['2005-08-16']['kd'] / 1e6:.1f}"
T["AGE05_C8"] = f"{E8['kelvin']['2005-08-16']['cd'] / 1e3:.0f}"
T["AGE05_LNB"] = f"{E1['ageing05_2003_K']['lnB_separate_vs_shared']:.0f}–{E1['ageing05_2003_SLS']['lnB_separate_vs_shared']:.0f}"
T["NSB_C05"] = f"{AG['NS_1F']['window_bins']['5-10mm']['2005-08-16']['cd_med'] / 1e3:.0f}"
_cnc = AG["NS_1F"]["kelvin"]; T["AGE05_CNS"] = f"{_cnc['2005-08-16']['cd'] / 1e3:.0f}"; T["AGE03_CNS"] = f"{_cnc['2003-05-26']['cd'] / 1e3:.0f}"
_M = {"EW": json.load(open(A / "item15_modelsel.json")), "NS": json.load(open(A / "item15_modelsel_NS.json"))}
def _lz(d, e): return {c: v["logZ"] for c, v in _M[d][e]["classes"].items()}
def _loss(d, e):
    z = _lz(d, e); b = max(z.values()); x = [b - z[c] for c in ("C3 eta=0, sk", "C6 eta=0, sL, sU")]
    return f"{min(x):.0f}–{max(x):.0f}" if round(min(x)) != round(max(x)) else f"{min(x):.0f}"
T["MS05_LOSS"] = _loss("EW", "2005-08-16"); T["MS05_LOSSNS"] = _loss("NS", "2005-08-16")
_z = _lz("EW", "2005-08-16"); T["MS05_BEST"] = max(_z, key=_z.get).split()[0]
T["MS05_SK"] = f"{_M['EW']['2005-08-16']['classes']['C2 sk']['post']['sk']['mean']:.2f}"
for d in ("EW", "NS"):
    z = _lz(d, "2012-12-07"); p = _M[d]["2012-12-07"]["classes"]["C5 eta, sL, sU"]["post"]
    T[f"MS12_{d}_ETA"] = f"{p['eta']['mean']:.2f}"; T[f"MS12_{d}_Z"] = f"{100 * p['z']['mean']:.1f}"
    T[f"MS12_{d}_DL"] = f"{z['C5 eta, sL, sU'] - z['C6 eta=0, sL, sU']:.0f}"
    T[f"MS12_{d}_ZC6"] = f"{100 * _M[d]['2012-12-07']['classes']['C6 eta=0, sL, sU']['post']['z']['mean']:.1f}"
DF2 = json.load(open(A / "item10_dampfloor.json"))
_f = DF2["NS"]["2012-12-07"]; _zf = {c: _f[c]["logZ"] for c in _f if c.startswith("C")}
T["F12_NS_BEST"] = max(_zf, key=_zf.get).split()[0]; T["F12_NS_ETA95"] = f"{_f['C5 eta, sL, sU']['post']['eta']['q95']:.2f}"
_f = DF2["EW"]["2012-12-07"]; T["F12_EW_ETA"] = f"{_f['C5 eta, sL, sU']['post']['eta']['mean']:.2f}"
DG = json.load(open(A / "review_2012_diag.json"))
T["D12_E34"] = f"{DG['C7 e34, sL, sU']['post']['e34']['mean']:.1f}"
T["D12_LNB"] = f"{DG['C7 e34, sL, sU']['logZ'] - DG['C5 eta, sL, sU']['logZ']:.0f}"
T["D12_EU"] = f"{DG['C8 eU, sL, sU']['post']['eU']['mean']:.1f}"
T["D12_ETA"] = f"{DG['C10 eta, e34, sL, sU']['post']['eta']['mean']:.2f}"; T["D12_Z"] = f"{100 * DG['C10 eta, e34, sL, sU']['post']['z']['mean']:.1f}"
P2 = json.load(open(A / "item2_hier.json"))["posterior"]
T["HIER_U05"] = f"{100 * P2['u_2005-08-16']['mean']:+.1f}".replace("-", "−"); T["HIER_U12"] = f"{100 * P2['u_2012-12-07']['mean']:+.1f}".replace("-", "−")
T["HIER_NREC"] = str(len([k for k in P2 if k.startswith("u_")]))
_LR = {(r["event"], r["dir"]): r for r in json.load(open(A / "item16_longterm.json"))["rows"]}
T["LT_F05"] = f"{_LR[('2005-08-16', 'EW')]['f1']:.3f}"; T["LT_F03"] = f"{_LR[('2003-05-26', 'EW')]['f1']:.3f}"
T["LT_F12"] = f"{_LR[('2012-12-07', 'EW')]['f1']:.3f}"; T["LT_A12"] = f"{_LR[('2012-12-07', 'EW')]['a8_gal']:.0f}"
T["LT_F13"] = f"{_LR[('2013-08-04', 'EW')]['f1']:.3f}"; T["LT_A13"] = f"{_LR[('2013-08-04', 'EW')]['a8_gal']:.0f}"
_fa = json.load(open(A / "item16_longterm.json"))["fits"]["EW_after_2011"]
T["LT_F12P"] = f"{_fa['f_at_30gal'] * (_LR[('2012-12-07', 'EW')]['a8_gal'] / 30) ** _fa['slope_b']:.3f}"
json.dump(T, open(Path(__file__).parent / "build_tables.json", "w"), indent=0, ensure_ascii=False)
