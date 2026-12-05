import json, sys, numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else "EW"
R = json.load(open(f"results/item12_glr_{D}.json"))
A = json.load(open("results/item11_aekf.json"))["synthetic"]
if R["synthetic"]:
    print("SYNTHETIC smoothed RMSE (mean of 3 seeds): eta | s_k | 90% coverage eta/sk")
    for s in ["damper rupture", "stiffness drop", "rupture + drop", "reversible softening", "constant"]:
        for m, src, key in [("EKF", R["synthetic"], "method"), ("GLR", R["synthetic"], "method"), ("AEKF", A, "filter")]:
            rr = [r for r in src if r["scenario"] == s and r[key] == m]
            f = lambda a, b: np.mean([r["smooth"][a][b] for r in rr])
            print("%-21s %-5s %.3f | %.4f | %.2f/%.2f" % (s, m, f("eta", "rmse"), f("sk", "rmse"), f("eta", "cover90"), f("sk", "cover90")))
if R["real"]:
    print("REAL: withheld-channel NRMSE  (held: 0=a4, 1=a8, 2=u7)")
    for ev in sorted({r["event"] for r in R["real"]}):
        for m in ("EKF", "AEKF", "GLR"):
            rr = sorted([r for r in R["real"] if r["event"] == ev and r["method"] == m], key=lambda r: r["held"])
            print(ev, "%-5s" % m, " ".join(("%.3f" % r["nrmse_held"]) if "nrmse_held" in r and r["nrmse_held"] < 100 else ("fail" if r.get("failed") else "div") for r in rr), " ndet", [len(r.get("detections", [])) for r in rr])
