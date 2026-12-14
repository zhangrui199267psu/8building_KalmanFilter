"""Addendum to item 14: energy dissipated by the measured dampers in the 10-60 s window and phase of the force
relative to the deformation near the first mode (cross-spectrum, 0.75-0.85 Hz), 2003 vs 2010 vs 2011-03-09.
    python item14b_energy.py -> results/item14_ageing.json["energy_phase"]"""
import json
import numpy as np
from scipy.signal import csd
from bldg.io import load_event, velocity, FS

out = json.load(open("results/item14_ageing.json"))
EP = {}
for d in ("EW", "NS"):
    for n in ("2003-05-26", "2010-06-13", "2011-03-09"):
        e = load_event(n, direction=d)
        for loc, u, f in (("1F", e.u1, e.f1), ("8F", e.u7, e.f7)):
            s = slice(int(10 * FS), int(60 * FS)); u, f = u[s], f[s]
            fr, P = csd(u, f, fs=FS, nperseg=4096); band = (fr >= 0.75) & (fr <= 0.85)
            EP[f"{d}_{loc}_{n}"] = {"E_kJ": float(np.sum(f * velocity(u)) / FS / 1e3),
                                   "phase_deg": float(np.degrees(np.angle(P[band].sum())))}
            print(d, loc, n, {k: round(v, 2) for k, v in EP[f"{d}_{loc}_{n}"].items()})
out["energy_phase"] = EP
json.dump(out, open("results/item14_ageing.json", "w"), indent=1, default=float)
