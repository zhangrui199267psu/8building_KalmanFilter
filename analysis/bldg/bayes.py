"""Transitional Markov chain Monte Carlo (Ching & Chen 2007) with log-evidence, for vectorised
log-likelihoods, plus helpers for the Gaussian likelihood with per-channel unknown error variance."""
from __future__ import annotations
import numpy as np


class UniformPrior:
    """Independent uniform priors on (possibly transformed) parameters."""

    def __init__(self, names, lo, hi):
        self.names, self.lo, self.hi = list(names), np.asarray(lo, float), np.asarray(hi, float)
        self.d = len(self.names)
        self.logp0 = -np.sum(np.log(self.hi - self.lo))

    def sample(self, n, rng):
        return self.lo + (self.hi - self.lo) * rng.random((n, self.d))

    def logpdf(self, th):
        inside = np.all((th >= self.lo) & (th <= self.hi), axis=1)
        return np.where(inside, self.logp0, -np.inf)


def tmcmc(prior: UniformPrior, loglik, n=600, seed=0, beta2=0.04, n_mcmc=3, max_stages=40, verbose=False):
    """loglik: callable (n, d) -> (n,). Returns samples (n,d), log-evidence, log-likelihoods, stages."""
    rng = np.random.default_rng(seed)
    th = prior.sample(n, rng)
    ll = loglik(th)
    p = 0.0
    logZ = 0.0
    stage = 0
    while p < 1 and stage < max_stages:
        stage += 1
        # choose dp such that the coefficient of variation of the weights equals 1
        ll_f = np.where(np.isfinite(ll), ll, -1e300)
        def cov_of(dp_):
            w_ = np.exp(dp_ * (ll_f - ll_f.max()))
            return w_.std() / w_.mean()
        if cov_of(1 - p) <= 1.0:
            dp = 1 - p
        else:
            lo, hi = 0.0, 1 - p
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if cov_of(mid) > 1.0:
                    hi = mid
                else:
                    lo = mid
            dp = max(lo, 1e-12)
        w = np.exp(dp * (ll_f - ll_f.max()))
        logZ += np.log(w.mean()) + dp * ll_f.max()
        p += dp
        wn = w / w.sum()
        mu = wn @ th
        S = beta2 * ((th - mu).T * wn) @ (th - mu) + 1e-12 * np.eye(prior.d)
        idx = rng.choice(n, n, p=wn)
        th, ll = th[idx].copy(), ll[idx].copy()
        L = np.linalg.cholesky(S)
        acc = 0
        for _ in range(n_mcmc):
            prop = th + rng.standard_normal(th.shape) @ L.T
            lp = prior.logpdf(prop)
            ok = np.isfinite(lp)
            llp = np.full(n, -np.inf)
            if ok.any():
                llp[ok] = loglik(prop[ok])
            a = np.log(rng.random(n)) < p * (llp - ll)
            a &= ok
            th[a], ll[a] = prop[a], llp[a]
            acc += a.mean()
        if verbose:
            print(f"  stage {stage}: p={p:.4f} acc={acc / n_mcmc:.2f} logZ={logZ:.2f}", flush=True)
    return {"samples": th, "logZ": logZ + 0.0, "loglik": ll, "stages": stage}


def gauss_loglik_sigma_marg(resid_sse, n_eff, n_obs):
    """Log-likelihood with per-channel error variance integrated out under a Jeffreys prior,
    tempered to n_eff independent samples per channel:
        log L = sum_j -(n_eff/2) * log(SSE_j / n_obs)   (+ constant common to all models).
    resid_sse: (B, p)."""
    return np.sum(-0.5 * n_eff * np.log(resid_sse / n_obs), axis=1)


def integrated_autocorr_time(r, max_lag=None):
    """Integrated autocorrelation time (in samples) of a residual series: 1 + 2 sum rho_k,
    summed up to the first non-positive autocorrelation (initial positive sequence)."""
    r = r - r.mean()
    n = len(r)
    f = np.fft.rfft(r, 2 * n)
    acf = np.fft.irfft(f * np.conj(f))[:n]
    acf /= acf[0]
    max_lag = max_lag or n // 4
    tau = 1.0
    for k in range(1, max_lag):
        if acf[k] <= 0:
            break
        tau += 2 * acf[k]
    return tau
