---
title: "Bayesian Forensic Assessment of Oil-Damper Failure and Effective Stiffness Loss during the 2011 Great East Japan Earthquake"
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

Strong earthquakes often disable the monitoring systems that should document them, so damage to supplemental dampers must be inferred from incomplete records. This paper presents a staged Bayesian forensic assessment of an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, when a power outage prevented recording the mainshock response. Records from 2003 to 2017, including damper measurements and nearby mainshock ground motion, support three contributions. First, a posterior-predictive reconstruction conditioned on the observed damage quantifies damper demand and failure in the unrecorded event: the first-story dampers had entered their cushion zone during the foreshock, their unconstrained mainshock piston-travel demand had a median of I4_XP1_MED mm against an allowable 24 mm, and they ruptured at about 87 s. Second, a record taken after the removal of the first-story dampers shows that the structural response alone can credit absent devices with substantial efficiency. Model-class selection with physical bounds, a hierarchical amplitude-dependent model and the device sensors separate the two causes: the post-earthquake records require the lost dampers together with a distributed reduction of about 20% in effective stiffness (post-to-pre ratio HIER_RATIO east–west, NS_RATIO north–south), which caused most of the frequency drop and persisted after the repair. Third, blind cross-event predictions show that single-record intervals understate uncertainty: propagating the stiffness variability between events raises the coverage of 90% intervals from CALB_COV_CUR to CALB_COV_PROP. Damper stroke should be checked against long-duration ground motions, and damper health judged from device sensors rather than frequency changes.

**Keywords:** Oil dampers; Forensic engineering; Structural health monitoring; Bayesian model updating; Model class selection; Hierarchical Bayesian modelling; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2;@r3;@r4;@r5], but evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage [@r6]. A forensic assessment must then infer the state of the devices, the demand of the unrecorded event and the cause of any change in the structure from a few records before and after it. Frequency changes, the most common indicator, are ambiguous: natural frequencies wander with amplitude and time [@clinton], real damage in full-scale tests changes them only slightly [@ji2011], and controlled buildings show such changes before, during and after strong events [@dan].

The 2011 Great East Japan Earthquake (GEJE) provided a rare negative case. While response-controlled buildings generally performed well [@r6], all first-story oil dampers of an eight-story steel building of Tohoku Institute of Technology in Sendai ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, whereas the frame showed no significant visible damage [@r7;@r8]. The damping system is documented in its design report [@r44]. Cao et al. [@r7] reported the damage, Qiu [@qiu] analysed the records and simulated the mainshock with a finite-element model, Xie et al. [@r8] attributed the failure to insufficient stroke and collision of the piston with the abutment, and Cao et al. [@r9] proposed a retrofit. Tong et al. examined the dynamic properties before and after the earthquake [@r10], long-term monitoring [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and floor-wise damping [@r13].

Three questions remain open. First, the mainshock demand on the dampers has only been estimated by single deterministic simulations (60–77 mm in the first story [@r7;@r8;@qiu]) with an assumed damper law, so its uncertainty and the time of rupture are unknown. Second, the frequency drop after the earthquake has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although the finite-element model of Qiu [@qiu] indicates that removing the dampers changes the first frequency by less than 1%, and damper loss has not been separated from a change of the frame by a formal test. Third, the models of the building have been checked only against the records used to identify them.

System identification provides the tools: Kalman filter (KF)-based estimation of known damper models [@r14;@r15;@r16;@r17;@r18], unknown-input formulations for unknown damper forces [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29], adaptive filters that reduce the sensitivity to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42], Bayesian model updating [@beck] with model-class selection by the evidence [@ching2007;@muto2008], hierarchical formulations for amplitude-dependent parameters [@behmanesh2015;@song2019], substructure identification from measured interface motion [@koh1991] and treatments of correlated prediction errors [@simoen2013]. Maxwell-type models with series stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle [@miyamoto2010;@scozzese2021]. These tools have not been combined for a damped building with incomplete records.

This paper combines them in a staged Bayesian assessment of the Sendai building. Its contributions answer the three open questions in turn:

1. A posterior-predictive reconstruction conditioned on the observed damage quantifies the stroke demand of dampers and the times of first stroke-end contact and rupture in an event whose response was not recorded. Its inputs are verified from the device sensors, which show no measurable loss of east–west damping since the year of completion, lost motion in a north–south first-story damper and entry into the cushion zone during the foreshock.
2. The structural response alone is shown not to separate device loss from a change of the frame, since a record taken after the removal of the first-story dampers credits the absent devices with a substantial efficiency. Model-class selection with physical bounds, a hierarchical amplitude-dependent model, an upper substructure and the device sensors separate the two, which overturns the earlier attribution of the frequency drop to the damper failure.
3. Blind predictions between records show that intervals from a single record understate the uncertainty, and embedding the stiffness variability between events improves their predictive calibration on a full-scale building.

Section 2 describes the building and the data, Section 3 the methods and Section 4 the results; Section 5 discusses them and Section 6 concludes.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building completed in 2003 (Figure 1a), approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south, NS). The first two stories form an 8 m atrium, treated as one story; the upper stories are 3.8 m high. The floor masses, derived from the structural drawings, are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof. Four oil dampers per story and direction are installed through chevron braces (Figure 1b, c). They are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [@r44] (Figure 1d). A first-story damper has a piston stroke of 16 mm and a cushion of 8 mm, so an allowable deformation of 24 mm, and a nominal force capacity of 200 kN; an upper-story damper has 8 + 5 = 13 mm and 100 kN. The design maximum forces used to size the orifices were 300 and 200 kN, and the force ratios in this paper refer to the nominal capacities. Forced-vibration tests show that the dampers raise the first frequency by only about 7% at very small amplitude [@r44].

![Figure 1. The building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) oil damper (adapted from [@r44]).](media/fig1_combined.png){width=5.0in}

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak ground acceleration at a strong-motion station on the campus, about 50 m from the building, was 354 cm/s² (EW) and 280 cm/s² (NS) [@r7;@qiu]. All first-story dampers failed mechanically, with the piston rods separated from the cylinders and extensive oil leakage (Figure 2). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [@r7] and, according to later reports, at the fourth story [@r8;@qiu]. No significant visible damage to the steel frame was reported [@r7;@r8].

![Figure 2. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input, measured by two redundant accelerometers), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first and eighth stories. The power failed during the mainshock, whose response was therefore not recorded. Table 1 summarizes the records. The 2010-06-13 and 2011-03-24 events had practically the same base acceleration, and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock. In the repair, the third- and fourth-story dampers were refurbished (September 2012) and the first-story dampers replaced by tin-plug rubber bearings (February 2013) [@r9;@r10]. The 2012-12-07 record was taken between the removal of the first-story dampers and the installation of the bearings. Two aftershocks of July 2011 and LT_N records from 2013–2017, whose damper channels are dead or at very low amplitude, are used for the fundamental frequency only.

Table 1. Earthquake records and peak EW responses (one damper; –: not available; 2015-05-13 damper values at very low amplitude, not used).

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

For practically equal base accelerations (31 and 30 cm/s²), the fundamental frequency in the EW direction, taken from the peak of the transfer function from the base to the eighth floor, dropped from 0.879 Hz (2010-06-13) to 0.747 Hz (2011-03-24), a reduction of 15% (Figure 3a). Between the foreshock and the aftershock it dropped from 0.844 to 0.770 Hz, although the aftershock response was 2.5 times larger (Figure 3b), and all post-earthquake records lie well below the pre-earthquake trend of frequency against response amplitude (Figure 3c). Earlier studies attributed this drop to the loss of damper stiffness [@r7;@r8;@r10]. The records after the repair are discussed in Section 4.5.

![Figure 3. Base-to-eighth-floor transfer functions: (a) equal-input records; (b) foreshock and aftershock; (c) frequency versus response amplitude (dotted: 2010 model without first-story dampers).](figures/fig_frequency_combined.png){width=6.5in}

# 3. Staged Bayesian assessment

## 3.1 Overview

The assessment uses the data typical of a monitored damped building after a strong earthquake: a few records before and after the event, device measurements, the base motion of the main event and an observed damage pattern, but no structural response during the event. Stage 0 checks the devices and their design law against the device sensors, and Stage 1 identifies the frame with explicit devices from the pre-event records. Stages 2–4 answer the three questions of Section 1: Stage 2 reconstructs the damper demand and failure sequence in the unrecorded event, Stage 3 diagnoses the cause of the frequency drop, and Stage 4 tests predictions between records. The posteriors of Stages 1 and 3 are propagated to Stages 2 and 4. The analysis is carried out for the EW direction and repeated independently for the NS direction, whose sensors and dampers are separate.

## 3.2 Structural model with explicit dampers

Each horizontal direction is represented by a seven-degree-of-freedom (DOF) shear model (Figure 4) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and the frame and damper matrices are assembled in chain form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$, with $n_i=4$ dampers per story. The frame damping is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$. DOF 1 is the third floor (top of the atrium), DOFs 2–6 are the fourth to eighth floors and DOF 7 is the roof, so the accelerations are measured at the base, DOF 2 and DOF 6. Stories are named by the floor at their bottom: the first story is the atrium, followed by the third to eighth stories, numbered $i$ = 1, …, 7 in the equations. The damper deformation is taken equal to the story drift $\delta_i$ (regression slope 1.00 for the measured first-story damper), and the equivalent linear (Kelvin) force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

![Figure 4. (a) Shear model with dampers and sensors; (b) upper substructure driven by the fourth-floor acceleration.](figures/fig_v4_model.png){width=5.4in}

## 3.3 Stage 0: device state and damper law

Because a failed device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics: the first-story damper deformation is compared with the fourth-floor displacement relative to the base, obtained by double integration of the measured accelerations (0.2–10 Hz), and the static offsets of the damper channels are tracked across records. For every record with a healthy damper channel, the equivalent Kelvin properties of Eq. (2) are estimated by linear least squares.

The damper law is taken from the mechanical model developed for these devices at the design stage [@r44]. Sinusoidal tests of a half-scale prototype (1.0 and 2.0 Hz, amplitudes up to about 6 mm) and quasi-static tests of the seal led the design report to represent the viscoelastic seal by a four-element model and the oil by a Maxwell fluid whose spring is the elastic deformation of the seal and whose dashpot is the turbulent orifice flow, with a pressure difference approximately proportional to the square of the flow velocity; both components reproduced the tests over a wide range of frequencies and amplitudes. Acceptance tests of the production devices are not documented, so their change in service is judged from the 2003-05-26 record, in the year of completion, which deformed the first-story dampers about as much as the 2011 foreshock (Section 4.1). The simplest form of the design model is the standard linear solid (SLS), with one dashpot $c$, one series stiffness $k_b$ for the seal, oil column, brace and connection, and a parallel spring $k_e$ for the seal. With deformation $\delta(t)$ of one device,

$$f=k_e\delta+f_M,\qquad \dot f_M=k_b\left(\dot\delta-f_M/c\right) \qquad (3)$$

where $f_M$ is the force of the Maxwell branch. The parameters are estimated by weighted nonlinear least squares, either shared by all records or separate for each record, with $\dot\delta$ obtained by central differences and a zero-phase 10-Hz low-pass filter. The SLS is compared with the Kelvin law (K, without series stiffness), the Maxwell law (M, without parallel spring), power-law versions of both with a free dashpot exponent $a$ (PK, MP; $a=2$ for the turbulent law) and a Maxwell law with a backlash gap (MG), by the Laplace (BIC) approximation of the log-evidence with the error variance of each record integrated out,

$$\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r} \qquad (4)$$

where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $N_{\mathrm{eff},r}=2BT_r$ its effective number of samples for bandwidth $B$ = 10 Hz and duration $T_r$, $n_\theta$ the number of law parameters and $n_r$ the number of records. The output-error and AEKF estimates of Stage 1 and the equivalent-linear reference of Stage 2 use the Kelvin law, and the TMCMC posterior of Stage 1 and the reconstruction of Stage 2 use the SLS. Stages 3 and 4 use the Kelvin law, which keeps the model linear so that the many likelihood evaluations can use exact discrete-time simulation.

## 3.4 Stage 1: baseline identification

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are identified from the two pre-earthquake records closest to the mainshock with the dampers fixed to their Stage 0 properties for the same event; the fourth and fifth, and the sixth and seventh stories share stiffnesses because they have the same member sections. The fourth- and eighth-floor accelerations and the first- and eighth-story damper deformations are used, band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. A fast reference estimate minimizes the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (5)$$

over the channels $j$, with covariance $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$ from the Jacobian $\mathbf J$ of the weighted residuals and the residual variance $\hat\sigma^2$ scaled to the effective number of samples ($2BT$ per channel) [@ljung]. The fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

The core estimator is transitional Markov chain Monte Carlo (TMCMC) [@ching2007], which samples the posterior and estimates the evidence $p(\mathbf D\mid\mathcal M)$ used for model-class selection. With Gaussian prediction errors whose variance per channel is integrated out under a Jeffreys prior, the log-likelihood is

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (6)$$

where $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for correlated errors [@simoen2013]. The sampler uses 500 samples per tempering stage and required 8–12 stages, and the log-evidence is decomposed into data fit and information gain [@muto2008]. As a cross-check, the model is also identified with a strong-tracking adaptive extended Kalman filter (AEKF) [@r39;@r43]. All estimators were verified on synthetic data.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The EW ground acceleration recorded at the nearby station (300 s, 100 Hz), taken as base input without spatial variation or soil–structure interaction, drives two models. An equivalent-linear reference with Kelvin dampers links the results to earlier deterministic simulations; its uncertainty is propagated by 300 Monte Carlo samples, with frame parameters drawn from a Gaussian distribution centred on the output-error estimate with covariance $4\boldsymbol{\Sigma}_\theta$ (formal standard deviations doubled for model-form uncertainty) and damper properties between the two pre-earthquake states. The posterior-predictive model contains, in each story $i$, the frame spring and dashpot and $n_i=4$ SLS devices, so that the story shear is

$$V_i=k_i\delta_i+c_{f,i}\dot\delta_i+n_i\,\alpha_i(t)\left(k_{e,i}\delta_i+f_{M,i}\right) \qquad (7)$$

where $\alpha_i(t)\in\{0,1\}$ indicates an intact device. The force of the Maxwell branch $f_{M,i}$ and the piston travel $x_{p,i}$ evolve as

$$\dot f_{M,i}=\begin{cases}k_{b,i}\left(\dot\delta_i-f_{M,i}/c_i\right), & |x_{p,i}|<x_{\mathrm{all},i}\ \text{or}\ \mathrm{sgn}(f_{M,i})\neq\mathrm{sgn}(x_{p,i})\\ \kappa\,k_{b,i}\,\dot\delta_i, & \text{otherwise (contact)}\end{cases}\qquad \dot x_{p,i}=f_{M,i}/c_i\ \text{(no contact)} \qquad (8)$$

with $x_{p,i}$ limited to $\pm x_{\mathrm{all},i}$ (24 mm in the first story, 13 mm above). A device ruptures permanently ($\alpha_i=0$) when $|f_{M,i}|>F_{\mathrm{rup},i}$. The contact stiffness $\kappa k_{b,i}$ represents the series flexibility of the piston rod, abutment, brace and connection, with $\kappa$ sampled over a decade above one, and unloading from contact is elastic. Rupture is instantaneous at an uncertain force threshold, because the torn pistons and opened abutments [@r8] indicate a brittle failure of the rod–abutment connection. The equations are integrated by a fourth-order Runge–Kutta scheme with two substeps per 0.01-s input sample, verified against the exact solution of the linear model.

The frame parameters are drawn from the TMCMC posterior on the 2011-03-09 record. The SLS parameters $\boldsymbol\varphi=[k_e,k_b,c]$ are interpolated between the two pre-earthquake fits, $\ln\boldsymbol\varphi=(1-\lambda)\ln\boldsymbol\varphi_{2010}+\lambda\ln\boldsymbol\varphi_{0309}$ with $\lambda\sim\mathcal U(0,1)$ (each parameter floored at 1 kN/m or 1 kN·s/m before the logarithm, so that a zero $k_e$ enters as a negligible spring; linear interpolation of $k_e$ without the floor gives a median first-story travel of MS_LIN_S), and $\ln\kappa\sim\mathcal U(0,\ln10)$, $F_{\mathrm{rup},1}\sim\mathcal U(200,600)$ kN and $F_{\mathrm{rup},2..7}\sim\mathcal U(100,400)$ kN (shared by the upper stories), with an initial first-story offset of −2.2 mm; 4000 samples are simulated. The frame is kept linear, because no significant frame damage was reported [@r7;@r8] and the reconstructed drift ratios are at most about 2%; the effect of this simplification is bounded by frame-softening variants (Section 4.3). The observation $O$ = {first-story devices ruptured, no upper-story device ruptured} enters through the likelihood $p(O\mid\boldsymbol\vartheta)=\mathbb 1[O(\boldsymbol\vartheta)]$, where $\boldsymbol\vartheta$ collects all sampled parameters, so retaining the samples that reproduce $O$ is exact rejection sampling from $p(\boldsymbol\vartheta\mid O)$. Fragility curves are obtained by scaling the record by 0.05–1.0 (200 samples per scale).

## 3.6 Stage 3: change diagnosis

For each record, seven model classes are compared by their TMCMC evidence with the likelihood of Eq. (6). All classes share the frame shape identified on 2011-03-09 with the frame damping ratio as a nuisance parameter, and the upper-story dampers use the Kelvin law of the eighth-story damper in the same record. The first-story dampers are scaled by an efficiency $\eta$ (uniform prior on [0, 1.5]) relative to the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07), and the frame stiffness globally ($s_k$) or separately below ($s_L$) and above ($s_U$) the fourth floor. Class C0 assumes no change, C1 changes only $\eta$, C2 only $s_k$, C3 sets $\eta=0$ and scales $s_k$, C4 estimates both, and C5 and C6 estimate $s_L$ and $s_U$ with $\eta$ free or zero. The fourth- and eighth-floor accelerations and the eighth-story damper deformation are used, and the pre-earthquake records serve as controls. The selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with $N_{\mathrm{eff}}=2BT$, with AR(1) errors, with doubled prior ranges and with the frame damping bounded below by 80% of its pre-earthquake value.

The fourth to eighth stories are also identified as a substructure [@koh1991] (Figure 4b) driven by the measured absolute acceleration of the fourth floor:

$$\mathbf M_U\ddot{\mathbf x}_U+\mathbf C_U\dot{\mathbf x}_U+\mathbf K_U\mathbf x_U=-\mathbf M_U\mathbf 1\,\ddot x_4^{\mathrm{abs}},\qquad \mathbf K_U=\mathrm{chain}\left(s_U k_{3..7}+n k_d\right) \qquad (9)$$

where $\mathbf x_U$ is the displacement relative to the fourth floor. Because the input is measured, this substructure contains no first-story damper and does not see the foundation, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction.

To separate amplitude dependence from permanent change, each record is divided into windows of $L$ = 20 s with a 10-s step, discarding windows whose eighth-floor RMS acceleration is below 30% of the largest. On a grid of stiffness factors and frame damping ratios, the response in a window is

$$\hat{\mathbf y}_t=\mathbf C\mathbf A_d^{\,t}\mathbf x_{0}+\mathbf y^{f}_t,\qquad t=0,\dots,L-1 \qquad (10)$$

where $\mathbf y^f$ is the forced response from rest and the unknown initial state $\mathbf x_0$ is eliminated by weighted least squares (variable projection). The likelihood follows Eq. (6), the damping is marginalised, and the mean $y_w$ and standard deviation $s_w$ of $\ln s_k$ in each window are modelled hierarchically [@behmanesh2015;@song2019] as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\varepsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \varepsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (11)$$

where $A_w$ is the RMS eighth-floor acceleration of the window, $u_e$ an event random effect, $b$ the amplitude slope of the effective stiffness and $\exp(g)$ the post-to-pre stiffness ratio at equal amplitude. With flat priors on $a$, $b$ and $g$ and half-normal priors of scale 0.1 on $\tau$ and $\sigma$, Eq. (11) is sampled by Metropolis-within-Gibbs.

The assumption of parameters that are constant within a record is checked by tracking $s_k$ and $\eta$ with a joint state–parameter extended Kalman filter (EKF) [@r32] and a Rauch–Tung–Striebel smoother:

$$\mathbf z_{n+1}=\mathbf A_d(\boldsymbol\psi_n)\mathbf z_n+\mathbf b_d(\boldsymbol\psi_n)\ddot x_{g,n}+\mathbf w_{z,n},\quad \boldsymbol\psi_{n+1}=\boldsymbol\psi_n+\mathbf w_{\psi,n},\quad \mathbf y_n=\mathbf C(\boldsymbol\psi_n)\mathbf z_n+\mathbf v_n \qquad (12)$$

where $\mathbf z=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$ is the state, $\boldsymbol\psi=[\ln s_k,\eta]^{\mathsf T}$ the tracked parameters, $n$ the time step and $\mathbf A_d$, $\mathbf b_d$ the exact zero-order-hold matrices; the random-walk and measurement-noise levels are selected by maximizing the innovation likelihood.

## 3.7 Stage 4: predictive validation

In a blind prediction, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with the damper laws of the source. The predictions include extrapolation in amplitude by factors up to 4.6, and the pre-earthquake model applied to the post-earthquake records serves as a wrong-hypothesis control. The median of 200 posterior samples is compared with the measured response by the NRMSE. The conventional predictive interval adds a Gaussian error at the source record's own error level and treats the stiffness as constant. In the proposed construction, the stiffness variability is embedded in the posterior predictive by extending Eq. (11) with state-dependent amplitude slopes,

$$y_w=a+b_{\mathrm{pre}}\,x_w\,(1-p_e)+g\,p_e+b_{\mathrm{post}}\,x_w\,p_e+u_e+\varepsilon_w \qquad (13)$$

with $x_w=\ln(A_w/A_{\mathrm{ref}})$, $p_e=1$ for the post-earthquake records and 0 otherwise, and priors $\mathcal N(0,0.05^2)$ on both slopes. Eq. (13) is refitted without the target record $e^*$, and each posterior sample of the source record $e$ is combined with a joint sample of the hierarchical parameters, with the stiffness factors piecewise constant over 10-s segments:

$$\ln s_{L,U}(t)=\ln s_{L,U}^{(e)}+b_{p_e}\left[\bar x(t)-\bar x_e\right]+\left(u_{e^*}-u_e\right)+\varepsilon(t),\quad u_{e^*}\sim\mathcal N(0,\tau^2),\ \varepsilon(t)\sim\mathcal N(0,\sigma^2) \qquad (14)$$

where $\bar x(t)$ is the logarithm of the RMS eighth-floor acceleration of the predicted median in a 20-s window, $\bar x_e$ the mean window amplitude of the source record, both limited to the fitted range, and the slope $b_{p_e}$ belongs to the hypothesis being tested; the construction is a hierarchical posterior predictive [@behmanesh2015;@sedehi2019] related to embedded model-error formulations [@sargsyan2015]. A prediction error scaled so that the 90% interval of the source record's own prediction is calibrated is added; no target response is used. The constructions are compared by the coverage of their 90% intervals and by the interval score of a central $(1-\alpha)$ interval $[l,u]$ [@gneiting2007],

$$S=(u-l)+\frac{2}{\alpha}(l-y)\,\mathbb{1}(y<l)+\frac{2}{\alpha}(y-u)\,\mathbb{1}(y>u) \qquad (15)$$

averaged over time and normalized by the RMS of the measured response. In addition, the 2011-04-07 record is identified from two of its three channels and the third is predicted (leave-one-sensor-out).
