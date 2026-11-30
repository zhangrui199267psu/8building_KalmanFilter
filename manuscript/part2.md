
# 4. Results

## 4.1 Stage 0: sensor health

Before the mainshock, the deformation of the first-story damper followed the story motion closely. Its correlation with the double-integrated fourth-floor displacement was 0.99 in 2010 and 0.94 on 2011-03-09, with a deformation-to-displacement ratio of 0.50–0.61 (Figure 6a). After the mainshock this relationship vanished. On 2011-04-07, when the fourth floor moved by up to 79 mm relative to the base, the first-story damper deformed by less than 1.5 mm and the correlation was 0.01 (Figure 6b). On 2011-03-24 the correlation was 0.22 for 17 mm of fourth-floor motion.

The static offsets tell the same story (Figure 6c). The offset of the deformation channel changed from about 0–2 mm before the mainshock to 19.5–19.7 mm in both post-earthquake records, and the force channel acquired a constant offset of −31 kN with no dynamic content. A residual of 19.5 mm is close to the 24 mm allowable travel and is consistent with a piston driven to the end of its stroke and separated from the cylinder, as observed in the field [@r8]. The first-story dampers were therefore mechanically disconnected after the mainshock, not merely degraded.

The raw record of the 2011-03-09 foreshock adds a finding that has not been reported before. Including its static offset of −2.2 mm, the first-story damper deformation ranged from −19.2 to +9.1 mm, so the piston passed the 16 mm stroke and entered its cushion zone under a base acceleration of only 31 cm/s². The first-story dampers had thus used most of their travel two days before the mainshock. The 22 mm peak reported for a 2003 event in the design report [@r44] suggests that this was not exceptional.

![Figure 6. Sensor-level evidence for the first-story damper: deformation versus fourth-floor displacement relative to the base on (a) 2011-03-09 and (b) 2011-04-07; (c) static offsets of the damper channels across the records.](figures/fig_sensor_forensics.png){width=6.5in}

## 4.2 Stage 0: damper constitutive law

Table 4 lists the equivalent Kelvin properties of single dampers, and Figure 7 shows the measured hysteresis. The first-story damper is strongly amplitude dependent. Its equivalent damping coefficient increased from 171 to 367 kN·s/m and its equivalent stiffness from 1.6 to 3.4 MN/m between the 2010 record (4 mm peak deformation) and the 2011-03-09 foreshock (15 mm). The eighth-story damper remained functional after the mainshock, with $R^2$ of 0.93–0.96 and equivalent coefficients at or above the pre-earthquake values.

Table 4. Equivalent Kelvin properties of a single oil damper identified from measured force and deformation (EW).

TABLE_DAMPERS

![Figure 7. Measured and fitted force–deformation relations of the first-story (1F) and eighth-story (8F) dampers.](figures/fig_damper_hysteresis.png){width=6.5in}

The Bayesian comparison of the six candidate laws is summarized in Table 5 and Figure 8. Three results stand out:

- **The standard linear solid is the preferred law for both devices.** This agrees with the viscoelastic-seal-plus-fluid description of the design report [@r44] and with the comparison of Qiu [@qiu]. The power-law dashpot gives an exponent slightly above one, consistent with turbulent flow, but improves the evidence less. The lost-motion element converged to a zero gap and is not retained.
- **The first-story damper's amplitude dependence is real.** For every law, record-specific parameters are decisively preferred over a single law for 2010 and 2011-03-09, by more than 600 log units. None of the candidate nonlinearities, including the quadratic orifice law, explains the stiffening between the two records.
- **The eighth-story damper changed after the mainshock without degrading.** Pre/post grouping of its parameters is preferred over a single law, but it loses to fully record-specific parameters. In the SLS law, the dashpot coefficient after the mainshock is about half its pre-earthquake value (243–246 versus 440–493 kN·s/m), while the series and parallel stiffnesses increased. The device stayed dissipative, but its internal properties changed, which is consistent with the seal wear observed in neighbouring stories.

For the mainshock reconstruction, the law and the parameter range are taken from the two pre-earthquake fits. At the larger amplitude of 2011-03-09 the SLS reduces to a Maxwell element ($k_e\approx0$; first story: $c$ = 1397 kN·s/m, $k_b$ = 5.3 MN/m).

Table 5. Log-evidence of the damper laws relative to the best alternative (Laplace approximation). "Shared": one parameter set for all records; "separate": record-specific parameters.

TABLE_LAWS

![Figure 8. Model comparison of damper laws for (a) the first-story and (b) the eighth-story damper.](figures/fig_v3_damper_laws.png){width=6.5in}

## 4.3 Stage 1: baseline model

Table 6 lists the frame parameters identified from the two pre-earthquake records, and Figure 9 shows the fit to the 2011-03-09 record. With the dampers represented explicitly, the model reproduces the eighth-floor acceleration and the eighth-story damper deformation with an NRMSE of 0.15–0.17, the fourth-floor acceleration with 0.20 and the first-story damper deformation with 0.31. The first natural frequency of the model (0.852 Hz) agrees with the transfer-function peak (0.844 Hz).

The three estimators are consistent. The AEKF converges to parameters within 1–11% of the output-error estimates. The TMCMC posterior, obtained with the SLS instead of the Kelvin damper law, differs from them by up to 20%; the largest difference is in the sixth–seventh-story stiffness, which is the least observable parameter. Its posterior coefficients of variation are below I4_BASE_MAXCOV%, and the residual autocorrelation times are I4_TAU samples, so $N_{\mathrm{eff}}$ is 7–16 times smaller than $N$. These narrow posteriors reflect parametric uncertainty only; the spread between estimators and records is a better measure of model-form uncertainty. The inherent frame damping is small (0.4–1.0%); most of the first-mode damping (2.5–2.8% in the model) is supplied by the dampers. Removing the first-story dampers lowers the first-mode damping to 1.4–1.5%.

Table 6. Identified frame parameters and fit quality: output error (formal 1σ), AEKF, and TMCMC with SLS dampers (posterior mean, 90% interval).

TABLE_IDENT

![Figure 9. Measured and simulated responses of the identified baseline model (2011-03-09).](figures/fig_ident_fit_0309.png){width=6.5in}

## 4.4 Stage 2: reconstructed mainshock demand

**Equivalent-linear reference.** With intact Kelvin dampers, the first-story deformation demand is 69 mm (Monte Carlo 5–95% range 68–82 mm; 89 mm with the 2010 baseline), and the force demand is 276 kN (157–275 kN). The 24 mm allowable deformation is exceeded in every sample and the 200 kN rating in 65% of them (Table 7, Figure 10). These values are consistent with the earlier deterministic estimates of 60–77 mm [@r7;@r8;@qiu].

![Figure 10. Equivalent-linear reference reconstruction: (a) peak damper deformation and (b) peak force per damper with capacities; (c) force–deformation response of the first-story damper.](figures/fig_mainshock_demand.png){width=6.5in}

**Posterior-predictive reconstruction.** With the Maxwell-type dampers and no stroke limit, the first-story piston travel has a median of I4_XP1_MED mm (90% interval I4_XP1_Q05–I4_XP1_Q95 mm). That is I4_RATIO times the allowable travel, and it is exceeded in I4_PSTROKE1 of the samples (Table 7, Figure 11a). The peak force per device without a stroke limit is I4_F1_MED kN (I4_F1_Q05–I4_F1_Q95 kN), so the rated 200 kN alone would be exceeded in I4_PFORCE1 of the samples. Because the series stiffness absorbs part of the drift, the Maxwell model predicts less piston travel than the Kelvin model predicts deformation. The conclusion that the stroke capacity was exhausted is unaffected.

The upper-story dampers also exceed their 13-mm travel in most samples, with the largest demands in the third to fifth stories (Table 7). This is where seal damage and leakage were observed. The demand at the top story remains below its travel, consistent with the unchanged behavior of the measured eighth-story damper.

Table 7. Reconstructed mainshock demand per damper: equivalent-linear reference (Kelvin) and posterior-predictive nonlinear model without stroke limit (Maxwell-type). Story labels denote the floor at the bottom of the story.

TABLE_MAIN

With contact and rupture modelled, the first-story piston reaches the stroke end in I4_PC1 of the samples (Figure 11b, Figure 12), mostly at I4_TC1_MED s during the first strong-motion phase. The third-story dampers reach their stroke end even earlier, at about 36 s. Contact alone does not cause rupture. The device then acts as a stiff strut, and the force builds up with each subsequent cycle.

Before conditioning, the first-story dampers rupture in I4_PRUP1 of the samples, but the third-story dampers rupture in I4_PRUPU. Only I4_PCONS_LOWER of the samples (I4_NCONS of 500) reproduce the observed pattern of first-story rupture without upper-story rupture. This low acceptance rate is itself informative: the observed outcome is not the most likely one unless the capacities are as follows.

Conditioning on the observed pattern updates the rupture capacities (Figure 11c). The first-story capacity has a posterior mean of I4_FR1_POST kN (90% interval I4_FR1_Q05–I4_FR1_Q95 kN), about 1.0–1.6 times the rated force. The upper-story capacity is I4_FRU_POST kN (I4_FRU_Q05–I4_FRU_Q95 kN), about 2.2–3.9 times the rated force. The survival of the upper dampers thus requires a substantially larger margin against contact forces than the first-story dampers had.

The conditioned rupture time is I4_TR_MED s (90% interval I4_TR_Q05–I4_TR_Q95 s). It falls in the strongest pulse of the record, about 45 s after first contact, and agrees closely with the failure times of about 85–90 s inferred in earlier studies from destructive-limit criteria [@r7;@r8]. After rupture the first-story drift grows to I4_DRIFT1_POST mm (median), and demand shifts to the stories above.

The fragility curves (Figure 11d) show how small the stroke margins were. The first-story stroke end is reached with 50% probability at a base acceleration of about I4_PGA50_CONTACT cm/s², about I4_PGA_FRAC of the mainshock. The 2011-04-07 aftershock (176 cm/s²) would have driven intact first-story dampers to their stroke end with probability I4_P_AFTERSHOCK. The upper-story dampers are even more stroke-critical: at least one of them reaches its 13-mm travel in every sample from 30% of the mainshock intensity (about 106 cm/s²) onward. Rupture of the first-story dampers requires more. Its unconditioned probability grows from 3% at 60% of the mainshock intensity to I4_PRUP1 at full intensity, which reflects the wide prior on the rupture capacity.

![Figure 11. Posterior-predictive mainshock reconstruction: (a) peak piston travel without stroke limit versus allowable travel; (b) times of first stroke-end contact and of rupture of the first-story dampers; (c) prior and posterior of the rupture capacities given the observed damage; (d) fragility curves for the scaled mainshock record.](figures/fig_v3_mainshock.png){width=6.5in}

![Figure 12. Representative posterior-predictive time histories of the first-story drift and damper force without stroke limit and with contact and rupture (dotted line: rupture).](figures/fig_v3_mainshock_history.png){width=6.5in}

## 4.5 Stage 3: post-earthquake condition

Table 8 and Figure 13a compare the model classes. In both control records the classes that remove the first-story dampers are rejected decisively: their log-evidence is 28–44 units below that of the best class. On 2011-03-09 the best class is C1 (dampers present, frame unchanged; $\eta$ = 1.08). For the 2010 record, the frame is slightly stiffer ($s_k\approx1.06$–1.09), as expected at its small amplitude, and the first-story damper efficiency exceeds one, reflecting the amplitude dependence of the damper law.

For both post-earthquake records the pattern is the opposite. "Damper loss only" (C1) is rejected by more than 1200 log units and "frame softening only" (C2) by 146–216 units. The best classes are those with the first-story dampers lost or nearly lost together with a frame softened by about 20%: C6 for 2011-03-24 and C5 for 2011-04-07, with C3, C4 and C6 within 2–11 log units. When $\eta$ is free, its posterior lies between 0.04 and 0.47 (Figure 13b), far from the pre-earthquake values, and the classes with $\eta$ fixed at zero are almost as plausible. Together with the sensor evidence of Section 4.1, the first-story dampers provided at most marginal resistance after the mainshock.

Table 8. Bayesian model-class selection: log-evidence relative to the best class for each record (0 = best), and posterior means of the key parameters.

TABLE_CLASSES

The localization of the stiffness change is shown in Figure 13c. In the full model, both the lower stories ($s_L$ = 0.81–0.83) and the upper stories ($s_U$ = 0.77–0.80) soften by about 20% after the mainshock. The independent upper-substructure identification, driven only by the measured fourth-floor motion, confirms this: its stiffness factor is 1.11 and 1.04 in the two control records and 0.81 and 0.78 after the mainshock. This substructure contains no first-story damper and does not see the soil. Its stiffness loss therefore cannot be caused by the loss of the first-story dampers or by soil–structure interaction. The stiffness reduction is distributed over the height of the building.

![Figure 13. Bayesian post-earthquake analysis: (a) log-evidence of the model classes (clipped at −60); (b) posterior of the first-story damper efficiency (class C4); (c) stiffness factors of the lower stories (full model, class C5) and of the upper substructure.](figures/fig_v3_model_classes.png){width=6.5in}

The hierarchical model (Figure 14) separates amplitude dependence from permanent change. The 18 window estimates fit the records with $R^2$ of 0.84–1.00 per channel. The effective stiffness decreases with response amplitude: the slope $b$ is HIER_B% per unit increase of $\ln A_w$ (95% interval HIER_B_LO% to HIER_B_HI%). After the mainshock the whole relation is shifted downward. The post-to-pre stiffness ratio at equal amplitude is HIER_RATIO (95% interval HIER_Q025–HIER_Q975), and its posterior lies entirely below one. The event random effects are small ($\tau$ = HIER_TAU), so the four records are described consistently by amplitude plus a single post-earthquake shift.

![Figure 14. Hierarchical amplitude-dependent model of the effective frame stiffness: (a) window estimates (error bars ±2σ) with posterior median relations and 95% bands before and after the mainshock; (b) posterior of the post-to-pre stiffness ratio at equal amplitude.](figures/fig_v3_hierarchical.png){width=6.5in}

## 4.6 Interpretation of the frequency reduction

For practically equal base accelerations (31 and 30 cm/s²), the fundamental frequency dropped from 0.879 Hz (2010-06-13) to 0.747 Hz (2011-03-24), a reduction of 15% (Figure 15). Between the foreshock and the aftershock it dropped from 0.844 to 0.770 Hz (9%), although the aftershock response was 2.5 times larger. All post-earthquake records lie well below the pre-earthquake trend (Figure 16).

![Figure 15. Transfer functions from the base to the eighth floor: (a) records of equal input amplitude before and after the mainshock; (b) foreshock and aftershock.](figures/fig_transfer_functions.png){width=6.5in}

Removing the first-story dampers from the 2010 model lowers the first frequency only from 0.871 to 0.856 Hz (1.8%), and removing all dampers only to 0.845 Hz (3.0%). The finite-element model of Qiu [@qiu] gave the same result: less than 1% when the first-, third- and fourth-story dampers are removed. The loss of the first-story dampers thus accounts for about one eighth of the 15% reduction.

The remainder corresponds to the post-to-pre stiffness ratio of about 0.80 found by the model-class selection, the substructure analysis and the hierarchical model alike. It contradicts the interpretation of earlier studies of this building, which attributed the frequency drop to the loss of damper stiffness [@r7;@r8;@r10]. Because the reduction appears in the upper substructure, it is neither localized at the first story nor caused by the foundation.

The most plausible explanation is distributed damage to nonstructural components (exterior cladding, partitions) and connections. The reconstructed mainshock story drifts of 1.2–2.0% in the third to fifth stories are large enough to cause such damage and, locally, yielding. The 2015 record (0.822 Hz at a very small amplitude) belongs to the retrofitted configuration and indicates at most partial recovery. Given the amplitude dependence of frequencies [@clinton], it should not be over-interpreted.

![Figure 16. Fundamental frequency versus peak eighth-floor acceleration for the pre-earthquake (open circles) and post-earthquake (filled squares) records. The dotted line is the frequency of the 2010 model without the first-story dampers.](figures/fig_frequency_amplitude.png){width=3.4in}

# 5. Discussion

**Mechanism and timing of the damper failure.** All lines of evidence point to the same mechanism:

- the first-story piston travel demand was several times the allowable travel under every model and parameter sample;
- the stroke end was reached at about 42 s, and rupture followed at about 87 s under the strongest pulse, after repeated contact;
- the residual offset after the event (19.5 mm) is close to the stroke capacity;
- the device was disconnected afterwards.

The failure was not incidental. The 24 mm allowable travel corresponds to a drift ratio of only 0.3% of the 8-m atrium story, and the foreshock had already used most of it. This agrees with the stroke-insufficiency conclusion of Xie et al. [@r8] and with reliability studies showing that end-stroke impact makes damper failure brittle and that code stroke margins can be insufficient [@scozzese2021;@miyamoto2010]. The posterior-predictive model adds what deterministic analyses could not: the separation of first contact from rupture, a rupture-time window that agrees with independent earlier estimates, capacity posteriors consistent with the observed damage, and fragility curves showing that the first-story dampers would have reached their stroke end at a fraction of the mainshock intensity. It also shows that the upper-story dampers survived only because their capacity against contact forces was high relative to their rating; without that margin the third-story dampers would probably have ruptured as well.

**Comparison with earlier studies of the building.** The first-story demand estimated here agrees with the earlier deterministic estimates [@r7;@r8;@qiu], and the loss of supplemental damping agrees with the drop of the identified damping ratio reported by Tong et al. [@r10]. The interpretation of the frequency drop differs. Earlier studies attributed it to the loss of damper stiffness [@r7;@r8;@r10]. The present Bayesian analyses show that the damper loss explains only a small part of it, and that the remainder is a distributed reduction of about 20% in effective stiffness, present also in the upper stories. This is consistent with the finite-element result of Qiu [@qiu]. It also matters for the retrofit: replacing the first-story dampers restores their damping but cannot restore stiffness lost elsewhere.

**Methodological implications.** First, damper sensors should be checked kinematically before they are used in model-based analyses; this check alone established the post-earthquake state of the first-story dampers. Second, damper loss and stiffness change must be assessed jointly. Testing either alone gives misleading conclusions, as classes C1 and C2 show, and evidence-based model-class selection gives a transparent way to do so. Third, the amplitude dependence of both the dampers and the frame is large enough to confound before–after comparisons. A hierarchical model over time windows removes this confounding and turns a few records into a consistent data set. Fourth, a substructure driven by measured interface motion is a simple and powerful control for localizing changes.

**Limitations.**

- **Model scope.** The model is a planar shear model of the EW response. Torsion, the closely spaced modes noted by Qiu [@qiu] and the detailed brace–damper connection are not modelled, and the damper deformation is equated with the story drift.
- **Damper law extrapolation.** The damper law is calibrated at amplitudes up to 15 mm, about a fifth of the mainshock demand.
- **Contact and rupture.** Stroke-end contact and rupture are represented by simple rules whose parameters are uncertain. They are treated probabilistically and constrained by the observed damage, but not independently validated.
- **Linear frame.** The frame is linear during the mainshock, although the post-earthquake stiffness reduction suggests some nonlinearity.
- **Error model.** The prediction-error model approximates temporal correlation through effective sample sizes. Bayes factors of the order reported here are robust to this approximation, but the narrow posterior intervals of individual parameters reflect parametric uncertainty only; model-form uncertainty is larger, as the differences between the 2010 and 2011-03-09 identifications show.
- **NS direction.** The NS direction and the post-retrofit configuration have not been analysed.

# 6. Conclusions

This study re-examined an eight-story steel building with oil dampers through the 2011 Great East Japan Earthquake, during which its monitoring system failed. Six records were analysed in a probabilistic forensic framework. The main conclusions are as follows.

1. Sensor-level data establish the state of the first-story dampers independently of any model. They had entered their cushion zone during the 2011-03-09 foreshock (raw deformation −19.2 mm), and after the mainshock they carried a 19.5 mm residual deformation and no longer followed the story motion. The directly measured eighth-story damper remained dissipative, with altered internal properties.
2. A standard linear solid (Maxwell element with a parallel spring) is the preferred damper law. The first-story damper is strongly amplitude dependent, and no single nonlinear law reproduces both pre-earthquake records.
3. The posterior-predictive reconstruction with stroke-end contact and rupture gives a first-story piston-travel demand of I4_XP1_MED mm (median) against 24 mm allowable. The stroke end was first reached at about I4_TC1_MED s. Conditioned on the observed damage, rupture occurred at about I4_TR_MED s (90% interval I4_TR_Q05–I4_TR_Q95 s) under the strongest pulse, in agreement with earlier estimates. The failure was stroke-governed and the expected outcome of the demand: the stroke end would have been reached at about I4_PGA_FRAC of the mainshock intensity. The survival of the upper dampers implies capacities against contact forces of 2–4 times their rating.
4. Bayesian model-class selection decisively rejects both "damper loss only" and "frame softening only" for the post-earthquake records. The first-story dampers were lost or nearly lost, and the effective stiffness was reduced by about 20%.
5. The upper substructure, which is unaffected by the first-story dampers and by the soil, shows the same reduction. The hierarchical model gives a post-to-pre stiffness ratio of HIER_RATIO (95% interval HIER_Q025–HIER_Q975) at equal amplitude. The frequency drop after the earthquake is therefore caused mainly by a distributed stiffness reduction, most plausibly in nonstructural components and connections, and only to a small extent by the loss of the first-story dampers.

For passively controlled buildings, these results support three practices: verifying damper stroke against the demands of long-duration ground motions with an explicit margin; monitoring damper health through the kinematic consistency of device sensors rather than through frequency changes; and assessing damper loss and stiffness change jointly, with amplitude effects accounted for, after strong earthquakes.
