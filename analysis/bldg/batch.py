"""Vectorised (batch-over-parameter-samples) simulators used by the Bayesian analyses.

linear_batch   exact ZOH simulation of the linear shear model for B parameter sets at once
NonlinearModel RK4 simulation with Maxwell-type oil dampers (optionally power-law dashpot and
               lost-motion gap), stroke-end contact and rupture, for B samples at once
"""
from __future__ import annotations
import numpy as np
from scipy import linalg


def chain_batch(v: np.ndarray) -> np.ndarray:
    """(B,n) story coefficients -> (B,n,n) shear chain matrices."""
    B, n = v.shape
    A = np.zeros((B, n, n))
    idx = np.arange(n)
    A[:, idx, idx] += v
    A[:, idx[:-1], idx[:-1]] += v[:, 1:]
    A[:, idx[:-1], idx[1:]] -= v[:, 1:]
    A[:, idx[1:], idx[:-1]] -= v[:, 1:]
    return A


def frame_damping(m, k, zeta):
    """Stiffness-proportional frame damping c_i = 2 zeta k_i / w1 (w1 of the bare frame)."""
    Kf = chain_batch(k)
    s = 1 / np.sqrt(m)
    w1 = np.sqrt(np.linalg.eigvalsh(Kf * s[None, :, None] * s[None, None, :])[:, 0])
    return 2 * zeta[:, None] * k / w1[:, None]


def state_matrices(m, k, c):
    """m (n,), k,c (B,n) total story coefficients -> A (B,2n,2n)."""
    B, n = k.shape
    K, C = chain_batch(k), chain_batch(c)
    Mi = 1 / m
    A = np.zeros((B, 2 * n, 2 * n))
    A[:, :n, n:] = np.eye(n)
    A[:, n:, :n] = -Mi[None, :, None] * K
    A[:, n:, n:] = -Mi[None, :, None] * C
    return A


def linear_batch(m, k, c, ag, dt, out_rows):
    """Simulate B linear models. out_rows: list of ('acc', dof) | ('drift', story) | ('disp', dof).
    Returns (B, len(out_rows), N). Absolute accelerations; drifts relative between floors."""
    B, n = k.shape
    A = state_matrices(m, k, c)
    Ad = linalg.expm(A * dt)
    b = np.concatenate([np.zeros(n), -np.ones(n)])
    Bd = np.linalg.solve(A, np.einsum("bij,j->bi", Ad - np.eye(2 * n)[None], b)[..., None])[..., 0]
    # output matrix (B, p, 2n)
    p = len(out_rows)
    Cm = np.zeros((B, p, 2 * n))
    for r, (kind, i) in enumerate(out_rows):
        if kind == "acc":
            Cm[:, r, :] = A[:, n + i, :]
        elif kind == "drift":
            Cm[:, r, i] = 1.0
            if i > 0:
                Cm[:, r, i - 1] = -1.0
        elif kind == "disp":
            Cm[:, r, i] = 1.0
    N = len(ag)
    x = np.zeros((B, 2 * n))
    X = np.empty((N, B, 2 * n))
    AdT = np.transpose(Ad, (0, 2, 1))
    for t in range(N):
        X[t] = x
        x = np.einsum("bi,bij->bj", x, AdT) + Bd * ag[t]
    return np.einsum("bpi,tbi->bpt", Cm, X)


# ------------------------------------------------------------------ nonlinear damper model
class NonlinearModel:
    """Shear model with frame (k, c_f per story) and n_d Maxwell oil dampers per story.
    Damper (per device):  dF/dt = kb * (v_story - v_p),  v_p = sign(F) (|F|/cd)^(1/alpha)
    Piston stroke x_p = integral of v_p. When |x_p| reaches `stroke` the piston is in contact with
    the abutment: v_p is set to 0 (device acts as spring kb in series), so force grows. If |F|
    exceeds F_rup the device ruptures permanently (F = 0). Lost motion (gap g): the brace is
    connected through a backlash element; v_story is replaced by the backlash output velocity.
    All arrays are batched: (B, n)."""

    def __init__(self, m, k, cf, cd, kb, alpha, gap, nd, stroke, f_rup, xp0=None, kct=None):
        self.m = m
        self.k, self.cf = k, cf
        self.cd, self.kb, self.alpha, self.gap = cd, kb, alpha, gap
        self.nd, self.stroke, self.f_rup = nd, stroke, f_rup
        self.xp0 = np.zeros_like(k) if xp0 is None else xp0
        self.kct = kb if kct is None else kct   # stiffness while the piston bears on the abutment

    def run(self, ag, dt, sub=1, record_every=1, k_t=None):
        """RK4 with `sub` substeps per input sample. Returns dict of histories (subsampled).
        k_t: optional frame-stiffness factor per input sample, shape (N,) or (N, B); default constant."""
        k0 = self.k
        B, n = self.k.shape
        x = np.zeros((B, n)); v = np.zeros((B, n)); F = np.zeros((B, n)); xp = self.xp0.copy()
        ub = np.zeros((B, n))     # backlash output (connected deformation)
        alive = np.ones((B, n), bool)
        t_rup = np.full((B, n), np.nan)
        h = dt / sub
        N = len(ag)
        nrec = (N + record_every - 1) // record_every
        rec = {k_: np.zeros((nrec, B, n)) for k_ in ("drift", "F", "xp", "acc")} if record_every <= N else {}
        t_contact = np.full((B, n), np.nan)
        peak = {"drift": np.zeros((B, n)), "F": np.zeros((B, n)), "xp": np.zeros((B, n)), "acc": np.zeros((B, n))}
        inv_a = 1.0 / self.alpha
        Mi = 1.0 / self.m

        def deriv(x, v, F, xp, a_g):
            d = np.diff(np.concatenate([np.zeros((B, 1)), x], 1), axis=1)
            dv = np.diff(np.concatenate([np.zeros((B, 1)), v], 1), axis=1)
            fs = self.k * d + self.cf * dv + self.nd * F * alive       # story shear
            # nodal force: story i acts +fs_i on DOF i-1, -fs_i on DOF i
            fn = -fs.copy()
            fn[:, :-1] += fs[:, 1:]
            acc = Mi * fn - a_g
            vp = np.sign(F) * (np.abs(F) / self.cd) ** inv_a
            contact = (np.abs(xp) >= self.stroke) & (np.sign(vp) == np.sign(xp))
            vp = np.where(contact, 0.0, vp)
            engaged = np.abs(d - ub) >= self.gap / 2
            vin = np.where(engaged, dv, 0.0)
            dF = np.where(contact, self.kct * vin, self.kb * (vin - vp)) * alive
            return v, acc, dF, vp, fs, acc + a_g

        for i in range(N - 1):
            if k_t is not None:
                kf = k_t[i]
                self.k = k0 * (kf[:, None] if np.ndim(kf) else kf)
            a0, a1 = ag[i], ag[i + 1]
            for s in range(sub):
                f0 = a0 + (a1 - a0) * s / sub
                fm = a0 + (a1 - a0) * (s + 0.5) / sub
                f1 = a0 + (a1 - a0) * (s + 1) / sub
                k1 = deriv(x, v, F, xp, f0)
                k2 = deriv(x + h / 2 * k1[0], v + h / 2 * k1[1], F + h / 2 * k1[2], xp + h / 2 * k1[3], fm)
                k3 = deriv(x + h / 2 * k2[0], v + h / 2 * k2[1], F + h / 2 * k2[2], xp + h / 2 * k2[3], fm)
                k4 = deriv(x + h * k3[0], v + h * k3[1], F + h * k3[2], xp + h * k3[3], f1)
                x = x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
                v = v + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
                F = F + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
                xp = xp + h / 6 * (k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3])
                xp = np.clip(xp, -self.stroke, self.stroke)
                d = np.diff(np.concatenate([np.zeros((B, 1)), x], 1), axis=1)
                ub = np.clip(ub, d - self.gap / 2, d + self.gap / 2)
                newly = alive & (np.abs(F) > self.f_rup)
                if newly.any():
                    t_rup[newly] = (i + (s + 1) / sub) * dt
                    alive &= ~newly
                    F = np.where(alive, F, 0.0)
            d = np.diff(np.concatenate([np.zeros((B, 1)), x], 1), axis=1)
            a_abs = k4[5]
            for key, val in (("drift", d), ("F", F), ("xp", xp), ("acc", a_abs)):
                np.maximum(peak[key], np.abs(val), out=peak[key])
            hit = np.isnan(t_contact) & (np.abs(xp) >= self.stroke - 1e-12)
            if hit.any():
                t_contact[hit] = (i + 1) * dt
            if rec and (i + 1) % record_every == 0:
                j = (i + 1) // record_every
                if j < nrec:
                    rec["drift"][j], rec["F"][j], rec["xp"][j], rec["acc"][j] = d, F, xp, a_abs
        self.k = k0
        return {"rec": rec, "peak": peak, "t_rup": t_rup, "t_contact": t_contact, "alive": alive, "dt_rec": dt * record_every}
