---
title: "A Staged Bayesian Framework for Post-Earthquake Forensic Assessment of Damped Buildings from Incomplete Monitoring Records"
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

Strong earthquakes often disable the monitoring systems that should document them, so the failure of supplemental dampers and the change of the structure must be inferred from a few records before and after the event. This paper proposes a staged Bayesian framework for this problem. Device sensors are checked kinematically and the device law is selected by its evidence; the frame is identified with explicit devices by transitional Markov chain Monte Carlo; the unrecorded event is reconstructed by posterior-predictive simulation with stroke-end contact and rupture, conditioned on the observed damage; competing explanations of the post-event change are compared by their evidence, while a hierarchical model separates amplitude dependence from permanent change; and blind cross-event predictions, whose intervals embed the stiffness variability between events, test the conclusions. The framework is demonstrated on an instrumented eight-story steel building whose first-story oil dampers ruptured in the unrecorded mainshock of the 2011 Great East Japan Earthquake. The reconstructed first-story piston-travel demand had a median of I4_XP1_MED mm against an allowable 24 mm, and rupture occurred about I4_TR_MED s into the record. "Damper loss only" and "frame softening only" are decisively rejected: the post-event records require the lost dampers together with a distributed stiffness reduction of about 20% at equal amplitude (post-to-pre ratio HIER_RATIO east–west, NS_RATIO north–south), so the frequency drop does not indicate the damper failure. Embedding the stiffness variability raises the coverage of blind 90% predictive intervals from CALB_COV_CUR to CALB_COV_PROP. The framework applies to other passively controlled buildings with sparse records.

**Keywords:** Supplemental dampers; Forensic engineering; Bayesian model updating; Model class selection; Hierarchical Bayesian modelling; Posterior predictive simulation; Structural health monitoring

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated in shaking-table tests and numerical simulations [@r3;@r4;@r5]. Evidence on how the devices behave in real buildings during strong earthquakes is scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage [@r6]. A forensic assessment must then infer the state of the devices, the demand of the unrecorded event and the cause of any change in the structure from a few records before and after it, and these quantities are easily confounded. Frequency changes, the most common indicator, are ambiguous: natural frequencies wander with amplitude and time [@clinton], real damage in full-scale tests changes them only slightly [@ji2011], and controlled buildings show such changes before, during and after strong events [@dan].

System identification provides the individual tools. When the damper model is known, Kalman filter (KF)-based parameter estimation is widely used [@r14;@r15;@r16;@r17;@r18]; when it is unknown, damper forces can be treated as unknown inputs [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29], and adaptive filters reduce the sensitivity to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. Bayesian model updating [@beck] quantifies parameter uncertainty and ranks model classes by their evidence [@ching2007;@muto2008], hierarchical formulations pool data sets with amplitude-dependent parameters [@behmanesh2015;@song2019], substructure identification uses measured interface motion [@koh1991], and correlated prediction errors must be accounted for [@simoen2013]. Maxwell-type models with series stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle [@miyamoto2010;@scozzese2021]. These tools have not been combined into a procedure for damped buildings with incomplete records, and three methodological gaps remain. The demand of an unrecorded event on the devices is estimated by deterministic simulation with an assumed device law, so its uncertainty is not quantified and the observed damage, the most direct evidence of that demand, is not used. Post-event changes in the dynamic properties are attributed to device loss or to structural damage without a formal test that separates the two and accounts for the amplitude dependence of the effective stiffness. Finally, the identified models are checked only against the records used to identify them, so the uncertainty of predictions from one event to another remains unknown.

This paper proposes a staged Bayesian framework that closes these gaps with the data typically available for a monitored damped building after a strong earthquake. Its contributions are a posterior-predictive reconstruction of the unrecorded event with stroke-end contact and rupture, in which the observed damage enters as binary data that condition the demand, the failure time and the device capacities; a change diagnosis that combines Bayesian model-class selection, a substructure identification isolating the frame from the devices and the soil, and a hierarchical model separating the amplitude dependence of the effective stiffness from the permanent change; and blind cross-event predictions whose intervals embed the stiffness variability between events, so that their calibration can be measured. These stages are preceded by a kinematic check of the device sensors and evidence-based selection of the device law, and each is checked by independent estimators or data.

The framework is demonstrated on a case in which these questions arise in full. In the 2011 Great East Japan Earthquake (GEJE), reconnaissance found generally good performance of response-controlled buildings [@r6], but all first-story oil dampers of an eight-story steel building of Tohoku Institute of Technology in Sendai ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, while the frame showed no significant visible damage [@r7;@r8]. Cao et al. [@r7] reported the damage, Qiu [@qiu] analysed the records and simulated the mainshock with a finite-element model, Xie et al. [@r8] attributed the failure to insufficient stroke and collision of the piston with the abutment, Cao et al. [@r9] proposed a retrofit, and Tong et al. examined the dynamic properties before and after the earthquake [@r10], long-term monitoring [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and floor-wise damping [@r13]. The mainshock demand has only been estimated by single deterministic simulations (60–77 mm in the first story [@r7;@r8;@qiu]), and the frequency drop after the earthquake has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although the finite-element model of Qiu [@qiu] indicates that removing the dampers changes the first frequency by less than 1%.

Section 2 presents the framework and Section 3 the building, the data and the implementation. Section 4 gives the results stage by stage, Section 5 discusses them and the transfer of the framework to other buildings, and Section 6 concludes. Additional derivations, settings and checks are given in the Supplementary Material.

# 2. Staged Bayesian forensic framework

## 2.1 Problem setting and overview

The framework assumes the data that typically remain after a strong earthquake in a monitored building with supplemental dampers: a few records before and after the event, possibly direct measurements of some devices, the base motion of the main event from another recorder and an observed damage pattern, but no record of the structural response during the event. It answers three questions in turn: what demand the event imposed on the devices and when they failed, what changed in the structure, and how reliably the resulting models predict other events. Stage 0 establishes the state and constitutive law of the devices from their sensors. Stage 1 identifies the frame with explicit devices from the pre-event records. Stage 2 propagates this posterior through the unrecorded event and conditions it on the observed damage. Stage 3 diagnoses the change between the pre- and post-event records, and Stage 4 tests the conclusions by blind predictions between records. The posteriors of Stages 1 and 3 are propagated to Stages 2 and 4, while the device law, the frame shape and the preprocessing are passed on as fixed inputs whose influence is examined by sensitivity analyses. Each stage has supporting checks with independent estimators or data, none of which is needed to obtain the result it checks.

## 2.2 Structural model with explicit dampers

Each horizontal direction is represented by a shear model with $n$ degrees of freedom (DOF) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_n)$, and the frame and damper matrices are assembled in chain form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$, with $n_i$ dampers in story $i$. The frame damping is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$. The damper deformation is taken equal to the story drift $\delta_i$, an assumption that is verified with the device sensors where they exist, and the equivalent linear (Kelvin) force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

Figure 1 shows the model of the application, including the substructure used in Stage 3.

![Figure 1. (a) Seven-degree-of-freedom shear model of the application with frame and damper elements, sensor locations and the substructure interface at the fourth floor; (b) upper substructure (stories 3–7) driven by the measured fourth-floor acceleration.](figures/fig_v4_model.png){width=6.0in}

## 2.3 Stage 0: device state and constitutive law

Because a failed or disconnected device can be mistaken for a healthy one by model-based methods, the device sensors are first checked against kinematics: the measured device deformation is compared with the story displacement obtained by double integration of the floor accelerations, and the static offsets of the device channels are tracked across records. For every healthy device record, six constitutive laws are compared: Kelvin (K), power-law Kelvin including the quadratic orifice law (PK), Maxwell with a dashpot $c$ in series with the brace and oil-column stiffness $k_b$ (M), Maxwell with a power-law dashpot (MP), the standard linear solid, a Maxwell element in parallel with a spring $k_e$ that represents a viscoelastic seal (SLS), and Maxwell with lost motion (MG). With deformation $\delta(t)$ and rate $\dot\delta(t)$ of one device, the laws are

$$\begin{aligned}&\text{K:}\ f=c\dot\delta+k\delta; \qquad \text{PK:}\ f=c\,\mathrm{sgn}(\dot\delta)|\dot\delta|^{a}+k\delta;\\ &\text{M:}\ \dot f=k_b\left(\dot\delta-f/c\right);\qquad \text{MP:}\ \dot f=k_b\left(\dot\delta-\mathrm{sgn}(f)\,(|f|/c)^{1/a}\right);\\ &\text{SLS:}\ f=k_e\delta+f_M,\ \dot f_M=k_b(\dot\delta-f_M/c);\qquad \text{MG:}\ \text{M driven by}\ \mathcal{B}_g[\delta] \end{aligned} \qquad (3)$$

where $\mathcal B_g$ is the backlash operator with gap $g$. The Maxwell-type laws are integrated by backward Euler with Newton iterations. Each law is fitted with parameters shared by all records or specific to each record, by weighted nonlinear least squares from several starting points, each record weighted by the inverse RMS of its force. With the error variance of each record integrated out and $N_{\mathrm{eff},r}=2BT_r$ for a record of duration $T_r$ and bandwidth $B$, the log-evidence is approximated by the Laplace/BIC form $\ln p(\mathbf D\mid\mathcal M)\approx-\sum_r\frac{N_{\mathrm{eff},r}}{2}\ln\hat\sigma_r^2-\frac{n_\theta+n_r}{2}\ln\sum_r N_{\mathrm{eff},r}$, where $\hat\sigma_r^2$ is the mean squared residual of record $r$, $n_\theta$ the number of law parameters and $n_r$ the number of records. Comparing shared and record-specific parameters tests whether a law captures the amplitude dependence of the device or whether its parameters must change between records.

## 2.4 Stage 1: baseline identification

The frame parameters $\boldsymbol{\theta}$ (log story stiffnesses, grouped where the data cannot resolve them, and the log frame damping ratio) are identified from the pre-event records by transitional Markov chain Monte Carlo (TMCMC) [@ching2007], with the devices represented by the law and parameters of Stage 0. With an unknown prediction-error variance per channel $j$ integrated out, the log-likelihood is

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (4)$$

The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$, with $\tau_j$ the integrated autocorrelation time of the residuals at a pilot estimate, accounts approximately for the temporal correlation of errors dominated by model-form error [@simoen2013]. TMCMC also returns the log-evidence $\ln p(\mathbf{D}\mid\mathcal{M})$ used for model-class selection [@muto2008]. Output-error and adaptive extended Kalman filter (AEKF) estimates [@r39;@r43] serve as cross-checks, and all estimators are verified on synthetic data.

## 2.5 Stage 2: posterior-predictive reconstruction of the unrecorded event

The recorded base acceleration of the event drives the model with the selected device law, here a dashpot $c$ in series with $k_b$ and in parallel with $k_e$. The piston travel $x_p$ is tracked; when $|x_p|$ reaches the allowable travel $x_{\mathrm{all}}$, the piston bears on the abutment:

$$\dot f_M=\begin{cases}k_b\left(\dot\delta-f_M/c\right), & \text{no contact}\\ \kappa k_b\,\dot\delta, & \text{contact}\end{cases}\qquad \dot x_p=f_M/c\ \text{(no contact)} \qquad (5)$$

where $f_M$ is the Maxwell force and $\kappa$ a contact stiffness multiplier. Contact persists while the force pushes the piston towards the abutment, and a device ruptures permanently when $|f_M|$ exceeds its capacity $F_{\mathrm{rup}}$, which reflects the brittle rod–abutment failure observed in the field [@r8]. In each Monte Carlo sample, the frame parameters are drawn from the Stage 1 posterior, the device parameters from the range identified in Stage 0, and $\kappa$ and $F_{\mathrm{rup}}$ from wide priors. The observed damage, which devices ruptured and which did not, is then used as binary data: retaining the consistent samples is exact rejection sampling of the posterior given the damage, in the manner of approximate Bayesian computation. The accepted samples give the posterior of the demand, of the time of contact and rupture and of the capacities, and fragility curves are obtained with the record scaled in amplitude. An equivalent-linear Monte Carlo reconstruction with Kelvin devices serves as a reference.

## 2.6 Stage 3: change diagnosis

For each post-event record, and for pre-event control records, competing explanations of the change are compared as model classes by their evidence. All share the frame shape of the baseline, with the frame damping as a nuisance parameter. The contribution of the suspected devices is scaled by an efficiency $\eta$ relative to an amplitude-matched pre-event record, and the frame stiffness is scaled globally ($s_k$) or separately below and above an instrumented interface floor ($s_L$, $s_U$). C0 assumes no change, C1 changes only $\eta$ ("device loss only"), C2 only $s_k$ ("frame softening only"), C3 removes the devices and scales $s_k$, C4 estimates $\eta$ and $s_k$, and C5 and C6 estimate $s_L$ and $s_U$ with $\eta$ free (C5) or zero (C6).

The part of the structure above the interface floor is also identified as a substructure driven by the measured interface acceleration [@koh1991] (Figure 1b). If it contains none of the suspected devices, a stiffness change identified in it cannot be caused by their loss or by soil–structure interaction.

To separate amplitude dependence from permanent change, each record is divided into overlapping windows with significant response, and the stiffness factor is estimated in each window with the initial state eliminated by least squares. The window estimates $y_w=\ln s_{k,w}$, with posterior standard deviations $s_w$, are modelled hierarchically [@behmanesh2015;@song2019] as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\epsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \epsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (6)$$

where $A_w$ is the RMS roof-level acceleration of the window and $u_e$ an event random effect. The slope $b$ describes the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. The posterior is sampled by Metropolis-within-Gibbs. The assumption of parameters constant within a record is checked by a joint state–parameter Kalman tracker.

## 2.7 Stage 4: predictive validation

In blind cross-event predictions, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, and pre-event models applied to post-event records serve as wrong-hypothesis controls. The conventional predictive interval (M0) adds a prediction error at the source error level to the posterior samples and treats the stiffness as constant. In the proposed construction (M3), the stiffness factors are perturbed segment by segment according to the amplitude law, a new-event effect and the within-record scatter of Eq. (6) refitted without the target record [@behmanesh2015;@sedehi2019;@sargsyan2015]. All error scales are calibrated on the source record. The constructions are compared by the coverage of their 90% intervals and the interval score [@gneiting2007], and the controls show whether a calibrated interval still exposes a wrong model.

# 3. Application: building, damage and monitoring data

## 3.1 Building and damping system

The building is an eight-story steel office building completed in 2003 (Figure 2a), approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south, NS). The first two stories form an 8 m atrium, treated as one story; the upper stories are 3.8 m high. The floor masses, derived from the structural drawings, are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof. Oil dampers are installed in every story through chevron braces, four per story in the EW direction (Figure 2b, c). According to the design report, they are viscoelastically sealed turbulent-flow oil dampers with a displacement limiter [@r44] (Figure 2d); their mechanical limits are listed in Table 1. Forced-vibration tests reported in the design report show that the dampers raise the first frequency by only about 7% at very small amplitude [@r44]. The rated maximum resistances are used as nominal capacities; the higher orifice design forces of 300 and 200 kN fall within the range considered for the rupture capacity in Section 3.4.

![Figure 2. The eight-story steel building: (a) exterior; (b) damper and sensor layout; (c) damper installation; (d) dimensions of the oil damper (adapted from [@r44]).](media/fig1_combined.png){width=5.6in}

Table 1. Mechanical capacity of a single oil damper (design documentation [@r44]).

| Location | Piston stroke (mm) | Cushion (mm) | Allowable deformation (mm) | Nominal force capacity (kN) |
|---|---|---|---|---|
| First story (1–2F) | 16 | 8 | 24 | 200 |
| Upper stories (3F–8F) | 8 | 5 | 13 | 100 |

## 3.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration at the first floor was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers failed mechanically, with the piston rods separated from the cylinders and extensive oil leakage (Figure 3). The upper-story dampers did not rupture, although oil leakage through worn seals was observed at the third story [@r7] and, according to later reports, at the fourth story [@r8;@qiu]. No significant visible damage to the steel frame was reported [@r7;@r8].

![Figure 3. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 3.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first story and in the eighth story. The power failed during the mainshock; its first-floor acceleration was retrieved from a separate strong-motion recorder. Table 2 summarizes the records. The 2010-06-13 and 2011-03-24 events had practically the same base acceleration, and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock. The dampers were modified from 2012 onwards [@r9;@r10], so the 2015 record is used only descriptively.

Table 2. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device.

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

## 3.4 Implementation

The seven-DOF model of each direction (Figure 1) has DOF 1 at the third floor (top of the atrium story), DOFs 2–6 at the fourth to eighth floors and DOF 7 at the roof, with $n_i=4$ dampers per story. The measured accelerations correspond to the base, DOF 2 and DOF 6, and the first- and eighth-story dampers measure the drifts of stories 1 and 7. In Stage 0, the device rates are obtained by central differences and a 10-Hz low-pass filter ($B$ = 10 Hz). In Stage 1, $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ is identified from the 2010-06-13 and 2011-03-09 records, using the fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations (0.2–10 Hz, 50 Hz). In Stage 2, 4000 samples are drawn with the frame posterior of 2011-03-09, the damper parameters log-interpolated between the 2010 and 2011-03-09 fits, $\kappa$ log-uniform on [1, 10], and $F_{\mathrm{rup}}$ uniform on [200, 600] kN in the first story and on [100, 400] kN in the upper stories (one shared value); $x_{\mathrm{all}}$ is 24 mm in the first story and 13 mm above, and the equations are integrated by a fourth-order Runge–Kutta scheme at 200 Hz. The observed damage is the rupture of all first-story dampers and of none above.

In Stage 3, the efficiency $\eta$ of the first-story dampers has a uniform prior on [0, 1.5], the stiffness factors have log-uniform priors, and the interface is the fourth floor, so that $s_L$ covers stories 1–2 and the substructure stories 3–7. The fourth- and eighth-floor accelerations and the seventh-story deformation are used, and the upper-story dampers follow the law measured by the eighth-story damper in the same record. Stage 3 uses the linear Kelvin law, whose complex stiffness in the first-mode band lies within 0.95–1.11 times that of the SLS fits, and Section 4.4 shows that the conclusions hold even without the upper-story dampers. The windows are 20 s long with a 10-s step, and $A_w$ is the RMS eighth-floor acceleration. In Stage 4, all records of both directions serve in turn as source and target.
