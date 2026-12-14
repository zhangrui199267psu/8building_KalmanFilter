"""Figure: damper ageing (EW, 2003 vs 2011-03-09) and NS first-story lost motion in the foreshock.
    python item14_figure.py -> figures/fig_ageing_lostmotion.{png,pdf}
(a) EW 1F force-deformation loops, 10-60 s, 2003-05-26 and 2011-03-09 (similar amplitude);
(b) NS 1F loops in the foreshock, before 15 s and from 15 s on (gap of LM_GAP mm identified by item14_ageing.py);
(c) NS 1F Kelvin damping coefficient in 5-s windows against window peak deformation (item14_ageing.json)."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from bldg.io import load_event, FS

plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "custom", "mathtext.rm": "Times New Roman",
                     "mathtext.it": "Times New Roman:italic", "font.size": 9, "axes.grid": True, "grid.linestyle": ":",
                     "savefig.dpi": 300, "savefig.bbox": "tight", "pdf.fonttype": 42, "ps.fonttype": 42})
COL = {"2003-05-26": "tab:blue", "2010-06-13": "k", "2011-03-09": "0.45"}
R = json.load(open(Path(__file__).parent / "results" / "item14_ageing.json"))
fig, ax = plt.subplots(1, 3, figsize=(6.5, 2.3))

sl = slice(int(10 * FS), int(60 * FS))
for n, lw in (("2003-05-26", 0.5), ("2011-03-09", 0.5)):
    e = load_event(n, direction="EW")
    ax[0].plot(1e3 * e.u1[sl], e.f1[sl] / 1e3, color=COL[n], lw=lw, label=n, alpha=0.85)
ax[0].set_xlabel("deformation (mm)"); ax[0].set_ylabel("force (kN)")
ax[0].legend(fontsize=6, loc="upper left", handlelength=1.2); ax[0].set_title("(a) EW, first story", fontsize=8)

e = load_event("2011-03-09", direction="NS")
t = np.arange(len(e.u1)) / FS
for (a, b), c, lab in (((0, 15), "k", "0–15 s"), ((15, 70), "tab:red", "15–70 s")):
    m = (t >= a) & (t < b)
    ax[1].plot(1e3 * e.u1[m], e.f1[m] / 1e3, color=c, lw=0.5, label=lab)
ax[1].set_xlabel("deformation (mm)"); ax[1].legend(fontsize=6, loc="upper left", handlelength=1.2)
ax[1].set_title("(b) NS, first story, 2011-03-09", fontsize=8)

W = R["NS_1F"]["windows"]
for n, mk in (("2003-05-26", "o"), ("2010-06-13", "s"), ("2011-03-09", "^")):
    for early in ((True, False) if n == "2011-03-09" else (None,)):
        x = [w for w in W if w["event"] == n and (early is None or (w["t0"] < 15) == early)]
        if not x:
            continue
        lab = n if early is None else f"{n} ({'before' if early else 'from'} 15 s)"
        ax[2].plot([w["peak_mm"] for w in x], [w["cd"] / 1e3 for w in x], mk, ms=3.5, color=COL[n] if early is not False else "tab:red",
                   mfc="none" if early is not False else "tab:red", label=lab)
ax[2].set_xscale("log"); ax[2].set_xlabel("window peak deformation (mm)"); ax[2].set_ylabel("damping coefficient (kN·s/m)")
ax[2].legend(fontsize=5.5, loc="upper left", handlelength=1.0); ax[2].set_title("(c) NS, 5-s windows", fontsize=8)
ax[2].set_ylim(0, 420); ax[2].set_xticks([1, 2, 5, 10]); ax[2].set_xticklabels(["1", "2", "5", "10"])
fig.tight_layout(w_pad=0.6)
out = Path(__file__).parent / "figures" / "fig_ageing_lostmotion"
fig.savefig(f"{out}.png"); fig.savefig(f"{out}.pdf")
print("written", out)
