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

Strong earthquakes often disable the monitoring systems that should document them, so damage to supplemental dampers must be inferred from incomplete records. This paper presents a staged Bayesian forensic assessment of an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, while a power outage prevented recording the mainshock. Four records with damper measurements, two before and two after the mainshock, and the mainshock base motion are combined through sensor checks, a posterior-predictive mainshock reconstruction conditioned on the observed damage, model-class selection with a hierarchical amplitude-dependent stiffness model, and blind cross-event predictions. The first-story dampers entered their cushion zone during the foreshock; the reconstructed mainshock piston-travel demand had a median of 56 mm against an allowable 24 mm, and rupture occurred about 87 s into the record. After the mainshock, the records require the lost dampers together with a distributed reduction of about 20% in effective stiffness at equal amplitude (post-to-pre ratio 0.80 east–west, 0.82 north–south), so the frequency drop was caused mainly by stiffness loss, not by the damper failure. Propagating the stiffness variability between events raises the coverage of blind 90% predictive intervals from 0.65 to 0.94. Damper stroke margins should be checked against long-duration ground motions, and frequency changes alone cannot reveal damper failure.

**Keywords:** Oil dampers; Forensic engineering; Structural health monitoring; Bayesian model updating; Model class selection; Hierarchical Bayesian modelling; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [1–5], but evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage [6]. A forensic assessment must then infer the state of the devices, the demand of the unrecorded event and the cause of any change in the structure from a few records before and after it. Frequency changes, the most common indicator, are ambiguous: natural frequencies wander with amplitude and time [7], real damage in full-scale tests changes them only slightly [8], and controlled buildings show such changes before, during and after strong events [9].

The 2011 Great East Japan Earthquake (GEJE) provided a rare negative case. While response-controlled buildings generally performed well [6], all first-story oil dampers of an eight-story steel building of Tohoku Institute of Technology in Sendai ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, whereas the frame showed no significant visible damage [10,11]. The damping system is documented in its design report [12]. Cao et al. [10] reported the damage, Qiu [13] analysed the records and simulated the mainshock with a finite-element model, Xie et al. [11] attributed the failure to insufficient stroke and collision of the piston with the abutment, and Cao et al. [14] proposed a retrofit. Tong et al. examined the dynamic properties before and after the earthquake [15], long-term monitoring [16], particle-filter identification of a nonlinear oil-damper model [17] and floor-wise damping [18].

Three questions remain open. First, the mainshock demand on the dampers has only been estimated by single deterministic simulations (60–77 mm in the first story [10,11,13]) with an assumed damper law, so its uncertainty and the time of rupture are unknown. Second, the frequency drop after the earthquake has been attributed to the loss of damper stiffness [10,11,15], although the finite-element model of Qiu [13] indicates that removing the dampers changes the first frequency by less than 1%, and damper loss has not been separated from a change of the frame by a formal test. Third, the models of the building have been checked only against the records used to identify them.

System identification provides the tools: Kalman filter (KF)-based estimation of known damper models [19–23], unknown-input formulations for unknown damper forces [24–34], adaptive filters that reduce the sensitivity to the noise covariances [35–47], Bayesian model updating [48] with model-class selection by the evidence [49,50], hierarchical formulations for amplitude-dependent parameters [51,52], substructure identification from measured interface motion [53] and treatments of correlated prediction errors [54]. Maxwell-type models with series stiffness are the accepted baseline for oil and viscous dampers [55], and end-stroke impact makes their failure brittle [56,57]. These tools have not been combined for a damped building with incomplete records.

This paper combines them in a staged Bayesian assessment of the Sendai building. Its contributions are fourfold. First, the mainshock stroke demand and the times of first contact and rupture are quantified by posterior-predictive simulation with stroke-end contact and rupture, conditioned on the observed damage. Second, damper loss and stiffness change are separated by model-class selection, a hierarchical amplitude-dependent model and an upper substructure, which overturns the earlier attribution of the frequency drop to the damper failure. Third, the design damper law is checked against in-service force measurements. Fourth, blind cross-event predictions whose intervals embed the stiffness variability between events are shown to be calibrated on a full-scale building. Section 2 describes the building and the data, Section 3 the methods and Section 4 the results; Section 5 discusses them and Section 6 concludes.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building completed in 2003 (Figure 1a), approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south, NS). The first two stories form an 8 m atrium, treated as one story; the upper stories are 3.8 m high. The floor masses, derived from the structural drawings, are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof. Four oil dampers per story and direction are installed through chevron braces (Figure 1b, c). They are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [12] (Figure 1d). A first-story damper has a piston stroke of 16 mm and a cushion of 8 mm, so an allowable deformation of 24 mm, and a nominal force capacity of 200 kN; an upper-story damper has 8 + 5 = 13 mm and 100 kN. The design maximum forces used to size the orifices were 300 and 200 kN, and the force ratios in this paper refer to the nominal capacities. Forced-vibration tests show that the dampers raise the first frequency by only about 7% at very small amplitude [12].

![Figure 1. The eight-story steel building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) dimensions of the oil damper (adapted from [12]).](media/fig1_combined.png){width=5.04in}

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration at the first floor was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers failed mechanically, with the piston rods separated from the cylinders and extensive oil leakage (Figure 2). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [10] and, according to later reports, at the fourth story [11,13]. No significant visible damage to the steel frame was reported [10,11].

![Figure 2. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=5.04in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input, measured by two redundant accelerometers), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first and eighth stories. The power failed during the mainshock, whose first-floor acceleration was retrieved from a separate strong-motion recorder. Table 1 summarizes the records. The 2010-06-13 and 2011-03-24 events had practically the same base acceleration, and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock. The dampers were modified from 2012 onwards [14,15], so the 2015 record is used only descriptively.

Table 1. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device; –: not available, because the first-story damper channel does not follow the story motion (device disconnected after the mainshock, Section 4.1).

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
| 2005-08-16 | pre | 0.9 | 0.9 | 0.4 | – | – | 0.01 | 0.05 |
| 2010-06-13 | pre | 30.7 | 32.3 | 36.3 | 4.2 | 8.8 | 0.44 | 1.05 |
| 2011-03-09 | pre | 31.0 | 94.7 | 127.8 | 14.5 | 62.2 | 1.50 | 2.73 |
| 2011-03-24 | post | 30.1 | 50.8 | 69.9 | – | – | 0.94 | 2.05 |
| 2011-04-07 | post | 175.8 | 242.9 | 323.8 | – | – | 5.34 | 14.47 |
| 2015-05-13 | post | 5.8 | 7.2 | 6.8 | – | – | 0.09 | 0.17 |

For practically equal base accelerations (31 and 30 cm/s²), the fundamental frequency in the EW direction, taken from the peak of the transfer function from the base to the eighth floor, dropped from 0.879 Hz (2010-06-13) to 0.747 Hz (2011-03-24), a reduction of 15% (Figure 3a). Between the foreshock and the aftershock it dropped from 0.844 to 0.770 Hz, although the aftershock response was 2.5 times larger (Figure 3b), and all post-earthquake records lie well below the pre-earthquake trend of frequency against response amplitude (Figure 3c). Earlier studies attributed this drop to the loss of damper stiffness [10,11,15]. The 2015 record (0.822 Hz) belongs to the retrofitted configuration and is not interpreted further.

![Figure 3. Transfer functions from the base to the eighth floor for (a) records of equal input amplitude before and after the mainshock and (b) the foreshock and the aftershock; (c) fundamental frequency versus peak eighth-floor acceleration for the pre-earthquake (open circles) and post-earthquake (filled squares) records, with the frequency of the 2010 model without the first-story dampers (dotted line; Section 4.5).](figures/fig_frequency_combined.png){width=5.04in}

# 3. Staged Bayesian assessment

## 3.1 Overview

The assessment uses the data typical of a monitored damped building after a strong earthquake: a few records before and after the event, device measurements, the base motion of the main event and an observed damage pattern, but no structural response during the event. Stage 0 checks the devices and their design law against the device sensors, and Stage 1 identifies the frame with explicit devices from the pre-event records. Stages 2–4 answer the three questions of Section 1: Stage 2 reconstructs the damper demand and failure sequence in the unrecorded event, Stage 3 diagnoses the cause of the frequency drop, and Stage 4 tests predictions between records. The posteriors of Stages 1 and 3 are propagated to Stages 2 and 4. The analysis is carried out for the EW direction and repeated independently for the NS direction, whose sensors and dampers are separate.

## 3.2 Structural model with explicit dampers

Each horizontal direction is represented by a seven-degree-of-freedom (DOF) shear model (Figure 4) subjected to the base acceleration $\ddot{x}_g$:



| | | |
|:---|:----------------------------------:|---:|
| | $$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g$$ | (1) |



where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and the frame and damper matrices are assembled in chain form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$, with $n_i=4$ dampers per story. The frame damping is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$. DOF 1 is the third floor (top of the atrium), DOFs 2–6 are the fourth to eighth floors and DOF 7 is the roof, so the accelerations are measured at the base, DOF 2 and DOF 6. Stories are named by the floor at their bottom: the first story is the atrium, followed by the third to eighth stories, numbered $i$ = 1, …, 7 in the equations. The damper deformation is taken equal to the story drift $\delta_i$ (regression slope 1.00 for the measured first-story damper), and the equivalent linear (Kelvin) force in one device is



| | | |
|:---|:----------------------------------:|---:|
| | $$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i$$ | (2) |



![Figure 4. (a) Seven-degree-of-freedom shear model with frame and damper elements, sensor locations and the substructure interface at the fourth floor; (b) upper substructure (fourth to eighth stories) driven by the measured fourth-floor acceleration.](figures/fig_v4_model.png){width=4.80in}

## 3.3 Stage 0: device state and damper law

Because a failed device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics: the first-story damper deformation is compared with the fourth-floor displacement relative to the base, obtained by double integration of the measured accelerations (0.2–10 Hz), and the static offsets of the damper channels are tracked across records. For every record with a healthy damper channel, the equivalent Kelvin properties of Eq. (2) are estimated by linear least squares.

The damper law is taken from the mechanical model developed for these devices at the design stage [12]. Sinusoidal tests of a half-scale prototype (1.0 and 2.0 Hz, amplitudes up to about 6 mm) and quasi-static tests of the seal led the design report to represent the viscoelastic seal by a four-element model and the oil by a Maxwell fluid whose spring is the elastic deformation of the seal and whose dashpot is the turbulent orifice flow, with a pressure difference approximately proportional to the square of the flow velocity; both components reproduced the tests over a wide range of frequencies and amplitudes. Acceptance tests of the production devices are not documented, and the only earlier record with a measurable damper response (2005) is too small to be used, so the change of the devices in service can be judged only from the two pre-earthquake records. The simplest form of the design model is the standard linear solid (SLS), with one dashpot $c$, one series stiffness $k_b$ for the seal, oil column, brace and connection, and a parallel spring $k_e$ for the seal. With deformation $\delta(t)$ of one device,



| | | |
|:---|:----------------------------------:|---:|
| | $$f=k_e\delta+f_M,\qquad \dot f_M=k_b\left(\dot\delta-f_M/c\right)$$ | (3) |



where $f_M$ is the force of the Maxwell branch. The parameters are estimated by weighted nonlinear least squares, either shared by all records or separate for each record, with $\dot\delta$ obtained by central differences and a zero-phase 10-Hz low-pass filter. The SLS is compared with the Kelvin law (K, without series stiffness), the Maxwell law (M, without parallel spring), power-law versions of both with a free dashpot exponent $a$ (PK, MP; $a=2$ for the turbulent law) and a Maxwell law with a backlash gap (MG), by the Laplace (BIC) approximation of the log-evidence with the error variance of each record integrated out,



| | | |
|:---|:----------------------------------:|---:|
| | $$\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r}$$ | (4) |



where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $N_{\mathrm{eff},r}=2BT_r$ its effective number of samples for bandwidth $B$ = 10 Hz and duration $T_r$, $n_\theta$ the number of law parameters and $n_r$ the number of records. The output-error and AEKF estimates of Stage 1 and the equivalent-linear reference of Stage 2 use the Kelvin law, and the TMCMC posterior of Stage 1 and the reconstruction of Stage 2 use the SLS. Stages 3 and 4 use the Kelvin law, which keeps the model linear so that the many likelihood evaluations can use exact discrete-time simulation.

## 3.4 Stage 1: baseline identification

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are identified from the two pre-earthquake records with the dampers fixed to their Stage 0 properties for the same event; the fourth and fifth, and the sixth and seventh stories share stiffnesses because they have the same member sections. The fourth- and eighth-floor accelerations and the first- and eighth-story damper deformations are used, band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. A fast reference estimate minimizes the weighted output error



| | | |
|:---|:----------------------------------:|---:|
| | $$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2$$ | (5) |



over the channels $j$, with covariance $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$ from the Jacobian $\mathbf J$ of the weighted residuals and the residual variance $\hat\sigma^2$ scaled to the effective number of samples ($2BT$ per channel) [58]. The fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

The core estimator is transitional Markov chain Monte Carlo (TMCMC) [49], which samples the posterior and estimates the evidence $p(\mathbf D\mid\mathcal M)$ used for model-class selection. With Gaussian prediction errors whose variance per channel is integrated out under a Jeffreys prior, the log-likelihood is



| | | |
|:---|:----------------------------------:|---:|
| | $$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const}$$ | (6) |



where $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for correlated errors [54]. The sampler uses 500 samples per tempering stage and required 8–12 stages, and the log-evidence is decomposed into data fit and information gain [50]. As a cross-check, the model is also identified with a strong-tracking adaptive extended Kalman filter (AEKF) [44,59]. All estimators were verified on synthetic data.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz) drives two models. An equivalent-linear reference with Kelvin dampers links the results to earlier deterministic simulations; its uncertainty is propagated by 300 Monte Carlo samples, with frame parameters drawn from a Gaussian distribution centred on the output-error estimate with covariance $4\boldsymbol{\Sigma}_\theta$ (formal standard deviations doubled for model-form uncertainty) and damper properties between the two pre-earthquake states. The posterior-predictive model contains, in each story $i$, the frame spring and dashpot and $n_i=4$ SLS devices, so that the story shear is



| | | |
|:---|:----------------------------------:|---:|
| | $$V_i=k_i\delta_i+c_{f,i}\dot\delta_i+n_i\,\alpha_i(t)\left(k_{e,i}\delta_i+f_{M,i}\right)$$ | (7) |



where $\alpha_i(t)\in\{0,1\}$ indicates an intact device. The force of the Maxwell branch $f_{M,i}$ and the piston travel $x_{p,i}$ evolve as



| | | |
|:---|:----------------------------------:|---:|
| | $$\dot f_{M,i}=\begin{cases}k_{b,i}\left(\dot\delta_i-f_{M,i}/c_i\right), & \vert x_{p,i}\vert <x_{\mathrm{all},i}\ \text{or}\ \mathrm{sgn}(f_{M,i})\neq\mathrm{sgn}(x_{p,i})\\ \kappa\,k_{b,i}\,\dot\delta_i, & \text{otherwise (contact)}\end{cases}\qquad \dot x_{p,i}=f_{M,i}/c_i\ \text{(no contact)}$$ | (8) |



with $x_{p,i}$ limited to $\pm x_{\mathrm{all},i}$ (24 mm in the first story, 13 mm above). A device ruptures permanently ($\alpha_i=0$) when $|f_{M,i}|>F_{\mathrm{rup},i}$. The contact stiffness $\kappa k_{b,i}$ represents the series flexibility of the piston rod, abutment, brace and connection, with $\kappa$ sampled over a decade above one, and unloading from contact is elastic. Rupture is instantaneous at an uncertain force threshold, because the torn pistons and opened abutments [11] indicate a brittle failure of the rod–abutment connection. The equations are integrated by a fourth-order Runge–Kutta scheme with two substeps per 0.01-s input sample, verified against the exact solution of the linear model.

The frame parameters are drawn from the TMCMC posterior on the 2011-03-09 record. The SLS parameters $\boldsymbol\varphi=[k_e,k_b,c]$ are interpolated between the two pre-earthquake fits, $\ln\boldsymbol\varphi=(1-\lambda)\ln\boldsymbol\varphi_{2010}+\lambda\ln\boldsymbol\varphi_{0309}$ with $\lambda\sim\mathcal U(0,1)$, and $\ln\kappa\sim\mathcal U(0,\ln10)$, $F_{\mathrm{rup},1}\sim\mathcal U(200,600)$ kN and $F_{\mathrm{rup},2..7}\sim\mathcal U(100,400)$ kN (shared by the upper stories), with an initial first-story offset of −2.2 mm; 4000 samples are simulated. The frame is kept linear, because no significant frame damage was reported [10,11] and the reconstructed drift ratios are at most about 2%; the effect of this simplification is bounded by frame-softening variants (Section 4.3). The observation $O$ = {first-story devices ruptured, no upper-story device ruptured} enters through the likelihood $p(O\mid\boldsymbol\vartheta)=\mathbb 1[O(\boldsymbol\vartheta)]$, where $\boldsymbol\vartheta$ collects all sampled parameters, so retaining the samples that reproduce $O$ is exact rejection sampling from $p(\boldsymbol\vartheta\mid O)$. Fragility curves are obtained by scaling the record by 0.05–1.0 (200 samples per scale).

## 3.6 Stage 3: change diagnosis

For each record, seven model classes are compared by their TMCMC evidence with the likelihood of Eq. (6). All classes share the frame shape identified on 2011-03-09 with the frame damping ratio as a nuisance parameter, and the upper-story dampers use the Kelvin law of the eighth-story damper in the same record. The first-story dampers are scaled by an efficiency $\eta$ (uniform prior on [0, 1.5]) relative to the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07), and the frame stiffness globally ($s_k$) or separately below ($s_L$) and above ($s_U$) the fourth floor. Class C0 assumes no change, C1 changes only $\eta$, C2 only $s_k$, C3 sets $\eta=0$ and scales $s_k$, C4 estimates both, and C5 and C6 estimate $s_L$ and $s_U$ with $\eta$ free or zero. The fourth- and eighth-floor accelerations and the eighth-story damper deformation are used, and the pre-earthquake records serve as controls. The selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with $N_{\mathrm{eff}}=2BT$, with AR(1) errors, with doubled prior ranges and with the frame damping bounded below by 80% of its pre-earthquake value.

The fourth to eighth stories are also identified as a substructure [53] (Figure 4b) driven by the measured absolute acceleration of the fourth floor:



| | | |
|:---|:----------------------------------:|---:|
| | $$\mathbf M_U\ddot{\mathbf x}_U+\mathbf C_U\dot{\mathbf x}_U+\mathbf K_U\mathbf x_U=-\mathbf M_U\mathbf 1\,\ddot x_4^{\mathrm{abs}},\qquad \mathbf K_U=\mathrm{chain}\left(s_U k_{3..7}+n k_d\right)$$ | (9) |



where $\mathbf x_U$ is the displacement relative to the fourth floor. Because the input is measured, this substructure contains no first-story damper and does not see the foundation, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction.

To separate amplitude dependence from permanent change, each record is divided into windows of $L$ = 20 s with a 10-s step, discarding windows whose eighth-floor RMS acceleration is below 30% of the largest. On a grid of stiffness factors and frame damping ratios, the response in a window is



| | | |
|:---|:----------------------------------:|---:|
| | $$\hat{\mathbf y}_t=\mathbf C\mathbf A_d^{\,t}\mathbf x_{0}+\mathbf y^{f}_t,\qquad t=0,\dots,L-1$$ | (10) |



where $\mathbf y^f$ is the forced response from rest and the unknown initial state $\mathbf x_0$ is eliminated by weighted least squares (variable projection). The likelihood follows Eq. (6), the damping is marginalised, and the mean $y_w$ and standard deviation $s_w$ of $\ln s_k$ in each window are modelled hierarchically [51,52] as



| | | |
|:---|:----------------------------------:|---:|
| | $$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\varepsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \varepsilon_w\sim\mathcal N(0,s_w^2+\sigma^2)$$ | (11) |



where $A_w$ is the RMS eighth-floor acceleration of the window, $u_e$ an event random effect, $b$ the amplitude slope of the effective stiffness and $\exp(g)$ the post-to-pre stiffness ratio at equal amplitude. With flat priors on $a$, $b$ and $g$ and half-normal priors of scale 0.1 on $\tau$ and $\sigma$, Eq. (11) is sampled by Metropolis-within-Gibbs.

The assumption of parameters that are constant within a record is checked by tracking $s_k$ and $\eta$ with a joint state–parameter extended Kalman filter (EKF) [37] and a Rauch–Tung–Striebel smoother:



| | | |
|:---|:----------------------------------:|---:|
| | $$\mathbf z_{n+1}=\mathbf A_d(\boldsymbol\psi_n)\mathbf z_n+\mathbf b_d(\boldsymbol\psi_n)\ddot x_{g,n}+\mathbf w_{z,n},\quad \boldsymbol\psi_{n+1}=\boldsymbol\psi_n+\mathbf w_{\psi,n},\quad \mathbf y_n=\mathbf C(\boldsymbol\psi_n)\mathbf z_n+\mathbf v_n$$ | (12) |



where $\mathbf z=[\mathbf x^{\mathsf T},\dot{\mathbf x}^{\mathsf T}]^{\mathsf T}$ is the state, $\boldsymbol\psi=[\ln s_k,\eta]^{\mathsf T}$ the tracked parameters, $n$ the time step and $\mathbf A_d$, $\mathbf b_d$ the exact zero-order-hold matrices; the random-walk and measurement-noise levels are selected by maximizing the innovation likelihood.

## 3.7 Stage 4: predictive validation

In a blind prediction, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with the damper laws of the source. The predictions include extrapolation in amplitude by factors up to 4.6, and the pre-earthquake model applied to the post-earthquake records serves as a wrong-hypothesis control. The median of 200 posterior samples is compared with the measured response by the NRMSE. The conventional predictive interval adds a Gaussian error at the source record's own error level and treats the stiffness as constant. In the proposed construction, the stiffness variability is embedded in the posterior predictive by extending Eq. (11) with state-dependent amplitude slopes,



| | | |
|:---|:----------------------------------:|---:|
| | $$y_w=a+b_{\mathrm{pre}}\,x_w\,(1-p_e)+g\,p_e+b_{\mathrm{post}}\,x_w\,p_e+u_e+\varepsilon_w$$ | (13) |



with $x_w=\ln(A_w/A_{\mathrm{ref}})$, $p_e=1$ for the post-earthquake records and 0 otherwise, and priors $\mathcal N(0,0.05^2)$ on both slopes. Eq. (13) is refitted without the target record $e^*$, and each posterior sample of the source record $e$ is combined with a joint sample of the hierarchical parameters, with the stiffness factors piecewise constant over 10-s segments:



| | | |
|:---|:----------------------------------:|---:|
| | $$\ln s_{L,U}(t)=\ln s_{L,U}^{(e)}+b_{p_e}\left[\bar x(t)-\bar x_e\right]+\left(u_{e^*}-u_e\right)+\varepsilon(t),\quad u_{e^*}\sim\mathcal N(0,\tau^2),\ \varepsilon(t)\sim\mathcal N(0,\sigma^2)$$ | (14) |



where $\bar x(t)$ is the logarithm of the RMS eighth-floor acceleration of the predicted median in a 20-s window, $\bar x_e$ the mean window amplitude of the source record, both limited to the fitted range, and the slope $b_{p_e}$ belongs to the hypothesis being tested; the construction is a hierarchical posterior predictive [51,60] related to embedded model-error formulations [61]. A prediction error scaled so that the 90% interval of the source record's own prediction is calibrated is added; no target response is used. The constructions are compared by the coverage of their 90% intervals and by the interval score of a central $(1-\alpha)$ interval $[l,u]$ [62],



| | | |
|:---|:----------------------------------:|---:|
| | $$S=(u-l)+\frac{2}{\alpha}(l-y)\,\mathbb{1}(y<l)+\frac{2}{\alpha}(y-u)\,\mathbb{1}(y>u)$$ | (15) |



averaged over time and normalized by the RMS of the measured response. In addition, the 2011-04-07 record is identified from two of its three channels and the third is predicted (leave-one-sensor-out).

# 4. Results

## 4.1 State of the dampers and their law

Before the mainshock, the first-story damper deformation followed the story motion: its correlation with the double-integrated fourth-floor displacement was 0.99 in 2010 and 0.94 on 2011-03-09 (Figure 5a). On 2011-04-07, when the fourth floor moved by up to 79 mm relative to the base, the damper deformed by less than 1.5 mm, with a correlation of 0.01 (Figure 5b). The static offset of the deformation channel changed from at most 2.2 mm in magnitude to about −19.6 mm after the mainshock, close to the 24 mm allowable travel, and the force channel acquired a constant offset of −31 kN with no dynamic content (Figure 5c). The first-story dampers were therefore mechanically disconnected, not merely degraded, as observed in the field [11].

![Figure 5. Sensor-level evidence for the first-story damper: deformation versus fourth-floor displacement relative to the base on (a) 2011-03-09 and (b) 2011-04-07; (c) static offsets of the damper channels across the records (deformation in mm, force in kN; the 2015 record belongs to the retrofitted configuration and is not interpreted).](figures/fig_sensor_forensics.png){width=5.04in}

Figure 6 shows the measured force–deformation relations, and Table 2 lists the equivalent Kelvin and the record-specific SLS properties of single dampers. The SLS has the highest evidence for both devices, ahead of the Maxwell law by 243–257 and of the Kelvin law by 476–686 log-evidence units. The power-law dashpots give exponents of 0.75–1.34 rather than the turbulent value of 2 and change the evidence of their linear counterparts by only −25 to +43 units, and the backlash gap converges to zero. The measured forces thus confirm the structure of the design model [12], a viscoelastic spring in parallel with a Maxwell branch, but not its quadratic orifice law, in agreement with the comparison of damper models by Qiu [13].

![Figure 6. Measured force–deformation relations of the first-story (1F) and eighth-story (8F) dampers and the fitted equivalent Kelvin law.](figures/fig_damper_hysteresis.png){width=5.04in}

Table 2. Properties of a single oil damper identified from measured force and deformation (EW): equivalent Kelvin law and record-specific SLS law (Eq. (3)); the last two rows give the eighth-story SLS parameters fitted jointly to the pre- and to the post-earthquake records. $R^2=1-\mathrm{NRMSE}^2$ of the force; –: not fitted (disconnected first-story dampers).

| Event | Location | $c_d$ (kN·s/m) | $k_d$ (kN/m) | $R^2$ Kelvin | $c$ SLS (kN·s/m) | $k_b$ (kN/m) | $k_e$ (kN/m) | $R^2$ SLS |
|---|---|---|---|---|---|---|---|---|
| 2010-06-13 | 1F | 171 | 1627 | 0.97 | 209 | 3243 | 1224 | 0.98 |
| 2010-06-13 | 8F | 108 | 1380 | 0.68 | 440 | 2234 | 0 | 0.72 |
| 2011-03-09 | 1F | 367 | 3412 | 0.81 | 1397 | 5308 | 0 | 0.88 |
| 2011-03-09 | 8F | 151 | 1231 | 0.87 | 493 | 1853 | 0 | 0.90 |
| 2011-03-24 | 1F | – | – | – | – | – | – | – |
| 2011-03-24 | 8F | 182 | 1980 | 0.96 | 246 | 2669 | 1517 | 0.98 |
| 2011-04-07 | 1F | – | – | – | – | – | – | – |
| 2011-04-07 | 8F | 170 | 1912 | 0.93 | 243 | 3437 | 1445 | 0.96 |
| pre (grouped) | 8F | – | – | – | 210 | 2226 | 726 | – |
| post (grouped) | 8F | – | – | – | 237 | 3251 | 1525 | – |

The first-story damper is strongly amplitude dependent: between the 2010 record (4 mm peak deformation) and the foreshock (15 mm), its equivalent damping coefficient increased from 171 to 367 kN·s/m and its equivalent stiffness from 1.6 to 3.4 MN/m. Record-specific parameters are preferred over a single law by more than 600 log units for every law, and the stiffening persists when the parts of the foreshock with cushion contact are excluded (3.36–3.56 MN/m), so the mainshock reconstruction samples the range between the two pre-earthquake fits. The eighth-story damper remained functional after the mainshock ($R^2$ = 0.93–0.96), but its SLS dashpot coefficient roughly halved and its stiffnesses increased, consistent with seal wear. Near the first mode (0.7–0.9 Hz), the magnitude of the complex stiffness of the SLS is within 0.95–1.11 times that of the Kelvin fit for every device and record, which justifies the Kelvin law in Stages 3 and 4.

## 4.2 Baseline model

Table 3 lists the frame parameters identified from the two pre-earthquake records, and Figure 7 shows the fit to the 2011-03-09 record, with an NRMSE of 0.15–0.17 for the eighth-floor acceleration and the eighth-story damper deformation, 0.20 for the fourth-floor acceleration and 0.31 for the first-story damper deformation. The first natural frequency of the model (0.852 Hz) agrees with the transfer-function peak (0.844 Hz). The AEKF converges to stiffnesses within 1–12% of the output-error estimates, and the TMCMC posterior with the SLS differs by up to 20%, mostly in the least observable sixth–seventh-story stiffness. The posterior coefficients of variation are below 3%, but the spread between estimators and records, up to about 30% for individual stiffnesses, is a better measure of model-form uncertainty. The inherent frame damping is small (0.4–1.0%); most of the first-mode damping (2.5–2.8%) is supplied by the dampers, and removing the first-story dampers alone lowers it to 1.4–1.5%.

![Figure 7. Measured and simulated responses of the identified baseline model (2011-03-09): (a) fourth-floor and (b) eighth-floor accelerations; (c) first-story and (d) eighth-story damper deformations.](figures/fig_ident_fit_0309_2x2.png){width=5.04in}

Table 3. Identified frame parameters and fit quality: output error (formal 1σ), AEKF (cross-check), and TMCMC with SLS dampers (posterior mean, 90% interval).

| Parameter | 2010-06-13 (OE) | 2011-03-09 (OE) | 2011-03-09 (AEKF) | 2011-03-09 (TMCMC, SLS) |
|---|---|---|---|---|
| $k_1$ (1–2F) [×10⁸ N/m] | 0.74 ± 0.01 | 0.84 ± 0.01 | 0.74 | 0.95 [0.93, 0.98] |
| $k_2$ (3F) [×10⁸ N/m] | 1.17 ± 0.02 | 0.82 ± 0.01 | 0.83 | 0.74 [0.72, 0.76] |
| $k_{34}$ (4F–5F) [×10⁸ N/m] | 1.15 ± 0.02 | 1.14 ± 0.02 | 1.24 | 1.20 [1.16, 1.23] |
| $k_{56}$ (6F–7F) [×10⁸ N/m] | 2.69 ± 0.08 | 2.00 ± 0.07 | 1.89 | 1.60 [1.55, 1.65] |
| $k_7$ (8F) [×10⁸ N/m] | 1.39 ± 0.01 | 1.35 ± 0.01 | 1.32 | 1.27 [1.24, 1.31] |
| $\zeta_f$ [%] | 1.02 ± 0.02 | 0.48 ± 0.01 | 0.39 | 0.62 [0.59, 0.65] |
| $f_1$ of model [Hz] / measured | 0.871 / 0.879 | 0.852 / 0.844 | – | – |
| $\zeta_1$ of model [%] | 2.5 | 2.8 | – | – |
| NRMSE 4F acc. | 0.35 | 0.20 | – | 0.24 |
| NRMSE 8F acc. | 0.25 | 0.15 | – | 0.17 |
| NRMSE 1F damper def. | 0.23 | 0.31 | – | 0.37 |
| NRMSE 8F damper def. | 0.30 | 0.17 | – | 0.20 |

## 4.3 Stroke demand and failure sequence

The stroke margin was already small before the mainshock. Including its static offset of −2.2 mm, the first-story damper deformation in the 2011-03-09 foreshock ranged from −19.2 to +9.1 mm under a base acceleration of only 31 cm/s². The piston travel, the deformation minus that of the series spring, peaked at 17.4–19.1 mm and exceeded the 16 mm stroke for about 0.15 s, so the dampers entered their cushion zone two days before the mainshock, a finding not reported before.

In the mainshock, without a stroke limit, the first-story piston travel has a median of 56 mm (90% interval 36–67 mm), 2.3 times the allowable travel, which is exceeded in 100% of the samples (Table 4, Figure 8a); the peak force per device of 158 kN (79–258 kN) would exceed the rated 200 kN in 31% of the samples. The equivalent-linear reference gives a first-story deformation of 74 mm (5–95% range 68–82 mm; Figure 9a) and a force of 222 kN (157–275 kN; Figure 9b), consistent with the earlier deterministic estimates of 60–77 mm [10,11,13]; the loop of an intact first-story damper extends far beyond both the allowable travel and the rated force (Figure 9c). The upper-story dampers also exceed their 13-mm travel in most samples, with the largest demands, corresponding to story drift ratios of 1.2–2.1%, in the third to fifth stories, where seal damage and leakage were observed; the demand at the top story remains below its travel.

Table 4. Reconstructed mainshock demand per damper. Kelvin: equivalent-linear reference; SLS: posterior-predictive model without stroke limit (median, 5–95% range in parentheses). P(stroke end): probability that the piston travel exceeds the allowable travel. Force: SLS median against the rated force. Stories are labelled by the floor at their bottom.

| Story | Allowable travel (mm) | Kelvin deformation (mm) | SLS piston travel (mm) | P(stroke end) | SLS force / rated (kN) |
|---|---|---|---|---|---|
| 1–2F | 24 | 74 (68–82) | 56 (36–67) | 1.00 | 158 / 200 |
| 3F | 13 | 79 (74–84) | 51 (46–56) | 1.00 | 135 / 100 |
| 4F | 13 | 52 (49–56) | 28 (25–32) | 1.00 | 76 / 100 |
| 5F | 13 | 45 (42–48) | 24 (22–27) | 1.00 | 66 / 100 |
| 6F | 13 | 20 (18–22) | 14 (13–16) | 0.91 | 40 / 100 |
| 7F | 13 | 13 (12–15) | 10 (9–11) | 0.00 | 28 / 100 |
| 8F | 13 | 10 (10–10) | 6 (6–7) | 0.00 | 18 / 100 |

With contact and rupture modelled, the first-story piston reaches the stroke end in 100% of the samples (Figure 8b), mostly at 42 s, and the third-story dampers even earlier, at about 36 s. Contact alone does not cause rupture: the device then acts as a stiff strut, and the force builds up with each subsequent cycle (Figure 10). Before conditioning, the first-story dampers rupture in 49% of the samples and the third-story dampers in 72%, and only 6% of the samples (257 of 4000) reproduce the observed pattern of first-story rupture without upper-story rupture. The low acceptance rate may also reflect shortcomings of the model, which the binary damage pattern cannot detect.

![Figure 8. Posterior-predictive mainshock reconstruction: (a) peak piston travel without stroke limit versus allowable travel; (b) times of first stroke-end contact and of rupture of the first-story dampers; (c) prior and posterior of the rupture capacities given the observed damage; (d) fragility curves for the scaled mainshock record.](figures/fig_v3_mainshock.png){width=5.04in}

![Figure 9. Equivalent-linear reference reconstruction with Kelvin dampers: (a) peak damper deformation and (b) peak force per damper for the 2011-03-09 and 2010 baselines with intact dampers and for the 2011-03-09 baseline with rupture of the first-story dampers at their stroke capacity (shading: 5–95% Monte Carlo range; black bars: allowable travel and rated force); (c) force–deformation response of one first-story damper of the intact model (dashed box: ±24 mm and ±200 kN).](figures/fig_mainshock_demand.png){width=5.04in}

![Figure 10. Typical accepted posterior-predictive sample: (a) first-story drift without stroke limit and with contact and rupture; (b) force–deformation response of one first-story device up to rupture (dotted: its rupture capacity); (c) piston travel with the ±24 mm limit up to rupture (vertical dotted line); (d) cumulative work on one device, with 2, 4 and 8 integration substeps per sample.](figures/fig_v3_mainshock_history.png){width=5.04in}

Conditioning updates the rupture capacities (Figure 8c). The first-story capacity has a posterior mean of 276 kN (90% interval 206–400 kN), about 1.0–2.0 times the rated force, and the upper-story capacity 327 kN (221–394 kN), about 2.2–3.9 times. These intervals are partly set by the priors; with priors widened to U(50, 1000) kN, only the upper-story capacity remains constrained, above about 345 kN. The damage pattern thus implies that the upper-story capacity was high relative to the first-story capacity, not the absolute values of either. The conditioned rupture time is 86.9 s (90% interval 86.3–87.4 s), about 45 s after first contact and after repeated contact episodes; the interval is narrow because every accepted sample ruptures in the same strongest pulse of the record. After rupture the first-story drift grows to 78 mm (median), and demand shifts to the stories above.

The fragility curves (Figure 8d) show how small the stroke margins were. The first-story stroke end is reached with 50% probability at a base acceleration of about 149 cm/s², 43% of the mainshock, and the 2011-04-07 aftershock would have driven intact dampers to their stroke end with probability 0.68. At least one upper-story damper reaches its 13-mm travel in every sample from 30% of the mainshock intensity onward.

These conclusions are robust to the damper law and the frame assumptions (Table 5). Other SLS parameter sets, the nonlinear Maxwell law and a square-root dashpot give first-story travel demands of 34–66 mm, above the 24 mm travel in every sample. A quadratic (orifice) dashpot keeps the travel at the limit but reaches 1.6 times the rated force, so the law decides whether the device fails by contact or by overload, not whether its capacity is exceeded. The time of first contact depends on the law (42–86 s), whereas the conditioned rupture time is 86–87 s with every law and frame variant, and a 20% frame softening lowers the travel demand only to 44–45 mm. The results are converged with 2, 4 and 8 integration substeps.

Table 5. Sensitivity of the first-story demand and of the conditioned rupture to the damper law and the frame assumptions (independent runs of 3000 samples). Travel and force: no stroke limit, median and 5–95% range; first contact and rupture time: medians of the accepted samples (–: too few); accepted: fraction reproducing the observed damage. Reference: SLS interpolated between the 2011-03-09 and 2010 fits; Law 03-09, Law 2010: SLS of one record; MP: nonlinear Maxwell law; $v^{0.5}$, $v^{2}$: square-root and quadratic dashpots; τ: between-record stiffness spread; Soft.: 20% frame softening from the start or between 40 and 90 s; Wide: capacities U(50, 1000) kN.

| Variant | 1F travel (mm) | 1F force (kN) | First contact (s) | Accepted | Rupture time (s) |
|---|---|---|---|---|---|
| Reference | 55 (36–67) | 160 (81–258) | 42 | 8.1% | 86.9 |
| Law 03-09 | 34 (34–35) | 270 (262–278) | 86 | 14.4% | 87.3 |
| Law 2010 | 66 (64–68) | 73 (71–75) | 42 | 3.0% | 86.9 |
| MP law | 40 (39–41) | 257 (250–265) | 86 | 20.0% | 86.9 |
| Dashpot $\propto v^{0.5}$ | 54 (53–56) | 170 (168–173) | 52 | 10.6% | 86.8 |
| Dashpot $\propto v^{2}$ | 24 (24–24) | 323 (313–334) | – | 25.7% | 86.8 |
| τ = 0.032 | 55 (37–66) | 160 (80–260) | 51 | 9.1% | 86.9 |
| τ = 0.11 | 54 (37–73) | 162 (78–293) | 49 | 8.3% | 86.9 |
| Soft. 0 s | 44 (33–51) | 117 (60–206) | 42 | 2.5% | 86.4 |
| Soft. 40–90 s | 45 (33–53) | 126 (60–215) | 42 | 5.5% | 87.0 |
| Wide, shared | – | – | 42 | 28.8% | 86.3 |
| Wide, per story | – | – | 42 | 20.3% | 86.4 |

## 4.4 Damper loss versus stiffness change

Table 6 and Figure 11a compare the model classes. In both control records the classes without first-story dampers are rejected by 28–44 log units; on 2011-03-09 the best class is C1 ($\eta$ = 1.08), and in 2010 the frame is slightly stiffer ($s_k\approx1.06$–1.09), as expected at its small amplitude. For both post-earthquake records the pattern is the opposite. "Damper loss only" (C1) is rejected by more than 1200 log units and "frame softening only" (C2) by 146–216 units. The best classes combine lost or nearly lost first-story dampers with a frame softened by about 20% (C6 for 2011-03-24 and C5 for 2011-04-07, with the other classes C3–C6 within 0.5–11 log units), and a free efficiency lies between 0.04 and 0.47 (Figure 11b), consistent with the sensor evidence.

Table 6. Bayesian model-class selection: log-evidence relative to the best class of each record (0 = best) and posterior means and 90% intervals of the key parameters.

| Class | Free parameters | 2010-06-13 | 2011-03-09 | 2011-03-24 | 2011-04-07 |
|---|---|---|---|---|---|
| C0 | – | -693.9 | -28.3 | -1270.1 | -1346.1 |
| C1 | η | -520.1 | 0.0 | -1262.0 | -1333.5 |
| C2 | $s_k$ | -8.0 | -3.5 | -215.9 | -146.2 |
| C3 | $s_k$ (η = 0) | -44.1 | -34.6 | -0.5 | -11.1 |
| C4 | η, $s_k$ | -2.6 | -1.8 | -1.8 | -2.1 |
| C5 | η, $s_L$, $s_U$ | 0.0 | -8.0 | -4.7 | 0.0 |
| C6 | $s_L$, $s_U$ (η = 0) | -34.2 | -28.3 | 0.0 | -1.9 |
| *Posterior mean [90% interval]* | | | | | |
| η | class C4 | 1.43 [1.28, 1.50] | 1.30 [1.14, 1.40] | 0.28 [0.07, 0.46] | 0.32 [0.22, 0.38] |
| $s_k$ | class C4 | 1.06 [1.06, 1.07] | 0.99 [0.98, 1.00] | 0.81 [0.80, 0.82] | 0.79 [0.79, 0.80] |
| $s_L$ | class C5 | 1.08 [1.08, 1.09] | 0.99 [0.98, 1.01] | 0.81 [0.81, 0.82] | 0.81 [0.80, 0.82] |
| $s_U$ | upper substructure | 1.11 [1.10, 1.12] | 1.04 [1.03, 1.04] | 0.81 [0.80, 0.82] | 0.78 [0.78, 0.78] |

![Figure 11. Post-earthquake model-class selection: (a) log-evidence relative to the best class of each record (symmetric logarithmic axis, linear between 0 and −10; dotted line: −5); (b) posterior of the first-story damper efficiency (class C4); (c) stiffness factors of the lower stories (class C5) and of the upper substructure.](figures/fig_v3_model_classes.png){width=5.04in}

The stiffness change is distributed over the height of the building (Figure 11c). Both the lower stories ($s_L$ = 0.81–0.83) and the upper stories ($s_U$ = 0.77–0.80) soften after the mainshock, and the independent upper substructure, unaffected by the first-story dampers and the soil, gives stiffness factors of 1.11 and 1.04 in the control records and 0.81 and 0.78 after the mainshock. Degradation of the upper dampers, which reach their stroke end in the reconstruction, does not explain this: a free efficiency factor on all upper dampers is 1.27–1.30 after the mainshock and 1.20–1.46 before it, and even if all upper dampers were lost after the earthquake the post-to-pre stiffness ratios would rise only from 0.73–0.82 to 0.78–0.90.

The rejection of the single-cause classes is robust to the error model and the priors (Figure 12). Across all variants of Section 3.6, C1 is rejected by log Bayes factors of 620–10508 and C2 by 72–1258, the best class always combines lost dampers with a softening of about 20%, and the stiffness factors vary by less than 0.03. The residuals of the three channels are correlated, so the Bayes factors may be overstated by up to a factor of about two, but with $N_{\mathrm{eff}}$ halved C1 and C2 are still rejected by more than 600 and 70 log units. The order of the closely ranked classes C3–C6 varies between TMCMC runs, so the conclusions rest on their common feature. The first-story damper efficiency is confounded with the frame damping (Figure 13; posterior correlation −0.92 to −0.94 in EW, weaker in NS). With the frame damping bounded below, the efficiency is 0.16–0.18 in EW and at most 0.02 in NS, where the class without first-story dampers is then preferred, consistent with the destruction of all eight first-story dampers [11].

![Figure 12. Sensitivity of the post-earthquake model-class selection to the prediction-error model and the priors (Section 3.6; wide prior: doubled prior ranges): (a) log Bayes factors of the best class against the single-cause classes C1 and C2; (b) first-story damper efficiency $\eta$ (median and 90% interval) and upper-story stiffness factor $s_U$ of class C5.](figures/fig_v4_sensitivity.png){width=5.04in}

![Figure 13. Joint posterior of the first-story damper efficiency $\eta$ and the frame damping ratio $\zeta_f$ (class C5, no damping bound) for the post-earthquake records: (a, b) EW; (c, d) NS.](figures/fig_review_eta_zeta.png){width=5.04in}

## 4.5 Amplitude dependence, frequency drop and north–south direction

The hierarchical model (Figure 14) separates amplitude dependence from permanent change. The 18 window estimates fit the records with $R^2$ of 0.84–1.00 per channel. The effective stiffness decreases with response amplitude, with a slope $b$ of -2.9% per unit increase of $\ln A_w$ (95% interval -4.7% to -1.0%), and after the mainshock the whole relation is shifted downward: the post-to-pre stiffness ratio at equal amplitude is 0.80 (95% interval 0.72–0.86), with small event effects ($\tau$ = 0.032). The ratio is 0.79–0.81 with non-overlapping windows of 10–30 s and 0.78–0.83 when any one earthquake is left out, although its upper bound then reaches 1.13 because only one record remains for one state.

![Figure 14. Hierarchical amplitude-dependent model of the effective frame stiffness: (a) window estimates (±2σ) with posterior median relations and 95% bands before and after the mainshock; (b) posterior of the post-to-pre stiffness ratio at equal amplitude.](figures/fig_v3_hierarchical.png){width=5.04in}

The within-record tracker supports the assumption of constant parameters. On synthetic records (Figure 15) it recovers step changes of the stiffness and of the damper efficiency within 0.01–0.02, whereas a tracker restricted to the stiffness misreads a damper loss as a spurious stiffness reduction. Applied to the EW records (Figure 16), the effective stiffness decreases during strong shaking and partly recovers afterwards. It is about 1.00 in the strong motion of the foreshock and 0.79–0.82 in that of the post-earthquake records, and the post-earthquake values remain below the pre-earthquake ones in the low-amplitude tails as well, so the shift is permanent. The first-story damper efficiency rises to about one at the peak of the foreshock (median 0.84) and stays at -0.17 to 0.03 after the mainshock. Because the trajectories also absorb model-form error, they are interpreted qualitatively.

![Figure 15. Synthetic validation of the joint EKF–RTS tracker on the 2011-04-07 base input with constant parameters, a stiffness step, a damper loss and both: true and smoothed stiffness factor (top) and first-story damper efficiency (bottom); the stiffness-only tracker is shown for comparison.](figures/fig_v4_tracking_synthetic.png){width=5.04in}

![Figure 16. Within-record tracking (EW): smoothed frame-stiffness factor and first-story damper efficiency with ±2σ bands, and the 5-s RMS envelope of the eighth-floor acceleration.](figures/fig_v4_tracking_EW.png){width=5.04in}

These results account for the frequency drop of Figure 3. Removing the first-story dampers from the 2010 model lowers the first frequency only from 0.871 to 0.856 Hz (1.8%), and removing all dampers to 0.845 Hz (3.0%), consistent with the finite-element result of Qiu [13] and below the 7% of the forced-vibration tests at very small amplitude [12]. A post-to-pre stiffness ratio of 0.80 (0.72–0.86) lowers the frequency by 11% (7–15%), and the larger response of the 2011-03-24 record lowers it by about 1% more through the amplitude law. Together these effects give about 13% (10–18%), consistent with the observed 15%. The loss of the first-story dampers thus explains about one eighth of the frequency drop, and the distributed stiffness reduction explains most of it.

The NS direction, analysed independently with its own sensors and dampers, reproduces these findings. Its fundamental frequency dropped from 0.811 Hz (2010) to 0.691 Hz (2011-03-24), damper loss alone is rejected by more than 1106 log units and frame softening alone by 29–53, the upper substructure softened from 1.03 and 0.99 to 0.76 and 0.78, and the post-to-pre stiffness ratio at equal amplitude is 0.82 (95% interval 0.73–0.92). The NS tracker (Figure 17) gives stiffness factors of 1.04 and 0.96 in the strong motion before the mainshock and 0.83 and 0.80 after it, and a first-story damper efficiency of zero within the model error after the mainshock; before it, the NS efficiency settles at a non-physical 2.2–2.7, which shows that the law from the single NS damper sensor does not represent the NS first story at that amplitude.

![Figure 17. Within-record tracking (NS): smoothed frame-stiffness factor and first-story damper efficiency with ±2σ bands, and the 5-s RMS envelope of the eighth-floor acceleration. Efficiencies outside 0–1 are non-physical and reflect model error.](figures/fig_v4_tracking_NS.png){width=5.04in}

## 4.6 Predictive validation

Figure 18a summarizes the blind cross-event predictions. The post-earthquake model identified on 2011-03-24 predicts the 4.6 times larger response of 2011-04-07 with a mean NRMSE of 0.28, practically equal to that of a fit to the record itself (0.26), and the reverse prediction gives 0.27 (fitted: 0.18). Extrapolating the pre-earthquake model from 2010 to the foreshock gives 0.62 (fitted: 0.18), because the 2010 damper law cannot anticipate the amplitude dependence of the first-story damper. The wrong-hypothesis controls give 1.06–1.37, and each channel left out of the identification of 2011-04-07 is predicted as well as when it is used (Figure 18c).

![Figure 18. Validation: (a) blind cross-event predictions (blue: correct configuration; red: pre-earthquake model applied to post-earthquake records) compared with fits to the target record; (b) coverage of the 90% blind predictive intervals for the conventional construction (grey) and with embedded stiffness variability (blue: valid pairs; red: wrong-hypothesis controls), EW and NS; (c) leave-one-sensor-out test for 2011-04-07.](figures/fig_v4_validation.png){width=5.04in}

Figure 18b and Table 7 compare the blind predictive intervals for the 8 valid source–target pairs of both directions. The conventional intervals cover on average only 0.65 of the measured response (lowest pair 0.45), and recalibrating them on the source record does not help (0.67). With the embedded stiffness variability, the coverage is 0.94 (lowest pair 0.86), without any use of the target response; the intervals are about twice as wide, but the interval score falls by 42% and the error of the predictive median by 21%. For the wrong-hypothesis controls the coverage remains 0.60 and the interval score is about four times that of the valid pairs, so an incorrect model class is still exposed. Most of the improvement comes from the variability between events: with the event effect alone, the mean EW coverage is 0.93, against 0.92 for the full construction and 0.71 for the conventional one.

Table 7. Calibration of blind cross-event predictions (EW and NS; 8 valid pairs, 4 wrong-hypothesis controls): conventional construction (constant stiffness, prediction error at the source error level) and proposed construction (embedded hierarchical stiffness variability, Eq. (14)). Coverage of the 90% intervals (mean and lowest pair), mean width and interval score normalized by the RMS response, and NRMSE of the predictive median.

| Construction | Coverage (min) | Width | Interval score | Median NRMSE | Coverage, controls | Interval score, controls |
|-------------------|----------|-------|---------|---------|---------|---------|
| Conventional | 0.65 (0.45) | 0.77 | 3.06 | 0.46 | 0.47 | 11.0 |
| Proposed (embedded variability) | 0.94 (0.86) | 1.53 | 1.78 | 0.36 | 0.60 | 6.9 |

# 5. Discussion

The results confirm the stroke-insufficiency explanation of Xie et al. [11] and agree with studies showing that end-stroke impact makes damper failure brittle and that code stroke margins can be insufficient [56,57]; the 24 mm allowable travel corresponds to a drift ratio of only 0.3% of the 8-m atrium story. The rupture time agrees with the earlier estimates of about 85 s [10] and 90 s [11]. Three points differ from the earlier analyses. The foreshock had already driven the dampers into their cushion zone. First contact and rupture are separated by about 45 s, and the upper-story dampers survived only because their capacity was high relative to that of the first-story dampers. The frequency drop (15% here, 12% in Tong et al. [15]) was caused mainly by stiffness loss, and the lost dampers explain only 1.8 of its 15 percentage points. The loss of damping seen by Tong et al. [15] is confirmed as $\eta\approx0$, and, as in the particle-filter identification of Tong et al. [17] and the design model [12], a spring in series with the dashpot is needed.

The stiffness of the frame changes at two time scales. Within each record it drops with amplitude and recovers as shaking decays, and across the mainshock the whole relation shifted downward by about 20%, in both horizontal directions and in the upper stories. Damage localized at the first-story damper bays would not produce this pattern. A plausible explanation, for which the records provide no direct evidence, is damage to nonstructural components (exterior cladding, partitions) and connections throughout the building, which soften reversibly under large deformation and are permanently loosened by an extreme event; the reconstructed story drifts of 1.2–2.1% are large enough to cause such damage. Replacing the first-story dampers therefore restores their damping but not the stiffness lost elsewhere. The two time scales also explain why the post-earthquake model extrapolates well, whereas the pre-earthquake model degrades with its amplitude-dependent damper law, and why intervals that ignore the variability between events are too narrow.

For practice, stroke rather than force capacity governed the devices, so a stroke check against long-duration records using demand percentiles would have revealed the deficit, and the device channels detected the disconnection of the dampers directly, whereas the frequency drop did not. Models updated after an event should be checked by predictions of other records, with intervals that include the variability between events.

The procedure transfers to other buildings to the extent that their data allow: without damper sensors, model-class selection alone must separate device loss from stiffness change, and the hierarchical model needs several records per state. The model is a planar shear model without torsion or the brace–damper connection, the damper law is calibrated at amplitudes up to about a third of the reconstructed demand, the frame is assumed linear during the mainshock, and the contact and rupture rules are constrained only by the binary damage pattern. Tests of the contact stiffness and abutment capacity of the devices, a three-dimensional nonlinear frame model, additional records per state and inspection of the nonstructural components would remove these limitations.

# 6. Conclusions

A staged Bayesian forensic assessment was carried out for an eight-story steel building whose oil dampers failed, and whose monitoring failed, during the 2011 Great East Japan Earthquake. The device sensors show that the first-story dampers were mechanically disconnected after the mainshock, and the measured forces confirm the structure of the design damper model, with an orifice resistance close to linear in velocity at the recorded amplitudes.

The first-story dampers were stroke-limited. They entered their cushion zone during the foreshock, the reconstructed mainshock piston-travel demand had a median of 56 mm against an allowable 24 mm, and, conditioned on the observed damage, they ruptured about 87 s into the record after repeated stroke-end contact, for every damper law and frame assumption examined.

The post-earthquake records require the loss of the first-story dampers together with a reduction of about 20% in effective stiffness at equal amplitude (post-to-pre ratios 0.80 east–west and 0.82 north–south), which also appears in an upper substructure unaffected by the first-story dampers and the soil. The lost dampers explain about one eighth of the 15% frequency drop, contrary to earlier interpretations.

Conventional predictive intervals from a single-record posterior cover only about two thirds of the response of another record, and propagating the stiffness variability between events raises the coverage close to the nominal 0.90 while still exposing an incorrect model class.

For passively controlled buildings, damper stroke should be verified against long-duration ground motions with an explicit margin, and damper health should be monitored through the kinematic consistency of device sensors rather than frequency changes.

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

[1] O. El-Khoury, H. Adeli, Recent advances on vibration control of structures under dynamic loading, Arch. Comput. Methods Eng. 20 (2013) 353–360.

[2] Z.R. Wani, M. Tantray, E. Noroozinejad Farsangi, N. Nikitas, M. Noori, B. Samali, T.Y. Yang, A critical review on control strategies for structural vibration control, Annu. Rev. Control 54 (2022) 103–124.

[3] Q. Wu, H. Yan, H. Zhu, X. Bai, Shaking table test study on the seismic isolation effect of a hybrid passive control system, Measurement 164 (2020) 108125.

[4] M. Basili, M. De Angelis, G. Fraraccio, Shaking table experimentation on adjacent structures controlled by passive and semi-active MR dampers, J. Sound Vib. 332 (2013) 3113–3133.

[5] N. Caterino, M. Spizzuoco, A. Occhiuzzi, Shaking table testing of a steel frame structure equipped with semi-active MR dampers: comparison of control algorithms, Smart Struct. Syst. 15 (2015) 963–995.

[6] K. Kasai, A. Mita, H. Kitamura, K. Matsuda, T.A. Morgan, A.W. Taylor, Performance of seismic protection technologies during the 2011 Tohoku-Oki earthquake, Earthq. Spectra 29 (2013) S265–S293.

[7] J.F. Clinton, S.C. Bradford, T.H. Heaton, J. Favela, The observed wander of the natural frequencies in a structure, Bull. Seismol. Soc. Am. 96 (2006) 237–257.

[8] X. Ji, G.L. Fenves, K. Kajiwara, M. Nakashima, Seismic damage detection of a full-scale shaking table test structure, J. Struct. Eng. 137 (2011) 14–21.

[9] M. Dan, Y. Ishizawa, S. Tanaka, S. Nakahara, S. Wakayama, M. Kohiyama, Vibration characteristics change of a base-isolated building with semi-active dampers before, during, and after the 2011 Great East Japan earthquake, Earthq. Struct. 8 (2015) 889–913.

[10] M. Cao, H. Tang, N. Funaki, S. Xue, Study on a real 8F steel building with oil damper damaged during the 2011 Great East Japan Earthquake, in: Proceedings of the 15th World Conference on Earthquake Engineering, Lisbon, Portugal, 2012.

[11] L. Xie, M. Cao, N. Funaki, H. Tang, S. Xue, Performance study of an eight-story steel building equipped with oil dampers damaged during the 2011 Great East Japan Earthquake Part 1: structural identification and damage reasoning, J. Asian Archit. Build. Eng. 14 (2015) 181–188.

[12] Y. Abe, J. Suzuya, N. Funaki, K. Mori, S. Kawamata, Development of vibration control systems for structures, Tohoku Institute of Technology, High-Tech Research Center Project Report, 2005, pp. 1–16 (in Japanese).

[13] Y. Qiu, Comparative study on the seismic performance of an energy-dissipating steel structure before and after the 2011 Great East Japan Earthquake, Master's thesis, Tongji University, Shanghai, 2013 (in Chinese).

[14] M. Cao, L. Xie, H. Tang, N. Funaki, S. Xue, Performance study of an 8-story steel building equipped with oil damper damaged during the 2011 Great East Japan Earthquake Part 2: novel retrofit strategy, J. Asian Archit. Build. Eng. 15 (2016) 303–310.

[15] Y. Tong, L. Xie, S. Xue, H. Tang, Performance of a passively-controlled steel building before and after the 2011 Great East Japan Earthquake, in: Structural Health Monitoring 2017: Proceedings of the 11th International Workshop on Structural Health Monitoring, Stanford, CA, USA, 2017, pp. 2385–2392.

[16] Y. Tong, S. Xue, L. Xie, H. Tang, Long-term seismic monitoring of a passively-controlled steel building on performance assessment under strong earthquake, Struct. Control Health Monit. 2023 (2023) 8091965.

[17] Y. Tong, L. Xie, S. Xue, H. Tang, Identification of a monitoring nonlinear oil damper using particle filtering approach, Mech. Syst. Signal Process. 189 (2023) 110020.

[18] Y. Tong, S. Xue, L. Xie, H. Tang, Damping evaluation of an eight-story steel building with nonlinear oil damper under strong earthquakes, J. Build. Eng. 67 (2023) 106004.

[19] G. Kerschen, K. Worden, A.F. Vakakis, J.C. Golinval, Past, present and future of nonlinear system identification in structural dynamics, Mech. Syst. Signal Process. 20 (2006) 505–592.

[20] J.P. Noël, G. Kerschen, Nonlinear system identification in structural dynamics: 10 more years of progress, Mech. Syst. Signal Process. 83 (2017) 2–35.

[21] Y. Lei, W. Hua, S. Luo, M. He, Detection and parametric identification of structural nonlinear restoring forces from partial measurements of structural responses, Struct. Eng. Mech. 54 (2015) 291–304.

[22] L. Liu, Y. Lei, M. He, A two-stage parametric identification of strong nonlinear structural systems with incomplete response measurements, Int. J. Struct. Stab. Dyn. 16 (2016) 1640022.

[23] C. Jin, S. Jang, X. Sun, An integrated real-time structural damage detection method based on extended Kalman filter and dynamic statistical process control, Adv. Struct. Eng. 20 (2017) 549–563.

[24] C.K. Ma, J.M. Chang, D.C. Lin, Input forces estimation of beam structures by an inverse method, J. Sound Vib. 259 (2003) 387–407.

[25] E. Lourens, E. Reynders, G. De Roeck, G. Lombaert, An augmented Kalman filter for force identification in structural dynamics, Mech. Syst. Signal Process. 27 (2012) 446–460.

[26] F. Naets, J. Cuadrado, W. Desmet, Stable force identification in structural dynamics using Kalman filtering and dummy-measurements, Mech. Syst. Signal Process. 50–51 (2015) 235–248.

[27] K. Maes, A.W. Smyth, G. De Roeck, G. Lombaert, Joint input-state estimation in structural dynamics, Mech. Syst. Signal Process. 70–71 (2016) 445–466.

[28] X. Zhang, J. He, M. Qi, Study on KF-based responses reconstruction of nonlinear structure and external excitation identification, J. Build. Struct. 41 (2020) 143–149 (in Chinese).

[29] L. Liu, J. Zhu, Y. Su, Y. Lei, Improved Kalman filter with unknown inputs based on data fusion of partial acceleration and displacement measurements, Smart Struct. Syst. 17 (2016) 903–915.

[30] L. Liu, Y. Su, J. Zhu, Y. Lei, Data fusion based EKF-UI for real-time simultaneous identification of structural systems and unknown external inputs, Measurement 88 (2016) 456–467.

[31] Y. Lei, S.J. Luo, M.Y. He, Identification of model-free structural nonlinear restoring forces using partial measurements of structural responses, Adv. Struct. Eng. 20 (2017) 69–80.

[32] Y. Lei, X. Yang, J. Huang, F. Zhang, L. Liu, Identification of model-free hysteretic forces of magnetorheological dampers embedded in buildings under unknown excitations using incomplete structural responses, Struct. Control Health Monit. 28 (2021) e2715.

[33] J. He, X. Zhang, M. Qi, B. Xu, Model-free identification of nonlinear restoring force with modified observation equation, Appl. Sci. 9 (2019) 306.

[34] H. Su, X. Yang, L. Liu, Y. Lei, Identifying nonlinear characteristics of model-free MR dampers in structures with partial response data, Measurement 130 (2018) 362–371.

[35] B. Zheng, P. Fu, B. Li, X. Yuan, A robust adaptive unscented Kalman filter for nonlinear estimation with uncertain noise covariance, Sensors 18 (2018) 808.

[36] R. Mehra, Approaches to adaptive filtering, IEEE Trans. Autom. Control 17 (1972) 693–698.

[37] J.N. Yang, S. Lin, H. Huang, L. Zhou, An adaptive extended Kalman filter for structural damage identification, Struct. Control Health Monit. 13 (2006) 849–867.

[38] J.N. Yang, S. Pan, H. Huang, An adaptive extended Kalman filter for structural damage identifications II: unknown inputs, Struct. Control Health Monit. 14 (2007) 497–521.

[39] K.V. Yuen, S.C. Kuok, Online updating and uncertainty quantification using nonstationary output-only measurement, Mech. Syst. Signal Process. 66 (2016) 62–77.

[40] R. Astroza, A. Alessandri, J.P. Conte, A dual adaptive filtering approach for nonlinear finite element model updating accounting for modeling uncertainty, Mech. Syst. Signal Process. 115 (2019) 782–800.

[41] A. Almagbile, J. Wang, W. Ding, Evaluating the performances of adaptive Kalman filter methods in GPS/INS integration, J. Glob. Position. Syst. 9 (2010) 33–40.

[42] S. Akhlaghi, N. Zhou, Z. Huang, Adaptive adjustment of noise covariance in Kalman filter for dynamic state estimation, in: 2017 IEEE Power & Energy Society General Meeting, IEEE, 2017, pp. 1–5.

[43] Q. Zhang, Q. Yang, Q. Xiang, Q. He, Z. Zhou, Y. Yao, Noise adaptive Kalman filter for joint polarization tracking and channel equalization using cascaded covariance matching, IEEE Photonics J. 10 (2018) 1–11.

[44] H. Zhou, P.M. Frank, Strong tracking Kalman filtering of nonlinear time-varying stochastic systems with coloured noise: application to parameter estimation and empirical robustness analysis, Int. J. Control 65 (1996) 295–307.

[45] H. Zhang, J. Xie, J. Ge, W. Lu, B. Zong, Adaptive strong tracking square-root cubature Kalman filter for maneuvering aircraft tracking, IEEE Access 6 (2018) 10052–10061.

[46] D.J. Jwo, S.H. Wang, Adaptive fuzzy strong tracking extended Kalman filtering for GPS navigation, IEEE Sens. J. 7 (2007) 778–789.

[47] Y. Du, H. Zhang, L. Zhao, W. Li, Time-varying parametric identification of nonlinear structural systems based on STUKF, J. Vib. Shock 36 (2017) 171–176 (in Chinese).

[48] J.L. Beck, L.S. Katafygiotis, Updating models and their uncertainties. I: Bayesian statistical framework, J. Eng. Mech. 124 (1998) 455–461.

[49] J. Ching, Y.C. Chen, Transitional Markov chain Monte Carlo method for Bayesian model updating, model class selection, and model averaging, J. Eng. Mech. 133 (2007) 816–832.

[50] M. Muto, J.L. Beck, Bayesian updating and model class selection for hysteretic structural models using stochastic simulation, J. Vib. Control 14 (2008) 7–34.

[51] I. Behmanesh, B. Moaveni, G. Lombaert, C. Papadimitriou, Hierarchical Bayesian model updating for structural identification, Mech. Syst. Signal Process. 64–65 (2015) 360–376.

[52] M. Song, B. Moaveni, C. Papadimitriou, A. Stavridis, Accounting for amplitude of excitation in model updating through a hierarchical Bayesian approach: application to a two-story reinforced concrete building, Mech. Syst. Signal Process. 123 (2019) 68–83.

[53] C.G. Koh, L.M. See, T. Balendra, Estimation of structural parameters in time domain: a substructure approach, Earthq. Eng. Struct. Dyn. 20 (1991) 787–801.

[54] E. Simoen, C. Papadimitriou, G. Lombaert, On prediction error correlation in Bayesian model updating, J. Sound Vib. 332 (2013) 4136–4152.

[55] S. Akcelyan, D.G. Lignos, T. Hikino, Adaptive numerical method algorithms for nonlinear viscous and bilinear oil damper models subjected to dynamic loading, Soil Dyn. Earthq. Eng. 113 (2018) 488–502.

[56] H.K. Miyamoto, A.S.J. Gilani, A. Wada, C. Ariyaratana, Limit states and failure mechanisms of viscous dampers and the implications for large earthquakes, Earthq. Eng. Struct. Dyn. 39 (2010) 1279–1297.

[57] F. Scozzese, L. Gioiella, A. Dall'Asta, L. Ragni, E. Tubaldi, Influence of viscous dampers ultimate capacity on the seismic reliability of building structures, Struct. Saf. 91 (2021) 102096.

[58] L. Ljung, System Identification: Theory for the User, second ed., Prentice Hall, Upper Saddle River, NJ, 1999.

[59] R. Zhang, S. Xue, X. Ban, R. Zhang, L. Xie, System identification of a structure equipped with a cable-bracing inerter system using adaptive extended Kalman filter, Struct. Control Health Monit. 2024 (2024) 4930237.

[60] O. Sedehi, C. Papadimitriou, L.S. Katafygiotis, Probabilistic hierarchical Bayesian framework for time-domain model updating and robust predictions, Mech. Syst. Signal Process. 123 (2019) 648–673.

[61] K. Sargsyan, H.N. Najm, R. Ghanem, On the statistical calibration of physical models, Int. J. Chem. Kinet. 47 (2015) 246–276.

[62] T. Gneiting, A.E. Raftery, Strictly proper scoring rules, prediction, and estimation, J. Am. Stat. Assoc. 102 (2007) 359–378.
