# Re-implementation of the 8-story oil-damper building analysis

This folder is a clean Python re-implementation of the MATLAB analysis in `Main program.zip`, `Sub_program.zip` and `KalmanFilter.zip`. It regenerates every number and figure in the revised manuscript (`manuscript/`) directly from the raw records in `Data_Building10.zip` and `records.zip`.

```bash
pip install numpy scipy matplotlib pytest
```

```bash
cd analysis && python -m pytest -q tests
```

```bash
cd analysis && python run_all.py
```

The test suite takes about 10 s. The full run takes about 5 min on 4 cores and writes `results/` and `figures/`.

| Module | Content |
|---|---|
| `bldg/io.py` | Raw data loading from the zip archives, channel map, sign conventions, filtering |
| `bldg/model.py` | 7-DOF shear model with **explicit** oil dampers (4 devices/story in EW), exact ZOH simulation, progressive damper-rupture simulation |
| `bldg/ident.py` | Kelvin and Maxwell damper fits, output-error (prediction-error) identification with parameter covariance, re-coded adaptive EKF |
| `bldg/modal.py` | Transfer functions and peak picking |
| `bldg/forward.py` | Mainshock reconstruction, Monte-Carlo uncertainty propagation, capacity checks |
| `bldg/post.py` | Augmented (unknown-input) Kalman filter, kept for reference. It is ill-posed with this sensor layout; see the paper. |
| `tests/` | Synthetic-data verification: parameter recovery, damper-loss detection, analytic SDOF checks |

## Problems found in the original MATLAB code (all fixed here)

1. **Interface force applied to the wrong DOF.** `B10_CK16_a2_a6_f7_AEKF.m` adds the upper-substructure force `f76` to `P16(4,:)` (DOF 4) instead of DOF 6.
2. **Dampers missing from the identification model.** The AEKF model contains no dampers. The identified story `c`, `k` therefore absorb the damper contribution, and the "additional damping forces" were later computed as `Cd*v + Kd*u` with the pre-event damper constants. This is why the post-earthquake "identified" 1F damper force (185 kN on 2011-04-07) had the same force/displacement ratio as before the earthquake: it could not reveal damper loss by construction.
3. **Stage 3 (post-event KF-RLS with fixed frame) does not exist in the code.** The 2011-04-07 results were obtained by re-running the free AEKF.
4. **One damper per story.** The building has 4 oil dampers per story in the EW direction (Fig. 2, and `mass.xlsx` lists 8 per story in total).
5. **Non-converged AEKF.** The fading factor was clipped at λ ≤ 1.0001, so the filter behaved as a plain EKF. The saved parameters stay within ±25% of the initial guesses (c = 1e6, k = 1e8), and one 0407 damping coefficient is negative. The paper's Table 3 values match neither these saved results nor the masses used in the code.
6. **Masses.** The paper listed 280–300 t/floor. The code and `mass.xlsx` use 158–233 t.
7. **Sign of the 1F damper displacement channel.** CH14 is opposite to the story drift (correlation −0.99 with the double-integrated 4F displacement). This is now handled explicitly.
8. **2015 record.** It is decimated (dt = 0.01 s), but it was treated as 200 Hz.
9. **Modal check.** It used `eig(diag(k), diag(m))` instead of the assembled stiffness matrix.

## Bayesian extensions (v3)

| Script | Output |
|---|---|
| `item3.py` | damper-law evidence → `results/item3_damperlaw.json` |
| `items15.py` | TMCMC model-class selection and upper substructure → `results/item15_modelsel.json` |
| `item2.py` | windowed stiffness and hierarchical model → `results/item2_hier.json` |
| `item4.py` | Bayesian baseline, posterior-predictive mainshock with contact and rupture, fragility → `results/item4_mainshock.json` |
| `figures_v3.py` | `figures/fig_v3_*.png` |

New modules: `bldg/bayes.py` (TMCMC, autocorrelation), `bldg/batch.py` (vectorised linear and nonlinear simulators), `bldg/damperlaw.py`, `bldg/modelsel.py`, `bldg/hier.py`, `bldg/mainshock_bayes.py`. Tests: `tests/test_bayes.py`.

## Validation and depth extensions (v4)

| Script | Output |
|---|---|
| `item6_tracking.py [EW\|NS]` | joint EKF + RTS smoother tracking of stiffness and damper efficiency, synthetic validation → `results/item6_tracking_*.json` |
| `item7_validation.py` | blind cross-event and amplitude-extrapolation prediction, interval calibration, leave-one-sensor-out → `results/item7_validation.json` |
| `item8_sensitivity.py` | model-class selection under 6 error-model and prior variants → `results/item8_sensitivity.json` |
| `item9_ns.py`, then `items15.py NS`, `item2.py NS`, `item6_tracking.py NS` | full NS-direction analysis → `results/*_NS.json`, `results/item9_ns.json` |
| `item10_dampfloor.py` | damper-efficiency vs frame-damping identifiability check → `results/item10_dampfloor.json` |
| `item4.py 4000` | mainshock reconstruction with 4000 samples, reusing the baseline posterior → `results/item4_*` |

New module: `bldg/tracking.py`. `figures_v3.py` also draws `figures/fig_v4_*.png`.

## Tracking-filter tests and calibrated blind prediction (v5)

| Script | Output |
|---|---|
| `item11_aekf_tracking.py` | strong-tracking AEKF vs EKF + RTS, synthetic → `results/item11_aekf.json`, `results/item11_summary.md` |
| `item12_glr.py [EW\|NS]` | GLR-gated adaptive filter–smoother vs EKF and AEKF, synthetic and leave-one-channel-out on the records → `results/item12_glr_*.json`, `results/item12_summary.md` |
| `item13_calibrated.py [v1\|v2]` (env `DIR=NS`) | blind cross-event prediction with embedded hierarchical stiffness variability (M0–M4) → `results/item13_calibrated_*.json`, `results/item13_summary.md` |
| `item13_hier_status.py` | hierarchical model with state-specific amplitude slopes → `results/item13_hier_status.json` |

New module: `bldg/discrepancy.py` (time-varying simulation, interval construction and scores). `bldg/tracking.py` gained the strong-tracking option, the GLR detection pass (`detect_and_smooth`), AR(1) discrepancy states and channel selection; `bldg/hier.py` gained `hierarchical_status`.

## Additional records: 2003 and 2011–2017 (v6)

`Data_Building10_add.zip` holds records that were not in `Data_Building10.zip`:

| File | Content |
|---|---|
| `030526.csv` | 2003-05-26, full 16 channels, 200 Hz, 300 s (third pre-earthquake record with damper channels) |
| `110725.csv`, `110731.csv` | 2011-07-25 and 2011-07-31 aftershocks, 16-ch system decimated to 100 Hz; 1F damper channels flat, 8F damper channels working |
| `140206.csv` … `141120.csv` | 2014 records, 16-ch system at 100 Hz; accelerations only (damper channels not functional) |
| `161112/` … `170228/` | 2016-11 to 2017-02, new 12-ch system (1F/3F/6F/8F × NS/EW/UD, 100 Hz), one ASCII file per channel |

`bldg/io.py` adds 2003-05-26 to `EVENTS` (status "pre") and reads the long-term records with `load_accel(name)` (`LONGTERM`). In 2003 all four damper deformation channels had static offsets of 6–10 mm (earlier transducer zero); only the dynamic parts are used.

| Script | Output |
|---|---|
| `item14_ageing.py`, `item14b_energy.py` | damper ageing 2003 vs 2010 vs 2011-03-09 (Kelvin/SLS fits, matched-amplitude windows, shared-vs-separate evidence, blind 2003 → 2011-03-09 force prediction, energy and phase, lost-motion gap fits) → `results/item14_ageing.json` |
| `item16_longterm.py` | first-mode frequency of all records 2003–2017 (EW, NS) at 0.024 Hz and 0.049 Hz resolution, power-law fits per group (pre, 2011 aftershocks, after repair) → `results/item16_longterm.json` |
| `item17_2003.py [EW\|NS]` | Stage 3 model classes and upper substructure for 2003, merged into `results/item15_modelsel[_NS].json` |

`item2.py`, `review_hier.py`, `item7_validation.py` and `item13_calibrated.py` include the 2003 record (hierarchical model windows; blind pairs 2003 ↔ 2011-03-09, 2003 → 2010-06-13, and the control 2003 → 2011-04-07). `item13_calibrated.py` takes `SEED_OFFSET=10` for the seed repetition (`seedB`).

`item14_figure.py` draws the ageing and lost-motion figure (manuscript Figure 7, both versions) from the records and `results/item14_ageing.json`: (a) EW first-story loops of 2003-05-26 and 2011-03-09; (b) NS first-story loops of the foreshock before and from 15 s; (c) NS damping coefficient in 5-s windows against window peak deformation.
