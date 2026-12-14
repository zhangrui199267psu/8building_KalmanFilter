"""Stage 2: reconstruction of the 2011-03-11 mainshock demand with uncertainty propagation."""
from __future__ import annotations
from dataclasses import replace
import numpy as np
from .model import Building, simulate, simulate_progressive, drifts, damper_forces

STROKE = np.array([0.024] + [0.013] * 6)       # allowable damper deformation [m] (Table 1)
F_CAP = np.array([200e3] + [100e3] * 6)        # nominal force capacity per device [N]


def peaks(b: Building, u, v, a):
    d = np.abs(drifts(u)).max(1)
    f = np.abs(damper_forces(b, u, v)).max(1)
    return {"drift": d, "force": f, "acc": np.abs(a).max(1), "disp": np.abs(u).max(1)}


def first_exceed(b, u, v, dt):
    d = np.abs(drifts(u)); f = np.abs(damper_forces(b, u, v))
    out = []
    for s in range(len(b.m)):
        iu = np.nonzero(d[s] > STROKE[s])[0]; i_f = np.nonzero(f[s] > F_CAP[s])[0]
        out.append((iu[0] * dt if len(iu) else np.nan, i_f[0] * dt if len(i_f) else np.nan))
    return np.array(out)


def monte_carlo(b_mean: Building, theta_mean, cov_log, apply, ag, dt, damper_samples, n=300, seed=1):
    """Propagate identification uncertainty (log-normal parameters, covariance from the
    output-error fit) and damper-parameter variability (list of (cd, kd) per device type)
    through the linear mainshock simulation."""
    rng = np.random.default_rng(seed)
    L = np.linalg.cholesky(cov_log + 1e-12 * np.eye(len(theta_mean)))
    res = {"drift": [], "force": [], "acc": []}
    for _ in range(n):
        th = theta_mean + L @ rng.standard_normal(len(theta_mean))
        b = apply(th)
        (cd1, kd1), (cd7, kd7) = damper_samples[rng.integers(len(damper_samples))]
        b = replace(b, cd=np.r_[cd1, [cd7] * 6], kd=np.r_[kd1, [kd7] * 6])
        u, v, a = simulate(b, ag, dt)
        p = peaks(b, u, v, a)
        for k in res:
            res[k].append(p[k])
    return {k: np.array(v) for k, v in res.items()}
