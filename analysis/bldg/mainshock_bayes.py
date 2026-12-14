"""Item 4: posterior-predictive reconstruction of the 2011-03-11 mainshock with the selected damper
law (standard linear solid = parallel spring ke + Maxwell(c, kb)), stroke-end contact and rupture,
conditioned on the observed damage (1F dampers ruptured; upper dampers not ruptured)."""
from __future__ import annotations
import numpy as np
from .batch import NonlinearModel, frame_damping
from .bayes import UniformPrior, tmcmc, integrated_autocorr_time
from .modelsel import prep, FSd
from .io import MASS
from .ident import GROUPS

ALLOW = np.array([0.024] + [0.013] * 6)       # allowable piston travel incl. cushion [m]


def build(theta, sls1, slsU, nd=4, stroke=None, f_rup=None, xp0=None, kct=None):
    """theta: (B, 6) = log k-groups (5) + log zeta. sls*: dict(c, kb, ke) or arrays (B,)."""
    B = theta.shape[0]
    k = np.zeros((B, 7))
    for j, g in enumerate(GROUPS):
        k[:, g] = np.exp(theta[:, [j]])
    z = np.exp(theta[:, 5])
    cf = frame_damping(MASS, k, z)
    def col(d, key):
        return np.broadcast_to(np.asarray(d[key], float).reshape(-1, 1) if np.ndim(d[key]) else np.full((B, 1), d[key]), (B, 1))
    c = np.hstack([col(sls1, "c"), np.repeat(col(slsU, "c"), 6, 1)])
    kb = np.hstack([col(sls1, "kb"), np.repeat(col(slsU, "kb"), 6, 1)])
    ke = np.hstack([col(sls1, "ke"), np.repeat(col(slsU, "ke"), 6, 1)])
    stroke = np.full((B, 7), 1e3) if stroke is None else stroke
    f_rup = np.full((B, 7), 1e12) if f_rup is None else f_rup
    return NonlinearModel(MASS, k + nd * ke, cf, c, kb, np.ones((B, 7)), np.zeros((B, 7)),
                          np.full((B, 7), float(nd)), stroke, f_rup, xp0, kct)


class Baseline:
    """TMCMC identification of the frame with the SLS dampers on the 2011-03-09 record."""

    def __init__(self, ev, sls1, slsU, skip=2.0):
        self.i0 = int(skip * FSd)
        self.y = np.vstack([prep(getattr(ev, c))[self.i0:] for c in ("a4", "a8", "u1", "u7")])
        self.ag = prep(ev.a0)
        self.sls1, self.slsU = sls1, slsU
        self.n_obs = self.y.shape[1]
        self.n_eff = np.full(4, 2 * 10.0 * self.n_obs / FSd)

    def predict(self, theta):
        out = build(theta, self.sls1, self.slsU).run(self.ag, 1 / FSd, sub=2)
        r = out["rec"]
        Y = np.stack([r["acc"][:, :, 1].T, r["acc"][:, :, 5].T, r["drift"][:, :, 0].T, r["drift"][:, :, 6].T], 1)
        return Y[:, :, self.i0:]

    def loglik(self, theta):
        Y = self.predict(theta)
        sse = np.sum((Y - self.y[None]) ** 2, axis=2)
        ll = np.sum(-0.5 * self.n_eff[None] * np.log(sse / self.n_obs), axis=1)
        return np.where(np.isfinite(ll), ll, -np.inf)

    def calibrate(self, theta):
        Y = self.predict(theta[None])[0]
        taus = np.array([integrated_autocorr_time(self.y[j] - Y[j]) for j in range(4)])
        self.n_eff = self.n_obs / taus
        return taus


def prior_baseline():
    lo = [np.log(3e7)] * 5 + [np.log(0.001)]
    hi = [np.log(6e8)] * 5 + [np.log(0.05)]
    return UniformPrior(["k1", "k2", "k34", "k56", "k7", "z"], lo, hi)
