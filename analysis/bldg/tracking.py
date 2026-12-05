"""Within-record tracking of time-varying parameters by a joint state-parameter extended Kalman
filter (EKF) with Rauch-Tung-Striebel (RTS) smoothing.

State z = [x (7 rel. displacements), v (7 velocities), theta (p parameters)], with
  theta = [ln s_k, eta]  (frame-stiffness factor, efficiency of the 1F dampers)
modelled as random walks. The structural part is propagated exactly (ZOH) for the current
parameters; the parameter Jacobians are evaluated by finite differences. Measurements: absolute
accelerations at 4F and 8F and the 7th-story (8F damper) deformation.

Noise covariances: R_j = (r_j * RMS_j)^2 with r_j the relative residual level of the time-invariant
fit (model error treated as measurement noise); process noise on the structural state and the
parameter random-walk intensity q are selected by maximising the innovation (marginal) likelihood.
"""
from __future__ import annotations
import numpy as np
from scipy import linalg
from .batch import state_matrices, frame_damping
from .io import MASS


class Tracker:
    def __init__(self, k_ref, kd, cd, y, ag, dt, z_frame, params=("lsk", "eta"), eta_scale=1.0, chans=(0, 1, 2), lnA=None):
        """kd, cd: (7,) total damper coefficients per story (all devices), story-1 entries are scaled by eta."""
        self.k_ref, self.kd, self.cd = k_ref, kd, cd
        self.y, self.ag, self.dt = y, ag, dt
        self.z_frame = z_frame
        self.params = params
        self.chans = list(chans)            # rows of [a4, a8, u7] contained in y
        # amplitude-informed model: ln s_k(t) = lsk(t) + b(t) * lnA(t), lnA = centred log response envelope
        self.lnA = lnA
        self._k = 0
        self.n = 7

    def _A(self, th):
        lsk = th[0] if "lsk" in self.params else 0.0
        if "b" in self.params and self.lnA is not None:
            lsk = lsk + th[self.params.index("b")] * self.lnA[min(self._k, len(self.lnA) - 1)]
        eta = th[self.params.index("eta")] if "eta" in self.params else 1.0
        k = (self.k_ref * np.exp(lsk))[None]
        cf = frame_damping(MASS, k, np.array([self.z_frame]))
        sc = np.ones(7); sc[0] = eta
        return state_matrices(MASS, k + sc * self.kd, cf + sc * self.cd)[0]

    def C_full(self, th):
        A = self._A(th)
        C = np.zeros((3, 14)); C[0] = A[8]; C[1] = A[12]; C[2, 6] = 1; C[2, 5] = -1
        return C

    def predict_channels(self, theta_t, x_t):
        """All three channels [a4, a8, u7] from (smoothed) parameters and states."""
        out = np.zeros((3, len(x_t)))
        for k in range(len(x_t)):
            self._k = k
            out[:, k] = self.C_full(theta_t[k]) @ x_t[k]
        return out

    def _mats(self, th):
        A = self._A(th)
        Ad = linalg.expm(A * self.dt)
        b = np.r_[np.zeros(7), -np.ones(7)]
        Bd = np.linalg.solve(A, (Ad - np.eye(14)) @ b)
        C = np.zeros((3, 14)); C[0] = A[8]; C[1] = A[12]; C[2, 6] = 1; C[2, 5] = -1
        return Ad, Bd, C[self.chans]

    def run(self, theta0, P_theta0, q, r_rel, qx=1e-10, smooth=True, lam_max=1.0, rho=0.95, block="param",
            Qextra=None, glr=None, disc=None):
        """lam_max = 1: standard EKF with random-walk parameters (fixed q).
        lam_max > 1: strong-tracking adaptive EKF (fading factor of Zhou & Frank, as used in the
        authors' AEKF [SCHM 2024]); the prior covariance of block ("param" or "all") is inflated by
        lambda_k in [1, lam_max] when the innovations exceed their predicted covariance. The RTS
        smoother uses the inflated prediction covariances, i.e. it is consistent with the adaptive filter."""
        p = len(self.params)
        # optional model-discrepancy states: one AR(1) process per measured channel,
        #   d_{k+1} = phi d_k + w_k,  Var(d) = (rel * RMS)^2,  y_k = C x_k + d_k + v_k
        nd = len(self.chans) if disc is not None else 0
        ns = 14 + nd
        nz = ns + p
        N = self.y.shape[1]
        rms = np.sqrt(np.mean(self.y ** 2, axis=1))
        R = np.diag((np.asarray(r_rel) * rms) ** 2)
        z = np.r_[np.zeros(ns), theta0]
        rms_ = np.sqrt(np.mean(self.y ** 2, axis=1))
        if nd:
            phi = float(disc.get("phi", 0.95)); vd = (np.asarray(disc.get("rel", 0.1)) * rms_) ** 2 * np.ones(nd)
        P = np.diag(np.r_[np.full(14, 1e-8), vd if nd else [], P_theta0])
        if np.ndim(q) == 0:
            q = np.full(p, float(q))
        Q = np.diag(np.r_[np.full(7, qx * self.dt ** 2), np.full(7, qx), (1 - phi ** 2) * vd if nd else [], np.asarray(q) * self.dt])
        zf = np.zeros((N, nz)); Pf = np.zeros((N, nz, nz)); zp = np.zeros((N, nz)); Pp = np.zeros((N, nz, nz)); Fs = np.zeros((N, nz, nz))
        loglik = 0.0
        eps = 1e-4
        V = None; lam_h = np.ones(N); e_prev = None
        # ---- GLR change detection (detection pass) -----------------------------------------------
        # hypotheses: jump of size nu in parameter j at onset k0. Signature recursion (Willsky & Jones):
        #   G-_{k0} = e_j,  rho_k = H_k G-_k,  G+_k = (I - K_k H_k) G-_k,  G-_{k+1} = F_{k+1} G+_k
        #   d = sum rho' S^-1 e,  J = sum rho' S^-1 rho,  T = d^2 / J  (chi2_1 under no change),  nu = d / J
        hyps = []; detections = []; Tmax_h = np.zeros(N)
        if glr is not None:
            step0 = max(1, int(round(glr.get("onset_step", 0.2) / self.dt)))
            Wn = int(round(glr.get("window", 4.0) / self.dt)); min_age = int(round(glr.get("min_age", 0.3) / self.dt))
            burn = int(round(glr.get("burn", 3.0) / self.dt)); thr = glr.get("threshold", 25.0)
        idx = np.arange(ns, nz) if block == "param" else np.arange(nz)

        Pcap = np.asarray(P_theta0, float)          # bounded fading: parameter variance never exceeds its prior
        LO = {"lsk": -1.0, "eta": -0.5, "b": -1.0}; HI = {"lsk": 1.0, "eta": 1.5, "b": 1.0}
        lo = np.array([LO[p_] for p_ in self.params]); hi = np.array([HI[p_] for p_ in self.params])
        for k in range(N):
            if k > 0:
                th = z[ns:]
                self._k = k - 1
                Ad, Bd, _ = self._mats(th)
                F = np.eye(nz); F[:14, :14] = Ad
                if nd:
                    F[14:ns, 14:ns] = phi * np.eye(nd)
                xs = z[:14]
                xn = Ad @ xs + Bd * self.ag[k - 1]
                for j in range(p):
                    t2 = th.copy(); t2[j] += eps
                    A2, B2, _ = self._mats(t2)
                    F[:14, ns + j] = ((A2 @ xs + B2 * self.ag[k - 1]) - xn) / eps
                z = np.r_[xn, phi * z[14:ns] if nd else [], th]
                P0 = F @ P @ F.T
                if lam_max > 1.0 and e_prev is not None:
                    # fading factor from the innovation covariance of the previous step
                    _, _, Cp = self._mats(th)
                    Hp = np.zeros((len(self.chans), nz)); Hp[:, :14] = Cp
                    if nd:
                        Hp[:, 14:ns] = np.eye(nd)
                    V = np.outer(e_prev, e_prev) if V is None else (rho * V + np.outer(e_prev, e_prev)) / (1 + rho)
                    Nk = V - Hp @ Q @ Hp.T - R
                    Mk = Hp @ P0 @ Hp.T
                    lam = np.clip(np.trace(Nk) / max(np.trace(Mk), 1e-300), 1.0, lam_max)
                    lam_h[k] = lam
                    if lam > 1.0:
                        sq = np.ones(nz); sq[idx] = np.sqrt(lam)
                        d = np.diag(P0)[ns:]
                        sq[ns:] = np.minimum(sq[ns:], np.sqrt(np.maximum(Pcap / np.maximum(d, 1e-300), 1.0)))
                        P0 = sq[:, None] * P0 * sq[None, :]
                P = P0 + Q
                if Qextra is not None:
                    P[ns:, ns:] += np.diag(Qextra[k])
                for h_ in hyps:
                    h_["G"] = F @ h_["G"]
                Fs[k] = F
            zp[k], Pp[k] = z, P
            th = z[ns:]
            self._k = k
            _, _, C = self._mats(th)
            H = np.zeros((len(self.chans), nz)); H[:, :14] = C
            if nd:
                H[:, 14:ns] = np.eye(nd)
            yh = C @ z[:14] + (z[14:ns] if nd else 0.0)
            for j in range(p):
                t2 = th.copy(); t2[j] += eps
                H[:, ns + j] = (self._mats(t2)[2] @ z[:14] + (z[14:ns] if nd else 0.0) - yh) / eps
            e = self.y[:, k] - yh
            e_prev = e
            S = H @ P @ H.T + R
            Si = np.linalg.inv(S)
            loglik += -0.5 * (e @ Si @ e + np.linalg.slogdet(2 * np.pi * S)[1])
            K = P @ H.T @ Si
            if glr is not None and k >= burn:
                # vector GLR: joint jump nu (p-vector) in all parameters at onset k0; T = d' J^-1 d ~ chi2_p
                if (k - burn) % step0 == 0:
                    G0 = np.zeros((nz, p)); G0[ns:, :] = np.eye(p)
                    hyps.append({"k0": k, "G": G0, "d": np.zeros(p), "J": np.zeros((p, p))})
                hyps = [h_ for h_ in hyps if k - h_["k0"] <= Wn]
                best = None
                for h_ in hyps:
                    Rh = H @ h_["G"]; Wh = Si @ Rh
                    h_["d"] += Wh.T @ e; h_["J"] += Wh.T @ Rh
                    if k - h_["k0"] >= min_age:
                        try:
                            nu_ = np.linalg.solve(h_["J"], h_["d"])
                        except np.linalg.LinAlgError:
                            continue
                        T = float(h_["d"] @ nu_)
                        if best is None or T > best[0]:
                            best = (T, h_, nu_)
                Tmax_h[k] = best[0] if best else 0.0
                IKH_ = np.eye(nz) - K @ H
                if best is not None and best[0] > thr:
                    T, hb, nu = best
                    cov = np.linalg.inv(hb["J"])
                    prof = []
                    for h_ in hyps:
                        try:
                            prof.append((h_["k0"], float(h_["d"] @ np.linalg.solve(h_["J"], h_["d"]))))
                        except np.linalg.LinAlgError:
                            pass
                    detections.append({"k": k, "k0": hb["k0"], "nu": nu.tolist(), "sd": np.sqrt(np.diag(cov)).tolist(),
                                       "T": T, "profile": prof})
                    corr = (hb["G"], nu, cov)
                    hyps = []
                else:
                    corr = None
                for h_ in hyps:
                    h_["G"] = IKH_ @ h_["G"]
            else:
                corr = None
            z = z + K @ e
            z[ns:] = np.clip(z[ns:], lo, hi)
            IKH = np.eye(nz) - K @ H
            P = IKH @ P @ IKH.T + K @ R @ K.T
            if corr is not None:
                Gp = IKH @ corr[0]
                z = z + Gp @ corr[1]
                z[ns:] = np.clip(z[ns:], lo, hi)
                P = P + Gp @ corr[2] @ Gp.T
            zf[k], Pf[k] = z, P
        out = {"lam": lam_h, "detections": detections, "Tmax": Tmax_h, "filt": zf[:, ns:], "filt_sd": np.sqrt(np.einsum("kii->ki", Pf[:, ns:, ns:])), "loglik": loglik}
        if smooth:
            zs, Ps = zf.copy(), Pf.copy()
            for k in range(N - 2, -1, -1):
                G = Pf[k] @ Fs[k + 1].T @ np.linalg.pinv(Pp[k + 1])
                zs[k] = zf[k] + G @ (zs[k + 1] - zp[k + 1])
                Ps[k] = Pf[k] + G @ (Ps[k + 1] - Pp[k + 1]) @ G.T
            out["smooth"] = zs[:, ns:]
            out["smooth_sd"] = np.sqrt(np.clip(np.einsum("kii->ki", Ps[:, ns:, ns:]), 0, None))
            out["d_smooth"] = zs[:, 14:ns]
            # smoothed response for validation
            out["x_smooth"] = zs[:, :14]
        return out


def detect_and_smooth(tr, theta0, P_theta0, q, r_rel, threshold=30.0, window=4.0, onset_step=0.2, min_age=0.3,
                      burn=3.0, inflate=1.0, disc=None):
    """Proposed GLR-gated adaptive Kalman filter-smoother (two passes).
    Pass 1: joint EKF with small random-walk intensity q and a bank of GLR tests for abrupt jumps in each
            parameter (onset grid `onset_step`, sliding window `window`); a change is declared when the
            GLR statistic exceeds `threshold`, the filter is corrected and the jump (onset, size, sd, onset
            likelihood profile) recorded.
    Pass 2: EKF + RTS smoother with time-varying process noise: impulses of variance inflate*(nu^2 + sd^2)
            on the detected parameter at the most likely onset, so that the smoother reconstructs a sharp
            transition there and smooth estimates elsewhere."""
    o1 = tr.run(theta0, P_theta0, q, r_rel, glr=dict(threshold=threshold, window=window, onset_step=onset_step,
                                                     min_age=min_age, burn=burn), smooth=False, disc=disc)
    N = tr.y.shape[1]; p = len(tr.params)
    Qx = np.zeros((N, p))
    for d in o1["detections"]:
        Qx[d["k0"]] += inflate * (np.asarray(d["nu"]) ** 2 + np.asarray(d["sd"]) ** 2)
    o2 = tr.run(theta0, P_theta0, q, r_rel, Qextra=Qx, disc=disc)
    o2["detections"] = o1["detections"]; o2["Tmax"] = o1["Tmax"]; o2["filt_pass1"] = o1["filt"]
    o2["loglik_pass1"] = o1["loglik"]
    return o2
