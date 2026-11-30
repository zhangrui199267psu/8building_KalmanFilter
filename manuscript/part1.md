---
title: "Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake"
---

::: {custom-style="Compact"}
Rui Zhang^a,1^, Songtao Xue^a,b^, Kangqian Xu^c,\*^, Zhuoran Yi^a,d^, Liyu Xie^a^

^a^ Department of Disaster Mitigation for Structures, Tongji University, 1239 Siping Road, Shanghai 200092, China

^b^ Department of Architecture, Tohoku Institute of Technology, 35-1 Yagiyama Kasumi-cho, Taihaku-ku, Sendai 982-8577, Japan

^c^ School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China

^d^ Department of Architecture and Building Science, Tohoku University, 6-6 Aramaki Aza Aoba, Aoba-ku, Sendai 980-8579, Japan

^1^ Present address: Université catholique de Louvain (UCLouvain), Place de l'Université 1, 1348 Louvain-la-Neuve, Belgium.

\* Corresponding author: Kangqian Xu, School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China. E-mail: xukangqian\@qut.edu.cn

ORCID iDs: Rui Zhang [to be added]; Songtao Xue [to be added]; Kangqian Xu [to be added]; Zhuoran Yi [to be added]; Liyu Xie [to be added].

:::

# Abstract

Strong earthquakes often disable the monitoring systems that should document them. This study re-examines an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, while a power outage prevented recording of the mainshock response. Six records (2005–2015), including direct damper measurements, are analysed with sensor-level checks, Bayesian damper-law selection, transitional Markov chain Monte Carlo (TMCMC) identification of a model with explicit dampers, a posterior-predictive reconstruction of the unrecorded mainshock with stroke-end contact and rupture, Bayesian model-class selection, substructure identification, a hierarchical amplitude-dependent stiffness model and within-record Kalman tracking. The first-story dampers entered their cushion zone during the foreshock and were disconnected after the mainshock. The reconstructed first-story piston travel had a median of I4_XP1_MED mm against an allowable 24 mm, and rupture occurred I4_TR_MED s into the record, in agreement with earlier estimates. For both post-earthquake records, "damper loss only" and "frame softening only" are decisively rejected: the data require the lost dampers together with a distributed reduction of about 20% in effective stiffness (post-to-pre ratio HIER_RATIO in the east–west and NS_RATIO in the north–south direction), which also appears in an upper substructure unaffected by the first story and the soil. Blind cross-event predictions, leave-one-sensor-out tests, interval calibration and alternative error models confirm these conclusions. The frequency drop after the earthquake is therefore caused mainly by distributed stiffness loss, not by the damper failure.

**Keywords:** Oil dampers; Bayesian model updating; Model class selection; Kalman filter; Hierarchical Bayesian modelling; Substructure identification; 2011 Great East Japan Earthquake

# 1. Introduction

## 1.1 Background and problem statement

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated in shaking-table tests and simulations [@r3;@r4;@r5]. Evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems often fail at the critical moment [@r6]. Reconnaissance after the 2011 Great East Japan Earthquake (GEJE) found generally good performance of response-controlled buildings [@r6]. This makes an eight-story steel building in Sendai a rare negative case: all its first-story oil dampers ruptured, the first documented in-service oil-damper failure in an earthquake, while the frame showed no significant visible damage [@r7;@r8]. A power outage prevented the recording of the mainshock response.

The problem addressed here is stated as follows.

- **Given:** (i) the base acceleration of the mainshock, without any structural response; (ii) complete records of floor accelerations and of the force and deformation of one first-story and one eighth-story damper for five smaller events before and after the mainshock (2005–2015), in two horizontal directions; (iii) the floor masses, the damper capacities and the observed damage pattern.
- **Required:** (a) the force and deformation demands on the dampers during the unrecorded mainshock, with their uncertainty and the time of failure; (b) the state of the damping system and of the structure after the earthquake; (c) the cause of the observed drop in the natural frequency.
- **Assumptions:** planar shear-type behavior in each horizontal direction, linear frame behavior at the amplitudes of the records, and damper behavior represented by constitutive laws selected from the measured device data.

## 1.2 State of the art

Methods applicable to this problem fall into five families.

- **Modal change detection.** Changes in natural frequencies or transfer functions are easy to obtain from routine records. However, frequencies wander with amplitude, temperature and time even without damage [@clinton], and real damage can change them only by a few percent [@ji2011]. Frequency changes alone therefore cannot separate damage mechanisms [@dan].
- **Kalman-filter-based joint state–parameter estimation.** Extended, unscented and adaptive Kalman filters identify parameters of linear and nonlinear structures recursively and can follow time variation [@r14;@r15;@r16;@r17;@r18;@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. They are efficient, but their results depend on the noise covariances. They provide no formal comparison of competing explanations, and their uncertainty statements are approximate.
- **Unknown-input (force) estimation.** Damper forces can be treated as unknown inputs and estimated together with the states [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29]. This avoids a damper model but requires that the input be observable from the sensors. Without collocated or displacement-type measurements the low-frequency content drifts [@r21].
- **Bayesian model updating and model-class selection.** Stochastic simulation methods such as transitional Markov chain Monte Carlo (TMCMC) provide parameter posteriors and the evidence for competing model classes [@beck;@ching2007;@muto2008]. Hierarchical formulations pool several data sets and represent amplitude-dependent parameters [@behmanesh2015;@song2019]. Their cost is higher, and the evidence is sensitive to the prediction-error model, whose correlation must be accounted for [@simoen2013].
- **Substructure identification.** Using measured interface motion as input reduces the number of unknowns and isolates parts of a structure [@koh1991]. It requires instrumented interfaces.

For the devices themselves, Maxwell-type models with series brace stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle and code stroke margins potentially insufficient [@miyamoto2010;@scozzese2021].

For this building, earlier studies by one research group documented the damping system [@r44] and the damage [@r7]. They estimated the mainshock demand by deterministic simulation [@r8;@qiu] and attributed the failure to insufficient stroke [@r8]. They also proposed a retrofit [@r9] and identified modal properties, damping and a nonlinear damper model from the monitoring records [@r10;@r11;@r12;@r13].

## 1.3 Motivation

Three questions remain open:

1. The mainshock demand has only been estimated by single deterministic simulations (60–77 mm for the first story [@r7;@r8;@qiu]). Its uncertainty, the time of rupture and the effect of stroke-end contact are unknown.
2. The post-earthquake frequency drop has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although a finite-element model indicates that removing the dampers changes the first frequency by less than 1% [@qiu]. No formal test has separated damper loss from a change in the structure.
3. The damper constitutive law has been assumed rather than selected by evidence, and its amplitude dependence has not been examined across records.

None of the method families above answers these questions alone. Kalman filters do not compare hypotheses, unknown-input estimation is unobservable with the available sensors, and modal changes are ambiguous.

## 1.4 Principle of the approach and contributions

The approach combines the families according to their strengths. Bayesian model-class selection, with a calibrated prediction-error model, compares explicit physical hypotheses. Substructuring at an instrumented floor localizes changes. A hierarchical model separates amplitude effects from permanent change. A joint state–parameter Kalman filter tests whether parameters are constant within a record. A posterior-predictive simulation with nonlinear dampers, conditioned on the observed damage, reconstructs the unrecorded mainshock. Every component is verified on synthetic data and validated on held-out records. The contributions are:

1. Sensor-level forensics showing that the first-story damper reached its cushion zone in the foreshock and was disconnected after the mainshock, while the eighth-story damper remained functional.
2. Bayesian selection of the damper law from measured force–deformation records, which favors a standard linear solid and establishes its amplitude dependence.
3. A posterior-predictive reconstruction of the unrecorded mainshock with stroke-end contact and rupture, conditioned on the observed damage. It yields the rupture time, capacity posteriors and fragility curves.
4. Bayesian model-class selection, upper-substructure identification and a hierarchical amplitude-dependent model, which together separate the loss of the first-story dampers from a distributed stiffness reduction.
5. Joint Kalman tracking within records, which separates reversible amplitude-dependent softening from the permanent change.
6. A validation programme comprising:
   - blind cross-event predictions;
   - leave-one-sensor-out tests;
   - interval calibration;
   - error-model sensitivity;
   - an identifiability check of damper versus frame damping;
   - an independent analysis of the north–south direction.
7. An open, verified implementation, which also corrects inconsistencies of an earlier implementation (Section 3.8).

**Expected impact.** The results show how damage to the damping system and to the building can be distinguished from incomplete monitoring data, with quantified confidence. The approach is transferable to other instrumented controlled buildings. The findings also bear directly on stroke design and post-earthquake inspection of oil-damped buildings.

Section 2 describes the building, its damage and the data. Section 3 presents the methods, Section 4 the results, Section 5 the discussion and limitations, and Section 6 the conclusions. Appendices A–H give the formulation of each method.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building on the Yagiyama campus of Tohoku Institute of Technology in Sendai, completed in 2003 (Figure 1). It is approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south). The first and second stories form a single atrium of approximately 8 m height and are treated as one story in this study; the upper stories have a height of 3.8 m. The floor masses, derived from the structural drawings (slabs, vertical members and stairs), are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof.

![Figure 1. The eight-story steel building.](media/fig1_building.jpeg){width=3.4in}

Oil dampers are installed in every story through chevron (V-shaped) braces. In the EW (longitudinal) direction, each story contains four dampers, two bays on each long façade (Figure 2); the floor-plan inventory lists eight dampers per story in total. High-capacity dampers are used in the first story and lower-capacity dampers in the upper stories. According to the design report, the dampers are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [@r44]: the relative displacement between the brace ends drives a piston that forces oil through an orifice, generating a resistance that grows approximately with the square of the velocity, while the viscoelastic seal adds stiffness and damping (Figure 3); no relief valve is documented. Forced-vibration tests reported in [@r44] show that the dampers raise the first frequency by about 7% at very small amplitude. The mechanical limits are listed in Table 1. The design report quotes 300 kN (first story) and 200 kN (upper stories) as orifice design forces but 200 kN and 100 kN as rated maximum resistance; the rated values are used as nominal capacities here, and the higher values fall within the range considered for the rupture capacity in Section 3.6.

![Figure 2. (a) Damper and sensor layout; (b) damper installation.](media/fig2_combined.png){width=6.3in}

![Figure 3. Dimensions of the oil damper (adapted from [@r44]).](media/fig5_damper_dims.png){width=3.6in}

Table 1. Mechanical capacity of a single oil damper (design documentation [@r44]).

| Location | Piston stroke (mm) | Cushion (mm) | Allowable deformation (mm) | Nominal force capacity (kN) |
|---|---|---|---|---|
| First story (1–2F) | 16 | 8 | 24 | 200 |
| Upper stories (3F–8F) | 8 | 5 | 13 | 100 |

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration recorded at the first floor of the building was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers suffered mechanical failure, with the piston rods separated from the cylinders and extensive oil leakage (Figure 4). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [@r7] and, according to later reports, also at the fourth story [@r8;@qiu]. No significant visible damage to the primary steel frame was reported [@r7;@r8]. (Qiu [@qiu] gives 259 cm/s² for the NS peak; 280 cm/s² is the value of the record used here.)

![Figure 4. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first story and in the eighth story (the story between the eighth floor and the roof). The power failed during the mainshock; the mainshock acceleration at the first floor was retrieved from a separate strong-motion recorder. Table 2 summarizes the six records analysed. Two pairs are of particular value: the 2010-06-13 and 2011-03-24 events had practically the same base acceleration (31 and 30 cm/s²), and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock with complete records. The 2015 record was stored with decimation (100 Hz) and was resampled. The damping system was modified after the earthquake: the third- and fourth-story dampers were reinstalled in September 2012 and the first-story dampers were replaced by tin–rubber bearings by February 2013 [@r9;@r10]. The 2015 record therefore belongs to a different configuration and is used only descriptively.

Table 2. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device.

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

The models in this study use seven degrees of freedom (DOFs): DOF 1 is the third-floor level (top of the combined first story), DOFs 2–6 are the fourth to eighth floors, and DOF 7 is the roof. The measured accelerations therefore correspond to the base, DOF 2 and DOF 6; the first-story damper measures the deformation of story 1 and the eighth-story damper that of story 7.

# 3. Forensic evaluation framework

## 3.1 Overview

The framework (Table 3) is driven by the availability of data. Stage 0 checks sensor health and selects the damper constitutive law directly from measured force–deformation pairs. Stage 1 identifies the frame from pre-earthquake records. Stage 2 reconstructs the mainshock demand by posterior-predictive simulation with the recorded base acceleration. Stage 3 compares competing explanations of the post-earthquake behavior. All stages are Bayesian, so that uncertainty propagates from the records to the conclusions.

Table 3. Stages of the forensic evaluation framework.

| Stage | Records | Data used | Method | Main output |
|---|---|---|---|---|
| 0 Sensor health and damper law | all | damper force and deformation, floor accelerations | kinematic consistency check; Bayesian selection among six damper laws | device state, damper law and parameters |
| 1 Baseline | 2010-06-13, 2011-03-09 | base, 4F, 8F accelerations; 1F and 8F damper deformations | output error; AEKF; TMCMC | frame posterior |
| 2 Mainshock | 2011-03-11 | base acceleration only | posterior-predictive simulation with nonlinear dampers, contact and rupture, conditioned on observed damage | demand distributions, rupture time, capacity posterior, fragility |
| 3 Post-earthquake | 2011-03-24, 2011-04-07 (controls: 2010-06-13, 2011-03-09); EW and NS | base, 4F, 8F accelerations; 8F damper | Bayesian model-class selection; upper-substructure identification; hierarchical model over 18 time windows; joint EKF–RTS tracking within records | damper efficiency $\eta$, localized stiffness factors, post/pre stiffness ratio, time histories of $s_k$ and $\eta$ |


## 3.2 Structural model with explicit dampers

The building is represented by a seven-DOF shear model (Figure 5) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and $\mathbf{K}_f$, $\mathbf{C}_f$, $\mathbf{K}_d$ and $\mathbf{C}_d$ are assembled in shear (chain) form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$. Here $n_i$ is the number of dampers per story acting in the EW direction ($n_i=4$), and $k_{d,i}$, $c_{d,i}$ are the properties of a single device. The inherent damping of the frame is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$, with $\omega_1$ the first circular frequency of the frame. The damper deformation is taken equal to the story drift $\delta_i=x_i-x_{i-1}$, and the force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

Unlike the earlier implementation, the dampers are part of the identification model, so that the frame parameters and the damper contribution are not confounded. Story $i$ connects DOF $i-1$ and DOF $i$ (DOF 0 is the base), so story 1 is the atrium story and story 7 lies between the eighth floor and the roof; in the tables, stories are labelled by the floor at their bottom. Equation (1) is integrated exactly for piecewise-constant input (zero-order hold), and absolute accelerations are obtained from the state equation.

![Figure 5. (a) Seven-degree-of-freedom shear model with frame (spring, dashpot) and damper elements in each story, the sensor locations and the interface used for substructuring at the instrumented fourth floor; (b) upper substructure (stories 3–7) driven by the measured fourth-floor acceleration.](figures/fig_v4_model.png){width=6.0in}

## 3.3 Stage 0: sensor health and damper-law selection

Because a failed or disconnected device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics: the deformation of the first-story damper is compared with the fourth-floor displacement relative to the base obtained by double integration of the measured accelerations (0.2–10 Hz). The static offsets of the force and deformation channels before each event are also tracked. For every record with a healthy damper channel, the single-device properties of Eq. (2) are estimated by linear least squares from the measured force, deformation and differentiated velocity, together with their standard errors and coefficient of determination $R^2$. The equivalent Kelvin properties of Eq. (2) are first estimated by linear least squares. The constitutive law is then selected among six candidates: Kelvin (K); power-law Kelvin, $f_d=c\,\mathrm{sgn}(\dot\delta)|\dot\delta|^{a}+k\delta$ (PK), which includes the quadratic law of a turbulent orifice; Maxwell, $\dot f_d=k_b(\dot\delta-f_d/c)$ (M), which represents the damper in series with the brace and oil-column stiffness $k_b$; Maxwell with a power-law dashpot (MP); the standard linear solid, a Maxwell element in parallel with a spring $k_e$ (SLS), which corresponds to the viscoelastic seal; and Maxwell with lost motion (MG). Each law is fitted either with one parameter set for all records or with record-specific parameters, and the alternatives are ranked by the Laplace approximation of the log-evidence with an effective sample size $N_{\mathrm{eff}}=2BT$ per record. The ranking is unchanged when $N_{\mathrm{eff}}$ is reduced tenfold (Appendix A).

## 3.4 Stage 1: baseline identification

**Output-error estimator.** The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are estimated by minimizing the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (3)$$

over the measured fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations, with the damper properties fixed to their Stage 0 values for the same event. Stories 3–4 and 5–6 share stiffness parameters because they have the same member sections, which improves identifiability without affecting the fit. The parameter covariance is approximated by $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$, with $\mathbf{J}$ the Jacobian of the weighted residuals and $\hat\sigma^2$ the residual variance scaled to the effective number of independent samples ($2BT$ per channel for bandwidth $B$ and duration $T$), which accounts for the correlation of band-limited residuals [@ljung]. The quality of fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

**AEKF cross-check.** The same model is identified independently with an AEKF whose state contains the displacements, velocities and log-parameters. The prediction covariance is inflated by a strong-tracking fading factor $\lambda_k\geq1$ [@r39;@r43] (Appendix C). The measurement noise covariance corresponds to a 5% RMS noise level of each channel.

**Bayesian identification.** For the probabilistic analyses the posterior of the parameters is sampled by TMCMC [@ching2007]. The likelihood assumes Gaussian prediction errors with an unknown variance per channel $j$, which is integrated out under a Jeffreys prior, giving

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (4)$$

The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$ is obtained from the integrated autocorrelation time $\tau_j$ of the residuals at a pilot estimate. This accounts approximately for the temporal correlation of prediction errors that are dominated by model-form error, which otherwise produces overconfident posteriors and inflated Bayes factors [@simoen2013]. The records are band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. TMCMC also returns the log-evidence $\ln p(\mathbf{D}\mid\mathcal{M})$ used for model-class selection, which is split into a data-fit term (posterior mean log-likelihood) and an information-gain penalty [@muto2008] (Appendix B).

**Verification.** All estimators were verified on synthetic data generated with the identified model and a broadband input: the output-error estimator recovers all parameters to within 2%, the model-comparison test correctly detects a simulated loss of the first-story dampers, the batch and nonlinear simulators agree with exact solutions to within 0.5%, and the TMCMC evidence of an analytic test case is recovered to within 0.15 log units.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz) drives two models. The equivalent-linear reference model uses the Kelvin dampers and the output-error baseline. Uncertainty is propagated by Monte Carlo simulation (300 samples), with frame parameters sampled from $\boldsymbol\theta$ and $4\boldsymbol{\Sigma}_\theta$ and damper properties sampled between the two measured pre-earthquake states. The model identified from the independent 2010 record serves as an alternative baseline, and a progressive variant removes the first-story dampers once their deformation first exceeds 24 mm.

The posterior-predictive model replaces the Kelvin elements by the selected damper law. Each device is a dashpot $c$ in series with the stiffness $k_b$, in parallel with $k_e$. The piston travel $x_p$ is tracked; when $|x_p|$ reaches the allowable travel (24 mm in the first story, 13 mm above), the piston bears on the abutment:

$$\dot f_d=\begin{cases}k_b\left(\dot\delta-f_d/c\right), & |x_p|<x_{\mathrm{all}}\\ k_{ct}\,\dot\delta, & \text{contact}\end{cases}\qquad \dot x_p=f_d/c\ \text{(no contact)} \qquad (5)$$

The device ruptures permanently when $|f_d|$ exceeds a rupture capacity $F_{\mathrm{rup}}$. Uncertain quantities are sampled as follows:

- frame parameters, from the TMCMC posterior identified on the 2011-03-09 record with the same damper law;
- damper parameters, by log-interpolation between the 2010 and 2011-03-09 fits;
- contact stiffness, $k_{ct}=\kappa k_b$ with $\kappa$ log-uniform on [1, 10];
- rupture capacity, $F_{\mathrm{rup}}$ uniform on [200, 600] kN in the first story and on [100, 400] kN above.

The first-story piston starts from the offset of −2.2 mm recorded before the foreshock. The equations are integrated with a fourth-order Runge–Kutta scheme at 200 Hz for 500 samples. The observed damage pattern (rupture of the first-story dampers, no rupture above) is then used as data. Retaining only the consistent samples conditions the reconstruction on the observed outcome and updates the rupture capacities, in the manner of approximate Bayesian computation. Fragility curves are obtained by repeating the simulation with the mainshock record scaled in amplitude (Appendix D).

## 3.6 Stage 3: post-earthquake model-class selection, substructure and hierarchical analyses

For each record, seven model classes are compared by their evidence (Table 8). All classes share the frame shape identified on 2011-03-09 and the frame damping ratio as a free nuisance parameter. The upper-story dampers use the law measured by the eighth-story damper in the same record. The first-story damper contribution is scaled by an efficiency factor $\eta$ (uniform prior on [0, 1.5]) relative to the Kelvin law of the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07). The frame stiffness is scaled globally ($s_k$) or separately for stories 1–2, from the base to the fourth floor ($s_L$), and stories 3–7, from the fourth floor to the roof ($s_U$), with log-uniform priors. The classes are:

- C0: no change;
- C1: damper efficiency only;
- C2: frame stiffness only;
- C3: first-story dampers lost ($\eta=0$) and global frame stiffness;
- C4: $\eta$ and $s_k$ free;
- C5: $\eta$, $s_L$ and $s_U$ free;
- C6: $\eta=0$ with $s_L$ and $s_U$ free.

The fourth- and eighth-floor accelerations and the seventh-story deformation are used; the first-story damper channel is excluded because its health is in question. The two pre-earthquake records serve as controls.

**Upper substructure.** Stories 3–7 (DOFs 3–7, from the fourth floor to the roof) are identified separately, driven by the measured fourth-floor absolute acceleration and observed through the eighth-floor acceleration and the seventh-story deformation [@koh1991]. This substructure contains no first-story damper and is insensitive to the base and soil, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction (Appendix E).

**Hierarchical amplitude model.** Each record is divided into 20-s windows (10-s step) with significant response. In each window the frame-stiffness factor $s_k$ is estimated on a grid, with the first-story dampers present before and removed after the mainshock. The unknown initial state of the window is eliminated by linear least squares (variable projection), and the frame damping is marginalised. The window estimates $y_w=\ln s_{k,w}$, with posterior standard deviations $s_w$, are modelled as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\epsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \epsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (6)$$

where $A_w$ is the RMS eighth-floor acceleration of the window and $u_e$ is an event random effect [@behmanesh2015;@song2019]. The term $b$ represents the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. Flat priors are used for $a$, $b$ and $g$, and half-normal priors for $\tau$ and $\sigma$. The posterior is sampled by Metropolis-within-Gibbs (Appendix F).

**Within-record tracking.** The model classes assume parameters that are constant within a record. To test this assumption, the frame-stiffness factor and the damper efficiency are tracked through each record by a joint state–parameter extended Kalman filter (EKF) [@r32] followed by a Rauch–Tung–Striebel smoother. The state $\mathbf z_k=[\mathbf x_k^{\mathsf T},\dot{\mathbf x}_k^{\mathsf T},\ln s_{k,k},\eta_k]^{\mathsf T}$ is propagated exactly for the current parameters, with random-walk parameters

$$\ln s_{k,k+1}=\ln s_{k,k}+w_{s,k},\qquad \eta_{k+1}=\eta_k+w_{\eta,k},\qquad w\sim\mathcal N(0,q\,\Delta t) \qquad (7)$$

and with parameter Jacobians evaluated by finite differences. The measurement noise is set to $r$ times the RMS of each channel, representing model error. The intensities $q$ and $r$ are selected by maximizing the innovation (marginal) likelihood over a grid, so the degree of time variation is decided by the data. The tracker is validated on synthetic records generated with the 2011-04-07 base input and known parameter histories: constant parameters, a stiffness step, a damper loss, and both. The full formulation is given in Appendix G.

An unknown-input (augmented) Kalman filter [@r20] that estimates the first-story damper force directly was also tested. The force acts on a floor without an accelerometer and has no direct feedthrough to the measured accelerations, so its low-frequency content is unobservable and the estimate drifts [@r21]. Validated against the measured force on 2011-03-09, it did not reproduce it, and it is not used.

## 3.7 Validation and robustness

The conclusions are tested in six ways.

1. **Blind cross-event prediction.** The posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with all damper laws taken from the source. This includes extrapolation in amplitude by factors up to 4.6. As controls, the pre-earthquake model predicts the post-earthquake records.
2. **Calibration of predictive intervals.** The 90% intervals (posterior samples plus prediction error with the source error level) are checked for coverage, and the error inflation that would give nominal coverage is computed.
3. **Leave-one-sensor-out.** The 2011-04-07 record is identified from two channels and the third is predicted.
4. **Error-model and prior sensitivity.** The model-class selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with the bandwidth-based $N_{\mathrm{eff}}=2BT$, with an AR(1) prediction-error model (whitened residuals), and with doubled prior ranges.
5. **Damper versus frame damping.** Because the efficiency of the first-story dampers can trade off against the frame damping ratio, the classes are re-run with the frame damping bounded below by 80% of its pre-earthquake value, since damage is not expected to reduce inherent damping.
6. **North–south direction.** The complete analysis is repeated independently for the NS direction, whose sensors and dampers are separate. The NS deformation channel of the first-story damper is dead (constant) after the mainshock, and the channel signs were verified kinematically.

The validation metrics are defined in Appendix H.

## 3.8 Implementation

All analyses were re-implemented in Python (NumPy/SciPy) and are fully reproducible from the raw records. The re-implementation corrected the following inconsistencies of the earlier MATLAB code, which affect previously reported values: the interface force of the upper substructure was applied to the wrong DOF; the dampers were absent from the identification model, so that the post-earthquake "identified" damper forces were computed from the pre-earthquake damper constants and could not reveal damper loss; one instead of four dampers per story was considered; the fading factor of the AEKF was capped at $\lambda\leq1.0001$, so that the parameters did not move appreciably from their initial values; the sign of the first-story damper deformation channel is opposite to the story drift; and the 2015 record is decimated.
