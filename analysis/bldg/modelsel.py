"""Items 1 and 5: Bayesian model-class selection ("1F dampers lost" vs "frame softened") and
substructure identification, using TMCMC on decimated (50 Hz) records.

All classes share a common frame reference (the 2011-03-09 baseline: story-stiffness shape k_ref)
and differ in which of the following are free:
  eta  efficiency of the 1F dampers (relative to the amplitude-matched pre-event Kelvin law)
  sk   global frame-stiffness factor;  sL / sU  factors on stories 1-2 / stories 3-7
  z    frame damping ratio (nuisance, free in every class)
Upper-story dampers use the Kelvin law measured by the 8F damper in the same record.
Likelihood: Gaussian, per-channel variance integrated out (Jeffreys), N_eff = 2 B T per channel."""
from __future__ import annotations
import numpy as np
from scipy import signal
from .batch import linear_batch, frame_damping
from .bayes import UniformPrior, tmcmc, gauss_loglik_sigma_marg
from .io import FS, MASS

DEC = 4
FSd = FS / DEC
BAND = (0.2, 10.0)


def prep(x):
    sos = signal.butter(4, BAND, "band", fs=FS, output="sos")
    return signal.sosfiltfilt(sos, x)[::DEC]


CLASSES = {
    "C0 no change": [],
    "C1 eta": ["eta"],
    "C2 sk": ["sk"],
    "C3 eta=0, sk": ["sk", "eta0"],
    "C4 eta, sk": ["eta", "sk"],
    "C5 eta, sL, sU": ["eta", "sL", "sU"],
    "C6 eta=0, sL, sU": ["sL", "sU", "eta0"],
}
BOUNDS = {"eta": (0.0, 1.5), "sk": (np.log(0.5), np.log(1.3)), "sL": (np.log(0.4), np.log(1.5)),
          "sU": (np.log(0.4), np.log(1.5)), "z": (np.log(0.001), np.log(0.06))}


class Problem:
    def __init__(self, ev, k_ref, kd1, cd1, kd7, cd7, channels=("a4", "a8", "u7"), skip=2.0, nd=4):
        self.channels = channels
        i0 = int(skip * FSd)
        self.y = np.vstack([prep(getattr(ev, c))[i0:] for c in channels])
        self.ag = prep(ev.a0)
        self.i0 = i0
        self.k_ref = k_ref
        self.kd = np.r_[kd1, [kd7] * 6] * nd
        self.cd = np.r_[cd1, [cd7] * 6] * nd
        self.rows = [{"a4": ("acc", 1), "a8": ("acc", 5), "u7": ("drift", 6), "u1": ("drift", 0)}[c] for c in channels]
        self.n_obs = self.y.shape[1]
        self.n_eff = np.full(len(channels), 2 * BAND[1] * self.n_obs / FSd)

    def calibrate_neff(self, eta, sL, sU, z):
        """Set N_eff per channel = N / tau_int of the residuals at a pilot (MAP-like) estimate."""
        from .bayes import integrated_autocorr_time
        Y = self.simulate(np.array([eta]), np.array([sL]), np.array([sU]), np.array([z]))[0, :, self.i0:]
        taus = np.array([integrated_autocorr_time(self.y[j] - Y[j]) for j in range(len(self.channels))])
        self.n_eff = self.n_obs / taus
        return taus

    def simulate(self, eta, sL, sU, z):
        B = len(eta)
        k = np.tile(self.k_ref, (B, 1))
        k[:, :2] *= sL[:, None]
        k[:, 2:] *= sU[:, None]
        cf = frame_damping(MASS, k, z)
        scale = np.ones((B, 7)); scale[:, 0] = eta
        return linear_batch(MASS, k + scale * self.kd, cf + scale * self.cd, self.ag, 1 / FSd, self.rows)

    def loglik_fn(self, names, eta_fixed):
        def ll(th):
            p = dict(zip(names, th.T))
            B = th.shape[0]
            eta = p["eta"] if "eta" in p else np.full(B, eta_fixed)
            sk = np.exp(p.get("sk", np.zeros(B)))
            sL = np.exp(p["sL"]) if "sL" in p else sk
            sU = np.exp(p["sU"]) if "sU" in p else sk
            Y = self.simulate(eta, sL, sU, np.exp(p["z"]))[:, :, self.i0:]
            sse = np.sum((Y - self.y[None]) ** 2, axis=2)
            return np.sum(-0.5 * self.n_eff[None] * np.log(sse / self.n_obs), axis=1)
        return ll


def run_class(prob: Problem, cls: str, n=500, seed=0):
    spec = CLASSES[cls]
    names = [s for s in spec if s != "eta0"] + ["z"]
    eta_fixed = 0.0 if "eta0" in spec else 1.0
    prior = UniformPrior(names, [BOUNDS[s][0] for s in names], [BOUNDS[s][1] for s in names])
    r = tmcmc(prior, prob.loglik_fn(names, eta_fixed), n=n, seed=seed)
    S = r["samples"]
    post = {}
    for j, nm in enumerate(names):
        x = S[:, j] if nm == "eta" else np.exp(S[:, j])
        post[nm] = {"mean": float(x.mean()), "sd": float(x.std()), "q05": float(np.percentile(x, 5)),
                    "q95": float(np.percentile(x, 95))}
    # data-fit / complexity decomposition of the evidence (Muto & Beck 2008)
    mean_ll = float(np.mean(r["loglik"]))
    return {"names": names, "logZ": float(r["logZ"]), "mean_loglik": mean_ll,
            "info_gain": float(mean_ll - r["logZ"]), "post": post, "samples": S, "stages": r["stages"]}


# ------------------------------------------------------------------ item 5: upper substructure
class UpperProblem:
    """Stories 3-7 (DOFs 3..7) driven by the measured 4F absolute acceleration: no 1F information."""

    def __init__(self, ev, k_ref, kd7, cd7, skip=2.0, nd=4):
        i0 = int(skip * FSd)
        self.y = np.vstack([prep(ev.a8)[i0:], prep(ev.u7)[i0:]])
        self.ag = prep(ev.a4)
        self.i0 = i0
        self.k_ref = k_ref[2:]
        self.m = MASS[2:]
        self.kd = np.full(5, kd7 * nd)
        self.cd = np.full(5, cd7 * nd)
        self.n_obs = self.y.shape[1]
        self.n_eff = np.full(2, 2 * BAND[1] * self.n_obs / FSd)

    def predict(self, sU, z):
        k = self.k_ref[None] * np.atleast_1d(sU)[:, None]
        cf = frame_damping(self.m, k, np.atleast_1d(z))
        return linear_batch(self.m, k + self.kd, cf + self.cd, self.ag, 1 / FSd, [("acc", 3), ("drift", 4)])[:, :, self.i0:]

    def calibrate_neff(self, sU, z):
        from .bayes import integrated_autocorr_time
        Y = self.predict(sU, z)[0]
        taus = np.array([integrated_autocorr_time(self.y[j] - Y[j]) for j in range(2)])
        self.n_eff = self.n_obs / taus
        return taus

    def loglik(self, th):
        sU, z = np.exp(th[:, 0]), np.exp(th[:, 1])
        k = self.k_ref[None] * sU[:, None]
        cf = frame_damping(self.m, k, z)
        Y = linear_batch(self.m, k + self.kd, cf + self.cd, self.ag, 1 / FSd, [("acc", 3), ("drift", 4)])[:, :, self.i0:]
        sse = np.sum((Y - self.y[None]) ** 2, axis=2)
        return np.sum(-0.5 * self.n_eff[None] * np.log(sse / self.n_obs), axis=1)


def run_upper(prob: UpperProblem, n=400, seed=0):
    prior = UniformPrior(["sU", "z"], [BOUNDS["sU"][0], BOUNDS["z"][0]], [BOUNDS["sU"][1], BOUNDS["z"][1]])
    r = tmcmc(prior, prob.loglik, n=n, seed=seed)
    sU = np.exp(r["samples"][:, 0])
    return {"sU_mean": float(sU.mean()), "sU_sd": float(sU.std()), "sU_q05": float(np.percentile(sU, 5)),
            "sU_q95": float(np.percentile(sU, 95)), "logZ": float(r["logZ"]), "samples": sU}
