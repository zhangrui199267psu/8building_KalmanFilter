"""7-DOF shear-building model with explicit oil dampers (Kelvin elements) per story."""
from __future__ import annotations
from dataclasses import dataclass, field, replace
import numpy as np
from scipy import linalg, signal

N_DOF = 7
N_DAMPERS_EW = 4  # oil dampers per story acting in EW (Fig. 2: 2 bays x 2 long facades; mass.xlsx lists 8/story in total)


def chain(vals: np.ndarray) -> np.ndarray:
    """Assemble a shear-type (chain) matrix from story coefficients (story i connects DOF i-1 and i)."""
    n = len(vals)
    A = np.zeros((n, n))
    for i, v in enumerate(vals):
        A[i, i] += v
        if i > 0:
            A[i - 1, i - 1] += v
            A[i - 1, i] -= v
            A[i, i - 1] -= v
    return A


@dataclass
class Building:
    m: np.ndarray                 # floor masses [kg]
    k: np.ndarray                 # frame story stiffness [N/m]
    zeta: float = 0.02            # inherent (frame) damping ratio, stiffness-proportional at mode 1
    cd: np.ndarray = field(default_factory=lambda: np.zeros(N_DOF))  # damper coefficient per device [N s/m]
    kd: np.ndarray = field(default_factory=lambda: np.zeros(N_DOF))  # damper stiffness per device [N/m]
    nd: np.ndarray = field(default_factory=lambda: np.full(N_DOF, N_DAMPERS_EW, float))  # effective devices
    c_frame: np.ndarray | None = None  # optional explicit frame damping per story

    def frame_c(self) -> np.ndarray:
        if self.c_frame is not None:
            return self.c_frame
        w1 = np.sqrt(linalg.eigh(chain(self.k), np.diag(self.m), eigvals_only=True)[0])
        return 2 * self.zeta / w1 * self.k   # stiffness-proportional: zeta_1 = zeta

    def matrices(self):
        M = np.diag(self.m)
        K = chain(self.k + self.nd * self.kd)
        C = chain(self.frame_c() + self.nd * self.cd)
        return M, C, K

    def modes(self, with_dampers=True):
        M, C, K = self.matrices() if with_dampers else (np.diag(self.m), None, chain(self.k))
        lam, phi = linalg.eigh(K, M)
        return np.sqrt(lam) / 2 / np.pi, phi

    def complex_modes(self):
        """Frequencies [Hz] and damping ratios from the state matrix (non-proportional damping)."""
        A = self.state_matrix()
        ev = linalg.eigvals(A)
        ev = ev[np.imag(ev) > 0]
        wn = np.abs(ev)
        z = -np.real(ev) / wn
        o = np.argsort(wn)
        return wn[o] / 2 / np.pi, z[o]

    def state_matrix(self):
        M, C, K = self.matrices()
        Mi = np.linalg.inv(M)
        n = len(self.m)
        return np.block([[np.zeros((n, n)), np.eye(n)], [-Mi @ K, -Mi @ C]])


def simulate(b: Building, ag: np.ndarray, dt: float, x0=None):
    """Linear response to base acceleration ag (exact ZOH discretisation).
    Returns relative displacement/velocity (n,N), absolute acceleration (n,N)."""
    n = len(b.m)
    A = b.state_matrix()
    B = np.concatenate([np.zeros(n), -np.ones(n)])[:, None]
    Ad = linalg.expm(A * dt)
    Bd = np.linalg.solve(A, (Ad - np.eye(2 * n)) @ B)
    Cm = np.eye(2 * n)
    _, y, _ = signal.dlsim((Ad, Bd, Cm, np.zeros((2 * n, 1)), dt), ag[:, None], x0=x0)
    u, v = y[:, :n].T, y[:, n:].T
    acc_rel = A[n:, :n] @ u + A[n:, n:] @ v - ag[None, :]
    return u, v, acc_rel + ag[None, :]


def drifts(u: np.ndarray) -> np.ndarray:
    d = np.diff(np.vstack([np.zeros((1, u.shape[1])), u]), axis=0)
    return d


def damper_forces(b: Building, u, v):
    """Force in ONE damper device of each story [N]."""
    return b.cd[:, None] * drifts(v) + b.kd[:, None] * drifts(u)


def simulate_progressive(b: Building, ag, dt, stroke, story_fail=(0,), residual=0.0):
    """Piecewise-linear response with damper rupture: when |drift| of a story listed in
    `story_fail` first exceeds stroke[i], its dampers are removed for the rest of the record
    (force -> residual * original). Exact ZOH stepping between events.
    Returns u, v, a_abs, fail_time dict."""
    n = len(b.m)
    bb = replace(b, cd=b.cd.copy(), kd=b.kd.copy())
    N = len(ag)
    u = np.zeros((n, N)); v = np.zeros((n, N)); a = np.zeros((n, N))
    fail = {}
    k0 = 0
    x0 = np.zeros(2 * n)
    while k0 < N - 1:
        uu, vv, aa = simulate(bb, ag[k0:], dt, x0=x0)
        dr = np.abs(drifts(uu))
        hit = None
        for s in story_fail:
            if s in fail:
                continue
            idx = np.nonzero(dr[s] > stroke[s])[0]
            if len(idx) and (hit is None or idx[0] < hit[1]):
                hit = (s, idx[0])
        if hit is None:
            u[:, k0:], v[:, k0:], a[:, k0:] = uu, vv, aa
            break
        s, j = hit
        j = max(j, 1)
        u[:, k0:k0 + j + 1], v[:, k0:k0 + j + 1], a[:, k0:k0 + j + 1] = uu[:, :j + 1], vv[:, :j + 1], aa[:, :j + 1]
        fail[s] = (k0 + j) * dt
        bb.cd[s] *= residual; bb.kd[s] *= residual
        x0 = np.concatenate([uu[:, j], vv[:, j]])
        k0 = k0 + j
    return u, v, a, fail
