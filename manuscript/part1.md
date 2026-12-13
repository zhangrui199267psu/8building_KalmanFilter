---
title: "Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake"
---

::: {custom-style="Author"}
Rui Zhang^a,b^, Songtao Xue^a,c^, Kangqian Xu^d,\*^, Zhuoran Yi^a,e^, Liyu Xie^a^

^a^ Department of Disaster Mitigation for Structures, Tongji University, 1239 Siping Road, Shanghai 200092, China

^b^ Institute of Mechanics, Materials and Civil Engineering (iMMC), Université catholique de Louvain (UCLouvain), Place du Levant 1, 1348 Louvain-la-Neuve, Belgium

^c^ Department of Architecture, Tohoku Institute of Technology, 35-1 Yagiyama Kasumi-cho, Taihaku-ku, Sendai 982-8577, Japan

^d^ School of Civil Engineering, Qingdao University of Technology, 777 Jialingjiang East Road, Huangdao District, Qingdao 266520, China

^e^ Department of Architecture and Building Science, Tohoku University, 6-6 Aramaki Aza Aoba, Aoba-ku, Sendai 980-8579, Japan

\* Corresponding author: Kangqian Xu, School of Civil Engineering, Qingdao University of Technology, 777 Jialingjiang East Road, Huangdao District, Qingdao 266520, China. E-mail: xukangqian\@qut.edu.cn

:::

# Abstract

Strong earthquakes often disable the monitoring systems that should document them, so damage to supplemental dampers must be inferred from incomplete records. This paper presents a staged Bayesian forensic assessment of an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, while a power outage prevented recording the mainshock. Six records with direct damper measurements are combined through kinematic sensor checks, evidence-based damper-law selection, Bayesian identification, a posterior-predictive mainshock reconstruction with stroke-end contact and rupture conditioned on the observed damage, model-class selection, a hierarchical amplitude-dependent stiffness model and blind cross-event predictions. The first-story dampers entered their cushion zone during the foreshock. The reconstructed mainshock piston-travel demand had a median of I4_XP1_MED mm against an allowable 24 mm, and rupture occurred about I4_TR_MED s into the record. After the mainshock, "damper loss only" and "frame softening only" are decisively rejected: the records require the lost dampers together with a distributed reduction of about 20% in effective stiffness at equal amplitude (post-to-pre ratio HIER_RATIO east–west, NS_RATIO north–south), also present in an upper substructure unaffected by the first story and soil. The frequency drop is therefore caused mainly by distributed stiffness loss, not by the damper failure. Propagating the stiffness variability between events raises the coverage of blind 90% predictive intervals from CALB_COV_CUR to CALB_COV_PROP. Damper stroke margins should be checked against long-duration ground motions, and frequency changes alone cannot reveal damper failure.

**Keywords:** Oil dampers; Forensic engineering; Structural health monitoring; Bayesian model updating; Model class selection; Hierarchical Bayesian modelling; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated in shaking-table tests and numerical simulations [@r3;@r4;@r5]. Evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage [@r6]. A forensic assessment must then infer the state of the devices, the demand of the unrecorded event and the cause of any change in the structure from a few records before and after it, and these quantities are easily confounded. Frequency changes, the most common indicator, are ambiguous: natural frequencies wander with amplitude and time [@clinton], real damage in full-scale tests changes them only slightly [@ji2011], and controlled buildings show such changes before, during and after strong events [@dan].

The 2011 Great East Japan Earthquake (GEJE) provided a rare negative case. While reconnaissance found generally good performance of response-controlled buildings [@r6], all first-story oil dampers of an eight-story steel building of Tohoku Institute of Technology in Sendai ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, and the frame showed no significant visible damage [@r7;@r8]. The design report documents the damping system [@r44]. Cao et al. [@r7] reported the damage, Qiu [@qiu] analysed the records and simulated the mainshock with a finite-element model, Xie et al. [@r8] attributed the failure to insufficient stroke and collision of the piston with the abutment, and Cao et al. [@r9] proposed a retrofit. Tong et al. examined the dynamic properties before and after the earthquake [@r10], long-term monitoring [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and floor-wise damping [@r13].

Three questions remain open. First, the mainshock demand on the dampers has only been estimated by single deterministic simulations (60–77 mm in the first story [@r7;@r8;@qiu]) with a damper law chosen by assumption, and the uncertainty of the demand and the time of rupture have not been quantified. Second, the frequency drop after the earthquake has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although the finite-element model of Qiu [@qiu] indicates that removing the dampers changes the first frequency by less than 1%, and no study has separated damper loss from a change of the frame by a formal test. Third, the models of the building have been checked only against the records used to identify them, so the uncertainty of predictions from one record to another is unknown.

System identification provides the tools. When the damper model is known, Kalman filter (KF)-based parameter estimation is widely used [@r14;@r15;@r16;@r17;@r18]; when it is unknown, damper forces can be treated as unknown inputs [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29], and adaptive filters reduce the sensitivity to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. Bayesian model updating [@beck] quantifies parameter uncertainty and ranks model classes by their evidence [@ching2007;@muto2008], hierarchical formulations pool data sets with amplitude-dependent parameters [@behmanesh2015;@song2019], substructure identification uses measured interface motion [@koh1991], and correlated prediction errors must be accounted for [@simoen2013]. Maxwell-type models with series stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle [@miyamoto2010;@scozzese2021]. These tools have not been combined for a damped building with incomplete records.

This paper combines them in a staged Bayesian assessment of the Sendai building, in which each method is chosen for the data available at that stage. The state and law of the dampers are established from their sensors, the frame is identified with explicit dampers, the unrecorded mainshock is reconstructed by posterior-predictive simulation with stroke-end contact and rupture conditioned on the observed damage, the change across the mainshock is diagnosed by model-class selection and a hierarchical amplitude-dependent model, and the conclusions are tested by blind predictions whose intervals embed the stiffness variability between events. The study quantifies probabilistically when the dampers reached their stroke end and ruptured, shows by formal tests that the frequency drop was caused mainly by a distributed loss of stiffness rather than by the damper failure, and shows how blind predictions must be constructed to have calibrated uncertainty. Section 2 describes the building and the data, Section 3 the methods and Section 4 the results. Section 5 discusses them and Section 6 concludes.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building completed in 2003 (Figure 1a), approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south, NS). The first two stories form an 8 m atrium, treated as one story; the upper stories are 3.8 m high. The floor masses, derived from the structural drawings, are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof. Oil dampers are installed in every story through chevron braces, four per story in the EW direction (Figure 1b, c). According to the design report, they are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [@r44] (Figure 1d); their mechanical limits are listed in Table 1. Forced-vibration tests reported in the design report show that the dampers raise the first frequency by only about 7% at very small amplitude [@r44]. The rated maximum resistances are used as nominal capacities; the higher orifice design forces of 300 and 200 kN fall within the range considered for the rupture capacity in Section 3.4.

![Figure 1. The eight-story steel building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) dimensions of the oil damper (adapted from [@r44]).](media/fig1_combined.png){width=6.5in}


Table 1. Mechanical capacity of a single oil damper (design documentation [@r44]).

| Location | Piston stroke (mm) | Cushion (mm) | Allowable deformation (mm) | Nominal force capacity (kN) |
|---|---|---|---|---|
| First story (1–2F) | 16 | 8 | 24 | 200 |
| Upper stories (3F–8F) | 8 | 5 | 13 | 100 |

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration at the first floor was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers failed mechanically, with the piston rods separated from the cylinders and extensive oil leakage (Figure 2). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [@r7] and, according to later reports, at the fourth story [@r8;@qiu]. No significant visible damage to the steel frame was reported [@r7;@r8].

![Figure 2. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first story and in the eighth story. The power failed during the mainshock; its first-floor acceleration was retrieved from a separate strong-motion recorder. Table 2 summarizes the records. The 2010-06-13 and 2011-03-24 events had practically the same base acceleration, and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock. The dampers were modified from 2012 onwards [@r9;@r10], so the 2015 record is used only descriptively.

Table 2. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device.

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

# 3. Staged Bayesian assessment

## 3.1 Overview

The assessment is organized by the data available for this building, which are typical of a monitored damped building after a strong earthquake: a few records before and after the event, device measurements, the base motion of the main event and an observed damage pattern, but no structural response during the event. Stage 0 checks the state of the devices and their design law against the device sensors. Stage 1 identifies the frame with explicit devices from the pre-event records. Stage 2 propagates this posterior through the unrecorded event and conditions it on the observed damage. Stage 3 diagnoses the change between the pre- and post-event records, and Stage 4 tests the conclusions by blind predictions between records. The posteriors of Stages 1 and 3 are propagated to Stages 2 and 4, and the damper law, frame shape and preprocessing are passed on as fixed inputs whose influence is examined by sensitivity analyses. Each stage has supporting checks with independent estimators or data: output-error and adaptive Kalman estimates for Stage 1, an equivalent-linear reconstruction and alternative damper laws for Stage 2, a substructure identification and within-record tracking for Stage 3, and leave-one-sensor-out tests, sensitivity analyses and the second horizontal direction for Stages 3 and 4.

## 3.2 Structural model with explicit dampers

Each horizontal direction is represented by a seven-degree-of-freedom (DOF) shear model (Figure 3) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and the frame and damper matrices are assembled in chain form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$, with $n_i=4$ dampers per story. The frame damping is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$. DOF 1 is the third floor (top of the atrium story), DOFs 2–6 are the fourth to eighth floors and DOF 7 is the roof, so the measured accelerations correspond to the base, DOF 2 and DOF 6, and the first- and eighth-story dampers measure the drifts of stories 1 and 7. The damper deformation is taken equal to the story drift $\delta_i$ (the measured first-story damper deformation matches the modelled drift with a regression slope of 1.00), and the equivalent linear (Kelvin) force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

![Figure 3. (a) Seven-degree-of-freedom shear model with frame and damper elements, sensor locations and the substructure interface at the fourth floor; (b) upper substructure (stories 3–7) driven by the measured fourth-floor acceleration.](figures/fig_v4_model.png){width=6.0in}

## 3.3 Stage 0: device state and damper law

Because a failed or disconnected device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics. The deformation of the first-story damper is compared with the fourth-floor displacement relative to the base obtained by double integration of the measured accelerations (0.2–10 Hz), and the static offsets of the force and deformation channels before each event are tracked across records. For every record with a healthy damper channel, the equivalent Kelvin properties of Eq. (2) are estimated by linear least squares from the measured force, deformation and differentiated velocity, together with their standard errors and coefficient of determination $R^2$.

The damper law is not selected from generic candidates but taken from the mechanical model developed for these devices at the design stage [@r44]. From sinusoidal tests of a half-scale device, the design report splits the resistance of the sealed oil damper into two components. The shear resistance of the viscoelastic seal is represented by a four-element model, a Kelvin solid in parallel with a Maxwell fluid. The internal-pressure resistance of the oil is represented by a Maxwell fluid whose spring is the elastic deformation of the seal and whose dashpot is the turbulent flow through the orifice, for which the pressure difference grows approximately with the square of the flow velocity. The design report verified both components against the tests and used them in multi-degree-of-freedom simulations of the building. In the installed device, the brace and connection add a further flexibility in series. The simplest form of this design model that keeps its structure is the standard linear solid (SLS), in which the seal and orifice dashpots are lumped into one dashpot $c$, the series flexibilities of the seal, oil column, brace and connection into one stiffness $k_b$, and the parallel stiffness of the seal into a spring $k_e$. With deformation $\delta(t)$ and rate $\dot\delta(t)$ of one device,

$$f=k_e\delta+f_M,\qquad \dot f_M=k_b\left(\dot\delta-f_M/c\right) \qquad (3)$$

where $f_M$ is the force of the Maxwell branch. The rate $\dot\delta$ is obtained by central differences and a zero-phase 10-Hz low-pass filter. The law is integrated by backward Euler with Newton iterations, which is stable also for the nonlinear dashpots below. The parameters, in log scale, are estimated by weighted nonlinear least squares, either shared by all records or separate for each record, with each record weighted by the inverse RMS of its force. The log-parameters are unbounded, which corresponds to flat priors on them. The optimization starts from $c$ = 300 kN·s/m, $k_b$ = 4 MN/m and $k_e$ = 0.5 MN/m, with additional starting points, and the best solution is retained.

Two simplifications of the design model are checked against the measured forces. The linear dashpot is checked by replacing it, in the Kelvin and Maxwell laws, by a power-law dashpot with a free exponent $a$ ($0.05\le a\le3$), which equals 2 for the turbulent law. This gives the power-law Kelvin law, $f=c\,\mathrm{sgn}(\dot\delta)|\dot\delta|^{a}+k\delta$ (PK), and the Maxwell law with a power-law dashpot, $\dot f=k_b\left(\dot\delta-\mathrm{sgn}(f)\,(|f|/c)^{1/a}\right)$ (MP). The series stiffness and the parallel spring are checked by the Kelvin law, $f=c\dot\delta+k\delta$ (K), and the Maxwell law, $\dot f=k_b(\dot\delta-f/c)$ (M), which omit one of them. A Maxwell law driven by a backlash operator with gap $g$ (MG) represents play in the connection. The exponent starts at 0.3, 0.6, 1 and 2 and the gap at 0.2, 1 and 3 mm. With the error variance of each record integrated out, the alternatives are compared by the Laplace (BIC) approximation of the log-evidence,

$$\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r} \qquad (4)$$

where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $N_{\mathrm{eff},r}=2BT_r$ its effective number of samples for bandwidth $B$ = 10 Hz and duration $T_r$, $n_\theta$ the number of law parameters and $n_r$ the number of records (one variance each). The comparison is unchanged when $N_{\mathrm{eff}}$ is reduced tenfold.

The SLS is used in the reconstruction of Stage 2. The change diagnosis of Stage 3 uses the equivalent Kelvin law instead, because it keeps the model linear, so that the many likelihood evaluations of the evidence computation and of the window analysis can use exact discrete-time simulation and the elimination of the initial state. In the band of the first mode before and after the mainshock (0.7–0.9 Hz), the magnitude of the complex stiffness of the fitted SLS lies within 0.95–1.11 times that of the Kelvin fit for every device and record. The loss stiffness differs more, by factors of 1.1–1.3 for the post-earthquake eighth-story fits and up to 2.3 for the poorly fitted 2010 eighth-story record ($R^2$ = 0.68–0.72). Section 4.4 shows that the conclusions hold even when the upper-story dampers are removed altogether, which bounds the effect of this simplification.

## 3.4 Stage 1: baseline identification

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are identified from the two pre-earthquake records, with the dampers modelled explicitly and their properties fixed to the Stage 0 values for the same event. Stories 3–4 and 5–6 share stiffness parameters because they have the same member sections, which improves identifiability without affecting the fit. The measured fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations are used, band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. A fast reference estimate minimizes the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (5)$$

over the channels $j$. Its covariance is approximated by $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$, with $\mathbf{J}$ the Jacobian of the weighted residuals and $\hat\sigma^2$ the residual variance scaled to the effective number of independent samples ($2BT$ per channel), which accounts for the correlation of band-limited residuals [@ljung]. This estimate also provides the equivalent-linear model of Stage 2. The quality of fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

The core estimator is transitional Markov chain Monte Carlo (TMCMC) [@ching2007], which samples the posterior of the parameters. The prediction errors are assumed Gaussian with an unknown variance per channel $j$, which is integrated out under a Jeffreys prior, so that the log-likelihood is

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (6)$$

The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for the temporal correlation of errors dominated by model-form error [@simoen2013]. TMCMC samples a sequence of tempered densities $p_m(\boldsymbol\theta)\propto p(\mathbf D\mid\boldsymbol\theta)^{\beta_m}p(\boldsymbol\theta)$ with $0=\beta_0<\beta_1<\dots<\beta_M=1$. At each stage, the increment $\beta_{m+1}-\beta_m$ is chosen such that the coefficient of variation of the plausibility weights $w_i=p(\mathbf D\mid\boldsymbol\theta_i)^{\beta_{m+1}-\beta_m}$ equals one. The samples are resampled according to $w_i$ and moved by Metropolis–Hastings steps with a Gaussian proposal whose covariance is 0.04 times the weighted sample covariance. The evidence used for model-class selection is estimated as

$$p(\mathbf D\mid\mathcal M)\approx\prod_{m=0}^{M-1}\frac{1}{N_s}\sum_{i=1}^{N_s}w_i^{(m)} \qquad (7)$$

The likelihood is evaluated by exact simulation of the linear model or by fourth-order Runge–Kutta integration of the nonlinear model. The sampler uses $N_s$ = 500 samples per stage and three Metropolis–Hastings steps per sample and stage, and required 8–12 stages. The log-evidence is decomposed into the posterior mean log-likelihood (data fit) and the expected information gain from prior to posterior (complexity penalty) [@muto2008].

As a cross-check, the same model is identified with an adaptive extended Kalman filter (AEKF) in the strong-tracking formulation of [@r43]. The augmented state is $\mathbf{z}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T},\boldsymbol\theta^{\mathsf T}]^{\mathsf T}$, with the log-parameters modelled as a random walk. With the state matrix $\mathbf{A}(\boldsymbol\theta)$ of Eq. (1), the structural part is propagated exactly over one sample $\Delta t$,

$$\mathbf{s}_{k}=\exp(\mathbf{A}\Delta t)\mathbf{s}_{k-1}+\mathbf{A}^{-1}\left(\exp(\mathbf{A}\Delta t)-\mathbf{I}\right)\mathbf{b}\,\ddot{x}_{g,k-1},\qquad \mathbf{s}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T}]^{\mathsf T} \qquad (8)$$

and the transition Jacobian $\mathbf{\Phi}_{k-1}$ with respect to $\boldsymbol\theta$ is evaluated by finite differences. The measurement equation $\mathbf{y}_k=h(\mathbf{z}_k)+\mathbf{v}_k$ contains the absolute accelerations at DOFs 2 and 6 and the drifts of stories 1 and 7. The prediction covariance is inflated by a strong-tracking fading factor [@r39;@r43],

$$\mathbf{P}_k^-=\lambda_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}+\mathbf{Q},\qquad \lambda_k=\max\left(1,\frac{\mathrm{tr}\left[\mathbf{V}_k-\mathbf{H}_k\mathbf{Q}\mathbf{H}_k^{\mathsf T}-\mathbf{R}\right]}{\mathrm{tr}\left[\mathbf{H}_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}\mathbf{H}_k^{\mathsf T}\right]}\right) \qquad (9)$$

where $\mathbf{V}_k=(\rho\mathbf{V}_{k-1}+\boldsymbol\varepsilon_k\boldsymbol\varepsilon_k^{\mathsf T})/(1+\rho)$ is the innovation covariance with forgetting factor $\rho=0.95$, and $\lambda_k$ is limited to 1.002. The update is

$$\mathbf{K}_k=\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}\left(\mathbf{H}_k\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}+\mathbf{R}\right)^{-1},\quad \hat{\mathbf{z}}_k^+=\hat{\mathbf{z}}_k^-+\mathbf{K}_k\boldsymbol\varepsilon_k,\quad \mathbf{P}_k^+=(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)\mathbf{P}_k^-(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)^{\mathsf T}+\mathbf{K}_k\mathbf{R}\mathbf{K}_k^{\mathsf T} \qquad (10)$$

The filter was run at 50 Hz with $\mathbf{R}$ corresponding to 5% RMS noise per channel, $\mathbf{Q}=10^{-9}$ for the log-parameters and an initial parameter standard deviation of 0.5 (in log units) around $k_i=1.5\times10^8$ N/m and $\zeta_f=0.02$. All estimators were verified on synthetic data generated with the identified model and a broadband input.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz) drives two models. The equivalent-linear reference model uses the Kelvin dampers and the output-error baseline. Its uncertainty is propagated by Monte Carlo simulation (300 samples), with frame parameters sampled from $\boldsymbol\theta$ and $4\boldsymbol{\Sigma}_\theta$ and damper properties sampled between the two measured pre-earthquake states. The model identified from the independent 2010 record serves as an alternative baseline, and a progressive variant removes the first-story dampers once their deformation first exceeds 24 mm.

The posterior-predictive model contains, in each story $i$, the frame spring and dashpot ($k_i$, $c_{f,i}$) and $n_i=4$ devices of the SLS law of Eq. (3). The story shear is

$$V_i=k_i\delta_i+c_{f,i}\dot\delta_i+n_i\,\alpha_i(t)\left(k_{e,i}\delta_i+f_{M,i}\right) \qquad (11)$$

where $\alpha_i(t)\in\{0,1\}$ indicates an intact device. The Maxwell force $f_{M,i}$ and the piston travel $x_{p,i}$ evolve as

$$\dot f_{M,i}=\begin{cases}k_{b,i}\left(\dot\delta_i-f_{M,i}/c_i\right), & |x_{p,i}|<x_{\mathrm{all},i}\ \text{or}\ \mathrm{sgn}(f_{M,i})\neq\mathrm{sgn}(x_{p,i})\\ \kappa\,k_{b,i}\,\dot\delta_i, & \text{otherwise (contact)}\end{cases}\qquad \dot x_{p,i}=f_{M,i}/c_i\ \text{(no contact)} \qquad (12)$$

with $x_{p,i}$ limited to $\pm x_{\mathrm{all},i}$ (24 mm in the first story, 13 mm above). A device ruptures permanently ($\alpha_i=0$) when $|f_{M,i}|>F_{\mathrm{rup},i}$. These rules are deliberately simple. The contact stiffness $\kappa k_{b,i}$ represents the series flexibility of the piston rod, abutment, brace and connection once the piston bears on the end of its travel; since it is not known, $\kappa$ is sampled over a decade above one. Contact persists while the Maxwell force pushes the piston towards the abutment, so unloading from contact is elastic, with the contact stiffness, until the force changes sign, after which the dashpot moves the piston away from the end. No energy is dissipated in contact. Rupture is instantaneous at a force threshold because the field evidence, pistons torn from the cylinders and opened abutments [@r8], indicates a brittle failure of the rod–abutment connection rather than progressive degradation; the threshold is uncertain and is inferred from the damage pattern. The equations are integrated by a fourth-order Runge–Kutta scheme with two substeps per 0.01-s input sample and linear interpolation of the input. The integrator was verified against the exact solution of the linear Maxwell model (error below 0.5%), and the results with contact and rupture were checked with 4 and 8 substeps.

The frame parameters are drawn from the TMCMC posterior on the 2011-03-09 record, identified with the same damper law. The damper parameters are $\ln\theta=(1-\lambda)\ln\theta_{2010}+\lambda\ln\theta_{0309}$, $\lambda\sim\mathcal U(0,1)$. The other inputs are $\ln\kappa\sim\mathcal U(0,\ln10)$, $F_{\mathrm{rup},1}\sim\mathcal U(200,600)$ kN, $F_{\mathrm{rup},2..7}\sim\mathcal U(100,400)$ kN (one value shared by all upper stories), and an initial first-story piston offset of −2.2 mm. In total, 4000 samples are simulated.

The observation $O$ = {first-story devices ruptured, no upper-story device ruptured} is used as binary data, with likelihood $p(O\mid\boldsymbol\vartheta)=\mathbb 1[O(\boldsymbol\vartheta)]$. Retaining the samples that reproduce $O$ is exact rejection sampling from the posterior $p(\boldsymbol\vartheta\mid O)$, that is, approximate Bayesian computation with zero tolerance. The posterior of the rupture capacities, the rupture time and the conditional demands are computed from these samples. For fragility curves, the same model is run with the mainshock record scaled by 0.05–1.0 (200 samples per scale), and the probabilities of reaching the stroke end and of rupture are recorded as functions of the scaled peak base acceleration.

## 3.6 Stage 3: change diagnosis

For each record, seven model classes are compared by their evidence. All classes share the frame shape identified on 2011-03-09 and the frame damping ratio as a free nuisance parameter. The upper-story dampers use the Kelvin law measured by the eighth-story damper in the same record. The first-story damper contribution is scaled by an efficiency factor $\eta$ (uniform prior on [0, 1.5]) relative to the Kelvin law of the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07). The frame stiffness is scaled globally ($s_k$) or separately for stories 1–2, from the base to the fourth floor ($s_L$), and stories 3–7, from the fourth floor to the roof ($s_U$), with log-uniform priors. Class C0 assumes no change. Class C1 allows only the damper efficiency to change, and class C2 only the frame stiffness. Class C3 removes the first-story dampers ($\eta=0$) and scales the global frame stiffness, and class C4 estimates $\eta$ and $s_k$ together. Classes C5 and C6 estimate the lower- and upper-story stiffness factors separately, with $\eta$ free in C5 and fixed at zero in C6. The fourth- and eighth-floor accelerations and the seventh-story deformation are used; the first-story damper channel is excluded because its health is in question. The two pre-earthquake records serve as controls. The evidence is computed by TMCMC with the likelihood of Eq. (6).

Stories 3–7 (DOFs 3–7) are also identified as a substructure [@koh1991] (Figure 3b), with the measured absolute acceleration of the fourth floor (DOF 2), $\ddot x_4^{\mathrm{abs}}$, as base input:

$$\mathbf M_U\ddot{\mathbf x}_U+\mathbf C_U\dot{\mathbf x}_U+\mathbf K_U\mathbf x_U=-\mathbf M_U\mathbf 1\,\ddot x_4^{\mathrm{abs}},\qquad \mathbf K_U=\mathrm{chain}\left(s_U k_{3..7}+n k_d\right) \qquad (13)$$

Here $\mathbf x_U$ is the displacement relative to the fourth floor, and $\mathbf C_U$ is assembled in the same way from the frame damping and the dampers. The outputs are the absolute eighth-floor acceleration and the seventh-story deformation. Because the input is measured, the substructure contains no first-story damper and is independent of the lower stories and of the foundation, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction. The unknowns $s_U$ and $\zeta_f$ are sampled by TMCMC with the likelihood of Eq. (6), with $N_{\mathrm{eff}}$ calibrated from a pilot run.

To separate amplitude dependence from permanent change, each record is divided into windows of $L$ = 20 s with a 10-s step. Windows whose eighth-floor RMS acceleration is below 30% of the largest window RMS are discarded. For a grid of stiffness factors (121 values, logarithmically spaced on [0.55, 1.3]) and frame damping ratios {0.3, 0.6, 1.2}%, the response in a window starting at sample $t_0$ is

$$\hat{\mathbf y}_t=\mathbf C\mathbf A_d^{\,t}\mathbf x_{0}+\mathbf y^{f}_t,\qquad t=0,\dots,L-1 \qquad (14)$$

where $\mathbf A_d$ is the discrete-time state matrix, $\mathbf y^f$ the forced response from rest and $\mathbf x_0$ the unknown state at the window start. Because Eq. (14) is linear in $\mathbf x_0$, $\mathbf x_0$ is eliminated by weighted linear least squares (variable projection), and no burn-in period is needed. The likelihood of each grid point follows Eq. (6), with $N_{\mathrm{eff},j}=L/\tau_j$ from the residual autocorrelation at the best grid point. The damping ratio is marginalised, and the mean $y_w$ and standard deviation $s_w$ of $y_w=\ln s_{k,w}$ are computed under a uniform prior on $\ln s_k$. The first-story dampers are included with their measured Kelvin law before the mainshock and removed after it. The window estimates are modelled hierarchically [@behmanesh2015;@song2019] as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\epsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \epsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (15)$$

where $A_w$ is the RMS eighth-floor acceleration of the window and $u_e$ an event random effect. The slope $b$ describes the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. Flat priors are used for $a$, $b$ and $g$, and half-normal priors of scale 0.1 for $\tau$ and $\sigma$. Eq. (15) is sampled by Metropolis-within-Gibbs with 40 000 iterations, of which the first quarter is discarded and every tenth is retained. In each iteration, the regression coefficients $(a,b,g)$ are drawn from their Gaussian full conditional (weights $1/(s_w^2+\sigma^2)$), each event effect $u_e$ is drawn from its Gaussian full conditional, and $\tau$ and $\sigma$ are updated by random-walk Metropolis steps on the log scale.

An unknown-input (augmented) Kalman filter [@r20] that estimates the first-story damper force directly was also tried. Because the force acts on a floor without an accelerometer, its low-frequency content is unobservable and the estimate drifts [@r21], so this filter is not used.

## 3.7 Within-record tracking

The model classes and the hierarchical model assume parameters that are constant within a record or a window. As a supporting check of this assumption, the frame-stiffness factor and the first-story damper efficiency are tracked through each record by a joint state–parameter extended Kalman filter (EKF) [@r32] followed by a Rauch–Tung–Striebel smoother. The augmented state is $\mathbf z_k=[\mathbf s_k^{\mathsf T},\boldsymbol\theta_k^{\mathsf T}]^{\mathsf T}$, with $\mathbf s=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$ and $\boldsymbol\theta=[\ln s_k,\eta]^{\mathsf T}$, and the transition and measurement equations are

$$\mathbf s_{k+1}=\mathbf A_d(\boldsymbol\theta_k)\mathbf s_k+\mathbf b_d(\boldsymbol\theta_k)\ddot x_{g,k}+\mathbf w_{s,k},\quad \boldsymbol\theta_{k+1}=\boldsymbol\theta_k+\mathbf w_{\theta,k},\quad \mathbf y_k=\mathbf C(\boldsymbol\theta_k)\mathbf s_k+\mathbf v_k \qquad (16)$$

where $\mathbf A_d=\exp(\mathbf A\Delta t)$ and $\mathbf b_d=\mathbf A^{-1}(\mathbf A_d-\mathbf I)\mathbf b$ are the exact zero-order-hold matrices for the current parameters. The outputs are the absolute accelerations of the fourth and eighth floors and the seventh-story deformation. The Jacobians are exact with respect to $\mathbf s$ and obtained by forward finite differences ($\epsilon=10^{-4}$) with respect to $\boldsymbol\theta$, and the covariance update uses the Joseph form. The measurement noise $\mathbf R=\mathrm{diag}\big((r\,\mathrm{RMS}_j)^2\big)$ represents measurement and model error, and $\mathbf Q=\mathrm{diag}(q_x\Delta t^2\mathbf I_7,q_x\mathbf I_7,q\Delta t\,\mathbf I_2)$ with $q_x=10^{-10}$. The intensities $(q,r)$ are selected from the grid $q\in\{10^{-5},10^{-4},10^{-3}\}$, $r\in\{0.1,0.2,0.3\}$, extended to $q\in\{10^{-6},\dots,10^{-1}\}$ and $r\in\{0.03,\dots,0.3\}$ in a check, by maximising the innovation log-likelihood

$$\ln p(\mathbf y_{1:N}\mid q,r)=-\frac12\sum_{k}\left[\boldsymbol\varepsilon_k^{\mathsf T}\mathbf S_k^{-1}\boldsymbol\varepsilon_k+\ln\det(2\pi\mathbf S_k)\right] \qquad (17)$$

where $\boldsymbol\varepsilon_k$ are the innovations and $\mathbf S_k$ their covariances, so the degree of time variation is decided by the data. The filtered estimates are refined by the Rauch–Tung–Striebel recursion

$$\mathbf G_k=\mathbf P_{k|k}\mathbf F_{k+1}^{\mathsf T}\mathbf P_{k+1|k}^{-1},\quad \mathbf z_{k|N}=\mathbf z_{k|k}+\mathbf G_k(\mathbf z_{k+1|N}-\mathbf z_{k+1|k}),\quad \mathbf P_{k|N}=\mathbf P_{k|k}+\mathbf G_k(\mathbf P_{k+1|N}-\mathbf P_{k+1|k})\mathbf G_k^{\mathsf T} \qquad (18)$$

with $\mathbf F$ the transition Jacobian. The records are band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. The initial values are $\boldsymbol\theta_0=[0,1]$ with standard deviations [0.32, 0.5], and the frame damping is fixed at 0.5%. The tracker is validated on synthetic records generated with the 2011-04-07 base input and known parameter histories: constant parameters, a stiffness step, a damper loss, and both.

## 3.8 Stage 4: predictive validation

Stage 4 tests the conclusions by blind cross-event predictions, by the calibration of their intervals and by supporting checks. In a blind prediction, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with all damper laws taken from the source. These predictions include extrapolation in amplitude by factors up to 4.6, and the pre-earthquake model applied to the post-earthquake records serves as a wrong-hypothesis control. For each pair, 200 posterior samples of the source record are simulated with the target base input, and the median prediction $\hat{\mathbf y}$ is compared with the measured response by the NRMSE.

The conventional predictive interval (M0) adds to each sample a Gaussian error with standard deviation $\mathrm{NRMSE}_{\mathrm{src},j}\,\mathrm{RMS}(\hat{\mathbf y}_j)$, where $\mathrm{NRMSE}_{\mathrm{src},j}$ is the error of the source record's own fit. It treats the stiffness as constant and therefore cannot represent its variability between events and with amplitude. In the proposed construction, this variability is embedded in the posterior predictive. For this purpose, the hierarchical model of Eq. (15) is extended by amplitude slopes that depend on the structural state,

$$y_w=a+b_{\mathrm{pre}}\,x_w\,(1-p_e)+g\,p_e+b_{\mathrm{post}}\,x_w\,p_e+u_e+\varepsilon_w \qquad (19)$$

with $x_w=\ln(A_w/A_{\mathrm{ref}})$, $p_e=1$ for the post-earthquake records and 0 otherwise, $u_e\sim N(0,\tau^2)$ and $\varepsilon_w\sim N(0,s_w^2+\sigma^2)$. Both slopes have Gaussian priors $N(0,0.05^2)$, so that a slope informed by a single record remains uncertain, and the model is sampled as Eq. (15). For a blind prediction of a target record $e^*$ from a source record $e$, Eq. (19) is refitted without the windows of $e^*$. Each of the 200 posterior samples of the source record is combined with a joint sample of the hierarchical parameters, and the stiffness factors of the lower and upper stories are made piecewise constant over segments of 10 s:

$$\ln s_{L,U}(t)=\ln s_{L,U}^{(e)}+b_{p_e}\left[\bar x(t)-\bar x_e\right]+\left(u_{e^*}-u_e\right)+\varepsilon(t),\quad u_{e^*}\sim N(0,\tau^2),\ \varepsilon(t)\sim N(0,\sigma^2) \qquad (20)$$

Here $\bar x(t)$ is the logarithm of the RMS eighth-floor acceleration in a 20-s window centred on the segment, taken from the predicted median response and updated once, and $\bar x_e$ is the energy-weighted mean window amplitude of the source record. Both are limited to the amplitude range of the windows used in the fit, so the log-linear law is not extrapolated. The slope $b_{p_e}$ belongs to the structural state of the source record, that is, to the hypothesis being tested. Within each segment the response is simulated exactly by zero-order hold, with state continuity across segments. This is a posterior predictive of a hierarchical Bayesian model [@behmanesh2015;@sedehi2019] in which the parameter variability depends on amplitude and structural state and varies within the record, and it is related to embedded model-error formulations [@sargsyan2015]. The predictive distribution of channel $j$ adds a Gaussian error,

$$\tilde y_j(t)=\hat y_j(t)+c_j\,r_j(t)\,\xi_j(t),\qquad \xi_j(t)\sim N(0,1) \qquad (21)$$

where $r_j$ is the RMS of the predicted median (M1, M3) or its 2-s moving RMS (M2, M4), and $c_j$ is chosen so that the 90% interval of the source record's own prediction covers 90% of its samples. For this self-prediction the new-event term of Eq. (20) is omitted. M1 and M2 use constant stiffness factors, M3 and M4 use Eq. (20), and no target response is used in any construction. The constructions are compared by the coverage of their 90% intervals, the fraction of target samples inside the interval, and by the interval score of a central $(1-\alpha)$ interval $[l,u]$ [@gneiting2007],

$$S=(u-l)+\frac{2}{\alpha}(l-y)\,\mathbb{1}(y<l)+\frac{2}{\alpha}(y-u)\,\mathbb{1}(y>u) \qquad (22)$$

averaged over time and normalized by the RMS of the measured response. It rewards narrow intervals and penalizes observations that fall outside them.

The supporting checks are the following. The 2011-04-07 record is identified with class C6 from two of its three channels, and the remaining channel is predicted (leave-one-sensor-out). The model-class selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with the bandwidth-based $N_{\mathrm{eff}}=2BT$, with an AR(1) prediction-error model and with doubled prior ranges. Because the efficiency of the first-story dampers can trade off against the frame damping ratio, the classes are re-run with the frame damping bounded below by 80% of its pre-earthquake value, since damage is not expected to reduce inherent damping. Finally, the complete analysis is repeated independently for the NS direction, whose sensors and dampers are separate; its first-story damper deformation channel is dead after the mainshock, and its channel signs were verified kinematically.
