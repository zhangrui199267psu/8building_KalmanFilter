"""Damper ageing check: 2003-05-26 vs 2010-06-13 vs 2011-03-09 (1F and 8F dampers, EW and NS).
Kelvin and SLS laws fitted per record; amplitude-matched 5-s window Kelvin coefficients; shared-vs-separate
evidence (Laplace/BIC) for 2003 and 2011-03-09, which have similar 1F amplitudes; blind prediction of the
2011-03-09 force from the law identified in 2003.
    python item14_ageing.py -> results/item14_ageing.json"""
import json
import numpy as np
from bldg.io import load_event, velocity, FS
from bldg.ident import fit_kelvin
from bldg import damperlaw as DL

EV = ["2003-05-26", "2005-08-16", "2010-06-13", "2011-03-09"]
SEG = {n: (30, 80) if n == "2005-08-16" else (10, 60) for n in EV}   # strong motion of 2005 starts at ~35 s
sl = lambda n: slice(int(SEG[n][0] * FS), int(SEG[n][1] * FS))
out = {}
for d in ("EW", "NS"):
    E = {n: load_event(n, direction=d) for n in EV}
    for loc in ("1F", "8F"):
        key = f"{d}_{loc}"
        rec = {n: ((E[n].u1 if loc == "1F" else E[n].u7)[sl(n)], (E[n].f1 if loc == "1F" else E[n].f7)[sl(n)]) for n in EV}
        x0 = None if loc == "1F" else {**DL.X0, "c": 1.5e5, "k": 1.5e6, "kb": 2e6, "ke": 3e5}
        o = {"peaks": {n: {"u_mm": float(1e3 * np.abs(u).max()), "F_kN": float(np.abs(f).max() / 1e3)} for n, (u, f) in rec.items()},
             "offset_mm": {n: float(E[n].offsets["u1_mm" if loc == "1F" else "u7_mm"]) for n in EV}}
        o["kelvin"] = {n: {k: float(fit_kelvin(u, f)[k]) for k in ("kd", "cd", "r2")} for n, (u, f) in rec.items()}
        sls = {n: DL.fit("SLS", [rec[n]], x0) for n in EV}
        o["sls"] = {n: {"params": r["params"], "nrmse": r["records"][0]["nrmse"], "logZ": r["log_evidence_laplace"]} for n, r in sls.items()}
        # ageing test at matched amplitude: one law for 2003 and 2011-03-09 vs separate laws
        for law in ("K", "SLS"):
            sh = DL.fit(law, [rec["2003-05-26"], rec["2011-03-09"]], x0)
            sep = [DL.fit(law, [rec[n]], x0) for n in ("2003-05-26", "2011-03-09")]
            lz_sep = sum(s["log_evidence_laplace"] for s in sep)
            u9, f9 = rec["2011-03-09"]
            fh = DL.predict(law, sep[0]["params"], u9, velocity(u9))
            o[f"ageing_{law}"] = {"logZ_shared": sh["log_evidence_laplace"], "logZ_separate": lz_sep,
                                  "lnB_separate_vs_shared": lz_sep - sh["log_evidence_laplace"],
                                  "shared_params": sh["params"], "shared_nrmse": [r["nrmse"] for r in sh["records"]],
                                  "blind_0309_from_2003_nrmse": float(np.sqrt(np.sum((f9 - fh) ** 2) / np.sum(f9 ** 2))),
                                  "own_0309_nrmse": sep[1]["records"][0]["nrmse"]}
            # same test for 2005 against 2003 (two years apart) and against 2011-03-09
            for ref in ("2003-05-26", "2011-03-09"):
                pair = ["2005-08-16", ref]
                sh = DL.fit(law, [rec[n] for n in pair], x0)
                sep = [DL.fit(law, [rec[n]], x0) for n in pair]
                ur, fr = rec[ref]; fh = DL.predict(law, sep[0]["params"], ur, velocity(ur))
                o[f"ageing05_{ref[:4]}_{law}"] = {"lnB_separate_vs_shared": sum(x["log_evidence_laplace"] for x in sep) - sh["log_evidence_laplace"],
                                                 "blind_from_2005_nrmse": float(np.sqrt(np.sum((fr - fh) ** 2) / np.sum(fr ** 2))),
                                                 "own_nrmse": sep[1]["records"][0]["nrmse"]}
        # 5-s windows: Kelvin coefficients vs window peak deformation
        W = []
        for n in EV:
            u = E[n].u1 if loc == "1F" else E[n].u7; f = E[n].f1 if loc == "1F" else E[n].f7; v = velocity(u)
            w = int(5 * FS)
            for i in range(0, len(u) - w, w // 2):
                s = slice(i, i + w); pk = np.abs(u[s]).max()
                if pk < (1e-3 if loc == "1F" else 2e-4):
                    continue
                sol, *_ = np.linalg.lstsq(np.c_[u[s], v[s]], f[s], rcond=None)
                r2 = 1 - np.mean((f[s] - np.c_[u[s], v[s]] @ sol) ** 2) / f[s].var()
                W.append({"event": n, "t0": i / FS, "peak_mm": float(1e3 * pk), "kd": float(sol[0]), "cd": float(sol[1]), "r2": float(r2)})
        o["windows"] = W
        bins = [(1, 5), (5, 10), (10, 30)] if loc == "1F" else [(0.2, 0.5), (0.5, 1.0), (1.0, 3.0)]
        o["window_bins"] = {f"{a}-{b}mm": {n: {"n": len(x), "kd_med": float(np.median([y["kd"] for y in x])) if x else None,
                                              "cd_med": float(np.median([y["cd"] for y in x])) if x else None}
                                          for n in EV for x in [[y for y in W if y["event"] == n and a <= y["peak_mm"] < b]]}
                            for a, b in bins}
        out[key] = o
        print(key, "peaks", {n: (round(p["u_mm"], 2), round(p["F_kN"], 1)) for n, p in o["peaks"].items()})
        print("   kelvin", {n: (round(k["kd"] / 1e3), round(k["cd"] / 1e3), round(k["r2"], 3)) for n, k in o["kelvin"].items()})
        print("   SLS", {n: ({k: round(v / 1e3) for k, v in s["params"].items()}, round(s["nrmse"], 3)) for n, s in o["sls"].items()})
        for law in ("K", "SLS"):
            a = o[f"ageing_{law}"]
            print(f"   ageing {law}: lnB(sep vs shared) {a['lnB_separate_vs_shared']:.1f}  blind 0309 from 2003 nrmse {a['blind_0309_from_2003_nrmse']:.3f} own {a['own_0309_nrmse']:.3f}")
            for ref in ("2003", "2011"):
                a = o[f"ageing05_{ref}_{law}"]
                print(f"   ageing05 vs {ref} {law}: lnB {a['lnB_separate_vs_shared']:.1f}  blind from 2005 {a['blind_from_2005_nrmse']:.3f} own {a['own_nrmse']:.3f}")
        for b, dd in o["window_bins"].items():
            print("   bin", b, {n: (x["n"], None if x["kd_med"] is None else round(x["kd_med"] / 1e3), None if x["cd_med"] is None else round(x["cd_med"] / 1e3)) for n, x in dd.items()})
json.dump(out, open("results/item14_ageing.json", "w"), indent=1, default=float)

# lost motion in the 1F damper connection: Maxwell law driven through a backlash of total width g,
# fitted on a gap grid (the gradient fit stalls at g = 0), before and after the first large cycle of 2011-03-09
from bldg.io import load_event as _le
gap = {}
for d in ("NS", "EW"):
    for n, segs in [("2003-05-26", [(10, 60)]), ("2005-08-16", [(30, 80)]), ("2010-06-13", [(10, 60)]), ("2011-03-09", [(0, 15), (22, 70)])]:
        e = _le(n, direction=d)
        for a, b in segs:
            s = slice(int(a * FS), int(b * FS)); u, f = e.u1[s], e.f1[s]
            best = None
            for g in [0, 1e-3, 2e-3, 3e-3, 4e-3, 5e-3, 6e-3, 7e-3, 8e-3, 9e-3, 10e-3]:
                ub = DL.backlash(u, g) if g > 0 else u
                r = DL.fit("M", [(ub, f)])
                if best is None or r["records"][0]["nrmse"] < best[1]:
                    best = (g, r["records"][0]["nrmse"], r["params"])
            nr0 = DL.fit("M", [(u, f)])["records"][0]["nrmse"]
            gap[f"{d}_{n}_{a}-{b}s"] = {"g_mm": 1e3 * best[0], "nrmse_gap": best[1], "nrmse_nogap": nr0, "params": best[2],
                                        "peak_mm": float(1e3 * np.abs(u).max())}
            print("gap", d, n, f"{a}-{b}s", "g %.0f mm nrmse %.3f (no gap %.3f) peak %.1f mm" % (1e3 * best[0], best[1], nr0, 1e3 * np.abs(u).max()), flush=True)
out["lost_motion"] = gap
json.dump(out, open("results/item14_ageing.json", "w"), indent=1, default=float)
