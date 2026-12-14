# Revision notes: Main_Document.docx

Files:
- `Main_Document_revised_tracked.docx`: every edit is a Word tracked change, with 11 margin comments for items only the authors can resolve.
- `Main_Document_revised_clean.docx`: the same edits with all changes accepted. The comments are kept.
- `Main_Document.docx`: the original, unchanged.

## Edits made (tracked)
1. **Abstract**: rewrote the ungrammatical sentence ("The case is challenging of…"), added the key numbers (1F demand ≈78 mm / 319 kN vs. capacity 24 mm / 200 kN), and softened "confirms" to "indicates".
2. **Keywords**: added "Kalman filter" and "2011 Great East Japan Earthquake".
3. **Text that contradicted the paper's own data**:
   - Sec. 4.2 said the DOF 2–6 structural parameters were identical, but Table 3 lists different values for each story. Rewritten.
   - Sec. 5.1.3 said errors were "within 10%" and "below 5%", but Table 4 gives 10.18% and 7.41%. Corrected.
   - Sec. 5.2 said upper-story displacements "slightly exceed" 13 mm, but Fig. 11(a) shows 33–60 mm. Rewritten with caveats.
   - Sec. 2.3 attached the 0.3% drift ratio to the force capacity. It now belongs to the 24 mm displacement.
4. **Overclaims softened**: "mechanically inevitable/unavoidable" became "consistent with demand exceeding capacity", "excellent stability" became "converged stably", "closely reproduce amplitude" became "reproduce phase/waveform", "confirms" became "supports". Changed in Secs. 3, 4.1, 5.1, 5.2 and 6.
5. **Quantitative results added** to Sec. 5.2 from Figs. 11–12: 77.6 mm (3.2× the limit), 319 kN (1.6×), and 11 mm / 17 kN at the top story.
6. **Limitations (5.4)**: added a point on the equivalent-linear damper model and the need for a sensitivity analysis.
7. **Redundancy removed**: a duplicated paragraph in 5.2, a duplicated sentence in 2.2, and a restatement of Table 2 in 4.1.
8. **Language and typos**: AEFK→AEKF, donate/donated→denote/denoted (×6), "is added to present"→"represent" (×3), onset→online, "and optimal"→"an optimal", main shock→mainshock, 2011GEJE, gal→cm/s², Mw 9.0–9.1, and the MDOF wording.
9. **Appendix**: removed the accidental bold on the intro paragraph. Fixed the swapped process/measurement noise wording. The KF-RLS derivation now cites [43,45,46] instead of [39]. Improved some sentences.
10. **References**: Neats→Naets [21], "Akhlaghi"→"Akhlaghi S" [37], 2715→e2715 [27].
11. **Declarations added** (highlighted placeholders): data availability, competing interests and CRediT. **The authors must confirm or complete these.**

## Open items for the authors (see comments in the document)
- **MAJOR:** Fig. 11(b) shows the 1F identified force on 0407 as ≈185 kN, with the same force/displacement ratio (~3.9 kN/mm) as before the earthquake. This does not visibly support the claimed "pronounced loss of first-story damping", which is a central claim.
- Reference [47] is cited but missing from the list, and the references are not in citation order.
- Upper-story reconstructed displacements are 2.5–4.6× the 13 mm limit, yet those dampers did not fail. This needs discussion and possibly a damper-stroke calculation from the brace geometry.
- The R/Q dimensions in Sec. 5.1.2 don't match the measurement and state sizes.
- The DOF ↔ floor mapping and the μ/u symbols are inconsistent (Eqs. 2, 7, 8).
- Eq. (A1) uses an inertance M_d, but the oil-damper model uses k_d.
- Table 3 damper values equal the LS pre-estimates. State whether they were fixed.
- Cite the source of the Table 1 capacities.
- Fig. 11(a) legend has a duplicate "Estimation-0407", and the 0311 roof acceleration of 12.3 m/s² needs a plausibility note.
- Refs [2] and [42] are incomplete.
- Not done: equations were not edited (OMML), and captions and formatting were not restyled to a specific journal template.
