---
title: "Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake"
---

::: {custom-style="Author"}
Rui Zhang^a,b^, Songtao Xue^a,c^, Kangqian Xu^d,\*^, Zhuoran Yi^a,e^, Liyu Xie^a^

^a^ Department of Disaster Mitigation for Structures, Tongji University, 1239 Siping Road, Shanghai 200092, China

^b^ Université catholique de Louvain (UCLouvain), Place de l'Université 1, 1348 Louvain-la-Neuve, Belgium

^c^ Department of Architecture, Tohoku Institute of Technology, 35-1 Yagiyama Kasumi-cho, Taihaku-ku, Sendai 982-8577, Japan

^d^ School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China

^e^ Department of Architecture and Building Science, Tohoku University, 6-6 Aramaki Aza Aoba, Aoba-ku, Sendai 980-8579, Japan

\* Corresponding author: Kangqian Xu, School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China. E-mail: xukangqian\@qut.edu.cn

:::

# Abstract

Strong earthquakes often disable the monitoring systems that should document them. This study re-examines an instrumented eight-story steel building in Sendai whose first-story oil dampers ruptured during the 2011 Great East Japan Earthquake, while a power outage prevented recording of the mainshock response. Six records (2005–2015), including direct damper measurements, are analysed with sensor-level checks, Bayesian damper-law selection, transitional Markov chain Monte Carlo (TMCMC) identification of a model with explicit dampers, a posterior-predictive reconstruction of the unrecorded mainshock with stroke-end contact and rupture, Bayesian model-class selection, substructure identification, a hierarchical amplitude-dependent stiffness model and within-record Kalman tracking. The first-story dampers entered their cushion zone during the foreshock and were disconnected after the mainshock. The reconstructed first-story piston travel had a median of I4_XP1_MED mm against an allowable 24 mm, and rupture occurred I4_TR_MED s into the record, in agreement with earlier estimates. For both post-earthquake records, "damper loss only" and "frame softening only" are decisively rejected: the data require the lost dampers together with a distributed reduction of about 20% in effective stiffness (post-to-pre ratio HIER_RATIO in the east–west and NS_RATIO in the north–south direction), which also appears in an upper substructure unaffected by the first story and the soil. Blind cross-event predictions, leave-one-sensor-out tests and alternative error models confirm these conclusions; embedding the identified stiffness variability raises the coverage of blind 90% predictive intervals from CALB_COV_CUR to CALB_COV_PROP. The frequency drop after the earthquake is therefore caused mainly by distributed stiffness loss, not by the damper failure.

**Keywords:** Oil dampers; Bayesian model updating; Model class selection; Kalman filter; Hierarchical Bayesian modelling; Substructure identification; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated extensively in shaking-table tests and numerical simulations [@r3;@r4;@r5]. Evidence on how these devices behave in real buildings during strong earthquakes is, however, scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage. As a result, the in-service failure mechanisms and residual performance of damping devices remain insufficiently documented [@r6].

The 2011 Great East Japan Earthquake (GEJE) provided a rare opportunity in this respect. Reconnaissance of response-controlled buildings found generally good performance [@r6], which makes the eight-story steel building of Tohoku Institute of Technology in Sendai a rare negative case: all oil dampers in its first story ruptured, which its investigators describe as the first in-service oil-damper failure in an earthquake, while the frame showed no significant visible damage [@r7;@r8]. All studies of the building to date come from one research group. The design report documents the damping system and its forced-vibration tests [@r44]. Cao et al. [@r7] reported the damage, Qiu [@qiu] analysed the records before and after the mainshock and simulated the mainshock with a finite-element model, Xie et al. [@r8] attributed the failure to insufficient stroke and collision of the piston with the abutment, and Cao et al. [@r9] proposed a retrofit. Tong et al. examined the dynamic properties before and after the earthquake [@r10], long-term monitoring [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and floor-wise damping under strong earthquakes [@r13]. Comparable before–during–after analyses of other controlled buildings [@dan], the amplitude- and time-dependent wander of natural frequencies in instrumented buildings [@clinton] and the small frequency changes produced by real damage in full-scale tests [@ji2011] show that frequency changes alone are an ambiguous damage indicator.

Three questions nevertheless remain open. First, the mainshock demand on the dampers has only been estimated by single deterministic simulations, which gave 60–77 mm for the first story [@r7;@r8;@qiu]; its uncertainty, the time of rupture and the consequences of stroke-end contact have not been quantified. Second, the reduction of the fundamental frequency after the earthquake has been attributed to the loss of damper stiffness [@r7;@r8;@r10], although the finite-element model of Qiu [@qiu] indicates that removing the dampers changes the first frequency by less than 1%; no study has separated damper loss from a change in the frame by a formal test. Third, the damper constitutive law has been chosen by assumption rather than by evidence, and its amplitude dependence has not been examined across records.

System identification provides the tools for these questions. When the damper model is known, restoring-force identification reduces to parameter estimation, for which Kalman filter (KF)-based methods are widely used [@r14;@r15;@r16;@r17;@r18]. When the model is unknown, damper forces can be treated as unknown inputs [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29]. Adaptive filters mitigate the sensitivity of KF estimators to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. Bayesian model updating [@beck] quantifies parameter uncertainty and, through the evidence, ranks competing model classes [@ching2007;@muto2008]; hierarchical formulations pool several data sets and represent amplitude-dependent parameters [@behmanesh2015;@song2019]; and substructure identification isolates parts of a structure using measured interface motion [@koh1991]. Prediction errors in field applications are correlated and dominated by model-form error, which must be accounted for to avoid overconfident posteriors [@simoen2013]. On the device side, Maxwell-type models with series brace stiffness are the accepted baseline for oil and viscous dampers [@akcelyan2018], and end-stroke impact makes their failure brittle [@miyamoto2010;@scozzese2021]. These tools have not been combined for a damped building with incomplete records.

This paper develops a forensic, capacity-based evaluation framework for passively controlled buildings with incomplete monitoring data and applies it to this building. It first uses sensor-level forensics of six records (2005–2015) to show that the first-story damper reached its cushion zone in the foreshock two days before the mainshock and was mechanically disconnected after it, while the eighth-story damper remained functional. The damper constitutive law is then selected by Bayesian comparison of measured force–deformation records, which favors a standard linear solid (a Maxwell element with a parallel spring) with amplitude-dependent properties. A seven-degree-of-freedom model with explicit dampers is identified by output error, an adaptive extended Kalman filter (AEKF) and TMCMC, with the prediction-error correlation accounted for through effective sample sizes.

On this basis, the unrecorded mainshock is reconstructed by posterior-predictive simulation with nonlinear dampers, stroke-end contact and rupture, conditioned on the observed damage pattern, which yields the rupture time, the posterior of the rupture capacity and damper fragility curves. Bayesian model-class selection, substructure identification and a hierarchical amplitude-dependent model together separate the loss of the first-story dampers from a distributed reduction of the effective stiffness, and a joint state–parameter Kalman filter with smoothing separates reversible amplitude-dependent softening within each record from the permanent change. The conclusions are tested by blind cross-event and amplitude-extrapolation predictions, leave-one-sensor-out tests, calibration of predictive intervals, sensitivity analyses of the prediction-error model and the priors, an identifiability check of damper versus frame damping, and an independent analysis of the north–south direction. For the blind predictions, a posterior-predictive scheme is proposed that embeds the stiffness variability identified by the hierarchical model, between events, with amplitude and within a record, and it is shown to give calibrated predictions between records without using the target response. The analysis is implemented in open, verified code, which also corrects several inconsistencies of the earlier implementation (Section 3.8).

Section 2 describes the building, its damage and the monitoring data. Section 3 presents the framework and methods, and Section 4 the results. Section 5 discusses the implications and limitations, and Section 6 concludes.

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

The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are estimated by minimizing the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (3)$$

over the measured fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations, with the damper properties fixed to their Stage 0 values for the same event. Stories 3–4 and 5–6 share stiffness parameters because they have the same member sections, which improves identifiability without affecting the fit. The parameter covariance is approximated by $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$, with $\mathbf{J}$ the Jacobian of the weighted residuals and $\hat\sigma^2$ the residual variance scaled to the effective number of independent samples ($2BT$ per channel for bandwidth $B$ and duration $T$), which accounts for the correlation of band-limited residuals [@ljung]. The quality of fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

The same model is identified independently with an AEKF whose state contains the displacements, velocities and log-parameters. The prediction covariance is inflated by a strong-tracking fading factor $\lambda_k\geq1$ [@r39;@r43] (Appendix C). The measurement noise covariance corresponds to a 5% RMS noise level of each channel.

For the probabilistic analyses the posterior of the parameters is sampled by TMCMC [@ching2007]. The likelihood assumes Gaussian prediction errors with an unknown variance per channel $j$, which is integrated out under a Jeffreys prior, giving

$$\ln p(\mathbf{D}\mid\boldsymbol\theta,\mathcal{M})=-\sum_j \frac{N_{\mathrm{eff},j}}{2}\ln\left(\frac{1}{N}\sum_t\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2\right)+\mathrm{const} \qquad (4)$$

The effective sample size $N_{\mathrm{eff},j}=N/\tau_j$ is obtained from the integrated autocorrelation time $\tau_j$ of the residuals at a pilot estimate. This accounts approximately for the temporal correlation of prediction errors that are dominated by model-form error, which otherwise produces overconfident posteriors and inflated Bayes factors [@simoen2013]. The records are band-pass filtered (0.2–10 Hz) and decimated to 50 Hz. TMCMC also returns the log-evidence $\ln p(\mathbf{D}\mid\mathcal{M})$ used for model-class selection, which is split into a data-fit term (posterior mean log-likelihood) and an information-gain penalty [@muto2008] (Appendix B).

All estimators were verified on synthetic data generated with the identified model and a broadband input: the output-error estimator recovers all parameters to within 2%, the model-comparison test correctly detects a simulated loss of the first-story dampers, the batch and nonlinear simulators agree with exact solutions to within 0.5%, and the TMCMC evidence of an analytic test case is recovered to within 0.15 log units.

## 3.5 Stage 2: posterior-predictive mainshock reconstruction

The recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz) drives two models. The equivalent-linear reference model uses the Kelvin dampers and the output-error baseline. Uncertainty is propagated by Monte Carlo simulation (300 samples), with frame parameters sampled from $\boldsymbol\theta$ and $4\boldsymbol{\Sigma}_\theta$ and damper properties sampled between the two measured pre-earthquake states. The model identified from the independent 2010 record serves as an alternative baseline, and a progressive variant removes the first-story dampers once their deformation first exceeds 24 mm.

The posterior-predictive model replaces the Kelvin elements by the selected damper law. Each device is a dashpot $c$ in series with the stiffness $k_b$, in parallel with $k_e$. The piston travel $x_p$ is tracked; when $|x_p|$ reaches the allowable travel (24 mm in the first story, 13 mm above), the piston bears on the abutment:

$$\dot f_d=\begin{cases}k_b\left(\dot\delta-f_d/c\right), & |x_p|<x_{\mathrm{all}}\\ k_{ct}\,\dot\delta, & \text{contact}\end{cases}\qquad \dot x_p=f_d/c\ \text{(no contact)} \qquad (5)$$

The device ruptures permanently when $|f_d|$ exceeds a rupture capacity $F_{\mathrm{rup}}$. In each sample, the frame parameters are drawn from the TMCMC posterior identified on the 2011-03-09 record with the same damper law, and the damper parameters are obtained by log-interpolation between the 2010 and 2011-03-09 fits. The contact stiffness is $k_{ct}=\kappa k_b$, with $\kappa$ log-uniform on [1, 10], and the rupture capacity is uniform on [200, 600] kN in the first story and on [100, 400] kN in the upper stories. The first-story piston starts from the offset of −2.2 mm recorded before the foreshock. The equations are integrated with a fourth-order Runge–Kutta scheme at 200 Hz for 4000 samples. The observed damage pattern (rupture of the first-story dampers, no rupture above) is then used as data. Retaining only the consistent samples conditions the reconstruction on the observed outcome and updates the rupture capacities, in the manner of approximate Bayesian computation. Fragility curves are obtained by repeating the simulation with the mainshock record scaled in amplitude (Appendix D).

## 3.6 Stage 3: post-earthquake model-class selection, substructure and hierarchical analyses

For each record, seven model classes are compared by their evidence (Table 8). All classes share the frame shape identified on 2011-03-09 and the frame damping ratio as a free nuisance parameter. The upper-story dampers use the law measured by the eighth-story damper in the same record. The first-story damper contribution is scaled by an efficiency factor $\eta$ (uniform prior on [0, 1.5]) relative to the Kelvin law of the amplitude-matched pre-earthquake record (2010-06-13 for 2011-03-24, 2011-03-09 for 2011-04-07). The frame stiffness is scaled globally ($s_k$) or separately for stories 1–2, from the base to the fourth floor ($s_L$), and stories 3–7, from the fourth floor to the roof ($s_U$), with log-uniform priors. Class C0 assumes no change. Class C1 allows only the damper efficiency to change, and class C2 only the frame stiffness. Class C3 removes the first-story dampers ($\eta=0$) and scales the global frame stiffness, and class C4 estimates $\eta$ and $s_k$ together. Classes C5 and C6 estimate the lower- and upper-story stiffness factors separately, with $\eta$ free in C5 and fixed at zero in C6. The free parameters of each class are listed in Table 8. The fourth- and eighth-floor accelerations and the seventh-story deformation are used; the first-story damper channel is excluded because its health is in question. The two pre-earthquake records serve as controls.

Stories 3–7 (DOFs 3–7, from the fourth floor to the roof) are identified separately, driven by the measured fourth-floor absolute acceleration and observed through the eighth-floor acceleration and the seventh-story deformation [@koh1991]. This substructure contains no first-story damper and is insensitive to the base and soil, so a stiffness change identified in it cannot be caused by the loss of the first-story dampers or by soil–structure interaction (Appendix E).

Each record is divided into 20-s windows (10-s step) with significant response. In each window the frame-stiffness factor $s_k$ is estimated on a grid, with the first-story dampers present before and removed after the mainshock. The unknown initial state of the window is eliminated by linear least squares (variable projection), and the frame damping is marginalised. The window estimates $y_w=\ln s_{k,w}$, with posterior standard deviations $s_w$, are modelled as

$$y_w=a+b\ln A_w+g\,\mathbb{1}_{\mathrm{post}}+u_e+\epsilon_w,\qquad u_e\sim\mathcal N(0,\tau^2),\quad \epsilon_w\sim\mathcal N(0,s_w^2+\sigma^2) \qquad (6)$$

where $A_w$ is the RMS eighth-floor acceleration of the window and $u_e$ is an event random effect [@behmanesh2015;@song2019]. The term $b$ represents the amplitude dependence of the effective stiffness, and $\exp(g)$ is the post-to-pre stiffness ratio at equal amplitude. Flat priors are used for $a$, $b$ and $g$, and half-normal priors for $\tau$ and $\sigma$. The posterior is sampled by Metropolis-within-Gibbs (Appendix F).

The model classes assume parameters that are constant within a record. To test this assumption, the frame-stiffness factor and the damper efficiency are tracked through each record by a joint state–parameter extended Kalman filter (EKF) [@r32] followed by a Rauch–Tung–Striebel smoother. The state $\mathbf z_k=[\mathbf x_k^{\mathsf T},\dot{\mathbf x}_k^{\mathsf T},\ln s_{k,k},\eta_k]^{\mathsf T}$ is propagated exactly for the current parameters, with random-walk parameters

$$\ln s_{k,k+1}=\ln s_{k,k}+w_{s,k},\qquad \eta_{k+1}=\eta_k+w_{\eta,k},\qquad w\sim\mathcal N(0,q\,\Delta t) \qquad (7)$$

and with parameter Jacobians evaluated by finite differences. The measurement noise is set to $r$ times the RMS of each channel, representing model error. The intensities $q$ and $r$ are selected by maximizing the innovation (marginal) likelihood over a grid, so the degree of time variation is decided by the data. The tracker is validated on synthetic records generated with the 2011-04-07 base input and known parameter histories: constant parameters, a stiffness step, a damper loss, and both. The full formulation is given in Appendix G.

An unknown-input (augmented) Kalman filter [@r20] that estimates the first-story damper force directly was also tested. The force acts on a floor without an accelerometer and has no direct feedthrough to the measured accelerations, so its low-frequency content is unobservable and the estimate drifts [@r21]. Validated against the measured force on 2011-03-09, it did not reproduce it, and it is not used.

## 3.7 Validation and robustness

The conclusions are tested in six ways. First, in blind cross-event predictions, the posterior of the best class identified on a source record predicts a target record from its base acceleration alone, with all damper laws taken from the source. These predictions include extrapolation in amplitude by factors up to 4.6, and the pre-earthquake model applied to the post-earthquake records serves as a control. Second, the calibration of the blind predictive intervals is assessed. The conventional construction adds a prediction error at the source error level to the posterior samples of the source record. It treats the stiffness as constant and therefore cannot represent its variability between events and with amplitude. In the proposed construction, this variability, as quantified by the hierarchical model with slopes specific to the structural state, is embedded in the posterior predictive. The stiffness factors of the source posterior are perturbed segment by segment according to the amplitude law, a new-event effect and the within-record scatter, and the hierarchical model is refitted without the target record (Appendix I). This is a posterior predictive of a hierarchical Bayesian model [@behmanesh2015;@sedehi2019] in which the parameter variability depends on amplitude and structural state and varies within the record, and it is related to embedded model-error formulations [@sargsyan2015]. All error scales are calibrated on the source record, so no target response is used. The constructions are compared by the coverage of their 90% intervals and by the interval score [@gneiting2007] in both directions. Third, the 2011-04-07 record is identified from two of its three channels and the remaining channel is predicted (leave-one-sensor-out).

Fourth, the model-class selection is repeated with $N_{\mathrm{eff}}$ halved and doubled, with the bandwidth-based $N_{\mathrm{eff}}=2BT$, with an AR(1) prediction-error model and with doubled prior ranges. Fifth, because the efficiency of the first-story dampers can trade off against the frame damping ratio, the classes are re-run with the frame damping bounded below by 80% of its pre-earthquake value, since damage is not expected to reduce inherent damping. Sixth, the complete analysis is repeated independently for the NS direction, whose sensors and dampers are separate; its first-story damper deformation channel is dead after the mainshock, and its channel signs were verified kinematically. The validation metrics are defined in Appendix H.

## 3.8 Implementation

All analyses were re-implemented in Python (NumPy/SciPy) and are fully reproducible from the raw records. The re-implementation corrected the following inconsistencies of the earlier MATLAB code, which affect previously reported values: the interface force of the upper substructure was applied to the wrong DOF; the dampers were absent from the identification model, so that the post-earthquake "identified" damper forces were computed from the pre-earthquake damper constants and could not reveal damper loss; one instead of four dampers per story was considered; the fading factor of the AEKF was capped at $\lambda\leq1.0001$, so that the parameters did not move appreciably from their initial values; the sign of the first-story damper deformation channel is opposite to the story drift; and the 2015 record is decimated.
