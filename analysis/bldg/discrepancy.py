"""Calibrated blind prediction with embedded parameter variability and a heteroscedastic discrepancy.

Model for a target record e* predicted from a source record e (no target response data used):
    ln s_{L,U}(t) = ln s_{L,U}^(e) + b [x_w(t) - x_e] + g (post_{e*} - post_e) + (u_{e*} - u_e) + eps_w(t)
    y_j(t) = h_j(theta(t); a_g) + c_j * env_j(t) * xi_j(t),   xi ~ N(0, 1)
x_w = log RMS of the 8F acceleration in 20-s windows (taken from the predicted median response, iterated),
x_e = energy-weighted mean window amplitude of the source; (a, b, g, tau, sig, u_e) are drawn jointly from the
hierarchical posterior refitted without the target record; u_{e*} ~ N(0, tau^2) (new event), eps_w ~ N(0, sig^2)
for each 10-s segment. env_j is the local (2-s) RMS of the predicted median of channel j, and the discrepancy
scales c_j are calibrated on the source record (90 % coverage of its own predictive intervals)."""
from __future__ import annotations
import numpy as np
from scipy import linalg
from .batch import state_matrices, frame_damping
from .io import MASS
from .modelsel import FSd

SEG = 10.0      # s, segment length of the piecewise-constant stiffness


def simulate_tv(P, eta, sL, sU, z, dlog):
    """P: modelsel.Problem. eta, sL, sU, z: (B,) ; dlog: (B, nseg) log-stiffness offsets per segment.
    Returns (B, nch, N) for the full record (including the skipped part)."""
    B = len(eta); n = 7; N = len(P.ag); L = int(SEG * FSd)
    nseg = dlog.shape[1]
    x = np.zeros((B, 2 * n)); Y = np.zeros((B, len(P.rows), N))
    bvec = np.r_[np.zeros(n), -np.ones(n)]
    for s in range(nseg):
        a0, a1 = s * L, min((s + 1) * L, N)
        if a0 >= N:
            break
        f = np.exp(dlog[:, s])
        k = np.tile(P.k_ref, (B, 1)); k[:, :2] *= (sL * f)[:, None]; k[:, 2:] *= (sU * f)[:, None]
        cf = frame_damping(MASS, k, z)
        sc = np.ones((B, 7)); sc[:, 0] = eta
        A = state_matrices(MASS, k + sc * P.kd, cf + sc * P.cd)
        Ad = linalg.expm(A / FSd)
        Bd = np.linalg.solve(A, np.einsum("bij,j->bi", Ad - np.eye(2 * n)[None], bvec)[..., None])[..., 0]
        Cm = np.zeros((B, len(P.rows), 2 * n))
        for r, (kind, i) in enumerate(P.rows):
            if kind == "acc":
                Cm[:, r] = A[:, n + i]
            else:
                Cm[:, r, i] = 1.0
                if i > 0:
                    Cm[:, r, i - 1] = -1.0
        AdT = np.transpose(Ad, (0, 2, 1))
        for t in range(a0, a1):
            Y[:, :, t] = np.einsum("bpi,bi->bp", Cm, x)
            x = np.einsum("bi,bij->bj", x, AdT) + Bd * P.ag[t]
    return Y


def nseg_of(P):
    return int(np.ceil(len(P.ag) / (SEG * FSd)))


def seg_amplitude(a8, nseg, win=20.0):
    """log RMS of a8 in a 20-s window centred on each 10-s segment."""
    L = int(SEG * FSd); W = int(win * FSd); out = np.zeros(nseg)
    for s in range(nseg):
        c = int((s + 0.5) * L); lo, hi = max(0, c - W // 2), min(len(a8), c + W // 2)
        out[s] = np.log(max(np.sqrt(np.mean(a8[lo:hi] ** 2)), 1e-6))
    return out


def source_amplitude(a8, win=20.0, step=10.0, rel_thr=0.3):
    """energy-weighted mean log window amplitude, same windows as the hierarchical model."""
    W, S = int(win * FSd), int(step * FSd)
    starts = range(int(2 * FSd), len(a8) - W, S)
    r = np.array([np.sqrt(np.mean(a8[s:s + W] ** 2)) for s in starts])
    keep = r >= rel_thr * r.max()
    return float(np.sum(r[keep] ** 2 * np.log(r[keep])) / np.sum(r[keep] ** 2))


def envelope(y, win=2.0):
    n = max(1, int(win * FSd))
    return np.sqrt(np.convolve(y ** 2, np.ones(n) / n, "same"))


def intervals(Y, sd, alpha=0.1, seed=11):
    """Y: (B, N) model draws; sd: (N,) or (B, N) discrepancy sd. Returns lo, hi, median of the predictive."""
    rng = np.random.default_rng(seed)
    D = Y + sd * rng.standard_normal(Y.shape)
    return np.percentile(D, 100 * alpha / 2, 0), np.percentile(D, 100 * (1 - alpha / 2), 0), np.median(D, 0)


def scores(y, lo, hi, med, alpha=0.1):
    """coverage, normalised mean width, normalised interval score (Gneiting & Raftery 2007), median NRMSE."""
    rms = np.sqrt(np.mean(y ** 2))
    w = hi - lo
    isc = w + (2 / alpha) * (lo - y) * (y < lo) + (2 / alpha) * (y - hi) * (y > hi)
    return {"cov": float(np.mean((y >= lo) & (y <= hi))), "width": float(np.mean(w) / rms),
            "iscore": float(np.mean(isc) / rms), "nrmse": float(np.sqrt(np.mean((y - med) ** 2)) / rms)}


def calibrate_scale(y, Y, base_sd, target=0.9, seed=11):
    """scale c such that the predictive intervals (draws Y + c*base_sd*xi) cover `target` of y."""
    lo_c, hi_c = 1e-3, 50.0
    for _ in range(30):
        c = np.sqrt(lo_c * hi_c)
        l, h, _ = intervals(Y, c * base_sd, seed=seed)
        if np.mean((y >= l) & (y <= h)) < target:
            lo_c = c
        else:
            hi_c = c
    return float(hi_c)
