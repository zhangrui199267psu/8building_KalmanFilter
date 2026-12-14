"""Review check (point 3): is the larger 1F Kelvin stiffness of the 2011-03-09 foreshock (vs 2010) caused by
cushion contact?  Refit f = kd*u + cd*v with the near-cushion excursions removed (total deformation incl.
the -2.2 mm static offset beyond a threshold, +-0.5 s), and in 5-s windows by amplitude.
    python review_cushion.py -> results/review_cushion.json"""
import json
import numpy as np
from scipy.ndimage import binary_dilation
from bldg.io import load_event, velocity, FS
from bldg.ident import fit_kelvin

e = load_event("2011-03-09"); e0 = load_event("2010-06-13")
u, f = e.u1, e.f1; v = velocity(u); tot = u - 0.0022
out = {"kelvin_2010": {k: float(fit_kelvin(e0.u1, e0.f1)[k]) for k in ("kd", "cd", "r2")},
       "kelvin_0309": {k: float(fit_kelvin(u, f)[k]) for k in ("kd", "cd", "r2")}, "excluded": {}, "windows": []}
for thr in (16, 14, 12, 10):
    bad = binary_dilation(np.abs(tot) >= thr * 1e-3, iterations=int(0.5 * FS))
    A = np.c_[u, v][~bad]; y = f[~bad]
    sol, *_ = np.linalg.lstsq(A, y, rcond=None)
    out["excluded"][f"{thr}mm"] = {"kept": float((~bad).mean()), "kd": float(sol[0]), "cd": float(sol[1]),
                                   "r2": float(1 - ((y - A @ sol) ** 2).mean() / y.var())}
w = int(5 * FS)
for i in range(0, len(u) - w, w // 2):
    s = slice(i, i + w)
    if np.abs(u[s]).max() < 1e-3:
        continue
    sol, *_ = np.linalg.lstsq(np.c_[u[s], v[s]], f[s], rcond=None)
    out["windows"].append({"t0": i / FS, "peak_dyn_mm": float(1e3 * np.abs(u[s]).max()), "peak_total_mm": float(1e3 * np.abs(tot[s]).max()),
                           "kd": float(sol[0]), "cd": float(sol[1])})
W = out["windows"]
lo = [x["kd"] for x in W if x["peak_total_mm"] < 9]; hi = [x["kd"] for x in W if x["peak_total_mm"] >= 15]
out["summary"] = {"kd_windows_total_below_9mm": [min(lo), float(np.median(lo)), max(lo)],
                  "kd_windows_reaching_15mm": [min(hi), float(np.median(hi)), max(hi)]}
json.dump(out, open("results/review_cushion.json", "w"), indent=1)
print(json.dumps(out["summary"]), json.dumps(out["excluded"]))
