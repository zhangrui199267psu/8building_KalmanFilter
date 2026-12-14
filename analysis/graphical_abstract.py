"""Graphical abstract for MSSP (>= 1328 px wide, readable at 13 cm)."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman",
                     "mathtext.it": "Times New Roman:italic", "font.size": 9, "pdf.fonttype": 42})
Z = np.load("results/item4_mainshock_samples.npz")
M = json.load(open("results/item15_modelsel.json"))
SE = np.load("results/item2_hier_samples.npy"); SN = np.load("results/item2_hier_samples_NS.npy")
fig, ax = plt.subplots(1, 3, figsize=(7.5, 2.7))
ax[0].hist(1e3 * Z["peak_xp_free"][:, 0], bins=30, color="tab:blue", alpha=0.75)
ax[0].axvline(24, color="k", ls="--"); ax[0].text(25, ax[0].get_ylim()[1] * 0.85, "allowable\n24 mm", fontsize=8)
ax[0].set_xlabel("1F piston travel demand (mm)"); ax[0].set_yticks([])
ax[0].set_title("1. Unrecorded mainshock:\nstroke exhausted, rupture at 87 s", fontsize=9)
e = "2011-04-07"; lz = {c: v["logZ"] for c, v in M[e]["classes"].items()}; b = max(lz.values())
names = [("C1 eta", "damper loss\nonly"), ("C2 sk", "frame softening\nonly"), ("C5 eta, sL, sU", "damper loss +\n20% stiffness loss")]
vals = [b - lz[c] for c, _ in names]
ax[1].barh(range(3), np.maximum(vals, 0.5), color=["tab:red", "tab:red", "tab:green"]); ax[1].set_xscale("log")
ax[1].text(0.6, 2, "best class", va="center", fontsize=8, color="tab:green"); ax[1].set_yticks(range(3)); ax[1].set_yticklabels([n for _, n in names], fontsize=8); ax[1].invert_yaxis()
ax[1].set_xlabel("log Bayes factor against best"); ax[1].set_title("2. What changed?\nBayesian model-class selection", fontsize=9)
ax[2].hist(np.exp(SE[:, 2]), bins=50, density=True, alpha=0.6, color="k", label="EW")
ax[2].hist(np.exp(SN[:, 2]), bins=50, density=True, alpha=0.6, color="tab:purple", label="NS")
ax[2].set_xlabel("post / pre stiffness ratio"); ax[2].set_yticks([]); ax[2].legend(fontsize=8)
ax[2].set_title("3. Distributed stiffness loss,\nnot damper loss, lowers frequency", fontsize=9)
fig.tight_layout(); fig.savefig("figures/graphical_abstract.png", dpi=300); fig.savefig("figures/graphical_abstract.pdf")
print("ok")
