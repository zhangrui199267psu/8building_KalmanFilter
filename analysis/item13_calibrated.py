"""Item 13: calibrated blind cross-event prediction.
Compares, on the blind source -> target pairs of item 7 (same-hypothesis pairs and wrong-hypothesis controls):
  M0 current       : source posterior, constant parameters, white error sd = source NRMSE x RMS (as in the paper)
  M1 current-cal   : as M0 with the error scale calibrated on the source (90 % source coverage)
  M2 hetero        : constant parameters, envelope-scaled discrepancy, calibrated on the source
  M3 embedded      : hierarchical amplitude-dependent / between-event / within-record stiffness variability,
                     constant error calibrated on the source
  M4 proposed      : M3 + envelope-scaled discrepancy, calibrated on the source
The hierarchical model is refitted without the target record; no target response is used anywhere.
    python item13_calibrated.py -> results/item13_calibrated.json"""
import json, sys, time
import numpy as np
from bldg.io import load_event
from bldg.ident import fit_kelvin
from bldg.modelsel import Problem, prep
from bldg.hier import hierarchical, hierarchical_status
from bldg import discrepancy as DQ

B = 200
VARIANT = sys.argv[1] if len(sys.argv) > 1 else "v2"      # v1: pooled slope, no clipping; v2: status slopes + clipping
import os
OFF = int(os.environ.get("SEED_OFFSET", "0"))              # seed repetition (results/item13_calibrated_seedB*: SEED_OFFSET=10)
DIR = os.environ.get("DIR", "EW"); SUF = "" if DIR == "EW" else "_NS"
R = json.load(open("results/results.json"))
K_REF = np.array(R["ident"]["2011-03-09"]["k_story"]) if DIR == "EW" else np.array(json.load(open("results/item9_ns.json"))["k_ref"])
MS = json.load(open(f"results/item15_modelsel{SUF}.json"))
HW = json.load(open(f"results/item2_hier{SUF}.json"))["windows"]
REF1F = {"2003-05-26": "2003-05-26", "2005-08-16": "2005-08-16", "2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09",
         "2012-12-07": "2010-06-13"}
EV = {n: load_event(n, direction=DIR) for n in REF1F}
K1 = {n: fit_kelvin(EV[n].u1, EV[n].f1) for n in ["2003-05-26", "2005-08-16", "2010-06-13", "2011-03-09"]}
K7 = {n: fit_kelvin(EV[n].u7, EV[n].f7) for n in EV}
CH = ("a4", "a8", "u7")
BEST = {e: max(v["classes"], key=lambda c: v["classes"][c]["logZ"]) for e, v in MS.items()} if DIR == "NS" else \
    {"2010-06-13": "C5 eta, sL, sU", "2011-03-09": "C1 eta", "2011-03-24": "C6 eta=0, sL, sU", "2011-04-07": "C5 eta, sL, sU"}
for _e in ("2003-05-26", "2005-08-16", "2012-12-07"):
    BEST.setdefault(_e, max(MS[_e]["classes"], key=lambda c: MS[_e]["classes"][c]["logZ"]))
# pairs with the 2003-05-26 record (8 years apart; 2003 -> 2011-04-07 is a wrong-hypothesis control)
PAIRS = [("2003-05-26", "2011-03-09"), ("2011-03-09", "2003-05-26"), ("2003-05-26", "2010-06-13"), ("2003-05-26", "2011-04-07"),
         ("2010-06-13", "2011-03-09"), ("2011-03-09", "2010-06-13"), ("2011-03-24", "2011-04-07"), ("2011-04-07", "2011-03-24"),
         ("2011-03-09", "2011-04-07"), ("2010-06-13", "2011-03-24")]
# pairs with the 2005-08-16 record (pre) and the 2012-12-07 record (post, first-story devices removed)
PAIRS += [("2005-08-16", "2003-05-26"), ("2003-05-26", "2005-08-16"), ("2005-08-16", "2011-03-09"),
          ("2011-03-24", "2012-12-07"), ("2011-04-07", "2012-12-07"), ("2012-12-07", "2011-03-24"),
          ("2005-08-16", "2011-04-07"), ("2010-06-13", "2012-12-07")]          # last two: wrong-hypothesis controls
POST = lambda e: e > "2011-03-11"


def key(c):
    return c.replace(" ", "_").replace(",", "").replace("=", "")


def source_samples(src, rng):
    cls = BEST[src]
    S = np.load(f"results/item15_samples{SUF}_{src}.npz")[key(cls)]
    names = MS[src]["classes"][cls]["names"]
    S = S[rng.integers(len(S), size=B)]
    p = dict(zip(names, S.T))
    eta = p["eta"] if "eta" in p else np.full(B, 0.0 if "eta=0" in cls else 1.0)
    sk = np.exp(p.get("sk", np.zeros(B)))
    sL = np.exp(p["sL"]) if "sL" in p else sk
    sU = np.exp(p["sU"]) if "sU" in p else sk
    return eta, sL, sU, np.exp(p["z"])


def hier_without(tgt, seed):
    rows = [r for r in HW if r["event"] != tgt]
    y = np.array([r["log_sk"] for r in rows]); s = np.array([r["log_sk_sd"] for r in rows])
    x = np.log([r["A8_rms"] for r in rows]); post = np.array([r["status"] == "post" for r in rows], float)
    ev = np.array([r["event"] for r in rows])
    if VARIANT == "v1":
        h = hierarchical(y, s, x, post, ev, n_iter=20000, seed=seed)
        return h["samples"], h["names"], (-np.inf, np.inf)
    h = hierarchical_status(y, s, x, post, ev, n_iter=20000, seed=seed)
    return h["samples"], h["names"], h["x_range"]


def embedded_offsets(H, names, src, rec_a8_med, nseg, new_event, rng, xr=(-np.inf, np.inf)):
    """(B, nseg) log-stiffness offsets relative to the source posterior. The amplitude law is evaluated for the
    status of the source (the hypothesis being tested) and not extrapolated beyond the calibrated range xr."""
    H = H[rng.integers(len(H), size=B)]
    col = {n: i for i, n in enumerate(names)}
    b = H[:, col["b"]] if "b" in col else H[:, col["b_post" if POST(src) else "b_pre"]]
    tau = H[:, col["tau"]]; sig = H[:, col["sig"]]
    u_src = H[:, col[f"u_{src}"]]
    xs = np.clip(DQ.source_amplitude(prep(EV[src].a8)), *xr)
    xw = np.clip(DQ.seg_amplitude(rec_a8_med, nseg), *xr)
    d = b[:, None] * (xw[None] - xs) + sig[:, None] * rng.standard_normal((B, nseg))
    if new_event:
        d += (tau * rng.standard_normal(B) - u_src)[:, None]
    return d


def predict_all(src, tgt, seed=0):
    rng = np.random.default_rng(seed)
    d1 = K1[REF1F[src]]; d7 = K7[src]
    P = Problem(EV[tgt], K_REF, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    eta, sL, sU, z = source_samples(src, rng)
    nseg = DQ.nseg_of(P)
    Y0 = DQ.simulate_tv(P, eta, sL, sU, z, np.zeros((B, nseg)))
    H, names, xr = hier_without(tgt if tgt != src else "__none__", seed)
    # embedded variability; amplitude of the predicted median, iterated once
    a8 = np.median(Y0[:, 1], 0)
    D = embedded_offsets(H, names, src, a8, nseg, new_event=(tgt != src), rng=rng, xr=xr)
    Y1 = DQ.simulate_tv(P, eta, sL, sU, z, D)
    D = embedded_offsets(H, names, src, np.median(Y1[:, 1], 0), nseg, new_event=(tgt != src), rng=rng, xr=xr)
    Y1 = DQ.simulate_tv(P, eta, sL, sU, z, D)
    i0 = P.i0
    return P, Y0[:, :, i0:], Y1[:, :, i0:]


def base_sds(Y):
    med = np.median(Y, 0)
    const = np.sqrt(np.mean(med ** 2, axis=1))[:, None] * np.ones_like(med)
    env = np.array([DQ.envelope(med[j]) for j in range(med.shape[0])])
    env = np.maximum(env, 0.05 * const)
    return const, env


if __name__ == "__main__":
    t0 = time.time()
    # source self-predictions -> calibration of every method on the source only
    cal, selfn = {}, {}
    for src in sorted({p[0] for p in PAIRS}):
        P, Yc, Ye = predict_all(src, src, seed=1 + OFF)
        cc, ce = base_sds(Yc); ec, ee = base_sds(Ye)
        cal[src] = {"M1": [], "M2": [], "M3": [], "M4": []}; selfn[src] = []
        for j in range(3):
            y = P.y[j]; med = np.median(Yc[:, j], 0)
            selfn[src].append(float(np.sqrt(np.mean((y - med) ** 2) / np.mean(y ** 2))))
            cal[src]["M1"].append(DQ.calibrate_scale(y, Yc[:, j], cc[j]))
            cal[src]["M2"].append(DQ.calibrate_scale(y, Yc[:, j], ce[j]))
            cal[src]["M3"].append(DQ.calibrate_scale(y, Ye[:, j], ec[j]))
            cal[src]["M4"].append(DQ.calibrate_scale(y, Ye[:, j], ee[j]))
        print("calibrated on", src, {k: np.round(v, 2).tolist() for k, v in cal[src].items()}, "self NRMSE", np.round(selfn[src], 3).tolist(), flush=True)
    out = {"pairs": [], "calibration": cal, "self_nrmse": selfn}
    for src, tgt in PAIRS:
        P, Yc, Ye = predict_all(src, tgt, seed=2 + OFF)
        cc, ce = base_sds(Yc); ec, ee = base_sds(Ye)
        row = {"source": src, "target": tgt, "wrong_hypothesis": POST(src) != POST(tgt),
               "amp_ratio": EV[tgt].peaks["a8_gal"] / EV[src].peaks["a8_gal"], "scores": {}}
        for m in ("M0", "M1", "M2", "M3", "M4"):
            row["scores"][m] = {}
            for j, c in enumerate(CH):
                y = P.y[j]
                if m == "M0":
                    Ym, sd = Yc[:, j], selfn[src][j] * cc[j]
                elif m == "M1":
                    Ym, sd = Yc[:, j], cal[src]["M1"][j] * cc[j]
                elif m == "M2":
                    Ym, sd = Yc[:, j], cal[src]["M2"][j] * ce[j]
                elif m == "M3":
                    Ym, sd = Ye[:, j], cal[src]["M3"][j] * ec[j]
                else:
                    Ym, sd = Ye[:, j], cal[src]["M4"][j] * ee[j]
                lo, hi, med = DQ.intervals(Ym, sd)
                row["scores"][m][c] = DQ.scores(y, lo, hi, med)
        out["pairs"].append(row)
        print(f"{src} -> {tgt} x{row['amp_ratio']:.1f}{' WRONG' if row['wrong_hypothesis'] else ''}", flush=True)
        for m, sc in row["scores"].items():
            print("   %s cov %s  width %s  iscore %s  nrmse %s" % (m, *[" ".join("%.2f" % sc[c][k] for c in CH) for k in ("cov", "width", "iscore", "nrmse")]), flush=True)
    json.dump(out, open(f"results/item13_calibrated_{VARIANT}{SUF}.json", "w"), indent=1)
    print("time %.0f s" % (time.time() - t0))
