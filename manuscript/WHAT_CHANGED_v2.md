# Manuscript v2: re-analysis and rewrite

`Main_Document_v2.docx` is built from `part1.md`, `part2.md` and `part3.md` by `python build.py` (pandoc). All tables are generated from `analysis/results/results.json`, and all result figures come from `analysis/figures/`. To regenerate everything, run `cd analysis && python run_all.py`, then `cd ../manuscript && python build.py`.

## Why the results changed

The original MATLAB code had errors that affect the published numbers (details in `analysis/README.md`):

- The upper-substructure interface force was applied to the wrong DOF.
- The dampers were missing from the identification model.
- The model used 1 damper per story instead of 4.
- The AEKF did not converge: its parameters stayed near the initial guesses.
- The first-story damper channel has a sign error.
- The paper's masses and Table 3 do not match the code.
- The post-earthquake KF-RLS stage was never implemented.

## New analyses (not in v1)

1. **Six-event dataset (2005–2015).** Includes the equal-amplitude pair 2010-06-13 / 2011-03-24 (31 vs 30 gal).
2. **Sensor-level forensics.** After 3/11 the 1F damper has a 19.5 mm residual deformation, a dead force channel, and its deformation is uncorrelated with story motion (r = 0.01–0.22, vs 0.94–0.99 before).
3. **Direct damper identification for every event.** The 8F damper was unchanged after the mainshock.
4. **Explicit-damper baseline model** identified by output error with covariance. It is cross-checked by a re-coded AEKF (agreement 1–11%) and verified on synthetic data.
5. **Mainshock reconstruction with uncertainty.** 1F damper demand is 69 mm (5–95%: 68–82 mm) against a 24 mm capacity, so P(exceed) = 1. The force exceeds 200 kN with P = 0.65. A progressive-rupture model places rupture at t = 42 s, which means the failure was stroke-governed.
6. **Post-event hypothesis test**, validated on 3/9 (η = 1.10). Post-event records require both η ≈ 0–0.18 and an effective stiffness reduced by 20–23%.

## Conclusions that changed

- **Frequency drop.** v1 attributed the frequency drop to damper loss. The model shows that losing the 1F dampers explains only about 1/8 of the 15% equal-amplitude drop. The rest is a 20–23% loss of effective stiffness, most likely nonstructural or connection damage. *Please check this against any inspection notes on partitions, cladding or connections.*
- **Upper-story stroke demand.** v1 said the upper-story displacements "slightly exceed" the stroke. The corrected model gives 1.0–5.8× the 13 mm stroke in stories 3F–7F. This is now discussed as cushion engagement and seal damage, which matches the oil leakage observed at 3F–4F.

## For the authors to check or complete

- **Damper count.** 4 dampers per story in EW was inferred from Fig. 2 and `mass.xlsx` (8 per story in total). Please confirm.
- **Mainshock record.** Please confirm that `records/110311-1FEW.txt` is the building's 1F record (PGA 354 gal, matching v1).
- **2015 record.** Please confirm whether the 1F dampers were replaced before 2015, as the new channel offsets suggest.
- **Declarations.** The data availability statement, competing-interest statement and CRediT entries are placeholders.
- **References.** Ref. "Du Y … STUKF 2017" is still incomplete. Refs [45]/[46] of v1 (KF-RLS) are no longer cited because that stage was replaced.
- **Removed figure.** Fig. 3 of v1 (transfer functions 1F/4F/8F) has been replaced by the new Fig. 13.
