
Appendices A–I give the formulation and settings of every method used in the paper, in the order of the stages in Table 3. Appendices C and G describe the two Kalman filters that serve as supporting checks.

# Appendix A. Damper constitutive laws and evidence approximation

For one device with deformation $\delta(t)$ and rate $\dot\delta(t)$, the following force laws are compared:

$$\begin{aligned}&\text{K:}\ f=c\dot\delta+k\delta; \qquad \text{PK:}\ f=c\,\mathrm{sgn}(\dot\delta)|\dot\delta|^{a}+k\delta;\\ &\text{M:}\ \dot f=k_b\left(\dot\delta-f/c\right);\qquad \text{MP:}\ \dot f=k_b\left(\dot\delta-\mathrm{sgn}(f)\,(|f|/c)^{1/a}\right);\\ &\text{SLS:}\ f=k_e\delta+f_M,\ \dot f_M=k_b(\dot\delta-f_M/c);\qquad \text{MG:}\ \text{M driven by}\ \mathcal{B}_g[\delta] \end{aligned} \qquad (A.1)$$

Here $\mathcal B_g$ is the backlash (play) operator with gap $g$. The rate $\dot\delta$ is obtained by central differences and a zero-phase 10-Hz low-pass filter. The Maxwell-type laws are integrated by backward Euler with Newton iterations, which is stable for any exponent $a$.

The parameters (in log scale, except $a$) are estimated by weighted nonlinear least squares, either shared by all records or separate for each record. The log-parameters are unbounded, which corresponds to flat priors on them in Eq. (A.2), and the exponent is bounded to $0.05\le a\le3$. The optimization starts from $c$ = 300 kN·s/m, $k$ = 2 MN/m, $k_b$ = 4 MN/m, $k_e$ = 0.5 MN/m, $a$ = 0.6 and $g$ = 1 mm, with additional starts at $a$ = 0.3, 1 and 2 and at $g$ = 0.2 and 3 mm, and the best solution is retained. The resulting record-specific SLS parameters, which are used in Stage 2, are listed in Table 4. Each record is weighted by the inverse RMS of its force. With the error variance of each record integrated out and $N_{\mathrm{eff},r}=2BT_r$ ($B$ = 10 Hz), the log-evidence is approximated by the Laplace/BIC form

$$\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r} \qquad (A.2)$$

where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $n_\theta$ the number of law parameters and $n_r$ the number of records (one variance each). The ranking of the laws was checked to be unchanged when $N_{\mathrm{eff}}$ is reduced tenfold.

# Appendix B. TMCMC sampling and evidence computation

TMCMC [@ching2007] samples a sequence of tempered densities $p_m(\boldsymbol\theta)\propto p(\mathbf D\mid\boldsymbol\theta)^{\beta_m}p(\boldsymbol\theta)$ with $0=\beta_0<\beta_1<\dots<\beta_M=1$. At each stage, the increment $\beta_{m+1}-\beta_m$ is chosen such that the coefficient of variation of the plausibility weights $w_i=p(\mathbf D\mid\boldsymbol\theta_i)^{\beta_{m+1}-\beta_m}$ equals one. The samples are resampled according to $w_i$ and moved by Metropolis–Hastings steps with a Gaussian proposal whose covariance is $0.04$ times the weighted sample covariance. The evidence is estimated as

$$p(\mathbf D\mid\mathcal M)\approx\prod_{m=0}^{M-1}\frac{1}{N_s}\sum_{i=1}^{N_s}w_i^{(m)} \qquad (B.1)$$

The likelihood is evaluated by exact simulation of the linear model or by fourth-order Runge–Kutta integration of the nonlinear model. The sampler uses $N_s$ = 500 samples per stage and three Metropolis–Hastings steps per sample and stage, and required 8–12 stages. The log-evidence is decomposed into the posterior mean log-likelihood (data fit) and the expected information gain from prior to posterior (complexity penalty) [@muto2008].

# Appendix C. Adaptive extended Kalman filter (baseline cross-check)

The AEKF follows the strong-tracking formulation used in [@r43]. The augmented state is $\mathbf{z}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T},\boldsymbol\theta^{\mathsf T}]^{\mathsf T}$ with $\boldsymbol\theta$ the log-parameters of Section 3.4, modelled as a random walk. With the state matrix $\mathbf{A}(\boldsymbol\theta)$ of Eq. (1), the structural part is propagated exactly over one sample $\Delta t$:

$$\mathbf{s}_{k}=\exp(\mathbf{A}\Delta t)\mathbf{s}_{k-1}+\mathbf{A}^{-1}\left(\exp(\mathbf{A}\Delta t)-\mathbf{I}\right)\mathbf{b}\,\ddot{x}_{g,k-1},\qquad \mathbf{s}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T}]^{\mathsf T} \qquad (C.1)$$

and the transition Jacobian $\mathbf{\Phi}_{k-1}$ with respect to $\boldsymbol\theta$ is evaluated by finite differences. The measurement equation $\mathbf{y}_k=h(\mathbf{z}_k)+\mathbf{v}_k$ contains the absolute accelerations at DOFs 2 and 6 and the drifts of stories 1 and 7. The prediction covariance is inflated by the fading factor

$$\mathbf{P}_k^-=\lambda_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}+\mathbf{Q},\qquad \lambda_k=\max\left(1,\frac{\mathrm{tr}\left[\mathbf{V}_k-\mathbf{H}_k\mathbf{Q}\mathbf{H}_k^{\mathsf T}-\mathbf{R}\right]}{\mathrm{tr}\left[\mathbf{H}_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}\mathbf{H}_k^{\mathsf T}\right]}\right) \qquad (C.2)$$

where $\mathbf{V}_k=(\rho\mathbf{V}_{k-1}+\boldsymbol\varepsilon_k\boldsymbol\varepsilon_k^{\mathsf T})/(1+\rho)$ is the innovation covariance with forgetting factor $\rho=0.95$ [@r39], and $\lambda_k$ is limited to 1.002. The update is

$$\mathbf{K}_k=\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}\left(\mathbf{H}_k\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}+\mathbf{R}\right)^{-1},\quad \hat{\mathbf{z}}_k^+=\hat{\mathbf{z}}_k^-+\mathbf{K}_k\boldsymbol\varepsilon_k,\quad \mathbf{P}_k^+=(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)\mathbf{P}_k^-(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)^{\mathsf T}+\mathbf{K}_k\mathbf{R}\mathbf{K}_k^{\mathsf T} \qquad (C.3)$$

The filter was run at 50 Hz with $\mathbf{R}$ corresponding to 5% RMS noise per channel, $\mathbf{Q}=10^{-9}$ for the log-parameters and an initial parameter standard deviation of 0.5 (in log units) around $k_i=1.5\times10^8$ N/m and $\zeta_f=0.02$.

# Appendix D. Posterior-predictive simulation with stroke-end contact and rupture

Each story $i$ contains the frame spring and dashpot ($k_i$, $c_{f,i}$) and $n_i=4$ devices of the SLS law of Eq. (A.1). The story shear is

$$V_i=k_i\delta_i+c_{f,i}\dot\delta_i+n_i\,\alpha_i(t)\left(k_{e,i}\delta_i+f_{M,i}\right) \qquad (D.1)$$

where $\alpha_i(t)\in\{0,1\}$ indicates an intact device. The Maxwell force $f_{M,i}$ and the piston travel $x_{p,i}$ evolve as

$$\dot f_{M,i}=\begin{cases}k_{b,i}\left(\dot\delta_i-f_{M,i}/c_i\right), & |x_{p,i}|<x_{\mathrm{all},i}\ \text{or}\ \mathrm{sgn}(f_{M,i})\neq\mathrm{sgn}(x_{p,i})\\ \kappa\,k_{b,i}\,\dot\delta_i, & \text{otherwise (contact)}\end{cases}\qquad \dot x_{p,i}=f_{M,i}/c_i\ \text{(no contact)} \qquad (D.2)$$

with $x_{p,i}$ limited to $\pm x_{\mathrm{all},i}$ (24 mm in the first story, 13 mm above). A device ruptures permanently ($\alpha_i=0$) when $|f_{M,i}|>F_{\mathrm{rup},i}$. These rules are deliberately simple. The contact stiffness $\kappa k_{b,i}$ represents the series flexibility of the piston rod, abutment, brace and connection once the piston bears on the end of its travel; since it is not known, $\kappa$ is sampled over a decade above one. Contact persists while the Maxwell force pushes the piston towards the abutment, so unloading from contact is elastic, with the contact stiffness, until the force changes sign, after which the dashpot moves the piston away from the end. No energy is dissipated in contact. Rupture is instantaneous at a force threshold because the field evidence, pistons torn from the cylinders and opened abutments [@r8], indicates a brittle failure of the rod–abutment connection rather than progressive degradation; the threshold is uncertain and is inferred from the damage pattern. The equations are integrated by a fourth-order Runge–Kutta scheme with two substeps per 0.01-s input sample and linear interpolation of the input. The integrator was verified against the exact solution of the linear Maxwell model (error below 0.5%). With contact and rupture, the results were checked with 4 and 8 substeps (Section 4.4).

The frame parameters are drawn from the TMCMC posterior on the 2011-03-09 record, identified with the same damper law. The damper parameters are $\ln\theta=(1-\lambda)\ln\theta_{2010}+\lambda\ln\theta_{0309}$, $\lambda\sim\mathcal U(0,1)$. The other inputs are $\ln\kappa\sim\mathcal U(0,\ln10)$, $F_{\mathrm{rup},1}\sim\mathcal U(200,600)$ kN, $F_{\mathrm{rup},2..7}\sim\mathcal U(100,400)$ kN (one value shared by all upper stories), and an initial first-story piston offset of −2.2 mm. In total, 4000 samples are simulated.

The observation $O$ = {first-story devices ruptured, no upper-story device ruptured} is used as binary data, with likelihood $p(O\mid\boldsymbol\vartheta)=\mathbb 1[O(\boldsymbol\vartheta)]$. Retaining the samples that reproduce $O$ is exact rejection sampling from the posterior $p(\boldsymbol\vartheta\mid O)$ (approximate Bayesian computation with zero tolerance). The posterior of the rupture capacities, the rupture time and the conditional demands are computed from these samples.

The same model is run with the mainshock record scaled by 0.05–1.0 (200 samples per scale). The probabilities of reaching the stroke end and of rupture are recorded as functions of the scaled peak base acceleration.

# Appendix E. Upper-substructure model

For stories 3–7 (DOFs 3–7) the measured absolute acceleration of the fourth floor (DOF 2), $\ddot x_4^{\mathrm{abs}}$, is the base input:

$$\mathbf M_U\ddot{\mathbf x}_U+\mathbf C_U\dot{\mathbf x}_U+\mathbf K_U\mathbf x_U=-\mathbf M_U\mathbf 1\,\ddot x_4^{\mathrm{abs}},\qquad \mathbf K_U=\mathrm{chain}\left(s_U k_{3..7}+n k_d\right) \qquad (E.1)$$

Here $\mathbf x_U$ is the displacement relative to the fourth floor, and $\mathbf C_U$ is assembled in the same way from the frame damping and the dampers. The upper-story dampers use the Kelvin law measured by the eighth-story damper in the same record. The reasons for using the Kelvin rather than the SLS law in Stage 3 are given in Section 3.6, and the effect of the upper-story damper assumption is examined in Section 4.9. The outputs are the absolute eighth-floor acceleration and the seventh-story deformation. Because the input is measured, the substructure is independent of the first-story dampers, of the lower stories and of the foundation. The unknowns $s_U$ and $\zeta_f$ are sampled by TMCMC with the likelihood of Eq. (4), with $N_{\mathrm{eff}}$ calibrated from a pilot run.

# Appendix F. Hierarchical amplitude-dependent stiffness model

Each record (50 Hz, band-pass 0.2–10 Hz) is divided into windows of $L$ = 20 s with a 10-s step (non-overlapping windows of 10, 20 and 30 s in the sensitivity check of Section 4.5). Windows whose eighth-floor RMS acceleration is below 30% of the largest window RMS are discarded. For a grid of stiffness factors (121 values, logarithmically spaced on [0.55, 1.3]) and frame damping ratios {0.3, 0.6, 1.2}%, the response in a window starting at sample $t_0$ is

$$\hat{\mathbf y}_t=\mathbf C\mathbf A_d^{\,t}\mathbf x_{0}+\mathbf y^{f}_t,\qquad t=0,\dots,L-1 \qquad (F.1)$$

where $\mathbf y^f$ is the forced response from rest and $\mathbf x_0$ the unknown state at the window start. Because Eq. (F.1) is linear in $\mathbf x_0$, $\mathbf x_0$ is eliminated by weighted linear least squares (variable projection), and no burn-in period is needed. The likelihood of each grid point follows Eq. (4), with $N_{\mathrm{eff},j}=L/\tau_j$ from the residual autocorrelation at the best grid point. The damping ratio is marginalised, and the mean $y_w$ and standard deviation $s_w$ of $\ln s_k$ are computed under a uniform prior on $\ln s_k$. The first-story dampers are included with their measured Kelvin law before the mainshock and removed after it.

Eq. (6) is sampled by Metropolis-within-Gibbs with 40 000 iterations, of which the first quarter is discarded and every tenth is retained. In each iteration, the regression coefficients $(a,b,g)$ are drawn from their Gaussian full conditional (flat prior, weights $1/(s_w^2+\sigma^2)$), each event effect $u_e$ is drawn from its Gaussian full conditional, and $\tau$ and $\sigma$ are updated by random-walk Metropolis steps on the log scale with half-normal priors of scale 0.1.

# Appendix G. Joint state–parameter EKF and RTS smoother (within-record check)

The augmented state is $\mathbf z_k=[\mathbf s_k^{\mathsf T},\boldsymbol\theta_k^{\mathsf T}]^{\mathsf T}$, with $\mathbf s=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$ and $\boldsymbol\theta=[\ln s_k,\eta]^{\mathsf T}$. The transition and measurement equations are

$$\mathbf s_{k+1}=\mathbf A_d(\boldsymbol\theta_k)\mathbf s_k+\mathbf b_d(\boldsymbol\theta_k)\ddot x_{g,k}+\mathbf w_{s,k},\quad \boldsymbol\theta_{k+1}=\boldsymbol\theta_k+\mathbf w_{\theta,k},\quad \mathbf y_k=\mathbf C(\boldsymbol\theta_k)\mathbf s_k+\mathbf v_k \qquad (G.1)$$

where $\mathbf A_d=\exp(\mathbf A\Delta t)$ and $\mathbf b_d=\mathbf A^{-1}(\mathbf A_d-\mathbf I)\mathbf b$ are the exact zero-order-hold matrices. The outputs are the absolute accelerations of the fourth and eighth floors and the seventh-story deformation. The prediction and update steps are those of the standard EKF. The Jacobians $\mathbf F_k=\partial\mathbf z_{k+1}/\partial\mathbf z_k$ and $\mathbf H_k=\partial\mathbf y_k/\partial\mathbf z_k$ are exact with respect to $\mathbf s$ and obtained by forward finite differences ($\epsilon=10^{-4}$) with respect to $\boldsymbol\theta$. The covariance update uses the Joseph form.

$\mathbf R=\mathrm{diag}\big((r\,\mathrm{RMS}_j)^2\big)$ represents measurement and model error. $\mathbf Q=\mathrm{diag}(q_x\Delta t^2\mathbf I_7,q_x\mathbf I_7,q\Delta t\,\mathbf I_2)$ has $q_x=10^{-10}$. The intensities $(q,r)$ are selected from the grid $q\in\{10^{-5},10^{-4},10^{-3}\}$, $r\in\{0.1,0.2,0.3\}$ (extended to $q\in\{10^{-6},\dots,10^{-1}\}$, $r\in\{0.03,\dots,0.3\}$ in the check of Section 4.6) by maximising the innovation log-likelihood

$$\ln p(\mathbf y_{1:N}\mid q,r)=-\frac12\sum_{k}\left[\boldsymbol\varepsilon_k^{\mathsf T}\mathbf S_k^{-1}\boldsymbol\varepsilon_k+\ln\det(2\pi\mathbf S_k)\right] \qquad (G.2)$$

where $\boldsymbol\varepsilon_k$ are the innovations and $\mathbf S_k$ their covariances.

The filtered estimates are refined by the Rauch–Tung–Striebel recursion

$$\mathbf G_k=\mathbf P_{k|k}\mathbf F_{k+1}^{\mathsf T}\mathbf P_{k+1|k}^{-1},\quad \mathbf z_{k|N}=\mathbf z_{k|k}+\mathbf G_k(\mathbf z_{k+1|N}-\mathbf z_{k+1|k}),\quad \mathbf P_{k|N}=\mathbf P_{k|k}+\mathbf G_k(\mathbf P_{k+1|N}-\mathbf P_{k+1|k})\mathbf G_k^{\mathsf T} \qquad (G.3)$$

The records are band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. The initial values are $\boldsymbol\theta_0=[0,1]$ with standard deviations [0.32, 0.5], and the frame damping is fixed at 0.5%. The tracker was validated on synthetic records with known parameter histories (Section 4.6).

# Appendix H. Validation metrics

The normalized error of a channel is $\mathrm{NRMSE}=\lVert\mathbf y-\hat{\mathbf y}\rVert_2/\lVert\mathbf y\rVert_2$, with $\hat{\mathbf y}$ the median prediction. In the blind cross-event predictions, 200 posterior samples of the source record are simulated with the target base input, using the damper laws of the source record.

In the conventional construction (M0), the 90% predictive interval adds to each sample a Gaussian error with standard deviation $\mathrm{NRMSE}_{\mathrm{src},j}\,\mathrm{RMS}(\hat{\mathbf y}_j)$, where $\mathrm{NRMSE}_{\mathrm{src},j}$ is the error of the source record's own fit. The coverage is the fraction of target samples inside the interval. The other constructions and the interval score are defined in Appendix I.

In the leave-one-sensor-out test, the class C6 posterior is identified from two channels and the median prediction of the third channel is compared with its NRMSE when it is used in the identification.

# Appendix I. Blind prediction with embedded stiffness variability

The hierarchical model of Appendix F is extended by amplitude slopes that depend on the structural state,

$$y_w=a+b_{\mathrm{pre}}\,x_w\,(1-p_e)+g\,p_e+b_{\mathrm{post}}\,x_w\,p_e+u_e+\varepsilon_w \qquad (I.1)$$

with $x_w=\ln(A_w/A_{\mathrm{ref}})$, $p_e=1$ for the post-earthquake records and 0 otherwise, $u_e\sim N(0,\tau^2)$ and $\varepsilon_w\sim N(0,s_w^2+\sigma^2)$. Both slopes have Gaussian priors $N(0,0.05^2)$, so that a slope informed by a single record remains uncertain, and the model is sampled as in Appendix F.

For a blind prediction of a target record $e^*$ from a source record $e$, Eq. (I.1) is refitted without the windows of $e^*$. Each of $B$ = 200 posterior samples of the best class of the source record is combined with a joint sample of the hierarchical parameters, and the stiffness factors of the lower and upper stories are made piecewise constant over segments of 10 s:

$$\ln s_{L,U}(t)=\ln s_{L,U}^{(e)}+b_{p_e}\left[\bar x(t)-\bar x_e\right]+\left(u_{e^*}-u_e\right)+\varepsilon(t),\quad u_{e^*}\sim N(0,\tau^2),\ \varepsilon(t)\sim N(0,\sigma^2) \qquad (I.2)$$

Here $\bar x(t)$ is the logarithm of the RMS eighth-floor acceleration in a 20-s window centred on the segment, taken from the predicted median response and updated once, and $\bar x_e$ is the energy-weighted mean window amplitude of the source record. Both are limited to the amplitude range of the windows used in the fit, so the log-linear law is not extrapolated. The slope $b_{p_e}$ belongs to the structural state of the source record, that is, to the hypothesis being tested. Within each segment the response is simulated exactly by zero-order hold, with state continuity across segments.

The predictive distribution of channel $j$ adds a Gaussian error,

$$\tilde y_j(t)=\hat y_j(t)+c_j\,r_j(t)\,\xi_j(t),\qquad \xi_j(t)\sim N(0,1) \qquad (I.3)$$

where $r_j$ is the RMS of the predicted median (M1, M3) or its 2-s moving RMS (M2, M4), and $c_j$ is chosen so that the 90% interval of the source record's own prediction covers 90% of its samples. For this self-prediction the new-event term of Eq. (I.2) is omitted. M1 and M2 use constant stiffness factors, M3 and M4 use Eq. (I.2), and no target response is used in any construction. The interval score of a central $(1-\alpha)$ interval $[l,u]$ is

$$S=(u-l)+\frac{2}{\alpha}(l-y)\,\mathbb{1}(y<l)+\frac{2}{\alpha}(y-u)\,\mathbb{1}(y>u) \qquad (I.4)$$

averaged over time and normalized by the RMS of the measured response [@gneiting2007]. It rewards narrow intervals and penalizes observations that fall outside them.

# CRediT authorship contribution statement

**Rui Zhang:** Writing – original draft, Visualization, Validation, Software, Methodology, Investigation, Formal analysis, Data curation, Conceptualization. **Songtao Xue:** Writing – review & editing, Supervision, Resources, Project administration, Data curation, Conceptualization. **Kangqian Xu:** Writing – review & editing, Project administration, Methodology, Funding acquisition. **Zhuoran Yi:** Writing – review & editing, Validation, Investigation. **Liyu Xie:** Writing – review & editing, Validation, Supervision, Resources, Data curation.

# Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

# Data availability

Data and code will be made available on request.

# Funding

This work was supported by the Shandong Provincial Natural Science Foundation [grant number ZR2025QC505] and the National Natural Science Foundation of China [grant number 52608507].

# Acknowledgements

The authors gratefully acknowledge Tongji University for providing the research environment, monitoring data and academic support during the first author's master's study, in which the data acquisition and the initial methodological development of this work were carried out. The re-analysis and revision of the study were carried out at UCLouvain.

# References

<!--REFERENCES-->
