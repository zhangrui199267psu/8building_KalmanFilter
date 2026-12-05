"""Item 2: amplitude-dependent, hierarchical Bayesian model of the effective frame stiffness.

Step 1 (window level): each record is split into 20-s windows (10-s step) of strong motion.
In each window the frame-stiffness factor s_k (relative to the 2011-03-09 baseline shape) is
estimated on a grid; the unknown initial state of the window is eliminated by linear least squares
(variable projection), so no burn-in is needed. The 1F dampers are included for pre-event records
(own measured Kelvin law) and removed for post-event records (Stage-3 result). The frame damping
ratio is marginalised over a small grid.

Step 2 (hierarchy):  y_w = log s_k,w  (with window-level posterior sd s_w)
    y_w = a + b (log A_w - log A_ref) + g * post_e + u_e + e_w,   u_e ~ N(0, tau^2), e_w ~ N(0, s_w^2 + sig^2)
A_w = RMS of the 8F acceleration in the window. g is the post-earthquake stiffness shift at equal
amplitude. Sampled with a random-walk Metropolis-within-Gibbs scheme."""
from __future__ import annotations
import numpy as np
from scipy import linalg
from .batch import state_matrices, frame_damping
from .bayes import integrated_autocorr_time
from .modelsel import prep, FSd
from .io import MASS

SK_GRID = np.exp(np.linspace(np.log(0.55), np.log(1.3), 121))
Z_GRID = np.array([0.003, 0.006, 0.012])


def window_estimates(ev, k_ref, kd, cd, win=20.0, step=10.0, rel_thr=0.3):
    """kd, cd: (7,) total damper coefficients per story (devices x per-device). Returns list of dicts."""
    y_all = np.vstack([prep(ev.a4), prep(ev.a8), prep(ev.u7)])
    ag = prep(ev.a0)
    L, S = int(win * FSd), int(step * FSd)
    starts = list(range(int(2 * FSd), y_all.shape[1] - L, S))
    rms8 = np.array([np.sqrt(np.mean(y_all[1, s:s + L] ** 2)) for s in starts])
    keep = [s for s, r in zip(starts, rms8) if r >= rel_thr * rms8.max()]
    # models on the (sk, z) grid
    G = [(sk, z) for sk in SK_GRID for z in Z_GRID]
    k = np.array([k_ref * sk for sk, _ in G])
    zz = np.array([z for _, z in G])
    cf = frame_damping(MASS, k, zz)
    A = state_matrices(MASS, k + kd[None], cf + cd[None])
    n = 7
    Ad = linalg.expm(A * (1 / FSd))
    b = np.r_[np.zeros(n), -np.ones(n)]
    Bd = np.linalg.solve(A, np.einsum("bij,j->bi", Ad - np.eye(2 * n)[None], b)[..., None])[..., 0]
    Cm = np.zeros((len(G), 3, 2 * n))
    Cm[:, 0] = A[:, n + 1]; Cm[:, 1] = A[:, n + 5]; Cm[:, 2, 6] = 1; Cm[:, 2, 5] = -1
    # free-response basis Phi[t] = Cm Ad^t  (B,3,2n), same for every window
    Phi = np.zeros((L, len(G), 3, 2 * n))
    P = np.tile(np.eye(2 * n), (len(G), 1, 1))
    for t in range(L):
        Phi[t] = np.einsum("bpi,bij->bpj", Cm, P)
        P = np.einsum("bij,bjk->bik", Ad, P)
    out = []
    for s in keep:
        y = y_all[:, s:s + L]
        w = 1 / np.sqrt(np.mean(y ** 2, axis=1))
        # forced response with zero initial state
        x = np.zeros((len(G), 2 * n)); Yf = np.zeros((len(G), 3, L))
        for t in range(L):
            Yf[:, :, t] = np.einsum("bpi,bi->bp", Cm, x)
            x = np.einsum("bij,bj->bi", Ad, x) + Bd * ag[s + t]
        # variable projection: min_x0 || W (y - Yf - Phi x0) ||
        Pm = np.transpose(Phi, (1, 2, 0, 3)) * w[None, :, None, None]          # (B,3,L,2n)
        Pm = Pm.reshape(len(G), 3 * L, 2 * n)
        r0 = ((y[None] - Yf) * w[None, :, None]).reshape(len(G), 3 * L)
        sol = np.array([np.linalg.lstsq(Pm[i], r0[i], rcond=None)[0] for i in range(len(G))])
        res = (r0 - np.einsum("bij,bj->bi", Pm, sol)).reshape(len(G), 3, L)
        sse = np.sum(res ** 2, axis=2)                                           # (B,3) weighted
        ibest = np.argmin(sse.sum(1))
        taus = np.array([integrated_autocorr_time(res[ibest, j]) for j in range(3)])
        neff = L / taus
        ll = np.sum(-0.5 * neff[None] * np.log(sse / L), axis=1).reshape(len(SK_GRID), len(Z_GRID))
        lls = np.logaddexp.reduce(ll, axis=1)                                    # marginalise z
        p = np.exp(lls - lls.max()); p /= p.sum()
        lg = np.log(SK_GRID)
        mu = p @ lg; sd = np.sqrt(p @ (lg - mu) ** 2)
        fit = 1 - sse[ibest] / np.sum((y * w[:, None]) ** 2, axis=1)
        out.append({"t0": s / FSd, "A8_rms": float(np.sqrt(np.mean(y[1] ** 2))), "log_sk": float(mu),
                    "log_sk_sd": float(max(sd, 1e-3)), "sk_map": float(SK_GRID[np.argmax(lls)]),
                    "fit_r2": fit.tolist(), "neff": neff.tolist()})
    return out


def hierarchical(y, s, x, post, event, n_iter=40000, seed=0, tau_scale=0.1, sig_scale=0.1):
    """Metropolis-within-Gibbs for y_i ~ N(a + b x_i + g post_i + u_e(i), s_i^2 + sig^2), u_e ~ N(0,tau^2).
    Half-normal priors on tau, sig; flat priors on a, b, g."""
    rng = np.random.default_rng(seed)
    ev_ids, e_idx = np.unique(event, return_inverse=True)
    E = len(ev_ids)
    X = np.c_[np.ones_like(x), x, post]
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    u = np.zeros(E); tau, sig = 0.05, 0.02
    keep = []
    for it in range(n_iter):
        v = s ** 2 + sig ** 2
        # beta | rest (conjugate, flat prior)
        W = 1 / v
        r = y - u[e_idx]
        Sinv = (X.T * W) @ X
        S = np.linalg.inv(Sinv)
        m = S @ ((X.T * W) @ r)
        beta = rng.multivariate_normal(m, S)
        # u_e | rest
        r = y - X @ beta
        for e in range(E):
            sel = e_idx == e
            prec = np.sum(1 / v[sel]) + 1 / tau ** 2
            mean = np.sum(r[sel] / v[sel]) / prec
            u[e] = mean + rng.standard_normal() / np.sqrt(prec)
        # tau, sig | rest: random-walk Metropolis on log scale with half-normal priors
        def lp_tau(t):
            return -E * np.log(t) - np.sum(u ** 2) / (2 * t ** 2) - t ** 2 / (2 * tau_scale ** 2) + np.log(t)

        def lp_sig(sg):
            vv = s ** 2 + sg ** 2
            rr = y - X @ beta - u[e_idx]
            return -0.5 * np.sum(np.log(vv) + rr ** 2 / vv) - sg ** 2 / (2 * sig_scale ** 2) + np.log(sg)
        tp = tau * np.exp(0.3 * rng.standard_normal())
        if np.log(rng.random()) < lp_tau(tp) - lp_tau(tau):
            tau = tp
        sp = sig * np.exp(0.3 * rng.standard_normal())
        if np.log(rng.random()) < lp_sig(sp) - lp_sig(sig):
            sig = sp
        if it >= n_iter // 4 and it % 10 == 0:
            keep.append(np.r_[beta, tau, sig, u])
    K = np.array(keep)
    return {"samples": K, "names": ["a", "b", "g", "tau", "sig"] + [f"u_{e}" for e in ev_ids]}


def hierarchical_status(y, s, x, post, event, n_iter=20000, seed=0, tau_scale=0.1, sig_scale=0.1, b_prior_sd=0.05):
    """As `hierarchical`, with status-specific amplitude slopes:
        y_i ~ N(a + b_pre x_i (1 - post_i) + g post_i + b_post x_i post_i + u_e(i), s_i^2 + sig^2)
    Gaussian priors N(0, b_prior_sd^2) on b_pre and b_post (weakly informative, keeps a slope estimated from a
    single record honestly uncertain); flat priors on a, g; half-normal priors on tau, sig."""
    rng = np.random.default_rng(seed)
    ev_ids, e_idx = np.unique(event, return_inverse=True)
    E = len(ev_ids)
    X = np.c_[np.ones_like(x), x * (1 - post), post, x * post]
    prior_prec = np.diag([0.0, 1 / b_prior_sd ** 2, 0.0, 1 / b_prior_sd ** 2])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    u = np.zeros(E); tau, sig = 0.05, 0.02
    keep = []
    for it in range(n_iter):
        v = s ** 2 + sig ** 2
        W = 1 / v
        r = y - u[e_idx]
        S = np.linalg.inv((X.T * W) @ X + prior_prec)
        beta = rng.multivariate_normal(S @ ((X.T * W) @ r), S)
        r = y - X @ beta
        for e in range(E):
            sel = e_idx == e
            prec = np.sum(1 / v[sel]) + 1 / tau ** 2
            u[e] = np.sum(r[sel] / v[sel]) / prec + rng.standard_normal() / np.sqrt(prec)

        def lp_tau(t):
            return -E * np.log(t) - np.sum(u ** 2) / (2 * t ** 2) - t ** 2 / (2 * tau_scale ** 2) + np.log(t)

        def lp_sig(sg):
            vv = s ** 2 + sg ** 2
            rr = y - X @ beta - u[e_idx]
            return -0.5 * np.sum(np.log(vv) + rr ** 2 / vv) - sg ** 2 / (2 * sig_scale ** 2) + np.log(sg)
        tp = tau * np.exp(0.3 * rng.standard_normal())
        if np.log(rng.random()) < lp_tau(tp) - lp_tau(tau):
            tau = tp
        sp = sig * np.exp(0.3 * rng.standard_normal())
        if np.log(rng.random()) < lp_sig(sp) - lp_sig(sig):
            sig = sp
        if it >= n_iter // 4 and it % 10 == 0:
            keep.append(np.r_[beta, tau, sig, u])
    K = np.array(keep)
    return {"samples": K, "names": ["a", "b_pre", "g", "b_post", "tau", "sig"] + [f"u_{e}" for e in ev_ids],
            "x_range": (float(x.min()), float(x.max()))}
