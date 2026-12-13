"""Flowchart of the staged Bayesian forensic framework -> figures/fig_framework.png/.pdf"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman",
                     "mathtext.it": "Times New Roman:italic", "pdf.fonttype": 42, "savefig.dpi": 300})
FIG = Path(__file__).parent / "figures"

stages = [
    ("Stage 0\nDevice state and law", "kinematic sensor check;\nevidence-based selection\namong device laws",
     "device records, floor\naccelerations (all records)", "device state,\ndevice law and\nparameters"),
    ("Stage 1\nBaseline", "TMCMC with explicit\ndevices; $N_{\\mathrm{eff}}$ from\nresidual autocorrelation",
     "pre-event records", "frame posterior,\nevidence"),
    ("Stage 2\nUnrecorded event", "posterior-predictive\nsimulation with contact\nand rupture; conditioning\non observed damage",
     "base motion of the\nevent; observed damage", "demand, failure time,\ncapacity posterior,\nfragility"),
    ("Stage 3\nChange diagnosis", "model-class selection;\nhierarchical amplitude-\ndependent model",
     "pre- and post-event\nrecords", "device efficiency,\nstiffness change at\nequal amplitude"),
    ("Stage 4\nPredictive validation", "blind cross-event\nprediction with embedded\nstiffness variability",
     "all records,\ntarget withheld", "coverage,\ninterval score"),
]
checks = ["evidence with\nreduced $N_{\\mathrm{eff}}$", "output error; AEKF;\nsynthetic tests",
          "equivalent-linear\nMonte Carlo; law and\nframe variants", "substructure; within-\nrecord Kalman tracking;\nprior/error sensitivity",
          "leave-one-sensor-out;\nsecond direction"]

fig, ax = plt.subplots(figsize=(7.2, 3.3)); ax.set_xlim(0, 102); ax.set_ylim(0, 56); ax.axis("off")
W, gap = 16.8, 2.6
xs = [5 + i * (W + gap) for i in range(5)]
rows = {"data": (45.5, 7.5), "stage": (36.5, 7.0), "core": (22.5, 12.0), "out": (12.0, 8.5), "chk": (1.0, 9.0)}
col = {"data": "#eef3f8", "stage": "#1f4e79", "core": "#dce9f5", "out": "#fbe9d6", "chk": "#f2f2f2"}
for i, (st, core, data, out) in enumerate(stages):
    x = xs[i]
    for key, txt in [("data", data), ("stage", st), ("core", core), ("out", out), ("chk", checks[i])]:
        y, h = rows[key]
        ax.add_patch(FancyBboxPatch((x, y), W, h, boxstyle="round,pad=0.25,rounding_size=0.8",
                                    fc=col[key], ec="#1f4e79" if key != "chk" else "0.5", lw=0.6,
                                    ls="-" if key != "chk" else "--"))
        ax.text(x + W / 2, y + h / 2, txt, ha="center", va="center", fontsize=6.3 if key != "stage" else 6.9,
                color="white" if key == "stage" else "black", fontweight="bold" if key == "stage" else "normal")
    for y0, y1 in [(45.5, 43.8), (36.5, 34.8), (22.5, 20.8)]:
        ax.annotate("", (x + W / 2, y1), (x + W / 2, y0), arrowprops=dict(arrowstyle="-|>", lw=0.6, color="#1f4e79"))
    ax.annotate("", (x + W / 2, 10.3), (x + W / 2, 12.0), arrowprops=dict(arrowstyle="-", lw=0.6, ls=":", color="0.4"))
    if i < 4:
        ax.annotate("", (xs[i + 1] - 0.2, 40), (x + W + 0.5, 40), arrowprops=dict(arrowstyle="-|>", lw=1.0, mutation_scale=8, color="#1f4e79"))
# propagated posteriors
ax.annotate("", (xs[2] + W / 2, 21.4 + 13.4), (xs[1] + W / 2, 21.4 + 13.4), arrowprops=dict(arrowstyle="-", lw=0))
ax.text(1.5, 49.2, "Data", rotation=90, ha="center", va="center", fontsize=7, color="0.3")
for lab, y in [("Core method", 28.5), ("Output", 16.2), ("Checks", 5.5)]:
    ax.text(1.5, y, lab, rotation=90, ha="center", va="center", fontsize=7, color="0.3")
fig.savefig(FIG / "fig_framework.png", bbox_inches="tight"); fig.savefig(FIG / "fig_framework.pdf", bbox_inches="tight")
