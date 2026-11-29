---
title: "Forensic Seismic Performance Evaluation of an Eight-Story Steel Building with Oil Dampers through the 2011 Great East Japan Earthquake Using Incomplete Monitoring Data"
---

Rui Zhang^1,2^, Songtao Xue^1,3^, Kangqian Xu^4,\*^, Zhuoran Yi^1,5^, Liyu Xie^1^

1\. Department of Disaster Mitigation for Structures, Tongji University, Shanghai, China\
2\. Department of Civil, Environmental and Geomatic Engineering, ETH Zurich, Zurich, Switzerland\
3\. Department of Architecture, Tohoku Institute of Technology, Sendai, Japan\
4\. School of Civil Engineering, Qingdao University of Technology, Qingdao, China\
5\. Department of Architecture and Building Science, Tohoku University, Sendai, Japan

\* Corresponding author: Kangqian Xu, School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China. E-mail: xukangqian\@qut.edu.cn

# Abstract

Strong earthquakes often disable the monitoring systems that are meant to document them. This study evaluates an instrumented eight-story steel building with oil dampers in Sendai, Japan, whose first-story dampers ruptured during the 2011 Great East Japan Earthquake (GEJE) while a power outage prevented the recording of structural and damper responses during the mainshock. Six earthquake records spanning 2005–2015, including direct measurements of damper force and deformation before and after the mainshock, are combined in a three-stage forensic framework: (i) baseline identification of a seven-degree-of-freedom model in which the oil dampers are represented explicitly, using an output-error estimator with parameter covariance cross-checked by an adaptive extended Kalman filter; (ii) reconstruction of the missing mainshock demand with Monte Carlo propagation of identification and damper-property uncertainty and a progressive damper-rupture model; and (iii) post-earthquake hypothesis testing with the frame fixed to its pre-earthquake state. Sensor-level evidence shows that, after the mainshock, the first-story damper retained a residual deformation of about 19.5 mm and no longer deformed with the story (correlation with story motion dropped from 0.94–0.99 to 0.01–0.22). The reconstructed peak first-story damper deformation was 69 mm (5–95% range 68–82 mm), about three times the 24-mm capacity in every sample, and the force capacity of 200 kN was exceeded with a probability of 0.65; rupture is predicted 42 s into the record. Post-earthquake records are reproduced only when the first-story dampers are removed, whereas the directly measured upper-story damper remained functional. The equal-amplitude comparison of records before and after the mainshock reveals a 15% drop in the fundamental frequency, of which the loss of the first-story dampers explains only part; the remainder indicates an additional reduction of the effective lateral stiffness of the structure–nonstructural system. The analysis code and data-processing chain are released to support reproducibility.

**Keywords:** Seismic performance evaluation; Oil dampers; Passive control; System identification; Kalman filter; Uncertainty quantification; Incomplete monitoring data; 2011 Great East Japan Earthquake

# 1. Introduction

Vibration control systems are widely used to improve the seismic performance of buildings [@r1;@r2], and their effectiveness has been demonstrated extensively in shaking-table tests and numerical simulations [@r3;@r4;@r5]. Evidence on how these devices behave in real buildings during strong earthquakes is, however, scarce, because strong-motion events are rare and monitoring systems frequently fail at the most critical loading stage. As a result, the in-service failure mechanisms and residual performance of damping devices remain insufficiently documented [@r6].

The 2011 Great East Japan Earthquake (GEJE) provided a rare opportunity in this respect. In an eight-story steel building in Sendai, all oil dampers in the first story ruptured while the main frame showed no significant visible damage [@r7]. The building has since motivated a sequence of studies: Cao et al. [@r7] reported the damage, Xie et al. [@r8] performed structural identification and attributed the failure to insufficient stroke and collision between the cylinder and the abutment, Cao et al. [@r9] proposed a retrofit strategy, and Tong et al. examined its performance before and after the earthquake [@r10], long-term monitoring and damping states [@r11], particle-filter identification of a nonlinear oil-damper model [@r12] and damping under strong earthquakes [@r13]. Comparable before–during–after analyses of other controlled buildings during the GEJE [@dan] and the well-known amplitude- and time-dependent wander of natural frequencies in instrumented buildings [@clinton] show that frequency changes alone are an ambiguous indicator of damage.

Two questions nevertheless remain open for this building. First, because the power failed during the mainshock, the force and deformation demands that the dampers actually experienced have never been quantified together with their uncertainty, so it remains unclear whether the observed failure was the expected outcome of the seismic demand or the result of unexpected device behavior. Second, the reduction of the fundamental frequency observed after the earthquake has been interpreted either as damage to the frame or as a consequence of damper loss, without a test that separates the two.

System identification provides the tools for both questions. When the damper model is known, restoring-force identification reduces to parameter estimation, for which Kalman filter (KF)-based methods are widely used [@r14;@r15;@r16;@r17;@r18]. When the model is unknown, damper forces can be treated as unknown inputs [@r19;@r20;@r21;@r22;@r23;@r24;@r25;@r26;@r27;@r28;@r29]. Adaptive filters mitigate the sensitivity of KF estimators to the noise covariances [@r30;@r31;@r32;@r33;@r34;@r35;@r36;@r37;@r38;@r39;@r40;@r41;@r42]. In field applications with sparse sensors these tools must be combined with explicit treatment of identifiability and uncertainty [@beck;@ljung], which previous studies of this building did not provide.

This paper develops a forensic, capacity-based evaluation framework for passively controlled buildings with incomplete monitoring data and applies it to this building. Its contributions are:

1. A multi-event analysis of six records (2005–2015) that includes direct measurements of damper force and deformation at the first and eighth stories before and after the mainshock, and sensor-level evidence of the state of the first-story damper after the earthquake.
2. A baseline model in which the four oil dampers per story are represented explicitly, identified by an output-error estimator with parameter covariance and verified against an adaptive extended Kalman filter (AEKF) and synthetic-data tests.
3. A reconstruction of the missing mainshock demand with Monte Carlo propagation of identification and damper-property uncertainty, a probabilistic demand–capacity comparison and a progressive damper-rupture model.
4. A post-earthquake hypothesis test that, with the frame fixed to its pre-earthquake state, estimates the remaining efficiency of the first-story dampers and separates damper loss from changes in the effective stiffness of the structure.
5. An open, verified re-implementation of the analysis, which corrects several inconsistencies of an earlier implementation (Section 3.7).

Section 2 describes the building, its damage and the monitoring data. Section 3 presents the framework and methods, and Section 4 the results. Section 5 discusses the implications and limitations, and Section 6 concludes.

# 2. Building, observed damage and monitoring data

## 2.1 Building and damping system

The building is an eight-story steel office building on the Yagiyama campus of Tohoku Institute of Technology in Sendai, completed in 2003 (Figure 1). It is approximately 34.2 m high, with plan dimensions of 48 m (east–west, EW) by 9.6 m (north–south). The first and second stories form a single atrium of approximately 8 m height and are treated as one story in this study; the upper stories have a height of 3.8 m. The floor masses, derived from the structural drawings (slabs, vertical members and stairs), are 233, 174, 168, 167, 167, 165 and 158 t from the third floor to the roof.

![Figure 1. The eight-story steel building.](media/fig1_building.jpeg){width=3.4in}

Oil dampers are installed in every story through chevron (V-shaped) braces. In the EW (longitudinal) direction, each story contains four dampers, two bays on each long façade (Figure 2); the floor-plan inventory lists eight dampers per story in total. High-capacity dampers are used in the first story and lower-capacity dampers in the upper stories. The dampers are viscoelastically sealed turbulent-flow oil dampers [@r44]: the relative displacement between the brace ends drives a piston that forces oil through an orifice, generating velocity-dependent resistance, while a viscoelastic seal adds stiffness and damping (Figure 3). Their mechanical limits are listed in Table 1.

![Figure 2. (a) Damper and sensor layout; (b) damper installation.](media/fig2_combined.png){width=6.3in}

![Figure 3. Dimensions of the oil damper (adapted from [@r44]).](media/fig5_damper_dims.png){width=3.6in}

Table 1. Mechanical capacity of a single oil damper (design documentation [@r44]).

| Location | Piston stroke (mm) | Cushion (mm) | Allowable deformation (mm) | Nominal force capacity (kN) |
|---|---|---|---|---|
| First story (1–2F) | 16 | 8 | 24 | 200 |
| Upper stories (3F–8F) | 8 | 5 | 13 | 100 |

## 2.2 Damage after the 2011 GEJE

During the GEJE (moment magnitude 9.0–9.1) the peak acceleration recorded at the first floor of the building was 354 cm/s² (EW) and 280 cm/s² (NS). All first-story dampers suffered mechanical failure, with the piston rods separated from the cylinders and extensive oil leakage (Figure 4). The upper-story dampers did not rupture, although oil leakage was observed at the third and fourth stories. No significant visible damage to the primary steel frame was reported [@r7;@r8].

![Figure 4. First-story oil damper (a) before and (b) after the 2011 GEJE.](media/fig4_combined.png){width=6.3in}

## 2.3 Monitoring system and available records

The monitoring system records 16 channels at 200 Hz: horizontal accelerations at the first floor (base input), fourth floor and eighth floor, and the force and deformation of one EW and one NS damper in the first story and in the eighth story (the story between the eighth floor and the roof). The power failed during the mainshock; the mainshock acceleration at the first floor was retrieved from a separate strong-motion recorder. Table 2 summarizes the six records analysed. Two pairs are of particular value: the 2010-06-13 and 2011-03-24 events had practically the same base acceleration (31 and 30 cm/s²), and the 2011-03-09 foreshock and the 2011-04-07 aftershock bracket the mainshock with complete records. The 2015 record was stored with decimation (100 Hz) and was resampled.

Table 2. Earthquake records and peak responses in the EW direction (band-pass 0.1–20 Hz). Damper quantities refer to one device.

| Event | State | Base (cm/s²) | 4F (cm/s²) | 8F (cm/s²) | 1F damper def. (mm) | 1F damper force (kN) | 8F damper def. (mm) | 8F damper force (kN) |
|---|---|---|---|---|---|---|---|---|
TABLE2ROWS

The models in this study use seven degrees of freedom (DOFs): DOF 1 is the third-floor level (top of the combined first story), DOFs 2–6 are the fourth to eighth floors, and DOF 7 is the roof. The measured accelerations therefore correspond to the base, DOF 2 and DOF 6; the first-story damper measures the deformation of story 1 and the eighth-story damper that of story 7.

# 3. Forensic evaluation framework

## 3.1 Overview

The framework (Table 3 summarizes the stages) is driven by the availability of data. Stage 0 checks sensor health and identifies damper constitutive behavior directly from the measured force–deformation pairs. Stage 1 identifies a baseline model from pre-earthquake records. Stage 2 reconstructs the mainshock demand by forward simulation with the recorded base acceleration and compares it with the device capacities, propagating the uncertainty of Stage 1. Stage 3 tests competing hypotheses on the post-earthquake condition with the frame fixed to its Stage 1 state.

Table 3. Stages of the forensic evaluation framework.

| Stage | Records | Data used | Method | Main output |
|---|---|---|---|---|
| 0 Sensor health and damper behavior | all | damper force and deformation, floor accelerations | kinematic consistency check, least squares (Kelvin, Maxwell) | device state, single-damper properties |
| 1 Baseline | 2010-06-13, 2011-03-09 | base, 4F, 8F accelerations; 1F and 8F damper deformations | output-error estimator with covariance; AEKF cross-check | frame parameters with uncertainty |
| 2 Mainshock | 2011-03-11 | base acceleration only | forward simulation, Monte Carlo, progressive rupture | demand–capacity ratios, exceedance probabilities, rupture time |
| 3 Post-earthquake | 2011-03-24, 2011-04-07 (validation: 2011-03-09) | base, 4F, 8F accelerations; 8F damper | hypothesis testing with frame fixed | damper efficiency $\eta$, effective stiffness factor $s_k$ |


## 3.2 Structural model with explicit dampers

The building is represented by a seven-DOF shear model (Figure 5) subjected to the base acceleration $\ddot{x}_g$:

$$\mathbf{M}\ddot{\mathbf{x}}+\left(\mathbf{C}_f+\mathbf{C}_d\right)\dot{\mathbf{x}}+\left(\mathbf{K}_f+\mathbf{K}_d\right)\mathbf{x}=-\mathbf{M}\mathbf{1}\ddot{x}_g \qquad (1)$$

where $\mathbf{x}$ is the displacement relative to the base, $\mathbf{M}=\mathrm{diag}(m_1,\dots,m_7)$, and $\mathbf{K}_f$, $\mathbf{C}_f$, $\mathbf{K}_d$ and $\mathbf{C}_d$ are assembled in shear (chain) form from the story coefficients $k_i$, $c_{f,i}$, $n_i k_{d,i}$ and $n_i c_{d,i}$. Here $n_i$ is the number of dampers per story acting in the EW direction ($n_i=4$), and $k_{d,i}$, $c_{d,i}$ are the properties of a single device. The inherent damping of the frame is stiffness-proportional, $c_{f,i}=2\zeta_f k_i/\omega_1$, with $\omega_1$ the first circular frequency of the frame. The damper deformation is taken equal to the story drift $\delta_i=x_i-x_{i-1}$, and the force in one device is

$$f_{d,i}=c_{d,i}\dot{\delta}_i+k_{d,i}\delta_i \qquad (2)$$

Unlike the earlier implementation, the dampers are part of the identification model, so that the frame parameters and the damper contribution are not confounded. Equation (1) is integrated exactly for piecewise-constant input (zero-order hold), and absolute accelerations are obtained from the state equation.

![Figure 5. Seven-DOF shear model of the building with frame and damper elements.](media/fig6_model.png){width=3.2in}

## 3.3 Stage 0: sensor health and damper constitutive identification

Because a failed or disconnected device can be mistaken for a healthy one by model-based methods, the damper sensors are first checked against kinematics: the deformation of the first-story damper is compared with the fourth-floor displacement relative to the base obtained by double integration of the measured accelerations (0.2–10 Hz). The static offsets of the force and deformation channels before each event are also tracked. For every record with a healthy damper channel, the single-device properties of Eq. (2) are estimated by linear least squares from the measured force, deformation and differentiated velocity, together with their standard errors and coefficient of determination $R^2$. A Maxwell model, $\dot f_d=k_b(\dot\delta-f_d/c_d)$, which represents the damper in series with the brace and oil-column stiffness $k_b$, is fitted for comparison.

## 3.4 Stage 1: baseline identification

**Output-error estimator.** The frame parameters $\boldsymbol{\theta}=[\ln k_1,\ln k_2,\ln k_{34},\ln k_{56},\ln k_7,\ln\zeta_f]$ are estimated by minimizing the weighted output error

$$J(\boldsymbol{\theta})=\sum_{j}\frac{1}{\overline{y_j^2}}\sum_{t}\left[y_j(t)-\hat y_j(t;\boldsymbol\theta)\right]^2 \qquad (3)$$

over the measured fourth- and eighth-floor accelerations and the first- and seventh-story damper deformations, with the damper properties fixed to their Stage 0 values for the same event. Stories 3–4 and 5–6 share stiffness parameters because they have the same member sections, which improves identifiability without affecting the fit. The parameter covariance is approximated by $\mathbf{\Sigma}_{\theta}=\hat\sigma^2(\mathbf{J}^{\mathsf T}\mathbf{J})^{-1}$, with $\mathbf{J}$ the Jacobian of the weighted residuals and $\hat\sigma^2$ the residual variance scaled to the effective number of independent samples ($2BT$ per channel for bandwidth $B$ and duration $T$), which accounts for the correlation of band-limited residuals [@ljung]. The quality of fit is measured by the normalized root-mean-square error, NRMSE $=\lVert y-\hat y\rVert_2/\lVert y\rVert_2$.

**AEKF cross-check.** The same model is identified independently with an AEKF whose state contains the displacements, velocities and log-parameters. The prediction covariance is inflated by a strong-tracking fading factor $\lambda_k\geq1$ [@r39;@r43] (Appendix A). The measurement noise covariance corresponds to a 5% RMS noise level of each channel.

**Verification.** Both estimators were verified on synthetic data generated with the identified model and a broadband input: the output-error estimator recovers all parameters to within 2%, and the Stage 3 test (below) correctly detects a simulated loss of the first-story dampers.

## 3.5 Stage 2: mainshock demand reconstruction

The baseline model is driven by the recorded first-floor EW acceleration of the mainshock (300 s, 100 Hz). The peak deformation and force of each damper are compared with the capacities of Table 1. Uncertainty is propagated by Monte Carlo simulation (300 samples): frame parameters are sampled from the log-normal distribution defined by $\boldsymbol\theta$ and $4\boldsymbol{\Sigma}_\theta$ (the covariance is inflated to account for model-form error), and damper properties are sampled between the two measured pre-earthquake states (2010-06-13 and 2011-03-09), reflecting their amplitude dependence. The model identified from the independent 2010 record is used as an alternative baseline. To represent the consequence of rupture, a progressive model removes the first-story dampers once their deformation first exceeds the 24-mm capacity and continues the exact integration with the reduced system.

## 3.6 Stage 3: post-earthquake hypothesis testing

For a post-earthquake record, the frame is fixed to the baseline identified from a pre-earthquake reference record, the upper-story dampers are assigned the properties measured by the eighth-story damper in the same record, and the first-story damper contribution is scaled by an efficiency factor $\eta$ ($n_1=4\eta$). Four hypotheses are compared on the accelerations at the fourth and eighth floors and on the seventh-story deformation (the first-story damper channel is excluded because its health is in question): H0, intact dampers ($\eta=1$); H1, first-story dampers lost ($\eta=0$); H2, $\eta$ estimated; and H3, $\eta$ and a global frame-stiffness scale factor $s_k$ estimated jointly. A coarse grid over $(\eta,s_k)$ locates the global basin of the cost before local optimization. The procedure is validated by applying it to the 2011-03-09 record with the 2010 baseline, for which the dampers are known to be intact. Two post-earthquake cases are analysed: 2011-03-24 with the 2010 baseline (equal input amplitude) and 2011-04-07 with the 2011-03-09 baseline.

An unknown-input (augmented) Kalman filter [@r20] that estimates the first-story damper force directly was also tested. With accelerations at only two floors and no first-story deformation, the low-frequency content of that force is unobservable and the estimate drifts [@r21]; when validated against the measured force on 2011-03-09 it did not reproduce it. The estimate is therefore not used, and the hypothesis test above replaces the KF–RLS force identification of the earlier implementation.

## 3.7 Implementation

All analyses were re-implemented in Python (NumPy/SciPy) and are fully reproducible from the raw records. The re-implementation corrected the following inconsistencies of the earlier MATLAB code, which affect previously reported values: the interface force of the upper substructure was applied to the wrong DOF; the dampers were absent from the identification model, so that the post-earthquake "identified" damper forces were computed from the pre-earthquake damper constants and could not reveal damper loss; one instead of four dampers per story was considered; the fading factor of the AEKF was capped at $\lambda\leq1.0001$, so that the parameters did not move appreciably from their initial values; the sign of the first-story damper deformation channel is opposite to the story drift; and the 2015 record is decimated.
