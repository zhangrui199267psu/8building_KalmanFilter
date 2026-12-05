# What changed in v5 (focus restructuring)

v4 is kept unchanged in `v4_backup/`.

The paper is now organized around three questions. Q1: what happened to the first-story dampers in the unrecorded mainshock (Stages 0–2). Q2: why the frequency dropped (Stage 3: model-class selection, substructure, hierarchical model). Q3: can the answers be trusted (validation, with the hierarchical model used to calibrate blind predictions).

- Abstract, Introduction (gap paragraph and contribution paragraphs) and Section 3.1 are rewritten around Q1–Q3. Keyword "Kalman filter" is replaced by "Predictive calibration". Table 3 no longer lists the AEKF or the EKF–RTS tracking.
- Section 3.4: the AEKF paragraph is reduced to one sentence (consistency check). The AEKF column stays in Table 6.
- Section 3.6: the tracking paragraph and Eq. (7) are reduced to one sentence. The unknown-input AKF paragraph is deleted.
- The old Section 4.7 (within-record tracking) is reduced to one paragraph at the end of Section 4.5 that supports the hierarchical result. The NS tracker sentence moved there from Section 4.9.
- Old Section 4.8 is split into 4.7 "Blind prediction and calibration" (cross-event, leave-one-sensor-out, calibration, state-specific slopes) and 4.8 "Robustness" (sensitivity, damping bound).
- Renumbering: Figures 19, 20, 21 become 17, 18, 19. The calibration table is now Table 9 and the robustness table Table 10. Appendices C (AEKF) and G (EKF–RTS) are removed; D, E, F, H, I become C, D, E, F, G.
- Discussion and Conclusions no longer refer to Kalman tracking.
- New `Supplementary_Material.md/.docx` holds S1 (AEKF formulation), S2 (EKF–RTS formulation, synthetic validation with Figure S1, record tracking with Figure S2, and the AEKF/GLR/discrepancy and unknown-input filter tests).
- Build: `python build.py` writes Main_Document_v5.docx and `python build.py supp` writes Supplementary_Material.docx. The cover letter is updated (three questions, Appendices A–G, Supplementary Material).

Main text: about 15,450 → 14,540 words (docx plain text including references). It is now 35 pages in the LibreOffice render.
