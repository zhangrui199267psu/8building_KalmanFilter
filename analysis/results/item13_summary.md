# Item 13: calibrated blind cross-event prediction (proposed: hierarchical embedded-variability prediction)

Blind source -> target predictions (no target response used; hierarchical model refitted without the target;
all error scales calibrated on the source record). EW and NS, 8 same-hypothesis pairs, 4 wrong-hypothesis controls.
Scores: empirical coverage of 90 % intervals, mean width / RMS, interval score / RMS (Gneiting & Raftery 2007),
NRMSE of the predictive median.

| method | coverage (min) | width | interval score | median NRMSE |
|---|---|---|---|---|
| M0 current (paper) | 0.65 (0.45) | 0.77 | 3.06 | 0.46 |
| M1 current, source-calibrated | 0.67 (0.47) | 0.81 | 2.96 | 0.46 |
| M2 heteroscedastic discrepancy only | 0.74 (0.33) | 1.29 | 2.55 | 0.46 |
| **M3 embedded hierarchical variability** | **0.94 (0.86)** | 1.53 | **1.78** | **0.36** |
| M4 M3 + heteroscedastic discrepancy | 0.92 (0.82) | 1.72 | 1.85 | 0.37 |

Wrong-hypothesis controls (pre-earthquake model -> post-earthquake record): M3 coverage 0.60, interval score 6.87
(vs 0.94 / 1.78 for valid pairs), so model invalidity remains detectable.

Hierarchical model with status-specific amplitude slopes (all windows): b_pre = -0.043 (stiffness decreases with
amplitude before the earthquake), b_post = +0.002 (no amplitude dependence after it). The log-linear law is not
extrapolated beyond the calibrated amplitude range. A pooled slope without range limits (v1) helped the
pre-earthquake pairs but degraded the post-earthquake pairs (median NRMSE 0.28 -> 0.44-0.68).

Conclusion: embedding the identified between-event and within-record stiffness variability in the posterior
predictive gives calibrated blind predictions without target-based inflation (coverage 0.67 -> 0.94; interval
score -40 %; median error -22 %). The heteroscedastic discrepancy adds no further benefit.
