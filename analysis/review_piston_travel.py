"""Review check (point 2): foreshock piston travel and the meaning of the 1F deformation sensor.
Piston travel of the SLS law: x_p = delta - f_M / k_b with f_M = f - k_e * delta (spring in series).
Uses the raw record (static offset kept, no high-pass) with 20 Hz and 5 Hz low-pass variants.
Also compares the measured 1F deformation with the modelled story-1 drift of the Stage 1 models.
    python review_piston_travel.py -> results/review_piston_travel.json"""
import json
import numpy as np
from scipy.signal import butter, filtfilt
from bldg import io
from bldg.io import load_event, MASS, FS
from bldg.model import Building
from bldg.ident import fit_kelvin, predict

D = json.load(open("results/item3_damperlaw.json")); R = json.load(open("results/results.json"))
out = {"piston": {}, "drift_ratio": {}}
raw = io.read_csv_event(io.EVENTS["2011-03-09"][0])
u = -raw[:, 13] * 1e-3                                  # EW 1F deformation [m], static offset kept
f = (raw[:, 9] - raw[:1000, 9].mean()) * 1e3            # 1F force [N], offset removed
i = np.argmin(u)
out["peak_deformation_mm"] = float(1e3 * u[i]); out["force_at_peak_kN"] = float(f[i] / 1e3)
PAR = {"SLS 2011-03-09": D["1F_SLS"]["separate"]["params"][1], "SLS 2010-06-13": D["1F_SLS"]["separate"]["params"][0],
       "SLS shared": D["1F_SLS"]["shared"]["params"]}
for flab, fc in [("raw", None), ("lowpass 20 Hz", 20), ("lowpass 5 Hz", 5)]:
    uu, ff = (u, f) if fc is None else (filtfilt(*butter(4, fc / (FS / 2)), u), filtfilt(*butter(4, fc / (FS / 2)), f))
    for plab, p in PAR.items():
        xp = uu - (ff - p["ke"] * (uu - uu[:1000].mean())) / p["kb"]
        out["piston"][f"{flab} | {plab}"] = {"min_mm": float(1e3 * xp.min()), "max_mm": float(1e3 * xp.max()),
                                             "time_beyond_16mm_s": float((np.abs(xp) > 0.016).sum() / FS)}
for n in ["2010-06-13", "2011-03-09"]:
    e = load_event(n); d1 = fit_kelvin(e.u1, e.f1); d7 = fit_kelvin(e.u7, e.f7)
    I = R["ident"][n]; est = dict(zip(I["names"], I["est"]))
    k = np.array([est["k1"], est["k2"], est["k34"], est["k34"], est["k56"], est["k56"], est["k7"]])
    b = Building(m=MASS.copy(), k=k, zeta=est["zeta"], cd=np.r_[d1["cd"], [d7["cd"]] * 6], kd=np.r_[d1["kd"], [d7["kd"]] * 6])
    p = predict(b, e); i0 = int(2 * FS); um, ud, x4 = e.u1[i0:], p["u1"][i0:], p["u"][1][i0:]
    out["drift_ratio"][n] = {"slope": float(um @ ud / (ud @ ud)), "corr": float(np.corrcoef(um, ud)[0, 1]),
                             "std_ratio": float(um.std() / ud.std()), "story1_share_of_x4": float(ud.std() / x4.std())}
json.dump(out, open("results/review_piston_travel.json", "w"), indent=1)
print(json.dumps(out, indent=1))
