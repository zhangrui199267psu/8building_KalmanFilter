# Manuscript v3: Bayesian extensions (literature-review roadmap, items 1–5)

`Main_Document_v3.docx` builds on v2. `python manuscript/build.py` regenerates it from `part1.md`, `part2.md` and `part3.md`. Every number in it is generated from `analysis/results/`.

## New analyses (scripts in `analysis/`)

| Item | Script | What it adds |
|---|---|---|
| 3 Damper-law selection | `item3.py`, `bldg/damperlaw.py` | Six laws (Kelvin, power-law, Maxwell, Maxwell-power, SLS, Maxwell+gap) compared by log-evidence. SLS (Maxwell + parallel spring) wins for both dampers. The 1F amplitude dependence is real: no single law fits 2010 and 3/9, power law included. The 8F damper changed after 3/11 but stayed dissipative. |
| 1 Model-class selection | `items15.py`, `bldg/modelsel.py`, `bldg/bayes.py` | TMCMC evidence for 7 classes per record. N_eff is calibrated from the residual autocorrelation. "Damper loss only" is rejected by more than 1200 log units, and "frame softening only" by 146–216. Both pre-event controls correctly keep the dampers. |
| 5 Substructure | `items15.py` (`UpperProblem`) | Stories 3–8 are driven by the measured 4F motion. They show the same 20% stiffness loss (s_U = 0.81 and 0.78 after, 1.11 and 1.04 before), which rules out 1F damage or SSI as the sole cause. |
| 2 Hierarchical amplitude model | `item2.py`, `bldg/hier.py` | 18 windows (variable projection) and an event-random-effect model. Post/pre stiffness ratio at equal amplitude = 0.80 (95% 0.72–0.86). |
| 4 Posterior-predictive mainshock | `item4.py`, `bldg/mainshock_bayes.py`, `bldg/batch.py` | TMCMC baseline with SLS dampers. Nonlinear RK4 simulation with stroke-end contact and rupture, conditioned on the observed damage. 1F piston travel median 55 mm (37–66) vs 24 mm. First contact at 42 s. Rupture at 87 s (86–87), matching the 85–90 s of the earlier papers. Capacity posteriors: 1F ≈ 1.0–1.6× rated; upper ≈ 2.2–3.9× rated. Fragility: 1F stroke end at 50% probability ≈ 148 cm/s² (43% of the mainshock). |

Figures: `analysis/figures/fig_v3_*.png`. Results: `analysis/results/item*.json`.

Tests: `python -m pytest -q tests` runs 12 tests. They cover TMCMC evidence on an analytic case, the autocorrelation time, the batch simulator against the single-model simulator, the nonlinear Maxwell simulator against an exact solution, and rupture.

To reproduce everything (about 1 h on 4 cores):

```bash
cd analysis && python run_all.py && python item3.py && python items15.py && python item2.py && python item4.py && python figures_v3.py
```

## Manuscript changes

- **Abstract, keywords, introduction:** rewritten around prior work on this building and the three open questions.
- **Metadata:** reconciled from the design report:
  - damper type: turbulent orifice, viscoelastic seal, displacement limiter, no relief valve;
  - 300 vs 200 kN design force;
  - 3F vs 3F–4F leakage;
  - 280 vs 259 gal;
  - retrofit timeline, so the 2015 record is used only descriptively.
- **Methods:** damper-law selection, the TMCMC likelihood (Eq. 4), the contact/rupture model (Eq. 5), model classes C0–C6, the upper substructure, the hierarchical model (Eq. 6), and Appendix B (TMCMC).
- **Results:** new Tables 5, 7 and 8 and Figures 8 and 11–14. The v2 grid hypothesis test and cost maps were replaced by the Bayesian analyses.
- **Discussion:** compares with prior studies (agreement on demand; disagreement on the cause of the frequency drop, supported by Qiu's FE result), retrofit implications, and expanded limitations.
- **References:** 11 added: Qiu thesis, Ji 2011, Ching & Chen 2007, Muto & Beck 2008, Behmanesh 2015, Song 2019, Simoen 2013, Koh 1991, Akcelyan 2018, Miyamoto 2010, Scozzese 2021.

## Still for the authors

- Read in full the 2023 SCHM, MSSP and JBE papers by Tong et al. before submission. Any overlap with the posterior-predictive or post-event analyses must be cited explicitly.
- Confirm the bibliographic details of the new references. They were not checked against the publisher pages; DOIs are not printed.
- Add the device test data if available: contact stiffness and abutment capacity. These are currently wide priors constrained only by the observed damage.
- Complete the declarations and the CRediT statement.
