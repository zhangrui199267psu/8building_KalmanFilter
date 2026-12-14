"""Review checks (points 3-5) on the posterior-predictive mainshock reconstruction (item 4).

Each variant draws N samples of the frame (2011-03-09 TMCMC posterior), the damper law, the rupture
capacities and the contact multiplier, runs the mainshock without stroke limit ("free": demand) and
with stroke-end contact and rupture ("cr"), and conditions on the observed damage (1F ruptured, no
upper-story rupture).  Variants:
  base          as in the manuscript (SLS law interpolated between the 2010 and 2011-03-09 states)
  law_0309      SLS law fixed at its 2011-03-09 parameters
  law_2010      SLS law fixed at its 2010-06-13 parameters
  law_MP        nonlinear Maxwell law (power-law dashpot) identified on 2011-03-09
  law_orifice   quadratic dashpot (F ~ v^2), equal to the 2011-03-09 law at the foreshock peak velocity
  law_relief    square-root dashpot (F ~ v^0.5), a relief-valve-like softening law, same calibration
  frame_tau     frame stiffness x exp(N(0, tau)), tau = posterior mean between-record spread of the hierarchical model
  frame_tau_hi  same with the upper 97.5% value of tau
  lin_ke        parallel spring k_e interpolated linearly between the two states (others log-linear)
  soft_before   frame stiffness reduced by 20% from the start of the record
  soft_during   frame stiffness reduced linearly from 100% to 80% between 40 s and 90 s
  prior_wide    capacities U(50, 1000) kN in all stories (one upper-story value)
  prior_story   capacities U(50, 1000) kN, independent in every upper story
  dt_sub4/8     time-step check: 4 or 8 RK4 substeps per 0.01 s sample (base uses 2), 600 samples
    python review_mainshock.py [N] -> results/review_mainshock.json (+ per-variant cache)"""
import json, os, sys, time
import numpy as np
from multiprocessing import Pool
from scipy import signal
from bldg.io import load_event, read_mainshock
from bldg.mainshock_bayes import build, ALLOW

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
O4 = json.load(open("results/item4_mainshock.json")); LAW = O4["laws"]
D3 = json.load(open("results/item3_damperlaw.json"))
S = np.load("results/item4_baseline.npz")["S"]
TAU = json.load(open("results/item2_hier.json"))["posterior"]["tau"]   # between-record spread (hierarchical model)
ag, dt = read_mainshock("EW")
ag = signal.sosfiltfilt(signal.butter(4, [0.1, 20], "band", fs=100, output="sos"), ag)
CACHE = "results/review_mainshock_cache"; os.makedirs(CACHE, exist_ok=True)

# foreshock peak piston velocities (calibration point for the orifice / relief laws)
e = load_event("2011-03-09")
V1 = float(np.abs(e.f1).max() / LAW["2011-03-09"]["1F"]["c"]); V8 = float(np.abs(e.f7).max() / LAW["2011-03-09"]["8F"]["c"])


def draw(name, n, seed):
    rng = np.random.default_rng(seed)
    th = S[rng.integers(len(S), size=n)].copy()
    lam = rng.random(n)
    if name == "law_0309": lam[:] = 1.0
    if name == "law_2010": lam[:] = 0.0
    li = lambda a, b: np.exp((1 - lam) * np.log(max(a, 1e3)) + lam * np.log(max(b, 1e3)))
    s1 = {k: li(LAW["2010-06-13"]["1F"][k], LAW["2011-03-09"]["1F"][k]) for k in ("c", "kb", "ke")}
    sU = {k: li(LAW["2010-06-13"]["8F"][k], LAW["2011-03-09"]["8F"][k]) for k in ("c", "kb", "ke")}
    if name == "lin_ke":                      # parallel spring interpolated linearly (no floor), others as in base
        s1["ke"] = (1 - lam) * LAW["2010-06-13"]["1F"]["ke"] + lam * LAW["2011-03-09"]["1F"]["ke"]
        sU["ke"] = (1 - lam) * LAW["2010-06-13"]["8F"]["ke"] + lam * LAW["2011-03-09"]["8F"]["ke"]
    alpha = np.ones((n, 7))
    if name == "law_MP":
        p1, p8 = D3["1F_MP"]["separate"]["params"][1], D3["8F_MP"]["separate"]["params"][1]
        s1 = {"c": np.full(n, p1["c"]), "kb": np.full(n, p1["kb"]), "ke": np.zeros(n)}
        sU = {"c": np.full(n, p8["c"]), "kb": np.full(n, p8["kb"]), "ke": np.zeros(n)}
        alpha[:, 0] = p1["a"]; alpha[:, 1:] = p8["a"]
    if name in ("law_orifice", "law_relief"):
        a = 2.0 if name == "law_orifice" else 0.5
        l1, l8 = LAW["2011-03-09"]["1F"], LAW["2011-03-09"]["8F"]
        # F = c_a |v|^a equal to the linear law c v at the foreshock peak piston velocity
        s1 = {"c": np.full(n, l1["c"] * V1 ** (1 - a)), "kb": np.full(n, l1["kb"]), "ke": np.full(n, l1["ke"])}
        sU = {"c": np.full(n, l8["c"] * V8 ** (1 - a)), "kb": np.full(n, l8["kb"]), "ke": np.full(n, l8["ke"])}
        alpha[:] = a
    tau = {"frame_tau": TAU["mean"], "frame_tau_hi": TAU["q975"]}.get(name)
    if tau:
        th[:, :5] += rng.normal(0, tau, n)[:, None]
    if name in ("prior_wide", "prior_story"):
        f1 = rng.uniform(50e3, 1000e3, n)
        fu = rng.uniform(50e3, 1000e3, (n, 6)) if name == "prior_story" else np.repeat(rng.uniform(50e3, 1000e3, n)[:, None], 6, 1)
    else:
        f1 = rng.uniform(200e3, 600e3, n); fu = np.repeat(rng.uniform(100e3, 400e3, n)[:, None], 6, 1)
    f_rup = np.c_[f1[:, None], fu]
    kctf = np.exp(rng.uniform(0, np.log(10), n))
    xp0 = np.zeros((n, 7)); xp0[:, 0] = -0.0022
    return th, s1, sU, alpha, f_rup, kctf, xp0, lam


def k_schedule(name):
    t = np.arange(len(ag)) * dt
    if name == "soft_before":
        return np.full(len(ag), 0.8)
    if name == "soft_during":
        return 1.0 - 0.2 * np.clip((t - 40.0) / 50.0, 0, 1)
    return None


def run(job):
    name, mode, n, seed, sub = job
    f = f"{CACHE}/{name}_{mode}_{n}_{sub}.npz"
    if os.path.exists(f):
        return job, dict(np.load(f))
    t0 = time.time()
    th, s1, sU, alpha, f_rup, kctf, xp0, lam = draw(name, n, seed)
    contact = mode == "cr"
    m = build(th, s1, sU, stroke=np.tile(ALLOW, (n, 1)) if contact else np.full((n, 7), 1e3),
              f_rup=f_rup if contact else np.full((n, 7), 1e12), xp0=xp0)
    m.alpha = alpha; m.kct = m.kb * kctf[:, None]
    o = m.run(ag, dt, sub=sub, record_every=10 ** 9, k_t=k_schedule(name))
    r = {"xp": o["peak"]["xp"], "drift": o["peak"]["drift"], "F": o["peak"]["F"], "t_rup": o["t_rup"],
         "t_contact": o["t_contact"], "alive": o["alive"], "f_rup": f_rup, "kctf": kctf, "lam": lam}
    np.savez(f, **r)
    print(f"{name:13s} {mode:4s} n={n} sub={sub} {time.time() - t0:5.0f} s", flush=True)
    return job, r


def summarize(free, cr):
    out = {}
    if free is not None:
        xp = free["xp"]
        out["xp1_mm"] = [float(1e3 * np.percentile(xp[:, 0], q)) for q in (5, 50, 95)]
        out["P_stroke_free"] = (xp >= ALLOW).mean(0).tolist()
        out["F1_kN"] = [float(np.percentile(free["F"][:, 0], q) / 1e3) for q in (5, 50, 95)]
        out["drift1_mm"] = [float(1e3 * np.percentile(free["drift"][:, 0], q)) for q in (5, 50, 95)]
    if cr is not None:
        rup = ~cr["alive"].astype(bool)
        ok = rup[:, 0] & ~rup[:, 1:].any(1)
        out.update({"n": int(len(ok)), "n_ok": int(ok.sum()), "P_consistent": float(ok.mean()),
                    "P_rup1": float(rup[:, 0].mean()), "P_rup_any_upper": float(rup[:, 1:].any(1).mean()),
                    "P_rup_story": rup.mean(0).tolist()})
        if ok.sum() >= 5:
            q = lambda x: [float(np.percentile(x, p)) for p in (5, 50, 95)] if len(x) else None
            out["t_rup1_s"] = q(cr["t_rup"][ok, 0])
            out["t_contact1_s"] = q(cr["t_contact"][ok, 0][~np.isnan(cr["t_contact"][ok, 0])])
            out["Frup1_kN"] = q(cr["f_rup"][ok, 0] / 1e3)
            out["FrupU_min_kN"] = q(cr["f_rup"][ok, 1:].min(1) / 1e3)
            out["kappa"] = q(cr["kctf"][ok]); out["kappa_prior"] = q(cr["kctf"])
            out["FrupU_prior_kN"] = q(cr["f_rup"][:, 1:].min(1) / 1e3)
            out["P_contact1"] = float((~np.isnan(cr["t_contact"][:, 0])).mean())
            out["Frup1_prior_kN"] = q(cr["f_rup"][:, 0] / 1e3)
    return out


if __name__ == "__main__":
    V = ["base", "law_0309", "law_2010", "law_MP", "law_orifice", "law_relief", "frame_tau", "frame_tau_hi",
         "soft_before", "soft_during", "lin_ke"]
    jobs = [(v, m, N, 11, 2) for v in V for m in ("free", "cr")]
    jobs += [("prior_wide", "cr", N, 11, 2), ("prior_story", "cr", N, 11, 2)]
    jobs += [("base", "cr", 600, 5, s) for s in (2, 4, 8)]
    with Pool(4) as pool:
        res = pool.map(run, jobs, chunksize=1)
    R = {(j[0], j[1], j[2], j[4]): r for j, r in res}
    out = {"N": N, "V_ref_1F": V1, "V_ref_8F": V8}
    for v in V:
        out[v] = summarize(R[(v, "free", N, 2)], R[(v, "cr", N, 2)])
    for v in ("prior_wide", "prior_story"):
        out[v] = summarize(None, R[(v, "cr", N, 2)])
    out["dt"] = {f"sub{s}": summarize(None, R[("base", "cr", 600, s)]) for s in (2, 4, 8)}
    b2, b8 = R[("base", "cr", 600, 2)], R[("base", "cr", 600, 8)]
    agree = (~b2["alive"].astype(bool)) == (~b8["alive"].astype(bool))
    both = (~b2["alive"].astype(bool))[:, 0] & (~b8["alive"].astype(bool))[:, 0]
    out["dt"]["rupture_agreement_sub2_vs_sub8"] = float(agree.all(1).mean())
    out["dt"]["max_abs_dt_rup1_s"] = float(np.nanmax(np.abs(b2["t_rup"][both, 0] - b8["t_rup"][both, 0]))) if both.any() else None
    out["dt"]["max_rel_dpeak_drift"] = float(np.max(np.abs(b2["drift"] / b8["drift"] - 1)))
    json.dump(out, open("results/review_mainshock.json", "w"), indent=1)
    for k, v in out.items():
        print(k, json.dumps(v)[:400])
