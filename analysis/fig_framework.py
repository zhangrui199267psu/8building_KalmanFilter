"""Framework diagram (Figure 5): core Bayesian chain and supporting checks."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman",
                     "mathtext.it": "Times New Roman:italic", "pdf.fonttype": 42, "font.size": 7})
COL = [
    ("Stage 0\nDevice state and law", "damper force and\ndeformation;\nfloor accelerations",
     "kinematic sensor check;\nBayesian selection\nof the damper law", "reduced $N_{\\mathrm{eff}}$", "device state;\ndamper law"),
    ("Stage 1\nBaseline", "pre-event records",
     "TMCMC identification\nwith explicit dampers;\n$N_{\\mathrm{eff}}$ from residual\nautocorrelation", "output error;\nAEKF;\nsynthetic tests", "frame posterior"),
    ("Stage 2\nUnrecorded event", "main-event base\nacceleration;\nobserved damage",
     "posterior-predictive\nsimulation with contact\nand rupture, conditioned\non the damage", "equivalent-linear\nMonte Carlo;\nalternative baseline", "demand, rupture time,\ncapacity posterior,\nfragility"),
    ("Stage 3\nChange diagnosis", "post-event records;\npre-event controls",
     "Bayesian model-class\nselection;\nhierarchical\namplitude model", "upper substructure;\nEKF–RTS tracking\nwithin records", "damper efficiency,\nstiffness factors,\npost/pre ratio"),
    ("Stage 4\nPredictive validation", "all records,\ntarget withheld",
     "blind prediction with\nembedded hierarchical\nstiffness variability", "leave-one-sensor-out;\nerror-model and prior\nsensitivity; 2nd direction", "coverage,\ninterval score"),
]
fig, ax = plt.subplots(figsize=(6.5, 4.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
W, X0, DX = 1.62, 0.12, 1.98
rows = {"head": (5.05, 0.55), "data": (4.15, 0.72), "core": (2.55, 1.3), "out": (1.45, 0.78), "check": (0.1, 0.95)}
labels = {"data": "Data", "core": "Core\nmethod", "check": "Supporting\ncheck", "out": "Output"}
def box(x, y, w, h, txt, fc, ec, ls="-", lw=0.8, fs=7, weight="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06", fc=fc, ec=ec, ls=ls, lw=lw))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, weight=weight, linespacing=1.15)
for i, (head, data, core, chk, out) in enumerate(COL):
    x = X0 + i * DX
    box(x, *[rows["head"][0]], W, rows["head"][1], head, "#dbe6f2", "#1f4e79", weight="bold") if False else None
    box(x, rows["head"][0], W, rows["head"][1], head, "#1f4e79", "#1f4e79", fs=7.2, weight="bold")
    ax.texts[-1].set_color("white")
    box(x, rows["data"][0], W, rows["data"][1], data, "#f2f2f2", "#7f7f7f")
    box(x, rows["core"][0], W, rows["core"][1], core, "#dbe6f2", "#1f4e79", lw=1.4)
    box(x, rows["check"][0], W, rows["check"][1], chk, "white", "#7f7f7f", ls="--")
    box(x, rows["out"][0], W, rows["out"][1], out, "#fbf3e4", "#b07d2b")
    xc = x + W / 2
    ax.annotate("", (xc, rows["core"][0] + rows["core"][1]), (xc, rows["data"][0]), arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#555"))
    ax.annotate("", (xc, rows["out"][0] + rows["out"][1]), (xc, rows["core"][0]), arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#555"))
    ax.annotate("", (xc, rows["out"][0]), (xc, rows["check"][0] + rows["check"][1]), arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#888", ls="--"))
    if i < 4:
        ax.annotate("", (x + DX, rows["core"][0] + rows["core"][1] / 2), (x + W, rows["core"][0] + rows["core"][1] / 2),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", lw=1.6, color="#1f4e79", shrinkA=1, shrinkB=1))
# questions
for (a, b, q) in [(0, 2, "Q1  What happened to the dampers in the unrecorded event?"), (3, 3, "Q2  Why did the\nfrequency drop?"), (4, 4, "Q3  Can the answers\nbe trusted?")]:
    x1, x2 = X0 + a * DX, X0 + b * DX + W
    ax.plot([x1, x1, x2, x2], [5.72, 5.8, 5.8, 5.72], color="k", lw=0.7)
    ax.text((x1 + x2) / 2, 5.85, q, ha="center", va="bottom", fontsize=7.2, style="italic")
ax.text(5.0, 2.45 + 1.45 + 0.04, "", fontsize=6)
fig.text(0.5, 0.005, "Bold arrows: posterior passed along the core chain.   Dashed boxes: supporting checks, each verifying one result or assumption independently.",
         ha="center", fontsize=6.5)
fig.subplots_adjust(0.005, 0.03, 0.995, 0.995)
for ext in ("png", "pdf"):
    fig.savefig(f"figures/fig_v5_framework.{ext}", dpi=400)
