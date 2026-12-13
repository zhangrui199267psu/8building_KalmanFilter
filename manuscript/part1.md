---
title: "Bayesian Forensic Assessment of Stroke-Limited Oil-Damper Failure and Distributed Stiffness Loss in a Steel Building during the 2011 Great East Japan Earthquake"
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

Strong earthquakes often disable the monitoring systems that should document them, so damage to supplemental dampers must be inferred from incomplete records. This paper presents a staged Bayesian forensic assessment of an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, while a power outage prevented recording the mainshock. Four records with damper measurements, two before and two after the mainshock, and the mainshock base motion are combined through sensor checks, a posterior-predictive mainshock reconstruction conditioned on the observed damage, model-class selection with a hierarchical amplitude-dependent stiffness model, and blind cross-event predictions. The first-story dampers entered their cushion zone during the foreshock. The reconstructed mainshock piston-travel demand had a median of I4_XP1_MED mm against an allowable 24 mm, and rupture occurred about 87 s into the record. After the mainshock, "damper loss only" and "frame softening only" are decisively rejected: the records require the lost dampers together with a distributed reduction of about 20% in effective stiffness at equal amplitude (post-to-pre ratio HIER_RATIO east–west, NS_RATIO north–south), also found in an upper substructure driven by the measured fourth-floor motion. The frequency drop is therefore caused mainly by distributed stiffness loss, not by the damper failure. Propagating the stiffness variability between events raises the coverage of blind 90% predictive intervals from CALB_COV_CUR to CALB_COV_PROP. Damper stroke margins should be checked against long-duration ground motions, and frequency changes alone cannot reveal damper failure.

**Keywords:** Oil dampers; Forensic engineering; Structural health monitoring; Bayesian model updating; Model class selection; Hierarchical Bayesian modelling; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated in shaking-table tests and numerical simulations [@r3;@r4;@r5]. Evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage [@r6]. A forensic assessment must then infer the state of the devices, the demand of the unrecorded event and the cause of any change in the structure from a few records before and after it, and these quantities are easily confounded. Frequency changes, the most common indicator, are ambiguous: natural frequencies wander with amplitude and time [@clinton], real damage in full-scale tests changes them only slightly [@ji2011], and controlled buildings show such changes before, during and after strong events [@dan].

The 2011 Great East Japan Earthquake (GEJE) provided a rare negative case. While reconnaissance found generally good performance of response-controlled buildings [@r6], all first-story oil dampers of an eight-story steel building of Tohoku Institute of Technology in Sendai ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, and the frame showed no significant visible damage [@r7;@r8]. The design report documents the damping system [@r44]. Cao et al. [@r7] reported the damage, Qiu [@qiu] analysed the records and simulated the mainshock with a finite-element model, Xie et al. [@r8] attributed the failure to insufficient stroke and collision of the piston with the abutment, and Cao et al. [@r9] proposed a retrofit. Tong et al. examined the dynamic properties before and after the earthquake [@r10], long-term monitoring [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and floor-wise damping [@r13].

Three questions remain open. First, the mainshock demand on the dampers has only been estimated by single deterministic simulations (60–77 mm in the first story [@r7;@r8;@qiu]) with a damper law chosen by assumption, and the uncertainty of the demand and the time of rupture have not been quantified. Second, the frequency drop after the earthquake has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although the finite-element model of Qiu [@qiu] indicates that removing the dampers changes the first frequency by less than 1%, and no study has separated damper loss from a change of the frame by a formal test. Third, the models of the building have been checked only against the records used to identify them, so the uncertainty of predictions from one record to another is unknown.

System identification provides the tools. When the damper model is known, Kalman filter (KF)-based parameter estimation is widely used [@r14;@r15;@r16;@r17;@r18]; when it is unknown, damper forces can be treated as unknown inputs [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29], and adaptive filters reduce the sensitivity to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. Bayesian model updating [@beck] quantifies parameter uncertainty and ranks model classes by their evidence [@ching2007;@muto2008], hierarchical formulations pool data sets with amplitude-dependent parameters [@behmanesh2015;@song2019], substructure identification uses measured interface motion [@koh1991], and correlated prediction errors must be accounted for [@simoen2013]. Maxwell-type models with series stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle [@miyamoto2010;@scozzese2021]. These tools have not been combined for a damped building with incomplete records.

This paper combines them in a staged Bayesian assessment of the Sendai building, in which each method is chosen for the data available at that stage. Its contributions answer the three open questions in turn:

1. The stroke-limited failure of the first-story dampers is reconstructed. The state of the dampers is established from their sensors and their design law is checked against the measured forces, the records show that the dampers entered their cushion zone in the foreshock two days before the mainshock, and the mainshock stroke demand and the times of first stroke-end contact and rupture are quantified by posterior-predictive simulation conditioned on the observed damage.
2. Damper loss and stiffness change are separated by model-class selection, a hierarchical amplitude-dependent model and an upper substructure, which overturns the earlier attribution of the frequency drop to the damper failure.
3. Blind cross-event predictions whose intervals embed the stiffness variability between events are shown to be calibrated on a full-scale building.

Section 2 describes the building and the data, Section 3 the methods and Section 4 the results; Section 5 discusses them and Section 6 concludes.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building completed in 2003 (Figure 1a), approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south, NS). The first two stories form an 8 m atrium, treated as one story; the upper stories are 3.8 m high. The floor masses, derived from the structural drawings, are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof. Oil dampers are installed in every story through chevron braces, four per story in the EW direction (Figure 1b, c). According to the design report, they are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [@r44] (Figure 1d); their mechanical limits are listed in Table 1. Forced-vibration tests reported in the design report show that the dampers raise the first frequency by only about 7% at very small amplitude [@r44].

![Figure 1. The eight-story steel building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) dimensions of the oil damper (adapted from [@r44]).](media/fig1_combined.png){width=6.5in}


Table 1. Mechanical capacity of a single oil damper (design documentation [@r44]). The text of the design report also gives design maximum forces of 300 kN (first story) and 200 kN (upper stories) for the sizing of the orifices, which lie within the prior range of the rupture capacity (Section 3.5); the force ratios in this paper refer to the nominal capacities listed here.

| Location | Piston stroke (mm) | Cushion (mm) | Allowable deformation (mm) | Nominal force capacity (kN) |
|---|---|---|---|---|
| First story (1–2F) | 16 | 8 | 24 | 200 |
| Upper stories (3F–8F) | 8 | 5 | 13 | 100 |

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration at the first floor was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers failed mechanically, with the piston rods separated from the cylinders and extensive oil leakage (Figure 2). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [@r7] and, according to later reports, at the fourth story [@r8;@qiu]. No significant visible damage to the steel frame was reported [@r7;@r8].

![Figure 2. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input, measured by two redundant accelerometers), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first story and in the eighth story. The power failed during the mainshock; its first-floor acceleration was retrieved from a separate strong-motion recorder. Table 2 summarizes the records. The 2010-06-13 and 2011-03-24 events had practically the same base acceleration, and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock. The dampers were modified from 2012 onwards [@r9;@r10], so the 2015 record is used only descriptively.

Table 2. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device; –: not available, because the first-story damper channel does not follow the story motion (device disconnected after the mainshock, Section 4.1).

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

The records also show the observation that motivates the change diagnosis. For practically equal base accelerations (31 and 30 cm/s²), the fundamental frequency in the EW direction, taken from the peak of the transfer function from the base to the eighth floor, dropped from 0.879 Hz (2010-06-13) to 0.747 Hz (2011-03-24), a reduction of 15% (Figure 3a). Between the foreshock and the aftershock it dropped from 0.844 to 0.770 Hz (9%), although the aftershock response was 2.5 times larger (Figure 3b), and all post-earthquake records lie well below the pre-earthquake trend of frequency against response amplitude (Figure 3c). Earlier studies attributed this drop to the loss of damper stiffness [@r7;@r8;@r10]. The 2015 record (0.822 Hz at a very small amplitude) belongs to the retrofitted configuration and indicates at most partial recovery; given the amplitude dependence of frequencies [@clinton], it is not interpreted further.

![Figure 3. Transfer functions from the base to the eighth floor for (a) records of equal input amplitude before and after the mainshock and (b) the foreshock and the aftershock; (c) fundamental frequency versus peak eighth-floor acceleration for the pre-earthquake (open circles) and post-earthquake (filled squares) records, with the frequency of the 2010 model without the first-story dampers (dotted line; Section 4.5).](figures/fig_frequency_combined.png){width=6.5in}

# 3. Staged Bayesian assessment

## 3.1 Overview

The assessment is organized by the data available, which are typical of a monitored damped building after a strong earthquake: a few records before and after the event, device measurements, the base motion of the main event and an observed damage pattern, but no structural response during the event. Stage 0 checks the devices and their design law against the device sensors, and Stage 1 identifies the frame with explicit devices from the pre-event records. Stages 2–4 answer the three questions of Section 1: Stage 2 reconstructs the damper demand and failure sequence in the unrecorded event, conditioned on the observed damage; Stage 3 diagnoses the cause of the frequency drop from the pre- and post-event records; and Stage 4 tests the uncertainty of predictions between records by blind predictions. The posteriors of Stages 1 and 3 are propagated to Stages 2 and 4, and the damper law, frame shape and preprocessing are passed on as fixed inputs whose influence is examined by sensitivity analyses. Each stage is checked with an independent estimator or data set. The analysis is carried out for the EW direction and repeated independently for the NS direction, whose sensors and dampers are separate; the NS first-story damper deformation channel is dead after the mainshock, and the NS channel signs were verified kinematically.

## 3.2 Structural model with explicit dampers

Each horizontal direction is represented by a seven-degree-of-freedom (DOF) shear model (Figure 4) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and the frame and damper matrices are assembled in chain form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$, with $n_i=4$ dampers per story. The frame damping is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$. DOF 1 is the third floor (top of the atrium story), DOFs 2–6 are the fourth to eighth floors and DOF 7 is the roof, so the measured accelerations correspond to the base, DOF 2 and DOF 6. Stories are named by the floor at their bottom: the first story is the 8-m atrium from the first to the third floor, and the third to eighth stories follow up to the roof. In the equations they are numbered $i$ = 1, …, 7, so the first- and eighth-story dampers measure the drifts $\delta_1$ and $\delta_7$. The damper deformation is taken equal to the story drift $\delta_i$ (the measured first-story damper deformation matches the modelled drift with a regression slope of 1.00), and the equivalent linear (Kelvin) force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

![Figure 4. (a) Seven-degree-of-freedom shear model with frame and damper elements, sensor locations and the substructure interface at the fourth floor; (b) upper substructure (fourth to eighth stories) driven by the measured fourth-floor acceleration.](figures/fig_v4_model.png){width=6.0in}

## 3.3 Stage 0: device state and damper law

Because a failed or disconnected device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics. The deformation of the first-story damper is compared with the fourth-floor displacement relative to the base obtained by double integration of the measured accelerations (0.2–10 Hz), and the static offsets of the force and deformation channels before each event are tracked across records. For every record with a healthy damper channel, the equivalent Kelvin properties of Eq. (2) are estimated by linear least squares from the measured force, deformation and differentiated velocity, together with their standard errors and coefficient of determination $R^2$.

The damper law is not selected from generic candidates but taken from the mechanical model developed for these devices at the design stage [@r44]. The design report describes sinusoidal tests of a half-scale prototype of the upper-story damper (orifice 1.0 mm in diameter and length) at 1.0 and 2.0 Hz and amplitudes up to about 6 mm, and quasi-static tests of the seal. The seal produced elliptical, viscoelastic loops that steepened with frequency, and the filled damper a resistance that grew nonlinearly with amplitude and frequency. The report represents the shear resistance of the viscoelastic seal by a four-element model, a Kelvin solid in parallel with a Maxwell fluid, and the internal-pressure resistance of the oil by a Maxwell fluid whose spring is the elastic deformation of the seal and whose dashpot is the turbulent flow through the orifice, with a pressure difference approximately proportional to the square of the flow velocity. Both components, identified from the tests, reproduced them over a wide range of frequencies and amplitudes and were scaled to size the orifices of the installed devices. Acceptance tests of the production devices and tests after installation are not documented, and the only earlier record with a measurable damper response (2005) has no usable first-story damper channel and an eighth-story damper deformation of only 0.01 mm, so the change of the devices in service before 2011 can be judged only from the two pre-earthquake records (Section 4.1). In the installed device, the brace and connection add a further flexibility in series. The simplest form of the design model that keeps its structure is the standard linear solid (SLS), in which the seal and orifice dashpots are lumped into one dashpot $c$, the series flexibilities of the seal, oil column, brace and connection into one stiffness $k_b$, and the parallel stiffness of the seal into a spring $k_e$. With deformation $\delta(t)$ and rate $\dot\delta(t)$ of one device,

$$f=k_e\delta+f_M,\qquad \dot f_M=k_b\left(\dot\delta-f_M/c\right) \qquad (3)$$

where $f_M$ is the force of the Maxwell branch. The rate $\dot\delta$ is obtained by central differences and a zero-phase 10-Hz low-pass filter, and the law is integrated by backward Euler with Newton iterations. The parameters, in log scale with flat priors, are estimated by weighted nonlinear least squares from several starting points, either shared by all records or separate for each record, with each record weighted by the inverse RMS of its force.

Two simplifications of the design model are checked against the measured forces. The linear dashpot is replaced by a power-law dashpot with a free exponent $a$ ($0.05\le a\le3$; $a=2$ for the turbulent law) in the power-law Kelvin law, $f=c\,\mathrm{sgn}(\dot\delta)|\dot\delta|^{a}+k\delta$ (PK), and in the Maxwell law with a power-law dashpot, $\dot f=k_b\left(\dot\delta-\mathrm{sgn}(f)\,(|f|/c)^{1/a}\right)$ (MP). The Kelvin law, $f=c\dot\delta+k\delta$ (K), and the Maxwell law, $\dot f=k_b(\dot\delta-f/c)$ (M), each omit one of the two stiffnesses, and a Maxwell law driven by a backlash operator with gap $g$ (MG) represents play in the connection. With the error variance of each record integrated out, the laws are compared by the Laplace (BIC) approximation of the log-evidence,

$$\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r} \qquad (4)$$

where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $N_{\mathrm{eff},r}=2BT_r$ its effective number of samples for bandwidth $B$ = 10 Hz and duration $T_r$, $n_\theta$ the number of law parameters and $n_r$ the number of records (one variance each). The comparison is unchanged when $N_{\mathrm{eff}}$ is reduced tenfold.

The laws are used as follows. The output-error and AEKF estimates of Stage 1 and the equivalent-linear reference of Stage 2 use the equivalent Kelvin law of Eq. (2), and the TMCMC posterior of Stage 1 and the posterior-predictive reconstruction of Stage 2 use the SLS. Stages 3 and 4 use the equivalent Kelvin law, because it keeps the model linear, so that the many likelihood evaluations of the evidence computation and of the window analysis can use exact discrete-time simulation and the elimination of the initial state. Its agreement with the SLS in the band of the first mode is examined in Section 4.1, and Section 4.4 shows that the conclusions hold even when the upper-story dampers are removed altogether, which bounds the effect of this simplification.

## 3.4 Stage 1: baseline identification

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are identified from the two pre-earthquake records, with the dampers modelled explicitly and their properties fixed to the Stage 0 values for the same event. The fourth and fifth stories, and the sixth and seventh stories, share stiffness parameters ($k_{34}$, $k_{56}$) because they have the same member sections, which improves identifiability without affecting the fit. The measured fourth- and eighth-floor accelerations and the first- and eighth-story damper deformations are used, band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. A fast reference estimate minimizes the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (5)$$

over the channels $j$. Its covariance is approximated by $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$, with $\mathbf{J}$ the Jacobian of the weighted residuals and $\hat\sigma^2$ the residual variance scaled to the effective number of independent samples ($2BT$ per channel), which accounts for the correlation of band-limited residuals [@ljung]. This estimate also provides the equivalent-linear model of Stage 2. The quality of fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

The core estimator is transitional Markov chain Monte Carlo (TMCMC) [@ching2007], which samples the posterior of the parameters and estimates the evidence $p(\mathbf D\mid\mathcal M)$ used for model-class selection. The prediction errors are assumed Gaussian with an unknown variance per channel $j$, which is integrated out under a Jeffreys prior, so that the log-likelihood is

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (6)$$

The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for the temporal correlation of errors dominated by model-form error [@simoen2013]. The likelihood is evaluated by exact simulation of the linear model or by fourth-order Runge–Kutta integration of the nonlinear model. The sampler uses 500 samples per tempering stage and three Metropolis–Hastings steps per sample and stage, and required 8–12 stages. The log-evidence is decomposed into the posterior mean log-likelihood (data fit) and the expected information gain from prior to posterior (complexity penalty) [@muto2008]. As a cross-check, the same model is identified with a strong-tracking adaptive extended Kalman filter (AEKF) [@r39;@r43] whose augmented state contains the displacements, velocities and log-parameters. All estimators were verified on synthetic data generated with the identified model and a broadband input.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz) drives two models. The equivalent-linear reference model uses the Kelvin dampers and the output-error baseline, and its uncertainty is propagated by Monte Carlo simulation (300 samples), with frame parameters sampled from a Gaussian distribution centred on the output-error estimate with covariance $4\boldsymbol{\Sigma}_\theta$, that is, with the formal standard deviations doubled to cover part of the model-form uncertainty indicated by the spread between estimators and records (Section 4.2), and damper properties sampled between the two measured pre-earthquake states. It links the present results to the deterministic simulations of earlier studies.

The posterior-predictive model contains, in each story $i$, the frame spring and dashpot ($k_i$, $c_{f,i}$) and $n_i=4$ devices of the SLS law of Eq. (3). The story shear is

$$V_i=k_i\delta_i+c_{f,i}\dot\delta_i+n_i\,\alpha_i(t)\left(k_{e,i}\delta_i+f_{M,i}\right) \qquad (7)$$

where $\alpha_i(t)\in\{0,1\}$ indicates an intact device. The force of the Maxwell branch $f_{M,i}$ and the piston travel $x_{p,i}$ evolve as

$$\dot f_{M,i}=\begin{cases}k_{b,i}\left(\dot\delta_i-f_{M,i}/c_i\right), & |x_{p,i}|<x_{\mathrm{all},i}\ \text{or}\ \mathrm{sgn}(f_{M,i})\neq\mathrm{sgn}(x_{p,i})\\ \kappa\,k_{b,i}\,\dot\delta_i, & \text{otherwise (contact)}\end{cases}\qquad \dot x_{p,i}=f_{M,i}/c_i\ \text{(no contact)} \qquad (8)$$

with $x_{p,i}$ limited to $\pm x_{\mathrm{all},i}$ (24 mm in the first story, 13 mm above). A device ruptures permanently ($\alpha_i=0$) when $|f_{M,i}|>F_{\mathrm{rup},i}$. These rules are deliberately simple. The contact stiffness $\kappa k_{b,i}$ represents the series flexibility of the piston rod, abutment, brace and connection; since it is not known, $\kappa$ is sampled over a decade above one. Contact persists while the force of the Maxwell branch pushes the piston towards the abutment, so unloading from contact is elastic and dissipates no energy. Rupture is instantaneous at an uncertain force threshold, inferred from the damage pattern, because the pistons torn from the cylinders and the opened abutments [@r8] indicate a brittle failure of the rod–abutment connection rather than progressive degradation. The equations are integrated by a fourth-order Runge–Kutta scheme with two substeps per 0.01-s input sample and linear interpolation of the input, verified against the exact solution of the linear Maxwell model (error below 0.5%).

The frame parameters are drawn from the TMCMC posterior on the 2011-03-09 record, identified with the same damper law. The SLS parameters $\boldsymbol\varphi=[k_e,k_b,c]$ of each story are interpolated between the two pre-earthquake fits, $\ln\boldsymbol\varphi=(1-\lambda)\ln\boldsymbol\varphi_{2010}+\lambda\ln\boldsymbol\varphi_{0309}$, $\lambda\sim\mathcal U(0,1)$. The other inputs are $\ln\kappa\sim\mathcal U(0,\ln10)$, $F_{\mathrm{rup},1}\sim\mathcal U(200,600)$ kN, $F_{\mathrm{rup},2..7}\sim\mathcal U(100,400)$ kN (one value shared by all upper stories), and an initial first-story piston offset of −2.2 mm. In total, 4000 samples are simulated. The frame is kept linear during the mainshock. No significant visible damage to the frame was reported [@r7;@r8], the reconstructed story drift ratios are at most about 2% (Section 4.3), and the post-earthquake records show a distributed reduction of effective stiffness of about 20% rather than localized damage (Section 4.4). The effect of this simplification is bounded by repeating the reconstruction with a 20% frame softening from the start of the record or introduced gradually during the strong motion, and with the spread of the stiffness between records (Section 4.3).

The observation $O$ = {first-story devices ruptured, no upper-story device ruptured} is used as binary data, with likelihood $p(O\mid\boldsymbol\vartheta)=\mathbb 1[O(\boldsymbol\vartheta)]$, where $\boldsymbol\vartheta$ collects the sampled frame, damper, contact and capacity parameters. Retaining the samples that reproduce $O$ is exact rejection sampling from the posterior $p(\boldsymbol\vartheta\mid O)$, that is, approximate Bayesian computation with zero tolerance. The posterior of the rupture capacities, the rupture time and the conditional demands are computed from these samples. For fragility curves, the same model is run with the mainshock record scaled by 0.05–1.0 (200 samples per scale), and the probabilities of reaching the stroke end and of rupture are recorded as functions of the scaled peak base acceleration.

## 3.6 Stage 3: change diagnosis

For each record, seven model classes are compared by their evidence, computed by TMCMC with the likelihood of Eq. (6). All classes share the frame shape identified on 2011-03-09, with the frame damping ratio as a free nuisance parameter, and the upper-story dampers use the Kelvin law of the eighth-story damper in the same record. The first-story dampers are scaled by an efficiency factor $\eta$ (uniform prior on [0, 1.5]) relative to the Kelvin law of the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07). The frame stiffness is scaled globally ($s_k$) or separately below the fourth floor ($s_L$, first and third stories) and above it ($s_U$, fourth to eighth stories), with log-uniform priors. Class C0 assumes no change, C1 changes only $\eta$, C2 only $s_k$, C3 sets $\eta=0$ and scales $s_k$, and C4 estimates $\eta$ and $s_k$ together; C5 and C6 estimate $s_L$ and $s_U$, with $\eta$ free in C5 and zero in C6. The data are the fourth- and eighth-floor accelerations and the eighth-story damper deformation; the first-story damper channel is excluded because its health is in question, and the two pre-earthquake records serve as controls. The selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with $N_{\mathrm{eff}}=2BT$, with an AR(1) prediction-error model, with doubled prior ranges, and with the frame damping bounded below by 80% of its pre-earthquake value, because $\eta$ can trade off against the frame damping, which damage is not expected to reduce.

The fourth to eighth stories (DOFs 3–7) are also identified as a substructure [@koh1991] (Figure 4b), with the measured absolute acceleration of the fourth floor (DOF 2), $\ddot x_4^{\mathrm{abs}}$, as base input:

$$\mathbf M_U\ddot{\mathbf x}_U+\mathbf C_U\dot{\mathbf x}_U+\mathbf K_U\mathbf x_U=-\mathbf M_U\mathbf 1\,\ddot x_4^{\mathrm{abs}},\qquad \mathbf K_U=\mathrm{chain}\left(s_U k_{3..7}+n k_d\right) \qquad (9)$$

Here $\mathbf x_U$ is the displacement relative to the fourth floor, $\mathbf C_U$ is assembled in the same way, and the outputs are the absolute eighth-floor acceleration and the eighth-story damper deformation. Because the input is measured, the substructure contains no first-story damper and does not see the foundation, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction. The parameters $s_U$ and $\zeta_f$ are sampled by TMCMC with the likelihood of Eq. (6), with $N_{\mathrm{eff}}$ calibrated from a pilot run.

To separate amplitude dependence from permanent change, each record is divided into windows of $L$ = 20 s with a 10-s step, and windows whose eighth-floor RMS acceleration is below 30% of the largest are discarded. On a grid of stiffness factors (121 values, logarithmically spaced on [0.55, 1.3]) and frame damping ratios {0.3, 0.6, 1.2}%, the response in a window is

$$\hat{\mathbf y}_t=\mathbf C\mathbf A_d^{\,t}\mathbf x_{0}+\mathbf y^{f}_t,\qquad t=0,\dots,L-1 \qquad (10)$$

where $\mathbf A_d$ is the discrete-time state matrix, $\mathbf y^f$ the forced response from rest and $\mathbf x_0$ the unknown initial state, which is eliminated by weighted linear least squares (variable projection), so no burn-in is needed. The likelihood follows Eq. (6) with $N_{\mathrm{eff},j}=L/\tau_j$, the damping ratio is marginalised, and the mean $y_w$ and standard deviation $s_w$ of $\ln s_k$ are computed under a uniform prior on $\ln s_k$. The first-story dampers are included with their measured Kelvin law before the mainshock and removed after it. The window estimates are modelled hierarchically [@behmanesh2015;@song2019] as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\varepsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \varepsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (11)$$

where $A_w$ is the RMS eighth-floor acceleration of the window and $u_e$ an event random effect. The slope $b$ describes the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. With flat priors on $a$, $b$ and $g$ and half-normal priors of scale 0.1 on $\tau$ and $\sigma$, Eq. (11) is sampled by Metropolis-within-Gibbs (40 000 iterations, first quarter discarded, every tenth retained), with Gaussian full conditionals for the regression coefficients and event effects and random-walk Metropolis steps for $\ln\tau$ and $\ln\sigma$.

The model classes and the hierarchical model assume parameters that are constant within a record or a window. This is checked by tracking $s_k$ and $\eta$ through each record with a joint state–parameter extended Kalman filter (EKF) [@r32] and a Rauch–Tung–Striebel smoother. With the state $\mathbf z=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$, the tracked parameters $\boldsymbol\psi=[\ln s_k,\eta]^{\mathsf T}$ and the time step $n$,

$$\mathbf z_{n+1}=\mathbf A_d(\boldsymbol\psi_n)\mathbf z_n+\mathbf b_d(\boldsymbol\psi_n)\ddot x_{g,n}+\mathbf w_{z,n},\quad \boldsymbol\psi_{n+1}=\boldsymbol\psi_n+\mathbf w_{\psi,n},\quad \mathbf y_n=\mathbf C(\boldsymbol\psi_n)\mathbf z_n+\mathbf v_n \qquad (12)$$

where $\mathbf A_d$ and $\mathbf b_d$ are the exact zero-order-hold matrices for the current parameters and the outputs are those of the model classes. The random-walk intensity $q$ of the parameters and the measurement-noise level $r$, relative to the RMS of each channel, are selected by maximizing the innovation likelihood over a grid, so that the data decide the degree of time variation. The tracker was validated on synthetic records with known parameter histories.

## 3.7 Stage 4: predictive validation

In a blind prediction, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with all damper laws taken from the source. These predictions include extrapolation in amplitude by factors up to 4.6, and the pre-earthquake model applied to the post-earthquake records serves as a wrong-hypothesis control. For each pair, 200 posterior samples of the source record are simulated with the target base input, and the median prediction $\hat{\mathbf y}$ is compared with the measured response by the NRMSE.

The conventional predictive interval adds to each sample a Gaussian error with standard deviation $\mathrm{NRMSE}_{\mathrm{src},j}\,\mathrm{RMS}(\hat{\mathbf y}_j)$, where $\mathrm{NRMSE}_{\mathrm{src},j}$ is the error of the source record's own fit. It treats the stiffness as constant and therefore cannot represent its variability between events and with amplitude. In the proposed construction, this variability is embedded in the posterior predictive. For this purpose, Eq. (11) is extended by amplitude slopes that depend on the structural state,

$$y_w=a+b_{\mathrm{pre}}\,x_w\,(1-p_e)+g\,p_e+b_{\mathrm{post}}\,x_w\,p_e+u_e+\varepsilon_w \qquad (13)$$

with $x_w=\ln(A_w/A_{\mathrm{ref}})$, $p_e=1$ for the post-earthquake records and 0 otherwise, and the error terms of Eq. (11). Both slopes have Gaussian priors $\mathcal N(0,0.05^2)$, so that a slope informed by a single record remains uncertain. For a blind prediction of a target record $e^*$ from a source record $e$, Eq. (13) is refitted without the windows of $e^*$. Each posterior sample of the source record is combined with a joint sample of the hierarchical parameters, and the stiffness factors of the lower and upper stories are made piecewise constant over segments of 10 s:

$$\ln s_{L,U}(t)=\ln s_{L,U}^{(e)}+b_{p_e}\left[\bar x(t)-\bar x_e\right]+\left(u_{e^*}-u_e\right)+\varepsilon(t),\quad u_{e^*}\sim\mathcal N(0,\tau^2),\ \varepsilon(t)\sim\mathcal N(0,\sigma^2) \qquad (14)$$

Here $\bar x(t)$ is the logarithm of the RMS eighth-floor acceleration in a 20-s window centred on the segment, taken from the predicted median response and updated once, and $\bar x_e$ is the energy-weighted mean window amplitude of the source record; both are limited to the amplitude range of the fitted windows, so the log-linear law is not extrapolated. The slope $b_{p_e}$ belongs to the structural state of the source record, that is, to the hypothesis being tested. The result is a posterior predictive of a hierarchical Bayesian model [@behmanesh2015;@sedehi2019] with amplitude- and state-dependent parameter variability, related to embedded model-error formulations [@sargsyan2015]. A Gaussian prediction error proportional to the RMS of the predicted median is added, scaled so that the 90% interval of the source record's own prediction, without the new-event term, covers 90% of its samples; no target response is used. The constructions are compared by the coverage of their 90% intervals and by the interval score of a central $(1-\alpha)$ interval $[l,u]$ [@gneiting2007],

$$S=(u-l)+\frac{2}{\alpha}(l-y)\,\mathbb{1}(y<l)+\frac{2}{\alpha}(y-u)\,\mathbb{1}(y>u) \qquad (15)$$

averaged over time and normalized by the RMS of the measured response, which rewards narrow intervals and penalizes misses.

As a further check, the 2011-04-07 record is identified with class C6 from two of its three channels, and the remaining channel is predicted (leave-one-sensor-out).
