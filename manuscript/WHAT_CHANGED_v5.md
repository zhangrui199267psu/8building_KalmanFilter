# What changed in v5 (one manuscript, explicit framework)

v4 is kept unchanged in `v4_backup/`. There is no Supplementary Material: all content of v4 is in the main manuscript.

The paper now presents one general Bayesian forensic framework with two clearly separated roles.

The core chain has five stages, and each one passes a posterior to the next:
- Stage 0: device state and damper law;
- Stage 1: TMCMC baseline;
- Stage 2: reconstruction of the unrecorded event, conditioned on the damage;
- Stage 3: change diagnosis by model-class selection and the hierarchical model;
- Stage 4: predictive validation by calibrated blind prediction.

The supporting checks each verify one result or assumption independently:
- output error and AEKF check the baseline;
- the equivalent-linear Monte Carlo is the reference for Stage 2;
- the upper substructure checks the localization of the change;
- EKF–RTS tracking checks that the parameters are constant within a record;
- leave-one-sensor-out tests, sensitivity analyses, the damping bound and the NS direction check robustness.

The three questions (dampers in the mainshock, cause of the frequency drop, trust) map onto Stages 0–2, Stage 3 and Stage 4.

Changes in the text:
- The framework diagram tried as a new Figure 5 was removed again; there are 21 figures as in v4. The two tracking figures are now Figures 15–16 (before the transfer functions, 17–18).
- Table 3 now has "Core method" and "Supporting checks" columns and a Stage 4 row.
- The Abstract, the Introduction contribution paragraphs, Section 3.1 and the Conclusions describe the framework as general, applicable to other instrumented buildings with supplemental dampers. The Introduction states the three new elements of the framework.
- Section titles now carry their stage:
  - 3.6 "Stage 3: change diagnosis";
  - 3.7 "Stage 4: predictive validation and robustness";
  - 4.5 "Stage 3: change diagnosis";
  - 4.6 "Stage 3 check: within-record tracking", which restores the full v4 tracking section and Figures 16–17;
  - 4.7 interpretation of the frequency reduction;
  - 4.8 "Stage 4: blind prediction and calibration";
  - 4.9 "Stage 4: robustness";
  - 4.10 the NS direction.
- The AEKF paragraph, Eq. (7) and the unknown-input filter paragraph are restored, each labelled as a supporting check or a tested alternative. Appendices A–I are as in v4.
- The calibration table is Table 9 and the robustness table Table 10.
