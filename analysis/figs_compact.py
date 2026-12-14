"""Compact layouts of the baseline-fit and frequency figures (same data as run_all.py).

    python figs_compact.py -> figures/fig_ident_fit_0309_2x2.*, figures/fig_frequency_combined.*
"""
from pathlib import Path
src = (Path(__file__).parent / "run_all.py").read_text()
exec(src[:src.index("# ============================================================ 4. mainshock")])

# baseline fit, 2 x 2
r = ident["2011-03-09"]; e = events["2011-03-09"]; t = e.t
fig, axs = plt.subplots(2, 2, figsize=(7.2, 3.6), sharex=True)
for i, (a_, (c, sc, unit)) in enumerate(zip(axs.flat, [("a4", 1, "m/s²"), ("a8", 1, "m/s²"), ("u1", 1e3, "mm"), ("u7", 1e3, "mm")])):
    a_.plot(t, sc * getattr(e, c), color="0.5", lw=0.5, label="measured")
    a_.plot(t, sc * r["pred"][c], color="tab:red", lw=0.4, ls="--", label="identified model")
    a_.set_ylabel(unit)
    a_.set_title(f"({'abcd'[i]}) " + {"a4": "4F acceleration", "a8": "8F acceleration", "u1": "1F damper deformation",
                                       "u7": "8F damper deformation"}[c], fontsize=8)
    a_.text(0.98, 0.86, f"NRMSE = {r['fit'][c]['nrmse']:.2f}", transform=a_.transAxes, ha="right", fontsize=7)
axs[0, 0].legend(fontsize=6.5, loc="lower left", ncol=2)
for a_ in axs[1]:
    a_.set_xlabel("time (s)")
fig.tight_layout(); fig.savefig(FIG / "fig_ident_fit_0309_2x2.png"); plt.close(fig)

# transfer functions + frequency vs amplitude, 1 x 3
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.4), gridspec_kw={"width_ratios": [1, 1, 1.05]})
for i, pair in enumerate([("2010-06-13", "2011-03-24"), ("2011-03-09", "2011-04-07")]):
    for n, c in zip(pair, ["k", "tab:red"]):
        d = modal[n]
        ax[i].plot(d["_f"], np.abs(d["_H"]), color=c, lw=0.8,
                   label=f"{n} ({events[n].peaks['a0_gal']:.0f} cm/s²)\n{d['f1']:.3f} Hz")
    ax[i].set_xlim(0.3, 3); ax[i].set_xlabel("frequency (Hz)")
    ax[i].legend(fontsize=5.5, loc="upper right", handlelength=1.2)
    ax[i].set_title(["(a) equal input amplitude", "(b) foreshock vs aftershock"][i], fontsize=8)
ax[0].set_ylabel("|H| 8F/1F")
a_ = ax[2]
for n, d in modal.items():
    if d["coh"] < 0.5 or n > "2012":
        continue                     # records after the repair are drawn with the long-term records below
    pre = events[n].status == "pre"
    a_.plot(events[n].peaks["a8_gal"], d["f1"], "o" if pre else "s", ms=4, color="k" if pre else "tab:red",
            mfc="none" if pre else "tab:red")
    right = events[n].peaks["a8_gal"] < 200
    a_.annotate(n[2:], (events[n].peaks["a8_gal"], d["f1"]), fontsize=5.5,
                xytext=(5 if right else -5, {"2011-03-24": -6, "2003-05-26": 4, "2005-08-16": -4}.get(n, 0)),
                ha="left" if right else "right", va="center", textcoords="offset points")
# long-term records (2011-07 aftershocks; 2012-12 without 1F devices; 2013-2017 after the repair), same estimator as above (item16_longterm.py)
import json as _json
_LT = _json.load(open(OUT / "item16_longterm.json"))["rows"]
_first = {"after_2011": True, "interim": True, "repaired": True}
for r in _LT:
    if r["dir"] != "EW" or (r["event"] in modal and r["event"] < "2012") or r["coh_coarse"] < 0.5:
        continue
    g = r["group"]
    a_.plot(r["a8_gal"], r["f1_coarse"], {"after_2011": "s", "interim": "D", "repaired": "^"}[g], ms=3.5 if g == "repaired" else 4,
            color={"after_2011": "tab:red", "interim": "tab:purple", "repaired": "tab:green"}[g], mfc="tab:red" if g == "after_2011" else "none",
            label=({"after_2011": "aftershocks 2011", "interim": "2012, no 1F devices", "repaired": "after repair 2013–2017"}[g] if _first[g] else None))
    _first[g] = False
a_.legend(fontsize=5.5, loc="lower left", handlelength=1.0, borderaxespad=0.3, framealpha=0.9)
a_.axhline(fcheck["2010-06-13"]["no_1F_dampers"], color="tab:blue", ls=":", lw=0.8)
a_.text(3.3, fcheck["2010-06-13"]["no_1F_dampers"] - 0.002, "2010 model without 1F dampers", fontsize=5.5, color="tab:blue",
        ha="left", va="top")
a_.set_xlim(3, 700); a_.set_ylim(0.66, 0.895)
a_.set_xscale("log"); a_.set_xlabel("8F peak acceleration (cm/s²)"); a_.set_ylabel("fundamental frequency (Hz)")
a_.set_title("(c) frequency versus amplitude", fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig_frequency_combined.png"); plt.close(fig)
log("done")
