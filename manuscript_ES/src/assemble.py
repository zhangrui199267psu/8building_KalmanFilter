"""Assemble the Engineering Structures version (part1.md, part2.md) from the condensed
templates in src/ and the equations, figures and table blocks of the full version."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent.parent
FULL = H.parent / "manuscript"
src = (FULL / "part1.md").read_text() + "\n" + (FULL / "part2.md").read_text()
lines = src.split("\n")
eq = {int(m.group(1)): l for l in lines if l.startswith("$$") for m in [re.search(r"\((\d+)\)\$\$\s*$", l)] if m}
fig = {int(m.group(1)): l for l in lines for m in [re.match(r"^!\[Figure (\d+)\. ", l)] if m}
def tab(old, new):
    i = next(k for k, l in enumerate(lines) if l.startswith(f"Table {old}. "))
    j = i + 2; blk = []
    while j < len(lines) and lines[j].strip(): blk.append(lines[j]); j += 1
    return re.sub(r"^Table \d+\.", f"Table {new}.", lines[i]) + "\n\n" + "\n".join(blk)
head = src[:src.index("# Abstract")]
head = re.sub(r'^title: ".*"$', 'title: "Bayesian Forensic Assessment of Oil-Damper Failure and Effective Stiffness Loss during the 2011 Great East Japan Earthquake"', head, flags=re.M)
def fill(t):
    t = re.sub(r"\{\{EQ (\d+)\}\}", lambda m: eq[int(m.group(1))], t)
    t = re.sub(r"\{\{FIG (\d+) (\d+)\}\}", lambda m: re.sub(r"^!\[Figure \d+\.", f"![Figure {m.group(2)}.", fig[int(m.group(1))]), t)
    t = re.sub(r"\{\{TAB (\d+) (\d+)\}\}", lambda m: tab(m.group(1), m.group(2)), t)
    t = re.sub(r"\{\{TABCAP (\d+) (\d+)\}\}", lambda m: tab(m.group(1), m.group(2)).split("\n")[0], t)
    assert "{{" not in t, t[t.index("{{"):t.index("{{") + 40]
    return t
(H / "part1.md").write_text(head + fill((H / "src/es_part1.md").read_text()))
(H / "part2.md").write_text(fill((H / "src/es_part2.md").read_text()))
print("assembled")

# ---- short captions for the ES version
FIGCAP = {
 1: "The building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) oil damper (adapted from [@r44]).",
 2: "First-story oil damper (a) before and (b) after the 2011 GEJE.",
 3: "Base-to-eighth-floor transfer functions: (a) equal-input records; (b) foreshock and aftershock; (c) frequency versus response amplitude (dotted: 2010 model without first-story dampers).",
 4: "(a) Shear model with dampers and sensors; (b) upper substructure driven by the fourth-floor acceleration.",
 5: "First-story damper deformation versus story displacement on (a) 2011-03-09 and (b) 2011-04-07; (c) static channel offsets.",
 6: "Measured damper force–deformation relations and fitted Kelvin law.",
 7: "Damper ageing and lost motion: (a) EW first-story loops, 2003 and 2011-03-09; (b) NS first-story loops in the foreshock; (c) NS damping in 5-s windows.",
 8: "Baseline fit (2011-03-09): (a, b) fourth- and eighth-floor accelerations; (c, d) first- and eighth-story damper deformations.",
 9: "Mainshock reconstruction: (a) piston travel; (b) contact and rupture times; (c) rupture capacities; (d) fragility curves.",
 10: "Equivalent-linear reconstruction: (a) damper deformation; (b) damper force; (c) first-story damper response (box: limits).",
 11: "Accepted sample: (a) first-story drift; (b) force–deformation; (c) piston travel; (d) cumulative work.",
 12: "Model-class selection: (a) relative log-evidence; (b) damper efficiency; (c) stiffness factors.",
 13: "Sensitivity of the class selection: (a) log Bayes factors against C1 and C2; (b) $\\eta$ and $s_U$ of class C5.",
 14: "Joint posterior of $\\eta$ and $\\zeta_f$ after the mainshock: (a, b) EW; (c, d) NS.",
 15: "Hierarchical stiffness model: (a) window estimates and fitted relations; (b) post-to-pre stiffness ratio.",
 16: "Synthetic test of the tracker: stiffness factor (top) and damper efficiency (bottom).",
 17: "Within-record tracking (EW) with ±2σ bands and response envelope.",
 18: "Within-record tracking (NS) with ±2σ bands and response envelope.",
 19: "Validation: (a) blind cross-event predictions; (b) coverage of 90% intervals; (c) leave-one-sensor-out test.",
}
TABCAP = {
 1: "Earthquake records and peak EW responses (one damper; –: not available; 2015-05-13 damper values at very low amplitude, not used).",
 2: "Identified single-damper properties (EW; –: disconnected damper).",
 3: "Identified frame parameters and fit quality.",
 4: "Reconstructed mainshock demand per damper (median, 5–95% range).",
 5: "Sensitivity of the first-story demand and rupture to the damper law and frame assumptions.",
 6: "Model-class selection: relative log-evidence (0 = best) and key parameters.",
 7: "Calibration of blind cross-event predictions (EW and NS).",
}
for fn in ("part1.md", "part2.md"):
    t = (H / fn).read_text()
    t = re.sub(r"^!\[Figure (\d+)\. .*?\]\((?=(?:media|figures)/)",
               lambda m: f"![Figure {m.group(1)}. {FIGCAP[int(m.group(1))]}](", t, flags=re.M)
    t = re.sub(r"^Table (\d+)\. .*$", lambda m: f"Table {m.group(1)}. {TABCAP[int(m.group(1))]}", t, flags=re.M)
    (H / fn).write_text(t)
print("short captions applied")

# ---- ES layout: the two within-record tracking figures are set narrower so that they share a page with text
WIDTH = {"fig_v4_tracking_EW.png": "5.2in", "fig_v4_tracking_NS.png": "5.2in", "fig_v4_validation.png": "5.8in"}
WIDTH.update({"fig1_combined.png": "5.0in", "fig_v4_model.png": "5.4in", "fig_v3_mainshock.png": "5.8in", "fig_v3_mainshock_history.png": "5.8in", "fig_ident_fit_0309_2x2.png": "5.8in", "fig_mainshock_demand.png": "5.8in", "fig_v4_tracking_synthetic.png": "5.8in", "fig_v3_hierarchical.png": "5.8in", "fig_v4_sensitivity.png": "5.8in", "fig_review_eta_zeta.png": "5.8in"})
for part in ("part1.md", "part2.md"):
    t = (H / part).read_text()
    for fn_, w in WIDTH.items():
        t = re.sub(r"(\((?:figures|media)/" + re.escape(fn_) + r"\))\{width=[^}]*\}", r"\1{width=" + w + "}", t)
    (H / part).write_text(t)
