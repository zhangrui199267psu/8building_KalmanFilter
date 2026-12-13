"""Long-term first-mode frequency 2003-2017 from the 1F->8F transfer function (EW and NS).
Common frequency resolution 0.024 Hz (parabolic peak interpolation) for all records; amplitude measure is the
8F peak absolute acceleration. Power-law fits f = f_ref (A/A_ref)^b by group (pre-2011, 2011 aftershocks,
post-repair 2014-2017).
    python item16_longterm.py -> results/item16_longterm.json"""
import json
import numpy as np
from scipy import signal
from bldg.io import EVENTS, LONGTERM, read_csv_event, load_accel, FS
from bldg.modal import transfer, peak

GROUP = lambda n: "pre" if n < "2011-03-11" else ("after_2011" if n < "2012" else ("interim" if n < "2013" else "repaired"))
rows = []
recs = {}
for n, (fname, _) in EVENTS.items():
    if n in LONGTERM:
        continue                        # 100 Hz records, taken from LONGTERM (same file) below
    raw = read_csv_event(fname); raw = raw - raw[: int(5 * FS)].mean(0)
    recs[n] = ({"1F": {"NS": raw[:, 0] / 100, "EW": raw[:, 1] / 100}, "8F": {"NS": raw[:, 4] / 100, "EW": raw[:, 5] / 100}}, FS)
for n in LONGTERM:
    recs[n] = load_accel(n)
for n, (a, fs) in sorted(recs.items()):
    sos = signal.butter(4, [0.1, 20.0], "band", fs=fs, output="sos")
    for d in ("EW", "NS"):
        x = signal.sosfiltfilt(sos, a["1F"][d]); y = signal.sosfiltfilt(sos, a["8F"][d])
        nps = int(4096 * fs / 100)
        f, H, C = transfer(x, y, fs, nperseg=min(nps, len(x) // 2))
        fp, z, A = peak(f, H, band=(0.55, 1.2))
        fc, Hc, Cc = transfer(x, y, fs, nperseg=int(4096 * fs / FS))       # resolution of Figure 3 (0.049 Hz)
        fpc, zc, _ = peak(fc, Hc, band=(0.4, 2.0))
        rows.append({"event": n, "group": GROUP(n), "dir": d, "fs": fs, "dur_s": len(x) / fs, "a1_gal": float(100 * np.abs(x).max()),
                     "a8_gal": float(100 * np.abs(y).max()), "f1": float(fp), "zeta_hp": float(z), "coh": float(np.interp(fp, f, C)),
                     "df": float(f[1] - f[0]), "f1_coarse": float(fpc), "coh_coarse": float(np.interp(fpc, fc, Cc))})
        print(f"{n:12s} {d} {GROUP(n):10s} a1 {rows[-1]['a1_gal']:6.1f} a8 {rows[-1]['a8_gal']:6.1f}  f1 {fp:.3f} (coarse {fpc:.3f})  coh {rows[-1]['coh']:.2f}")
fits = {}
for key, fk in (("", "f1"), ("_coarse", "f1_coarse")):
 for d in ("EW", "NS"):
     for g in ("pre", "after_2011", "repaired"):
         R = [r for r in rows if r["dir"] == d and r["group"] == g and r["coh"] > 0.5 and r["a8_gal"] > 3]
         X = np.log(np.array([r["a8_gal"] for r in R]) / 30.0); Y = np.log([r[fk] for r in R])
         if len(R) >= 3:
             A = np.c_[np.ones_like(X), X]; sol, res, *_ = np.linalg.lstsq(A, Y, rcond=None)
             s2 = np.sum((Y - A @ sol) ** 2) / max(len(Y) - 2, 1); cov = s2 * np.linalg.inv(A.T @ A)
             fits[f"{d}_{g}{key}"] = {"n": len(R), "f_at_30gal": float(np.exp(sol[0])), "f_at_30gal_sd": float(np.exp(sol[0]) * np.sqrt(cov[0, 0])),
                                 "slope_b": float(sol[1]), "slope_sd": float(np.sqrt(cov[1, 1])), "resid_sd": float(np.sqrt(s2))}
         else:
             fits[f"{d}_{g}{key}"] = {"n": len(R), "f_mean": float(np.exp(Y.mean())) if len(R) else None}
         print(d, g, key, fits[f"{d}_{g}{key}"])
json.dump({"rows": rows, "fits": fits}, open("results/item16_longterm.json", "w"), indent=1)
