"""Stage 3: post-earthquake evaluation with the frame fixed to its pre-earthquake identification.
(1) model-comparison / efficiency-factor estimation for the 1F dampers;
(2) joint input-state Kalman filter that reconstructs the story-1 damper force as an unknown input."""
from __future__ import annotations
from dataclasses import replace
import numpy as np
from scipy import linalg
from .model import Building
from .io import FS


def akf_story_force(b_bare: Building, ev, channels=("a4", "a8", "u7"), q_p=1e10, r_rel=0.05, decim=2):
    """Augmented Kalman filter (Lourens et al. 2012) with a random-walk unknown force p acting
    in story 1 (between the base and DOF1, i.e. total force of the 1F dampers).
    b_bare: building WITHOUT the 1F dampers. Returns time history of p [N] (total, all devices)."""
    n = 7
    dt = decim / FS
    sl = slice(None, None, decim)
    y = np.vstack([getattr(ev, c)[sl] for c in channels])
    ag = ev.a0[sl]
    A = b_bare.state_matrix()
    M = np.diag(b_bare.m)
    Bp = np.zeros(2 * n); Bp[n] = -1 / M[0, 0]           # story-1 damper force resists DOF1 motion
    Bg = np.r_[np.zeros(n), -np.ones(n)]
    Ac = np.zeros((2 * n + 1, 2 * n + 1)); Ac[:2 * n, :2 * n] = A; Ac[:2 * n, -1] = Bp
    Ad = linalg.expm(Ac * dt)
    Bgd = (np.linalg.solve(A, (linalg.expm(A * dt) - np.eye(2 * n)) @ Bg))
    Bgd = np.r_[Bgd, 0.0]
    rows = {"a4": 1, "a8": 5}
    H = []
    for c in channels:
        h = np.zeros(2 * n + 1)
        if c in rows:
            h[:2 * n] = A[n + rows[c]]; h[-1] = Bp[n + rows[c]]
        elif c == "u7":
            h[6], h[5] = 1, -1
        elif c == "u1":
            h[0] = 1
        H.append(h)
    H = np.array(H)
    R = np.diag((r_rel * np.sqrt(np.mean(y ** 2, axis=1))) ** 2)
    Q = np.diag(np.r_[np.full(2 * n, 1e-14), q_p * dt])
    x = np.zeros(2 * n + 1); P = np.diag(np.r_[np.full(2 * n, 1e-8), 1e10])
    out = np.zeros(len(ag)); xs = np.zeros((len(ag), 2 * n + 1))
    for k in range(len(ag)):
        if k > 0:
            x = Ad @ x + Bgd * ag[k - 1]
            P = Ad @ P @ Ad.T + Q
        S = H @ P @ H.T + R
        K = P @ H.T @ np.linalg.inv(S)
        x = x + K @ (y[:, k] - H @ x)
        P = (np.eye(len(x)) - K @ H) @ P
        out[k] = x[-1]; xs[k] = x
    return {"t": np.arange(len(ag)) * dt, "p": out, "x": xs}
