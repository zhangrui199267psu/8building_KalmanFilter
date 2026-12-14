# What changed in v6 (Engineering Structures, forensic case study)

v5 is kept in `v5_backup/` and v4 in `v4_backup/`. The content is complete: all results, 21 figures, 10 tables and Appendices A–I are the same as in v5.

- The paper is now positioned as a forensic case study, not as a general framework:
  - the Abstract and the Introduction contribution paragraphs present findings and engineering lessons;
  - the Section 3 title is now "Forensic evaluation approach";
  - Section 3.1 and the Table 3 caption no longer claim generality.
- The Abstract ends with the two practical lessons on stroke margins and on frequency change versus damper failure.
- Keywords: "Forensic engineering" and "Structural health monitoring" replace "Substructure identification" and "Predictive calibration".
- Discussion: a new paragraph says which parts of the approach transfer to other buildings and which data they need, and states the two findings of widest relevance.
- Conclusions: the general-framework sentence is removed. There are now four practices, adding the propagation of stiffness variability between events when predicting.
- The cover letter is rewritten for Engineering Structures as a Research Paper; the MSSP-specific subject area and long-article justification are removed.
- Highlights 1–2 are reworded for the case study.
- Data availability now refers to the journal's research data policy instead of "Option C".
- Build: `python build.py` writes Main_Document_v6.docx, and `export_submission.py` exports v6.
