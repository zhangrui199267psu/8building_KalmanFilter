"""Verification of the Bayesian extensions: python -m pytest -q tests"""
import numpy as np
from scipy import linalg, signal
from types import SimpleNamespace
from bldg.bayes import UniformPrior, tmcmc, integrated_autocorr_time
from bldg.batch import linear_batch, frame_damping, NonlinearModel
from bldg.model import Building, simulate, drifts, chain
from bldg.io import MASS

K = np.array([8e7, 8e7, 1.1e8, 1.1e8, 2e8, 2e8, 1.3e8])


def test_tmcmc_gaussian_evidence():
    s = np.array([0.3, 0.5]); mu = np.array([1.0, -1.0])
    ll = lambda th: -0.5 * np.sum(((th - mu) / s) ** 2, 1) - np.log(2 * np.pi * s.prod())
    r = tmcmc(UniformPrior(["a", "b"], [-5, -5], [5, 5]), ll, n=1000, seed=3)
    assert abs(r["logZ"] - np.log(1 / 100)) < 0.3
    assert np.allclose(r["samples"].mean(0), mu, atol=0.1)


def test_autocorr_time_white_and_ar1():
    rng = np.random.default_rng(0)
    assert integrated_autocorr_time(rng.standard_normal(20000)) < 1.2
    x = np.zeros(20000); e = rng.standard_normal(20000)
    for i in range(1, len(x)):
        x[i] = 0.9 * x[i - 1] + e[i]
    assert 12 < integrated_autocorr_time(x) < 26          # theory: (1+0.9)/(1-0.9) = 19


def test_linear_batch_matches_single():
    b = Building(m=MASS.copy(), k=K, zeta=0.01, cd=np.r_[3.7e5, [1.5e5] * 6], kd=np.r_[3.4e6, [1.2e6] * 6])
    rng = np.random.default_rng(1); ag = np.convolve(rng.standard_normal(2000), np.ones(5) / 5, "same"); dt = 0.02
    u, v, a = simulate(b, ag, dt)
    kk = (b.k + b.nd * b.kd)[None]; cc = (b.frame_c() + b.nd * b.cd)[None]
    Y = linear_batch(MASS, np.repeat(kk, 3, 0), np.repeat(cc, 3, 0), ag, dt, [("acc", 5), ("drift", 0)])
    assert np.allclose(Y[2, 0], a[5]) and np.allclose(Y[1, 1], drifts(u)[0])


def test_nonlinear_maxwell_matches_exact_linear():
    n = 7; cf = frame_damping(MASS, K[None], np.array([0.01]))[0]
    cd = np.r_[1.4e6, [5e5] * 6]; kb = np.r_[5e6, [2e6] * 6]; nd = 4
    D = np.eye(n) - np.eye(n, k=-1)
    Mi = 1 / MASS
    A = np.zeros((3 * n, 3 * n)); A[:n, n:2 * n] = np.eye(n)
    A[n:2 * n, :n] = -Mi[:, None] * chain(K); A[n:2 * n, n:2 * n] = -Mi[:, None] * chain(cf)
    A[n:2 * n, 2 * n:] = -Mi[:, None] * (D.T * nd)
    A[2 * n:, n:2 * n] = kb[:, None] * D; A[2 * n:, 2 * n:] = -np.diag(kb / cd)
    B = np.r_[np.zeros(n), -np.ones(n), np.zeros(n)][:, None]
    rng = np.random.default_rng(0); ag = np.convolve(rng.standard_normal(1500), np.ones(5) / 5, "same"); dt = 0.02
    _, y, _ = signal.dlsim(signal.cont2discrete((A, B, np.eye(3 * n), np.zeros((3 * n, 1))), dt, "foh"), ag[:, None])
    one = np.ones((1, 7))
    out = NonlinearModel(MASS, K * one, cf * one, cd * one, kb * one, one, 0 * one, nd * one, 1e3 * one, 1e12 * one).run(ag, dt, sub=4)
    ex = (D @ y[:, :n].T)[0]
    assert np.abs(out["rec"]["drift"][:, 0, 0] - ex).max() / np.abs(ex).max() < 0.01


def test_rupture_removes_damper_force():
    one = np.ones((1, 7)); cf = frame_damping(MASS, K[None], np.array([0.01]))[0]
    t = np.arange(0, 20, 0.01); ag = 3.0 * np.sin(2 * np.pi * 0.9 * t)
    m = NonlinearModel(MASS, K * one, cf * one, 1.4e6 * one, 5e6 * one, one, 0 * one, 4 * one,
                       np.r_[0.024, [10.0] * 6][None], np.r_[2e5, [1e12] * 6][None])
    out = m.run(ag, 0.01, sub=2, record_every=1)
    assert np.isfinite(out["t_rup"][0, 0]) and not out["alive"][0, 0]
    assert np.all(out["rec"]["F"][-10:, 0, 0] == 0)


def test_tracker_recovers_stiffness_step():
    from bldg.tracking import Tracker
    from bldg.batch import state_matrices
    rng = np.random.default_rng(2)
    dt = 0.02; N = 2000; t = np.arange(N) * dt
    ag = np.convolve(rng.standard_normal(N), np.ones(4) / 4, "same") * 0.5
    kd = np.r_[3.4e6, [1.2e6] * 6] * 4; cd = np.r_[3.7e5, [1.5e5] * 6] * 4
    sk = np.where(t < 20, 1.0, 0.8)
    x = np.zeros(14); Y = np.zeros((3, N)); last = None
    for k in range(N):
        if sk[k] != last:
            kk = (K * sk[k])[None]; cf = frame_damping(MASS, kk, np.array([0.01]))
            A = state_matrices(MASS, kk + kd, cf + cd)[0]; Ad = linalg.expm(A * dt)
            Bd = np.linalg.solve(A, (Ad - np.eye(14)) @ np.r_[np.zeros(7), -np.ones(7)]); last = sk[k]
        Y[:, k] = [A[8] @ x, A[12] @ x, x[6] - x[5]]; x = Ad @ x + Bd * ag[k]
    Y += 0.03 * Y.std(1)[:, None] * rng.standard_normal(Y.shape)
    o = Tracker(K, kd, cd, Y, ag, dt, 0.01).run(np.array([0.0, 1.0]), np.array([0.1, 0.25]), 1e-3, [0.03] * 3)
    s = np.exp(o["smooth"][:, 0])
    assert abs(s[int(12 / dt)] - 1.0) < 0.03 and abs(s[int(32 / dt)] - 0.8) < 0.03
