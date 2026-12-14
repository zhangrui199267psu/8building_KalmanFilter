"""Item 9: NS-direction baseline (output error on 2011-03-09), damper laws and modal frequencies.
    python item9_ns.py  -> results/item9_ns.json ; then: python items15.py NS ; python item2.py NS ; python item6_tracking.py NS"""
import json
import numpy as np
from scipy import signal
from bldg.io import load_event, MASS, FS, bandpass
from bldg.model import Building
from bldg.ident import fit_kelvin, output_error, GROUPS
from bldg.modal import transfer, peak

EV = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
ev = {n: load_event(n, direction="NS") for n in EV}


def dbl_int(a, lo=0.2, hi=10.0):
    sos = signal.butter(4, [lo, hi], "band", fs=FS, output="sos")
    v = signal.sosfiltfilt(sos, np.cumsum(signal.sosfiltfilt(sos, a)) / FS)
    return signal.sosfiltfilt(sos, np.cumsum(v) / FS)


out = {"events": {}}
for n, e in ev.items():
    d1 = fit_kelvin(e.u1, e.f1); d7 = fit_kelvin(e.u7, e.f7)
    f, H, C = transfer(e.a0, e.a8, FS, 4096); fp, z, A = peak(f, H, (0.4, 2.0))
    x4 = dbl_int(e.a4 - e.a0); u1 = bandpass(e.u1, 0.2, 10)
    out["events"][n] = {"peaks": {k: float(v) for k, v in e.peaks.items()}, "offsets": {k: float(v) for k, v in e.offsets.items()},
                        "corr_u1_x4": float(np.corrcoef(u1, x4)[0, 1]) if u1.std() > 0 else None,
                        "d1": {k: float(d1[k]) for k in ("cd", "kd", "r2")}, "d7": {k: float(d7[k]) for k in ("cd", "kd", "r2")},
                        "f1": float(fp), "coh": float(np.interp(fp, f, C))}
    print(n, out["events"][n]["f1"], out["events"][n]["d1"], out["events"][n]["d7"], flush=True)
ident = {}
for n in ["2010-06-13", "2011-03-09"]:
    e = ev[n]; d1 = fit_kelvin(e.u1, e.f1); d7 = fit_kelvin(e.u7, e.f7)
    b0 = Building(m=MASS.copy(), k=np.full(7, 1.5e8), zeta=0.02, cd=np.r_[d1["cd"], [d7["cd"]] * 6], kd=np.r_[d1["kd"], [d7["kd"]] * 6])
    r = output_error(b0, e, groups=GROUPS)
    fr, zr = r["building"].complex_modes()
    ident[n] = {"names": r["names"], "est": r["est"].tolist(), "std": r["std"].tolist(), "k_story": r["building"].k.tolist(),
                "fit": r["fit"], "f1_model": float(fr[0]), "zeta1_model": float(zr[0])}
    print("OE NS", n, np.round(r["est"], 4), {c: round(v["nrmse"], 3) for c, v in r["fit"].items()}, round(fr[0], 3), flush=True)
out["ident"] = ident
out["k_ref"] = ident["2011-03-09"]["k_story"]; out["zeta_ref"] = ident["2011-03-09"]["est"][-1]
json.dump(out, open("results/item9_ns.json", "w"), indent=1)
