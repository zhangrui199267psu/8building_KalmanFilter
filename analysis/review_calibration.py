"""Review point 8: (i) simpler alternatives to the embedded-variability construction M3,
(ii) per-pair scores on the full record and on its strong-motion part,
(iii) full leave-one-event-out for the pair 2010-06-13 -> 2011-03-09: the baseline frame shape is
     re-identified without the target (2010-06-13 output-error fit) and the source TMCMC is rerun with it.
    python review_calibration.py -> results/review_calibration.json"""
import sys, json, time
sys.argv = [sys.argv[0], "v2"]
import numpy as np
import item13_calibrated as I
from bldg.modelsel import Problem, run_class, prep
from bldg import discrepancy as DQ

B = I.B
K_2010 = np.array(I.R["ident"]["2010-06-13"]["k_story"])
MODES = ("M0", "M1", "M3", "A1", "A2", "A3")


def offsets(mode, H, names, src, a8, nseg, new_event, rng, xr):
    if mode == "M3":
        return I.embedded_offsets(H, names, src, a8, nseg, new_event, rng, xr)
    H = H[rng.integers(len(H), size=B)]
    col = {n: i for i, n in enumerate(names)}
    tau = H[:, col["tau"]]; sig = H[:, col["sig"]]; u_src = H[:, col[f"u_{src}"]]
    if mode == "A1":       # constant random perturbation, same spread as event + window scatter, no amplitude law
        return (np.sqrt(tau ** 2 + sig ** 2) * rng.standard_normal(B))[:, None] * np.ones((1, nseg))
    if mode == "A2":       # event-level variability only
        return ((tau * rng.standard_normal(B) - u_src) if new_event else np.zeros(B))[:, None] * np.ones((1, nseg))
    if mode == "A3":       # amplitude law only
        b = H[:, col["b_post" if I.POST(src) else "b_pre"]]
        xs = np.clip(DQ.source_amplitude(prep(I.EV[src].a8)), *xr)
        xw = np.clip(DQ.seg_amplitude(a8, nseg), *xr)
        return b[:, None] * (xw[None] - xs)
    raise ValueError(mode)


def loo_samples(src, kref, seed=0):
    """TMCMC of the best class of `src` with the frame shape kref."""
    d1 = I.K1[I.REF1F[src]]; d7 = I.K7[src]
    P = Problem(I.EV[src], kref, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    pilot = run_class(P, "C4 eta, sk", n=300, seed=1)
    pp = pilot["post"]
    P.calibrate_neff(pp["eta"]["mean"], pp["sk"]["mean"], pp["sk"]["mean"], pp["z"]["mean"])
    r = run_class(P, I.BEST[src], n=500, seed=2)
    return r["samples"], r["names"], r["logZ"]


def draw(src, rng, override=None):
    if override is None:
        return I.source_samples(src, rng)
    S, names = override
    S = S[rng.integers(len(S), size=B)]
    p = dict(zip(names, S.T)); cls = I.BEST[src]
    eta = p["eta"] if "eta" in p else np.full(B, 0.0 if "eta=0" in cls else 1.0)
    sk = np.exp(p.get("sk", np.zeros(B)))
    return eta, (np.exp(p["sL"]) if "sL" in p else sk), (np.exp(p["sU"]) if "sU" in p else sk), np.exp(p["z"])


def predict(src, tgt, kref, override, seed):
    rng = np.random.default_rng(seed)
    d1 = I.K1[I.REF1F[src]]; d7 = I.K7[src]
    P = Problem(I.EV[tgt], kref, d1["kd"], d1["cd"], d7["kd"], d7["cd"])
    eta, sL, sU, z = draw(src, rng, override)
    nseg = DQ.nseg_of(P)
    Y0 = DQ.simulate_tv(P, eta, sL, sU, z, np.zeros((B, nseg)))
    H, names, xr = I.hier_without(tgt if tgt != src else "__none__", seed)
    Ys = {"M0": Y0, "M1": Y0}
    for m in ("M3", "A1", "A2", "A3"):
        r2 = np.random.default_rng(seed + 7)
        D = offsets(m, H, names, src, np.median(Y0[:, 1], 0), nseg, tgt != src, r2, xr)
        Y1 = DQ.simulate_tv(P, eta, sL, sU, z, D)
        D = offsets(m, H, names, src, np.median(Y1[:, 1], 0), nseg, tgt != src, r2, xr)
        Ys[m] = DQ.simulate_tv(P, eta, sL, sU, z, D)
    return P, {m: Y[:, :, P.i0:] for m, Y in Ys.items()}


def strong_mask(y8):
    env = DQ.envelope(y8)
    return env > 0.3 * env.max()


def run_pair(src, tgt, kref=None, override=None):
    kref = I.K_REF if kref is None else kref
    Ps, Ys = predict(src, src, kref, override, seed=1)
    cal, selfn = {}, []
    for j in range(3):
        y = Ps.y[j]; med = np.median(Ys["M0"][:, j], 0)
        selfn.append(float(np.sqrt(np.mean((y - med) ** 2) / np.mean(y ** 2))))
    for m in MODES[1:]:
        cal[m] = []
        for j in range(3):
            c, _ = I.base_sds(Ys[m]); cal[m].append(DQ.calibrate_scale(Ps.y[j], Ys[m][:, j], c[j]))
    P, Y = predict(src, tgt, kref, override, seed=2)
    st = strong_mask(P.y[1])
    row = {"source": src, "target": tgt, "wrong_hypothesis": I.POST(src) != I.POST(tgt), "strong_frac": float(st.mean()),
           "scores": {}, "scores_strong": {}, "cal": cal}
    for m in MODES:
        c, _ = I.base_sds(Y[m])
        row["scores"][m], row["scores_strong"][m] = {}, {}
        for j, ch in enumerate(I.CH):
            sd = (selfn[j] if m == "M0" else cal[m][j]) * c[j]
            lo, hi, med = DQ.intervals(Y[m][:, j], sd)
            y = P.y[j]
            row["scores"][m][ch] = DQ.scores(y, lo, hi, med)
            row["scores_strong"][m][ch] = DQ.scores(y[st], lo[st], hi[st], med[st])
    return row


if __name__ == "__main__":
    t0 = time.time()
    out = {"pairs": []}
    for src, tgt in I.PAIRS:
        row = run_pair(src, tgt); out["pairs"].append(row)
        print(src, "->", tgt, {m: round(np.mean([row["scores"][m][c]["cov"] for c in I.CH]), 2) for m in MODES},
              "strong", {m: round(np.mean([row["scores_strong"][m][c]["cov"] for c in I.CH]), 2) for m in MODES}, "%.0f s" % (time.time() - t0), flush=True)
    S, names, lz = loo_samples("2010-06-13", K_2010)
    row = run_pair("2010-06-13", "2011-03-09", kref=K_2010, override=(S, names))
    row["logZ_source"] = lz; out["loo_shape"] = row
    print("LOO shape 2010 -> 0309", {m: round(np.mean([row["scores"][m][c]["cov"] for c in I.CH]), 2) for m in MODES},
          {m: round(np.mean([row["scores"][m][c]["nrmse"] for c in I.CH]), 3) for m in MODES}, flush=True)
    json.dump(out, open("results/review_calibration.json", "w"), indent=1)
    print("time %.0f s" % (time.time() - t0))
