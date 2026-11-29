"""Verification tests: python -m pytest -q tests"""
import numpy as np
from dataclasses import replace
from types import SimpleNamespace
from bldg.model import Building, simulate, simulate_progressive, drifts, chain
from bldg.ident import output_error, fit_kelvin, GROUPS
from bldg.io import MASS, FS


def test_chain_matrix():
    K = chain(np.array([2.0, 1.0]))
    assert np.allclose(K, [[3, -1], [-1, 1]])


def test_sdof_free_vibration_frequency():
    b = Building(m=np.array([1000.0]), k=np.array([4e4 * np.pi ** 2 * 1000 / 1000]), zeta=0.0,
                 cd=np.zeros(1), kd=np.zeros(1), nd=np.zeros(1))
    f, _ = b.complex_modes()
    assert abs(f[0] - np.sqrt(b.k[0] / 1000) / 2 / np.pi) < 1e-9


def test_harmonic_steady_state_amplitude():
    m, k, z = 1000.0, 4e5, 0.05
    b = Building(m=np.array([m]), k=np.array([k]), zeta=z, cd=np.zeros(1), kd=np.zeros(1), nd=np.zeros(1))
    wn = np.sqrt(k / m); w = 0.7 * wn; dt = 0.002
    t = np.arange(0, 60, dt)
    u, v, a = simulate(b, np.sin(w * t), dt)
    r = w / wn
    amp = 1 / wn ** 2 / np.sqrt((1 - r ** 2) ** 2 + (2 * z * r) ** 2)
    assert abs(np.abs(u[0, -5000:]).max() / amp - 1) < 0.01


def _synthetic():
    rng = np.random.default_rng(0)
    b = Building(m=MASS.copy(), k=np.array([8e7, 8e7, 1.1e8, 1.1e8, 2e8, 2e8, 1.3e8]), zeta=0.01,
                 cd=np.r_[3.7e5, [1.5e5] * 6], kd=np.r_[3.4e6, [1.2e6] * 6])
    t = np.arange(0, 40, 1 / FS)
    ag = np.convolve(rng.standard_normal(len(t)), np.ones(20) / 20, "same") * 0.3
    u, v, a = simulate(b, ag, 1 / FS)
    d = drifts(u)
    ev = SimpleNamespace(a0=ag, a4=a[1], a8=a[5], u1=d[0], u7=d[6])
    return b, ev


def test_output_error_recovers_parameters():
    b, ev = _synthetic()
    start = replace(b, k=np.full(7, 1.5e8), zeta=0.03)
    r = output_error(start, ev, groups=GROUPS)
    true = [8e7, 8e7, 1.1e8, 2e8, 1.3e8, 0.01]
    assert np.all(np.abs(r["est"] / true - 1) < 0.02), r["est"]


def test_output_error_recovers_damper_loss():
    b, ev = _synthetic()
    lost = replace(b, nd=b.nd.copy()); lost.nd[0] = 0
    u, v, a = simulate(lost, ev.a0, 1 / FS)
    ev2 = SimpleNamespace(a0=ev.a0, a4=a[1], a8=a[5], u1=drifts(u)[0], u7=drifts(u)[6])
    r = output_error(b, ev2, free=("eta1",), channels=("a4", "a8", "u7"))
    assert r["est"][0] < 0.05


def test_kelvin_fit_exact():
    t = np.arange(0, 20, 1 / FS)
    u = 0.01 * np.sin(2 * np.pi * 0.8 * t)
    v = 0.01 * 2 * np.pi * 0.8 * np.cos(2 * np.pi * 0.8 * t)
    f = 3e5 * v + 2e6 * u
    k = fit_kelvin(u, f)
    assert abs(k["cd"] / 3e5 - 1) < 0.02 and abs(k["kd"] / 2e6 - 1) < 0.02


def test_progressive_without_failure_equals_linear():
    b, ev = _synthetic()
    u, v, a = simulate(b, ev.a0, 1 / FS)
    up, vp, ap, fail = simulate_progressive(b, ev.a0, 1 / FS, np.full(7, 10.0))
    assert not fail and np.allclose(u, up)
