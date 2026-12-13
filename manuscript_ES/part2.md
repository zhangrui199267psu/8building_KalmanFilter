# 4. Results

## 4.1 State of the dampers and their law

Before the mainshock, the first-story damper deformation followed the story motion: its correlation with the double-integrated fourth-floor displacement was SENS_CORR03 in 2003, 0.99 in 2010 and 0.94 on 2011-03-09 (Figure 5a). On 2011-04-07, when the fourth floor moved by up to 79 mm relative to the base, the damper deformed by less than 1.5 mm, with a correlation of 0.01 (Figure 5b). The static offset of the deformation channel changed from at most 2.2 mm in magnitude in 2005–2011 (6–10 mm on all deformation channels in 2003, from an earlier zero setting) to about −19.6 mm after the mainshock, close to the 24 mm allowable travel, and the force channel acquired a constant offset of −31 kN with no dynamic content (Figure 5c). The first-story dampers were therefore mechanically disconnected, not merely degraded, as observed in the field [@r8].

![Figure 5. First-story damper deformation versus story displacement on (a) 2011-03-09 and (b) 2011-04-07; (c) static channel offsets.](figures/fig_sensor_forensics.png){width=6.5in}

Figure 6 shows the measured force–deformation relations, and Table 2 lists the equivalent Kelvin and the record-specific SLS properties of single dampers. The SLS has the highest evidence for both devices, ahead of the Maxwell law by 243–257 and of the Kelvin law by 476–686 log-evidence units. The power-law dashpots give exponents of 0.75–1.34 rather than the turbulent value of 2 and change the evidence of their linear counterparts by only −25 to +43 units, and the backlash gap converges to zero. The measured forces thus confirm the structure of the design model [@r44], a viscoelastic spring in parallel with a Maxwell branch, but not its quadratic orifice law, in agreement with the comparison of damper models by Qiu [@qiu].

![Figure 6. Measured damper force–deformation relations and fitted Kelvin law.](figures/fig_damper_hysteresis.png){width=6.5in}

Table 2. Identified single-damper properties (EW; –: disconnected damper).

TABLE_DAMPERS

The first-story damper is strongly amplitude dependent: between the 2010 record (4 mm peak deformation) and the foreshock (15 mm), its equivalent damping coefficient increased from 171 to 367 kN·s/m and its equivalent stiffness from 1.6 to 3.4 MN/m. Record-specific parameters are preferred over a single law by more than 600 log units for every law, and the stiffening persists when the parts of the foreshock with cushion contact are excluded (3.36–3.56 MN/m), so the mainshock reconstruction samples the range between the two pre-earthquake fits. The eighth-story damper remained functional after the mainshock ($R^2$ = 0.93–0.96), but its SLS dashpot coefficient roughly halved and its stiffnesses increased, consistent with seal wear. Near the first mode (0.7–0.9 Hz), the magnitude of the complex stiffness of the SLS is within 0.95–1.11 times that of the Kelvin fit for every device and record, which justifies the Kelvin law in Stages 3 and 4.

The 2003 record shows that the EW dampers did not age (Figure 7a). At similar first-story deformations (AGE_U03 mm in 2003, AGE_U09 mm in the foreshock), the equivalent damping coefficient was AGE_C03 and AGE_C09 kN·s/m, the dissipated energy AGE_E03 and AGE_E09 kJ, and the 2003 law predicts the foreshock force with an NRMSE of AGE_BLIND (own fit AGE_OWN). The 2005 record, of the same amplitude, gave damping coefficients 10–30% lower in all four dampers, a variation absent in 2011 that may reflect the oil viscosity in the only summer record. The NS first-story damper, in contrast, lost motion during the foreshock (Figure 7b, c): from its first large cycles the force stayed near 2 kN over several millimetres, a Maxwell law with a gap of LM_GAP mm fits best (at most 1 mm in 2003, 2005 and 2010, zero in the first 15 s), and its damping in 5–10 mm windows fell from NSB_C03 kN·s/m (2003) and NSB_C05 (2005) to NSB_C10 (2010) and NSB_C09 (foreshock).

![Figure 7. Damper ageing and lost motion: (a) EW first-story loops, 2003 and 2011-03-09; (b) NS first-story loops in the foreshock; (c) NS damping in 5-s windows.](figures/fig_ageing_lostmotion.png){width=6.5in}

## 4.2 Baseline model

Table 3 lists the frame parameters identified from the two pre-earthquake records, and Figure 8 shows the fit to the 2011-03-09 record, with an NRMSE of 0.15–0.17 for the eighth-floor acceleration and the eighth-story damper deformation, 0.20 for the fourth-floor acceleration and 0.31 for the first-story damper deformation. The first natural frequency of the model (0.852 Hz) agrees with the transfer-function peak (0.844 Hz). The AEKF converges to stiffnesses within 1–12% of the output-error estimates, and the TMCMC posterior with the SLS differs by up to 20%, mostly in the least observable sixth–seventh-story stiffness. The posterior coefficients of variation are below I4_BASE_MAXCOV%, but the spread between estimators and records, up to about 30% for individual stiffnesses, is a better measure of model-form uncertainty. The inherent frame damping is small (0.4–1.0%); most of the first-mode damping (2.5–2.8%) is supplied by the dampers, and removing the first-story dampers alone lowers it to 1.4–1.5%.

![Figure 8. Baseline fit (2011-03-09): (a, b) fourth- and eighth-floor accelerations; (c, d) first- and eighth-story damper deformations.](figures/fig_ident_fit_0309_2x2.png){width=6.5in}

Table 3. Identified frame parameters and fit quality.

TABLE_IDENT

## 4.3 Stroke demand and failure sequence

The stroke margin was already small before the mainshock. Including its static offset of −2.2 mm, the first-story damper deformation in the 2011-03-09 foreshock ranged from −19.2 to +9.1 mm under a base acceleration of only 31 cm/s². The piston travel, the deformation minus that of the series spring, peaked at 17.4–19.1 mm and exceeded the 16 mm stroke for about 0.15 s, so the dampers entered their cushion zone two days before the mainshock, a finding not reported before.

In the mainshock, without a stroke limit, the first-story piston travel has a median of I4_XP1_MED mm (90% interval I4_XP1_Q05–I4_XP1_Q95 mm), I4_RATIO times the allowable travel, which is exceeded in I4_PSTROKE1 of the samples (Table 4, Figure 9a); the peak force per device of I4_F1_MED kN (I4_F1_Q05–I4_F1_Q95 kN) would exceed the rated 200 kN in I4_PFORCE1 of the samples. The equivalent-linear reference gives a first-story deformation of 74 mm (5–95% range 68–82 mm; Figure 10a) and a force of 222 kN (157–275 kN; Figure 10b), consistent with the earlier deterministic estimates of 60–77 mm [@r7;@r8;@qiu]; the loop of an intact first-story damper extends far beyond both the allowable travel and the rated force (Figure 10c). The upper-story dampers also exceed their 13-mm travel in most samples, with the largest demands, corresponding to story drift ratios of 1.2–2.1%, in the third to fifth stories, where seal damage and leakage were observed; the demand at the top story remains below its travel.

Table 4. Reconstructed mainshock demand per damper (median, 5–95% range).

TABLE_MAIN

With contact and rupture modelled, the first-story piston reaches the stroke end in I4_PC1 of the samples (Figure 9b), mostly at I4_TC1_MED s, and the third-story dampers even earlier, at about 36 s. Contact alone does not cause rupture: the device then acts as a stiff strut, and the force builds up with each subsequent cycle (Figure 11). Before conditioning, the first-story dampers rupture in I4_PRUP1 of the samples and the third-story dampers in I4_PRUPU, and only I4_PCONS_LOWER of the samples (I4_NCONS of I4_NTOT) reproduce the observed pattern of first-story rupture without upper-story rupture. The low acceptance rate may also reflect shortcomings of the model, which the binary damage pattern cannot detect.

![Figure 9. Mainshock reconstruction: (a) piston travel; (b) contact and rupture times; (c) rupture capacities; (d) fragility curves.](figures/fig_v3_mainshock.png){width=6.5in}

![Figure 10. Equivalent-linear reconstruction: (a) damper deformation; (b) damper force; (c) first-story damper response (box: limits).](figures/fig_mainshock_demand.png){width=6.5in}

![Figure 11. Accepted sample: (a) first-story drift; (b) force–deformation; (c) piston travel; (d) cumulative work.](figures/fig_v3_mainshock_history.png){width=6.5in}

Conditioning updates the rupture capacities (Figure 9c). The first-story capacity has a posterior mean of I4_FR1_POST kN (90% interval I4_FR1_Q05–I4_FR1_Q95 kN), about 1.0–2.0 times the rated force, and the upper-story capacity I4_FRU_POST kN (I4_FRU_Q05–I4_FRU_Q95 kN), about 2.2–3.9 times. These intervals are partly set by the priors; with priors widened to U(50, 1000) kN, only the upper-story capacity remains constrained, above about 345 kN. The damage pattern thus implies that the upper-story capacity was high relative to the first-story capacity, not the absolute values of either. The conditioned rupture time is I4_TR_MED s (90% interval I4_TR_Q05–I4_TR_Q95 s), about 45 s after first contact and after repeated contact episodes; the interval is narrow because every accepted sample ruptures in the same strongest pulse of the record. After rupture the first-story drift grows to I4_DRIFT1_POST mm (median), and demand shifts to the stories above.

The fragility curves (Figure 9d) show how small the stroke margins were. The first-story stroke end is reached with 50% probability at a base acceleration of about I4_PGA50_CONTACT cm/s², I4_PGA_FRAC of the mainshock, and the 2011-04-07 aftershock would have driven intact dampers to their stroke end with probability I4_P_AFTERSHOCK. At least one upper-story damper reaches its 13-mm travel in every sample from 30% of the mainshock intensity onward.

These conclusions are robust to the damper law and the frame assumptions (Table 5). Other SLS parameter sets, the nonlinear Maxwell law and a square-root dashpot give first-story travel demands of 34–66 mm, above the 24 mm travel in every sample. A quadratic (orifice) dashpot keeps the travel at the limit but reaches 1.6 times the rated force, so the law decides whether the device fails by contact or by overload, not whether its capacity is exceeded. The time of first contact depends on the law (42–86 s), whereas the conditioned rupture time is 86–87 s with every law and frame variant, and a 20% frame softening lowers the travel demand only to 44–45 mm. The results are converged with 2, 4 and 8 integration substeps.

Table 5. Sensitivity of the first-story demand and rupture to the damper law and frame assumptions.

TABLE_MS_SENS

## 4.4 Damper loss versus stiffness change

Table 6 and Figure 12a compare the model classes. In both control records the classes without first-story dampers are rejected by 28–44 log units; on 2011-03-09 the best class is C1 ($\eta$ = 1.08), and in 2010 the frame is slightly stiffer ($s_k\approx1.06$–1.09), as expected at its small amplitude. The 2003 and 2005 records give the same decision (no-damper classes MS03_LOSS and MS05_LOSS log units below the best, MS03_LOSSNS and MS05_LOSSNS in NS), with a frame stiffer than the 2011-03-09 reference ($s_k$ = MS03_SK and MS05_SK). For both post-earthquake records the pattern is the opposite. "Damper loss only" (C1) is rejected by more than 1200 log units and "frame softening only" (C2) by 146–216 units. The best classes combine lost or nearly lost first-story dampers with a frame softened by about 20% (C6 for 2011-03-24 and C5 for 2011-04-07, with the other classes C3–C6 within 0.5–11 log units), and a free efficiency lies between 0.04 and 0.47 (Figure 12b), consistent with the sensor evidence.

Table 6. Model-class selection: relative log-evidence (0 = best) and key parameters.

TABLE_CLASSES

![Figure 12. Model-class selection: (a) relative log-evidence; (b) damper efficiency; (c) stiffness factors.](figures/fig_v3_model_classes.png){width=6.5in}

The stiffness change is distributed over the height of the building (Figure 12c). Both the lower stories ($s_L$ = 0.81–0.83) and the upper stories ($s_U$ = 0.77–0.80) soften after the mainshock, and the independent upper substructure, unaffected by the first-story dampers and the soil, gives stiffness factors of 1.11 and 1.04 in the control records and 0.81 and 0.78 after the mainshock. Degradation of the upper dampers, which reach their stroke end in the reconstruction, does not explain this: a free efficiency factor on all upper dampers is 1.27–1.30 after the mainshock and 1.20–1.46 before it, and even if all upper dampers were lost after the earthquake the post-to-pre stiffness ratios would rise only from 0.73–0.82 to 0.78–0.90.

The rejection of the single-cause classes is robust to the error model and the priors (Figure 13). Across all variants of Section 3.6, C1 is rejected by log Bayes factors of SENS_C1 and C2 by SENS_C2, the best class always combines lost dampers with a softening of about 20%, and the stiffness factors vary by less than 0.03. With $N_{\mathrm{eff}}$ halved for correlated residuals, C1 and C2 are still rejected by more than 600 and 70 log units. The first-story damper efficiency is confounded with the frame damping (Figure 14; posterior correlation −0.92 to −0.94 in EW, weaker in NS). With the frame damping bounded below, the efficiency is EW_ETA_FLOOR in EW and at most NS_ETA_FLOOR in NS, where the class without first-story dampers is then preferred, consistent with the destruction of all eight first-story dampers [@r8]. The 2012-12-07 record, taken after these dampers were removed, tests this blindly. Without the bound, efficiencies of MS12_EW_ETA (EW) and MS12_NS_ETA (NS) are preferred, with frame damping of only MS12_EW_Z% and MS12_NS_Z%; with it, the NS record selects the class without first-story dampers, and in EW a free factor on the refurbished third- and fourth-story dampers gains D12_LNB log units and leaves $\eta$ = D12_ETA. Efficiencies up to about a quarter thus arise without any device.

![Figure 13. Sensitivity of the class selection: (a) log Bayes factors against C1 and C2; (b) $\eta$ and $s_U$ of class C5.](figures/fig_v4_sensitivity.png){width=6.5in}

![Figure 14. Joint posterior of $\eta$ and $\zeta_f$ after the mainshock: (a, b) EW; (c, d) NS.](figures/fig_review_eta_zeta.png){width=6.5in}

## 4.5 Amplitude dependence, frequency drop and north–south direction

The hierarchical model (Figure 15) separates amplitude dependence from permanent change. The effective stiffness decreases with response amplitude, with a slope $b$ of HIER_B% per unit increase of $\ln A_w$ (95% interval HIER_B_LO% to HIER_B_HI%), and after the mainshock the whole relation is shifted downward: the post-to-pre stiffness ratio at equal amplitude is HIER_RATIO (95% interval HIER_Q025–HIER_Q975), with small event effects ($\tau$ = HIER_TAU; HIER_U03% in 2003 to HIER_U09% in the foreshock); at equal amplitude the EW frequency was LT_F03 Hz in 2003 and LT_F05 Hz in 2005 [@r10]. The ratio is RH_WIN with non-overlapping windows of 10–30 s and RH_LOO when any one earthquake is left out (upper bounds at most RH_LOO_POST_UB).

![Figure 15. Hierarchical stiffness model: (a) window estimates and fitted relations; (b) post-to-pre stiffness ratio.](figures/fig_v3_hierarchical.png){width=6.5in}

The within-record tracker supports the assumption of constant parameters. On synthetic records (Figure 16) it recovers step changes of the stiffness and of the damper efficiency within 0.01–0.02, whereas a tracker restricted to the stiffness misreads a damper loss as a spurious stiffness reduction. Applied to the EW records (Figure 17), the effective stiffness decreases during strong shaking and partly recovers afterwards. It is about TRK_PRE_STRONG in the strong motion of the foreshock and TRK_POST_STRONG after the mainshock, also in the low-amplitude tails, so the shift is permanent. The first-story damper efficiency rises to about one at the peak of the foreshock (median TRK_ETA_0309) and stays at TRK_ETA_POST after the mainshock.

![Figure 16. Synthetic test of the tracker: stiffness factor (top) and damper efficiency (bottom).](figures/fig_v4_tracking_synthetic.png){width=6.5in}

![Figure 17. Within-record tracking (EW) with ±2σ bands and response envelope.](figures/fig_v4_tracking_EW.png){width=5.2in}

These results account for the frequency drop of Figure 3. Removing the first-story dampers from the 2010 model lowers the first frequency only from 0.871 to 0.856 Hz (1.8%), and removing all dampers to 0.845 Hz (3.0%), consistent with Qiu [@qiu] and below the 7% of forced-vibration tests at very small amplitude [@r44]. A post-to-pre stiffness ratio of HIER_RATIO (HIER_Q025–HIER_Q975) lowers the frequency by HIER_FD% (HIER_FD_LO–HIER_FD_HI%), and the larger response of the 2011-03-24 record lowers it by about HIER_AMPF% more through the amplitude law. Together these effects give about HIER_FT% (HIER_FT_LO–HIER_FT_HI%), consistent with the observed 15%. The damper loss thus explains about one eighth of the drop, and the distributed stiffness reduction most of it.

The records of the repair period confirm this (Figure 3c). Without first-story devices (2012-12-07) the EW frequency was LT_F12 Hz, as the 2011 aftershocks predict (LT_F12P Hz), and with the bearings LT_F13 Hz (2013-08-04). At an eighth-floor peak of 30 cm/s², the EW fundamental frequency was LT_FPRE Hz before the mainshock, LT_FAFT Hz in the 2011 aftershocks and LT_FREP Hz in the LT_N records of 2013–2017, still LT_DEF% below its pre-earthquake value (probability LT_PDEF); the repair recovered only LT_REC% of the drop (90% interval LT_REC_LO–LT_REC_HI%). Removing all dampers lowers the frequency by only 3.0%, and devices of positive stiffness such as the bearings can only raise it, so this deficit cannot come from the devices. In the NS direction it is not significant (LT_DEFNS%).

The NS direction, analysed independently with its own sensors and dampers, reproduces these findings. Its fundamental frequency dropped from NS_F2010 Hz (2010) to NS_F0324 Hz (2011-03-24), damper loss alone is rejected by more than NS_C1 log units and frame softening alone by NS_C2, the upper substructure softened from NS_SU_PRE to NS_SU_POST, and the post-to-pre stiffness ratio at equal amplitude is NS_RATIO (95% interval NS_Q025–NS_Q975). The NS tracker (Figure 18) gives stiffness factors of 1.04 and 0.96 in the strong motion before the mainshock and 0.83 and 0.80 after it, and a first-story damper efficiency of zero within the model error after the mainshock; before it, the NS efficiency settles at a non-physical 2.2–2.7, consistent with the lost motion of the measured NS damper during the foreshock (Section 4.1).

![Figure 18. Within-record tracking (NS) with ±2σ bands and response envelope.](figures/fig_v4_tracking_NS.png){width=5.2in}

## 4.6 Predictive validation

Figure 19a summarizes the blind cross-event predictions. The post-earthquake model identified on 2011-03-24 predicts the 4.6 times larger response of 2011-04-07 with a mean NRMSE of VAL_POST_UP, practically equal to that of a fit to the record itself (VAL_POST_UP_SELF), and the reverse prediction gives VAL_POST_DN (fitted: VAL_POST_DN_SELF). Extrapolating the pre-earthquake model from 2010 to the foreshock gives VAL_PRE_UP (fitted: VAL_PRE_UP_SELF), because the 2010 damper law cannot anticipate the amplitude dependence of the first-story damper. The wrong-hypothesis controls give VAL_WRONG, and each channel left out of the identification of 2011-04-07 is predicted as well as when it is used (Figure 19c).

![Figure 19. Validation: (a) blind cross-event predictions; (b) coverage of 90% intervals; (c) leave-one-sensor-out test.](figures/fig_v4_validation.png){width=6.5in}

Figure 19b and Table 7 compare the blind predictive intervals for the CALB_NPAIR valid source–target pairs of both directions. The conventional intervals cover on average only CALB_COV_CUR of the measured response (lowest pair CALB_COVMIN_CUR), and recalibrating them on the source record does not help (CALB_COV_CURCAL). With the embedded stiffness variability, the coverage is CALB_COV_PROP (lowest pair CALB_COVMIN_PROP): the intervals are about twice as wide, but the interval score falls by CALB_IS_RED% and the error of the predictive median by CALB_NR_RED%. For the wrong-hypothesis controls the coverage remains CALB_WR_COV and the interval score is CALB_WR_RAT times that of the valid pairs, so an incorrect model class is still exposed. The pairs between 2003 and 2011-03-09 are the most difficult (EW NRMSE V03_NR; fit V03_SELF), because the frame was about 10% stiffer in 2003; their coverage rises from V03_COV0 to V03_COV, short of the nominal level. Most of the improvement comes from the variability between events (EW coverage RC_COV_A2 with the event effect alone).

Table 7. Calibration of blind cross-event predictions (EW and NS).

TABLE_CALIB

# 5. Discussion

The results confirm the stroke-insufficiency explanation of Xie et al. [@r8] and agree with studies showing that end-stroke impact makes damper failure brittle [@scozzese2021;@miyamoto2010]; the rupture time agrees with the earlier estimates of about 85–90 s [@r7;@r8]. They differ from the earlier analyses in three respects: the foreshock had already driven the dampers into their cushion zone, the upper-story dampers survived only because their capacity was high relative to that of the first-story dampers, and the lost dampers explain only 1.8 of the 15 percentage points of the frequency drop attributed to them [@r7;@r8;@r10]. As in [@r12;@r44], a spring in series with the dashpot is needed.

The frame stiffness changes at two time scales: it drops with amplitude within each record, and across the mainshock the whole relation shifted downward by about 20% in both directions and in the upper stories, which damage localized at the first-story damper bays would not produce. A plausible but unverified explanation is damage to nonstructural components and connections, for which the reconstructed drifts of 1.2–2.1% are large enough. Replacing the first-story dampers therefore restores a first-story device but not the stiffness lost elsewhere, as the records after the repair confirm.

Without damper sensors, model-class selection alone must separate device loss from stiffness change, and the hierarchical model needs several records per state. The planar shear model omits torsion and the brace–damper connection, the damper law is calibrated at about a third of the reconstructed demand, the frame is assumed linear during the mainshock, and the contact and rupture rules are constrained only by the damage pattern. Tests of the contact stiffness and abutment capacity of the devices, a three-dimensional nonlinear frame model, more records with working damper channels and inspection of the nonstructural components would remove these limitations.

# 6. Conclusions

A staged Bayesian forensic assessment of an eight-story steel building whose oil dampers failed during the 2011 Great East Japan Earthquake shows that the first-story dampers were stroke-limited. They entered their cushion zone during the foreshock, the reconstructed mainshock piston-travel demand had a median of I4_XP1_MED mm against an allowable 24 mm, and, conditioned on the observed damage, they ruptured about 87 s into the record after repeated stroke-end contact, for every damper law and frame assumption examined. The device sensors show that they were disconnected after the mainshock, the measured forces confirm the design damper model, and the damping of the EW dampers was unchanged between the year of completion and the foreshock.

The post-earthquake records require the loss of the first-story dampers together with a reduction of about 20% in effective stiffness at equal amplitude (post-to-pre ratios HIER_RATIO east–west and NS_RATIO north–south), which also appears in an upper substructure unaffected by the first-story dampers and the soil. The lost dampers explain about one eighth of the 15% frequency drop, contrary to earlier interpretations, and after the first-story dampers were replaced by rubber bearings the frequency remained LT_DEF% below its pre-earthquake value until 2017.

Conventional predictive intervals from a single-record posterior cover only CALB_COV_CUR of the response of another record; propagating the stiffness variability between events raises this to CALB_COV_PROP and still exposes an incorrect model class.

For passively controlled buildings, damper stroke should be verified against long-duration ground motions with an explicit margin, damper health should be monitored through the kinematic consistency of device sensors rather than frequency changes, and models updated after an event should be checked by blind predictions of other records.
