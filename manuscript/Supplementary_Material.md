---
title: "Supplementary Material for: Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake"
---

This supplement documents the Kalman-filter analyses that are used in the main paper only as consistency checks. Section S1 gives the adaptive extended Kalman filter (AEKF) used to cross-check the baseline identification (Section 3.4 and Table 6 of the main paper). Section S2 gives the joint state–parameter tracker that checks the assumption of parameters constant within a record (Sections 3.6 and 4.5), its synthetic validation, its application to the records, and the alternative filters that were tested but not adopted. Equation, section, table and figure numbers without the prefix S refer to the main paper.

# S1. Adaptive extended Kalman filter (baseline cross-check)

The AEKF follows the strong-tracking formulation used in [@r43]. The augmented state is $\mathbf{z}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T},\boldsymbol\theta^{\mathsf T}]^{\mathsf T}$ with $\boldsymbol\theta$ the log-parameters of Section 3.4, modelled as a random walk. With the state matrix $\mathbf{A}(\boldsymbol\theta)$ of Eq. (1), the structural part is propagated exactly over one sample $\Delta t$:

$$\mathbf{s}_{k}=\exp(\mathbf{A}\Delta t)\mathbf{s}_{k-1}+\mathbf{A}^{-1}\left(\exp(\mathbf{A}\Delta t)-\mathbf{I}\right)\mathbf{b}\,\ddot{x}_{g,k-1},\qquad \mathbf{s}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T}]^{\mathsf T} \qquad (S1)$$

and the transition Jacobian $\mathbf{\Phi}_{k-1}$ with respect to $\boldsymbol\theta$ is evaluated by finite differences. The measurement equation $\mathbf{y}_k=h(\mathbf{z}_k)+\mathbf{v}_k$ contains the absolute accelerations at DOFs 2 and 6 and the drifts of stories 1 and 7. The prediction covariance is inflated by the fading factor

$$\mathbf{P}_k^-=\lambda_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}+\mathbf{Q},\qquad \lambda_k=\max\left(1,\frac{\mathrm{tr}\left[\mathbf{V}_k-\mathbf{H}_k\mathbf{Q}\mathbf{H}_k^{\mathsf T}-\mathbf{R}\right]}{\mathrm{tr}\left[\mathbf{H}_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}\mathbf{H}_k^{\mathsf T}\right]}\right) \qquad (S2)$$

where $\mathbf{V}_k=(\rho\mathbf{V}_{k-1}+\boldsymbol\varepsilon_k\boldsymbol\varepsilon_k^{\mathsf T})/(1+\rho)$ is the innovation covariance with forgetting factor $\rho=0.95$ [@r39], and $\lambda_k$ is limited to 1.002. The update is

$$\mathbf{K}_k=\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}\left(\mathbf{H}_k\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}+\mathbf{R}\right)^{-1},\quad \hat{\mathbf{z}}_k^+=\hat{\mathbf{z}}_k^-+\mathbf{K}_k\boldsymbol\varepsilon_k,\quad \mathbf{P}_k^+=(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)\mathbf{P}_k^-(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)^{\mathsf T}+\mathbf{K}_k\mathbf{R}\mathbf{K}_k^{\mathsf T} \qquad (S3)$$

The filter was run at 50 Hz with $\mathbf{R}$ corresponding to 5% RMS noise per channel, $\mathbf{Q}=10^{-9}$ for the log-parameters and an initial parameter standard deviation of 0.5 (in log units) around $k_i=1.5\times10^8$ N/m and $\zeta_f=0.02$.

With these settings the AEKF converges to frame parameters within 1–11% of the output-error estimates (Table 6).

# S2. Joint state–parameter tracking within records

## S2.1 Formulation

The model classes assume parameters that are constant within a record. To test this assumption, the frame-stiffness factor and the damper efficiency are tracked through each record by a joint state–parameter extended Kalman filter (EKF) [@r32] followed by a Rauch–Tung–Striebel smoother. The state $\mathbf z_k=[\mathbf x_k^{\mathsf T},\dot{\mathbf x}_k^{\mathsf T},\ln s_{k,k},\eta_k]^{\mathsf T}$ is propagated exactly for the current parameters, with random-walk parameters

$$\ln s_{k,k+1}=\ln s_{k,k}+w_{s,k},\qquad \eta_{k+1}=\eta_k+w_{\eta,k},\qquad w\sim\mathcal N(0,q\,\Delta t) \qquad (S7)$$

and with parameter Jacobians evaluated by finite differences. The measurement noise is set to $r$ times the RMS of each channel, representing model error. The intensities $q$ and $r$ are selected by maximizing the innovation (marginal) likelihood over a grid, so the degree of time variation is decided by the data. The tracker is validated on synthetic records generated with the 2011-04-07 base input and known parameter histories: constant parameters, a stiffness step, a damper loss, and both.

The augmented state is $\mathbf z_k=[\mathbf s_k^{\mathsf T},\boldsymbol\theta_k^{\mathsf T}]^{\mathsf T}$, with $\mathbf s=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$ and $\boldsymbol\theta=[\ln s_k,\eta]^{\mathsf T}$. The transition and measurement equations are

$$\mathbf s_{k+1}=\mathbf A_d(\boldsymbol\theta_k)\mathbf s_k+\mathbf b_d(\boldsymbol\theta_k)\ddot x_{g,k}+\mathbf w_{s,k},\quad \boldsymbol\theta_{k+1}=\boldsymbol\theta_k+\mathbf w_{\theta,k},\quad \mathbf y_k=\mathbf C(\boldsymbol\theta_k)\mathbf s_k+\mathbf v_k \qquad (S4)$$

where $\mathbf A_d=\exp(\mathbf A\Delta t)$ and $\mathbf b_d=\mathbf A^{-1}(\mathbf A_d-\mathbf I)\mathbf b$ are the exact zero-order-hold matrices. The outputs are the absolute accelerations of the fourth and eighth floors and the seventh-story deformation. The prediction and update steps are those of the standard EKF. The Jacobians $\mathbf F_k=\partial\mathbf z_{k+1}/\partial\mathbf z_k$ and $\mathbf H_k=\partial\mathbf y_k/\partial\mathbf z_k$ are exact with respect to $\mathbf s$ and obtained by forward finite differences ($\epsilon=10^{-4}$) with respect to $\boldsymbol\theta$. The covariance update uses the Joseph form.

$\mathbf R=\mathrm{diag}\big((r\,\mathrm{RMS}_j)^2\big)$ represents measurement and model error. $\mathbf Q=\mathrm{diag}(q_x\Delta t^2\mathbf I_7,q_x\mathbf I_7,q\Delta t\,\mathbf I_2)$ has $q_x=10^{-10}$. The intensities $(q,r)$ are selected from the grid $q\in\{10^{-5},10^{-4},10^{-3}\}$, $r\in\{0.1,0.2,0.3\}$ by maximising the innovation log-likelihood

$$\ln p(\mathbf y_{1:N}\mid q,r)=-\frac12\sum_{k}\left[\boldsymbol\varepsilon_k^{\mathsf T}\mathbf S_k^{-1}\boldsymbol\varepsilon_k+\ln\det(2\pi\mathbf S_k)\right] \qquad (S5)$$

where $\boldsymbol\varepsilon_k$ are the innovations and $\mathbf S_k$ their covariances.

The filtered estimates are refined by the Rauch–Tung–Striebel recursion

$$\mathbf G_k=\mathbf P_{k|k}\mathbf F_{k+1}^{\mathsf T}\mathbf P_{k+1|k}^{-1},\quad \mathbf z_{k|N}=\mathbf z_{k|k}+\mathbf G_k(\mathbf z_{k+1|N}-\mathbf z_{k+1|k}),\quad \mathbf P_{k|N}=\mathbf P_{k|k}+\mathbf G_k(\mathbf P_{k+1|N}-\mathbf P_{k+1|k})\mathbf G_k^{\mathsf T} \qquad (S6)$$

The records are band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. The initial values are $\boldsymbol\theta_0=[0,1]$ with standard deviations [0.32, 0.5], and the frame damping is fixed at 0.5%. The tracker was validated on synthetic records with known parameter histories (Section S2.2).

## S2.2 Synthetic validation

The synthetic tests confirm that the joint EKF–smoother recovers what it is designed to recover (Figure S1). With constant parameters it does not drift, and the maximum-likelihood selection chooses the smallest random-walk intensity. Step changes of the stiffness (1.0 → 0.8), of the damper efficiency (1 → 0) or of both during strong shaking are recovered within 0.01–0.02. A tracker restricted to the stiffness factor misreads a damper loss as a 3% stiffness reduction, which confirms that both quantities must be tracked jointly.

![Figure S1. Synthetic validation of the joint EKF–RTS tracker on the 2011-04-07 base input: true and smoothed stiffness factor (top) and damper efficiency (bottom); the stiffness-only tracker is shown for comparison.](figures/fig_v4_tracking_synthetic.png){width=6.5in}

## S2.3 Application to the records

Applied to the records (Figure S2), the tracker shows first that the effective stiffness decreases during strong shaking and partly recovers afterwards. Its logarithm is strongly negatively correlated with the 5-s RMS envelope of the eighth-floor response (TRK_CORR for the 2011 records). This is the within-record counterpart of the amplitude dependence quantified by the hierarchical model, and it indicates an amplitude-dependent, largely reversible mechanism such as friction in nonstructural components and connections.

The permanent shift persists in the quiet parts of the records. The stiffness factor is about TRK_PRE_STRONG in the strong-motion part of the foreshock and TRK_POST_STRONG in the strong-motion parts of the two post-earthquake records, and the post-earthquake values remain well below the pre-earthquake ones in the low-amplitude tails as well. The first-story damper efficiency behaves as expected. During the foreshock it rises from near zero at small amplitude to about one at the peak response (median TRK_ETA_0309 during strong motion), which is the amplitude dependence of the damper seen in time. During the strong motion of both post-earthquake records it stays at TRK_ETA_POST, that is, zero within the model error. The large uncertainty bands in the quiet initial parts show where the records carry no information.

![Figure S2. Within-record tracking (EW): smoothed frame-stiffness factor and first-story damper efficiency with ±2σ bands, and the 5-s RMS envelope of the eighth-floor acceleration.](figures/fig_v4_tracking_EW.png){width=6.5in}

## S2.4 Alternative filters

Within a record, however, the tracked trajectories also absorb model-form error. On the measured records the likelihood-selected random-walk intensity lies at the upper end of the grid, and a channel withheld from the tracker is predicted no better by more elaborate trackers than by the plain filter–smoother. Neither the strong-tracking AEKF of [@r43], nor a two-pass filter–smoother with generalized-likelihood-ratio detection of abrupt parameter jumps, nor AR(1) model-discrepancy states improved this prediction, although the detection scheme reduced the stiffness error after simulated abrupt changes about fourfold. The tracked trajectories are therefore interpreted qualitatively, and the post-earthquake condition is quantified by the record-level analyses of Section 4.5 of the main paper.

An unknown-input (augmented) Kalman filter [@r20] that estimates the first-story damper force directly was also tested. The force acts on a floor without an accelerometer and has no direct feedthrough to the measured accelerations, so its low-frequency content is unobservable and the estimate drifts [@r21]. Validated against the measured force on 2011-03-09, it did not reproduce it, and it is not used.

# References

<!--REFERENCES-->
