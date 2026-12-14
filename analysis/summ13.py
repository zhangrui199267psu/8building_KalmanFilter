import json, numpy as np, sys
V = sys.argv[1] if len(sys.argv) > 1 else "v2"
rows = []
for suf in ("", "_NS"):
    for p in json.load(open(f"results/item13_calibrated_{V}{suf}.json"))["pairs"]:
        rows.append((suf or "_EW", p))
for wrong in (False, True):
    print("WRONG-HYPOTHESIS controls" if wrong else "SAME-HYPOTHESIS pairs (EW + NS), mean over pairs and channels")
    sel = [p for d, p in rows if p["wrong_hypothesis"] == wrong]
    for m in ("M0", "M1", "M2", "M3", "M4"):
        f = lambda k: np.mean([np.mean([p["scores"][m][c][k] for c in ("a4", "a8", "u7")]) for p in sel])
        per = [np.mean([p["scores"][m][c]["cov"] for c in ("a4", "a8", "u7")]) for p in sel]
        print("  %s cov %.2f (min %.2f)  width %.2f  iscore %.2f  median NRMSE %.2f" % (m, f("cov"), min(per), f("width"), f("iscore"), f("nrmse")))
