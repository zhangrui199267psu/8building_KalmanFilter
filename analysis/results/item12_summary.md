# Item 12: proposed GLR-gated adaptive Kalman filter-smoother and model-discrepancy variants

## Synthetic (EW, 2011-04-07 input, 3 seeds; smoothed RMSE eta | s_k)
| scenario | EKF+RTS (ML q) | GLR filter-smoother |
|---|---|---|
| damper rupture | 0.068 / 0.026 | 0.062 / 0.006 |
| stiffness drop | 0.026 / 0.024 | 0.009 / 0.006 |
| rupture + drop | 0.057 / 0.026 | 0.043 / 0.007 |
| reversible softening | 0.009 / 0.008 | 0.015 / 0.005 |
| constant | 0.001 / 0.001 | 0.005 / 0.003 (0 false alarms) |
GLR eta intervals are over-confident (coverage 0.37-0.84). Strong-tracking AEKF smoother diverges.

## Measured records, leave-one-channel-out prediction (NRMSE of the withheld channel)
EW and NS: EKF+RTS best on every record (EW 0.06-0.28, NS 0.12-0.29). GLR: 11-55 detections per record and
much worse predictions; AEKF diverges on several records. The likelihood-tuned EKF always selects the
largest q, i.e. the parameters absorb model-form error.

## Variants tested on measured records (2011-03-09, 2011-04-07; a8 withheld)
- amplitude-informed stiffness ln s_k = c + b ln A(t): withheld NRMSE unchanged (0.063 vs 0.062; 0.121 vs 0.122).
- AR(1) model-discrepancy states per channel: worse (0.073-0.091 vs 0.062; 0.145-0.193 vs 0.122);
  GLR on top still gives 100+ detections.

## Conclusion
Within-record tracking on the measured records is limited by model-form error of the 7-DOF shear model, not by
the filter. No filter variant improved the prediction of an unseen channel. The GLR method is advantageous only
when the model is adequate (synthetic data). Tracked eta within a record is poorly identified on real data
(5-95% range up to 2-4 on 2011-04-07), which should be stated as a caveat for Section 4.8.
