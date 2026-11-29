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
