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

This paper combines them in a staged Bayesian assessment of the Sendai building, in which each method is chosen for the data available at that stage. The state and law of the dampers are established from their sensors, the frame is identified with explicit dampers, the unrecorded mainshock is reconstructed by posterior-predictive simulation with stroke-end contact and rupture conditioned on the observed damage, the change across the mainshock is diagnosed by model-class selection and a hierarchical amplitude-dependent model, and the conclusions are tested by blind predictions whose intervals embed the stiffness variability between events. The study quantifies probabilistically when the dampers reached their stroke end and ruptured, shows by formal tests that the frequency drop was caused mainly by a distributed loss of stiffness rather than by the damper failure, and shows how blind predictions must be constructed to have calibrated uncertainty. Section 2 describes the building and the data, Section 3 the methods and Section 4 the results. Section 5 discusses them and Section 6 concludes. Additional derivations, settings and checks are given in the Supplementary Material.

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

## 3.3 Stages 0 and 1: device state, damper law and baseline

The damper sensors are first checked against kinematics: the first-story damper deformation is compared with the fourth-floor displacement relative to the base obtained by double integration of the measured accelerations, and the static offsets of the damper channels are tracked across records.

The damper law is not selected from generic candidates but taken from the mechanical model developed for these devices at the design stage [@r44]. From sinusoidal tests of a half-scale device, the design report splits the resistance of the sealed oil damper into two components. The shear resistance of the viscoelastic seal is represented by a four-element model, a Kelvin solid in parallel with a Maxwell fluid. The internal-pressure resistance of the oil is represented by a Maxwell fluid whose spring is the elastic deformation of the seal and whose dashpot is the turbulent flow through the orifice, for which the pressure difference grows approximately with the square of the flow velocity. The design report verified both components against the tests and used them in multi-degree-of-freedom simulations of the building. In the installed device, the brace and connection add a further flexibility in series. The simplest form of this design model that keeps its structure is the standard linear solid (SLS), in which the seal and orifice dashpots are lumped into one dashpot $c$, the series flexibilities of the seal, oil column, brace and connection into one stiffness $k_b$, and the parallel stiffness of the seal into a spring $k_e$. With deformation $\delta(t)$ and rate $\dot\delta(t)$ of one device,

$$f=k_e\delta+f_M,\qquad \dot f_M=k_b\left(\dot\delta-f_M/c\right) \qquad (3)$$

where $f_M$ is the force of the Maxwell branch. The law is integrated by backward Euler with Newton iterations, and its parameters are estimated by weighted nonlinear least squares from several starting points, each record weighted by the inverse RMS of its force. Two simplifications of the design model are checked against the measured forces. The linear dashpot is checked by replacing it, in the Kelvin and Maxwell laws, by a power-law dashpot with force $c\,\mathrm{sgn}(\dot\delta_c)|\dot\delta_c|^{a}$ at dashpot rate $\dot\delta_c$ and a free exponent $a$, which equals 2 for the turbulent law. The series stiffness and the parallel spring are checked by the Kelvin law, $f=c\dot\delta+k\delta$, and the Maxwell law ($k_e=0$), which omit one of them. The alternatives are compared by the Laplace approximation of the log-evidence, $\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r}$, where the error variance of each record $r$ is integrated out, $\hat\sigma_r^2$ is its mean squared residual, $N_{\mathrm{eff},r}=2BT_r$ with $B$ = 10 Hz, $n_\theta$ is the number of law parameters and $n_r$ the number of records. The comparison is unchanged when $N_{\mathrm{eff}}$ is reduced tenfold.

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are identified from the two pre-earthquake records by transitional Markov chain Monte Carlo (TMCMC) [@ching2007], with the dampers modelled explicitly. With an unknown prediction-error variance per channel $j$ integrated out, the log-likelihood is

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (4)$$

over the fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations (0.2–10 Hz, 50 Hz). The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for the temporal correlation of errors dominated by model-form error [@simoen2013]. TMCMC also returns the log-evidence $\ln p(\mathbf{D}\mid\mathcal{M})$ used for model-class selection [@muto2008]. Output-error and adaptive extended Kalman filter (AEKF) estimates [@r39;@r43] serve as cross-checks, and all estimators were verified on synthetic data (Section S2).

## 3.4 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock drives the model with the selected damper law, a dashpot $c$ in series with $k_b$ and in parallel with $k_e$. The piston travel $x_p$ is tracked; when $|x_p|$ reaches the allowable travel $x_{\mathrm{all}}$ (24 mm in the first story, 13 mm above), the piston bears on the abutment:

$$\dot f_M=\begin{cases}k_b\left(\dot\delta-f_M/c\right), & \text{no contact}\\ \kappa k_b\,\dot\delta, & \text{contact}\end{cases}\qquad \dot x_p=f_M/c\ \text{(no contact)} \qquad (5)$$

where $f_M$ is the Maxwell force. Contact persists while the force pushes the piston towards the abutment, and a device ruptures permanently when $|f_M|$ exceeds its capacity $F_{\mathrm{rup}}$; these rules, which reflect the brittle rod–abutment failure observed in the field [@r8], are detailed in Section S3. In each of 4000 samples, the frame parameters are drawn from the TMCMC posterior of the 2011-03-09 record, the damper parameters are log-interpolated between the 2010 and 2011-03-09 fits, $\kappa$ is log-uniform on [1, 10], and $F_{\mathrm{rup}}$ is uniform on [200, 600] kN in the first story and on [100, 400] kN in the upper stories (one shared value). The equations are integrated by a fourth-order Runge–Kutta scheme at 200 Hz. The observed damage (rupture of the first-story dampers, no rupture above) is then used as binary data: retaining the consistent samples is exact rejection sampling of the posterior given the damage, in the manner of approximate Bayesian computation. Fragility curves are obtained with the record scaled in amplitude. An equivalent-linear Monte Carlo reconstruction with Kelvin dampers serves as a reference.

## 3.5 Stage 3: change diagnosis

For each record, seven model classes are compared by their evidence. All share the frame shape identified on 2011-03-09, with the frame damping as a nuisance parameter. The first-story damper contribution is scaled by an efficiency $\eta$ (uniform on [0, 1.5]) relative to the amplitude-matched pre-earthquake record, and the frame stiffness is scaled globally ($s_k$) or separately for stories 1–2 ($s_L$, base to fourth floor) and stories 3–7 ($s_U$, fourth floor to roof), with log-uniform priors. C0 assumes no change, C1 changes only $\eta$, C2 only $s_k$, C3 removes the first-story dampers and scales $s_k$, C4 estimates $\eta$ and $s_k$, and C5 and C6 estimate $s_L$ and $s_U$ with $\eta$ free (C5) or zero (C6). The fourth- and eighth-floor accelerations and the seventh-story deformation are used, and the upper-story dampers follow the law measured by the eighth-story damper in the same record. Stage 3 uses the linear Kelvin law, whose complex stiffness in the first-mode band lies within 0.95–1.11 times that of the SLS fits (Section S1).

Stories 3–7 are also identified as a substructure driven by the measured fourth-floor acceleration [@koh1991] (Figure 3b). It contains no first-story damper and is insensitive to the base and soil, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction (Section S4).

To separate amplitude dependence from permanent change, each record is divided into 20-s windows (10-s step) with significant response, and the stiffness factor is estimated in each window with the initial state eliminated by least squares. The window estimates $y_w=\ln s_{k,w}$, with posterior standard deviations $s_w$, are modelled hierarchically [@behmanesh2015;@song2019] as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\epsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \epsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (6)$$

where $A_w$ is the RMS eighth-floor acceleration of the window and $u_e$ an event random effect. The slope $b$ describes the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. The posterior is sampled by Metropolis-within-Gibbs (Section S4). The assumption of parameters constant within a record is checked by a joint state–parameter Kalman tracker (Section S5).

## 3.6 Stage 4: predictive validation

In blind cross-event predictions, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone; the pre-earthquake model applied to the post-earthquake records serves as a wrong-hypothesis control. The conventional predictive interval (M0) adds a prediction error at the source error level to the posterior samples and treats the stiffness as constant. In the proposed construction (M3), the stiffness factors are perturbed segment by segment according to the amplitude law, a new-event effect and the within-record scatter of Eq. (6) refitted without the target record [@behmanesh2015;@sedehi2019;@sargsyan2015]. All error scales are calibrated on the source record. The constructions are compared by the coverage of their 90% intervals and the interval score [@gneiting2007] (Section S7). Robustness checks and the NS direction are described in Sections S10–S11.
