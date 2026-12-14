# Manuscript v4: Kalman tracking, validation, robustness, NS direction

`Main_Document_v4.docx` builds on v3. It is 34 pages, the abstract is 278 words, and it adds Figures 17–21 and Table 9.

## Added

1. **Within-record Kalman tracking** (`bldg/tracking.py`, `item6_tracking.py`). A joint state–parameter EKF with an RTS smoother tracks the stiffness factor s_k(t) and the damper efficiency η(t). The noise intensities are chosen by maximum innovation likelihood.
   - **Synthetic validation:** no drift with constant parameters, and step changes are recovered within 0.01–0.02. A stiffness-only tracker misreads damper loss as a 3% stiffness loss, so joint tracking is required.
   - **Records:** stiffness softens reversibly within each record (correlation with the response envelope −0.80 to −0.93). The permanent ~20% shift persists in the quiet tails. η rises from 0 to 1 with amplitude during the foreshock and stays ≈0 after the mainshock.
2. **Blind validation** (`item7_validation.py`).
   - The post-event model predicts a 4.6× larger record blind as well as a direct fit (NRMSE 0.28 vs 0.26).
   - Pre-event amplitude extrapolation degrades (0.62), because the 1F damper's behaviour depends on amplitude.
   - Wrong-hypothesis controls fail (1.06–1.37).
   - Predictive intervals need 1.2–2.5× error inflation for 90% coverage when the model is correct, against 7.4–7.6× when it is wrong.
   - In the leave-one-sensor-out test, held-out NRMSE equals in-sample NRMSE.
3. **Robustness** (`item8_sensitivity.py`).
   - Six error-model and prior variants were tested: N_eff/2, 2N_eff, 2BT, AR(1) and wide priors.
   - Single-cause classes are always rejected: C1 by 620–10,508 and C2 by 72–1,258 log units.
   - The stiffness factors vary by less than 0.03 across variants.
4. **Damping-floor identifiability check** (`item10_dampfloor.py`). Bounding the frame damping at its pre-event level resolves the NS trade-off between frame and damper damping: NS η ≤ 0.02, which agrees with all eight 1F dampers being destroyed.
5. **NS direction** (`item9_ns.py` + NS runs). The analysis is fully independent and reproduces the EW findings:
   - f1 0.811 → 0.691 Hz;
   - upper-substructure stiffness 0.76–0.78 after the mainshock;
   - hierarchical post/pre ratio 0.82 (0.73–0.92).
6. **Mainshock with 4000 samples.** 257 samples are consistent with the observed damage, so the statistics are stable. Rupture at 87 s (86–87). Capacity posteriors: 1F 276 kN (206–400); upper 327 kN (221–394).

## Still open / for the authors

- **Length.** At 34 pages the paper is long. Consider moving Table 9, Figure 17 and Appendix B to supplementary material, or splitting it into two papers.
- **Predictive uncertainty.** Calibration shows that model-form uncertainty is about 2–3× the residual level of the fits. The reconstruction's probability statements should be read with this in mind; a formal discrepancy model would be the next methodological step.
- **Data.** Device test data (contact stiffness, abutment capacity) and post-earthquake nonstructural inspection notes would strengthen Section 4.4 and the interpretation of the stiffness loss.
- **Earlier checklist.** The items in `WHAT_CHANGED_v3.md` still apply: read the 2023 Tong et al. papers in full, check the reference details, and complete the declarations.
