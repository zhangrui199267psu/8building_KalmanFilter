# Item 11: strong-tracking AEKF vs standard EKF for within-record tracking (synthetic, EW, 2011-04-07 input)

Truth known; 5% RMS measurement noise; channels a4, a8, u7. eta = 1F damper efficiency, rupture 1 -> 0 at 40 s within 0.5 s.

## Full run (item11_aekf_tracking.py, 5 scenarios x 3 seeds), tuning by innovation likelihood
- EKF (q selected from 1e-6..1e-3): stable in all cases. Damper rupture: filtered half-change delay 1.6-1.7 s,
  smoothed eta RMSE 0.06-0.07, 90% coverage 0.81-0.90. Stiffness drop: delay 0.3 s. Constant: no false trend.
- AEKF (q = 1e-6, lam_max selected from 1.01/1.05/1.2): likelihood selects lam_max = 1.2 in 12/15 cases; filtered
  rupture delay 0.5 s (faster), but the fading factor is active ~40% of the time even without any change, the
  filtered eta wanders to the physical bounds and the RTS smoother diverges. Likelihood-based selection of
  lam_max favours over-adaptation.

## Controlled grid, damper rupture, seed 1
| q | lam_max | filt RMSE | filt t50 (s) | smooth RMSE |
|---|---|---|---|---|
| 1e-3 | 1 (EKF) | 0.129 | 1.7 | 0.063 |
| 1e-5 | 1 (EKF) | 0.241 | 5.4 | 0.283 |
| 1e-5 | 1.002 | 0.227 | 4.8 | 0.171 |
| 1e-5 | 1.01 | 0.187 | 3.4 | 0.101 |
| 1e-6 | 1.05 | 0.132 | 1.5 | 0.082 |
Constant case: EKF q=1e-5 smooth RMSE 0.003; AEKF 0.006-0.034 (fading active 38% of samples = false alarms).

## Conclusion
For a fixed small random-walk intensity the fading factor substantially improves the reaction to an abrupt
damper loss (RMSE 0.28 -> 0.08-0.10). Once q is tuned by maximum likelihood per record, as in the paper, the
plain EKF + RTS smoother is as fast and more accurate, and the AEKF adds false alarms in quiet segments.
The AEKF therefore reduces the sensitivity to the choice of q but does not improve on a likelihood-tuned EKF.
