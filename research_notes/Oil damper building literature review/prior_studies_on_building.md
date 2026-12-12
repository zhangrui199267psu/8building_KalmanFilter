# Prior studies on the TIT Yagiyama 8-story steel building with oil (turbulent-flow) dampers

Scope: every publication found on Building No. 10 (10号館; Administration / Environmental Information Engineering research building), Tohoku Institute of Technology, Kasumi-cho (Yagiyama) campus, 35-1 Yagiyama Kasumicho, Taihaku-ku, Sendai. Six local PDFs were read in full with pdftotext. The web check was limited: J-STAGE, Wiley, vibcon.tongji.edu.cn and ScienceDirect full texts were blocked in this session (DNS/proxy refusal). For the 2023 journal papers I could only read search-engine abstracts and snippets. Anything taken from those is marked **[abstract only]**.

Local source paths, cited below as [L1]-[L6]:
- [L1] `/home/user/8building_KalmanFilter/Study on a real 8F steel building with oil damper damaged during the 2011 gr.pdf` (15WCEE paper)
- [L2] `/home/user/8building_KalmanFilter/xue-WCEE-Damper(format revised).pdf`. This is the same 15WCEE paper in a format-revised version. Text is identical apart from "Heshen" spelling, "School" vs "College" in the Tongji affiliation, and the missing reference to the photo supplement.
- [L3] `/home/user/8building_KalmanFilter/Performance_Study_of_an_Eight-story_Steel_Building.pdf` (JAABE 2015 Part 1)
- [L4] `/home/user/8building_KalmanFilter/Performanceofapassively-controlledsteelbuildingbeforeandafterthe2011great.pdf` (IWSHM 2017)
- [L5] `/home/user/8building_KalmanFilter/硕士论文-2013-建筑与土木工程-裘亦文-日本311地震前后某耗能减振钢结构的抗震性能对比研究.pdf` (Qiu 2013 thesis)
- [L6] `/home/user/8building_KalmanFilter/05-03-15-ハイテク報告書-船木.pdf` (Abe et al. 2005 HRC report)

---

## Q1. Bibliographic inventory: what each study did and found

### Takeaway
I found 12 items that are confirmed to be about this building:
- 1 design and early-monitoring report (2005)
- 1 conference paper (15WCEE 2012)
- 1 master's thesis (2013)
- 2 companion JAABE papers (2015, 2016)
- 1 Chinese-language "lessons learned" paper (2014; details unknown)
- 1 IWSHM paper (2017)
- 3 papers by Tong et al. (2023: SCHM, MSSP, JBE)
- Japanese conference talks by Funaki (2010, 2011, 2017)

All of them come from one group: TIT (Funaki, Xue) and Tongji (Xue, Xie, Tang, Cao, Tong, Qiu). No independent group has analysed the building. Two 2026 sparse-Kalman multi-damper papers cite the Tong MSSP work but did not use this building's data, as far as I could tell.

### Cited Findings

**(1) Abe Y., Suzuya J., Funaki N., Mori K., Kawamata S. (2005), 「構造物の振動制御システムの開発」 (Development of a vibration control system for structures), Tohoku Institute of Technology High-Tech Research Center (ハイテク・リサーチ・センター) Project 3 report, dated 2005-03-15 per filename. No DOI. Japanese.** [L6]
- The building was completed in March 2003: 8 stories above ground, 1 basement level. Basement is RC; superstructure is steel with PC floor slabs. Building area 637 m²; total floor area 4,240 m². Use: university building. [L6, Table 4]
- Stories 1–2 form an atrium (吹き抜け). There are 4 dampers per story per direction (long and short sides), 56 in total. The frame is a pure moment frame, deliberately made as flexible as possible to raise damper effectiveness. Member sizes were not reduced to credit the dampers. [L6 §2.3]
- Damper type: "turbulent-flow damper sealed with viscoelastic material" (粘弾性物質でシールした乱流ダンパー), developed by Kawamata and Funaki. A pair of pistons sits in a cylinder filled with N10 oil. The piston–cylinder gap is sealed with diene polymer VE material (Showa Electric SDM-1). Resistance comes from turbulent pressure at an orifice, which is about ∝ velocity², plus VE shear of the seal. Each damper carries a displacement limiter (変位リミッター). The limiter is intended to give the frame a *hardening* restoring force at large amplitude and to prevent resonance. [L6 §2.1]
- Damper specifications [L6 Table 1]:
  - 1–2F type: movable displacement to cushion surface 16.0 mm; maximum resistance 200 kN
  - General (3F+) type: 8.0 mm; 100 kN
  - Internal inconsistency: the text says the orifices were designed for a design maximum resistance of 300 kN (1–2F) and 200 kN (general), at 10 N/mm² maximum internal pressure when the stroke gap is used up near the first-mode period.
  - Suspended damper mass: 140 kg (1–2F) and 80 kg (general).
- Damper model from 1/2-scale sinusoidal tests:
  - The VE seal is modelled with a 4-element model (Maxwell fluid in parallel with Kelvin solid). Parameters at 20 °C: kK = 100.0 N/mm, cK = 884.9 N·s/mm, kMV = 326.0 N/mm, cMV = 16.25 N·s/mm.
  - The fluid is modelled as a Maxwell fluid (seal elasticity as a spring, turbulence as a dashpot). Pipe-friction law f = 1.35 Re^-0.01, bounded between 1.15 and 1.55 Re^-0.01.
  - The tests showed a phase lag of peak pressure relative to peak velocity, attributed to seal bulging. [L6 §2.2]
- Forced-vibration tests (100 kN exciter on the roof, June 2002) and microtremor measurements, before and after the dampers were installed [L6 Table 6]:

  | Direction | Mode | Without dampers | With dampers |
  |---|---|---|---|
  | Long side | 1st | 1.025 Hz | 1.100 Hz |
  | Long side | 2nd | 3.200 Hz | 3.275 Hz |
  | Short side | 1st | 1.050 Hz | 1.125 Hz |
  | Short side | 2nd | 3.250 Hz | 3.500 Hz |

  - The forced-vibration hysteresis loops were elliptical and dominated by the VE seal. The exciter could not drive the dampers to amplitudes where turbulent pressure develops (8F damper amplitude about ±0.5 mm). [L6 §3]
- Monitoring system:
  - Rion LS-10C servo accelerometers on 1F, 4F and 8F, measuring both horizontal directions.
  - Displacement meters (NEC 9E08-D4-30 strain type) and load cells (Kyowa LUK-A-200KNSA1) on one damper per direction on 1F and 8F, so 4 dampers in total.
  - NEC DL-2300AP logger. [L6 Fig. 12]
- 2003-05-26 off-Miyagi earthquake (MJ 7.1, depth 72 km; JMA intensity 3 on campus) [L6 §4]:
  - 1F peak acceleration: short side 131.6 gal, long side 101.5 gal. 8F: 135.2 and 159.2 gal.
  - 8F/1F amplification 1.03–1.57. Building period about 1.1 s. Input dominant period about 0.2 s.
  - Damper loops showed internal-pressure (turbulent) resistance. **Maximum damper displacement 22 mm, maximum force 70 kN.**
  - Peak response was about 1/2–1/3 of five conventional campus buildings.
- Stated future work: time-history prediction for an expected large Miyagi-oki earthquake, and continued observation. [L6 §5]

**(2) Cao M., Tang H., Funaki N., Xue S. (2012), "Study on a real 8F steel building with oil damper damaged during the 2011 Great East Japan Earthquake," Proc. 15th World Conference on Earthquake Engineering (15WCEE), Lisbon, Portugal, 24–28 Sept 2012.** [L1, L2]
- The paper number and DOI were not verified. 15WCEE papers have no DOIs.
- Note: the author list has four names. Xie is not an author, and Xue is listed last with dual TIT/Tongji affiliation.
- Data and records:
  - Forced-vibration frequencies as in (1).
  - 2003-05-26 record used for model "identification" (EW).
  - 2011-03-09 foreshock and 2011-04-07 aftershock used for comparison.
  - 2011-03-11 free-field ground motion recorded about 50 m away: EW 354 gal, NS 280 gal.
- Model:
  - SAP2000 FE frame with rigid joints and bilinear elastic-plastic steel.
  - Dampers use the SAP2000 damper link, calibrated from a 2003 1.0 Hz damper test.
  - **Identification adjusted floor masses only**, with the target of matching the first natural frequency. [L1 §3]
- Findings:
  - 2011-03-09 8F/1F transfer function: peak about 4.2 at **1.13 Hz** (EW) and about 3.8 at 1.27 Hz (NS).
  - 2011-04-07: the observed peak magnification exceeds the simulated value, so "some properties of our steel building maybe changed".
  - Mainshock simulated; the aftershock period is longer "because of the absence of the dampers in 1st floor". [L1 §4]
- Damage:
  - All 8 dampers on 1F were destroyed and leaked oil.
  - **8 dampers on 3F were "undestroyed but leaked the oil out".** WCEE names only 3F; later papers say 3F and 4F.
  - Stroke limit 16 mm (1F) and 8 mm (others); cushion 8 mm (1F) and 5 mm (others).
  - Method: the 3F simulated drift-to-limit ratio is 2.6. Applied to 1F, this gives a **62 mm** destructive limit, and "the 1st floor dampers had been destroyed at about **85 s**". [L1 §4.3]
- The 1st–2nd floor atrium height is stated as **6 m** here [L1 §2.1], against 8 m in later papers.

**(3) Qiu Yiwen 裘亦文 (2013), 《日本311地震前后某耗能减振钢结构的抗震性能对比研究》 (Comparative study on seismic performance of a steel structure with oil dampers before and after the 311 Japan earthquake), Master of Engineering (professional degree) thesis, Tongji University, Sept 2013. Supervisor Xue Songtao; co-supervisor Xie Liyu. Funded by NSFC 51208377 and MOE doctoral fund 20110072120036.** [L5]
- Building data [L5 §2.1, Tables 2.1–2.4]:
  - Height 30.8 m (1F and 2F each 4 m, together forming an 8 m space; 3F and up each 3.8 m). Plan 48 m (10 bays × 4.8 m) × 9.6 m (2.1 + 5.4 + 2.1 m).
  - Exterior columns: box 450 × 40 SN490 (1–2F), tapering to 450 × 19 SN400A (7–8F). Interior columns: box 250 × 16/12 SN295.
  - Brace tubes: φ267.4 × 18 (1F) and φ216.3 × 12 (3F+), SN490.
  - 1F damper: design maximum force 200 kN, stroke 16 mm plus 8 mm cushion, so 24 mm actual. 3F+ damper: 100 kN, 8 mm plus 5 mm, so 13 mm.
- Records and peaks [L5 Table 2.5]:

  | Record | 1F accel EW / NS (mm/s²) | Measured damper displacement | Measured damper force |
  |---|---|---|---|
  | 2003-05-26 | 1014.6 / 1316.2 | 1F EW 22.0 mm, NS 12.2 mm; 8F about 2 mm | 1F EW −69.6 kN |
  | 2011-03-09 | 319.8 / 262.5 | **1F EW 17.0 mm**, NS 10.5 mm | 1F EW −63.0 kN |
  | 2011-03-11 free field | 3538.2 / 2588.0 (UD 1465.9) | none | none |
  | 2011-03-24 | 308.8 / 312.3 | 1F transducer invalid (无效) | — |
  | 2011-04-07 | 1760.4 / 2889.6 | 1F invalid; 8F 6.4 / 5.6 mm | 8F −13.9 / −24.8 kN |

- Identification:
  - Covariance-driven SSI with 1F as input and 4F/8F as outputs; Butterworth band-pass 0.1–25 Hz.
  - Before, from 2011-03-09: X 0.846 / 2.684 Hz; Y 0.819 / 2.532 Hz.
  - After, from 2011-03-24: X 0.836 / 2.423 Hz; Y 0.785 / 2.326 Hz.
  - **First-mode drop only 1.18 % (X) and 4.15 % (Y); second-mode drop 9.72 % (X) and 8.14 % (Y).** Attributed to stiffness loss from the failure of the 1F, 3F and 4F dampers. [L5 Tables 2.6–2.8]
- Damper model:
  - Kelvin, Maxwell, standard-linear-solid (SLS) and four-parameter models were fitted by least squares to measured damper force–displacement from 2003-05-26 8F-EW and 2011-04-07 8F-NS.
  - SLS fitted best (SSR 131.4 vs Kelvin 1352 for 2003). Kelvin was adopted for SAP2000 because it is simple and its energy is close to SLS.
  - Kelvin parameters [L5 Table 3.3]:

    | Damper | c (kN·s/m) | k (kN/m) |
    |---|---|---|
    | 1F NS | 304.1 | 2104.6 |
    | 1F EW | 339.1 | 1027.1 |
    | 3F+ NS | 203.9 | 2205.7 |
    | 3F+ EW | 153.5 | 1860.4 |

  - The 3F+ values come from 8F data.
- FE model: SAP2000 FNA with an elastic frame, uniform 2 % modal damping and bi-directional input. Model and identified frequencies agree within about 5 %.
- **Model frequencies [L5 Table 3.6]: no dampers 0.817 / 0.869 / 0.912 Hz; with dampers 0.830 / 0.881 / 0.929 Hz; after (1F, 3F, 4F dampers removed) 0.823 / 0.875 / 0.920 Hz.** The thesis concludes that the dampers barely change stiffness (about 1.6 %) and act through damping. Removing the dampers in the model gives a first-mode change of only about 0.8 %.
- Performance comparisons [L5 §3.3]:
  - Dampers reduce maximum interstory drift by up to 15.8 % (2003-05-26) and 17.9 % (2011-03-09), and floor acceleration by up to 26.3 %.
  - Dampers dissipate about 20 % of input energy, against about 77 % for structural damping. 1F dampers account for 58.2 % (2003) and 62.3 % (2011-03-09) of damper energy.
  - Maximum 1F damper stroke: 17.18 mm (2003-05-26) and 16.26 mm (2011-03-09). Thesis comment: "not beyond design allowable".
  - After 3/11, drift increases by up to 22.8 % (Y, 2011-03-24) and damper energy share falls from 10.5 % to 2.7 %.
- **Mainshock (3/11) elastoplastic time history with intact original dampers (Kelvin):**
  - Corner-column bases partly yield because of torsion; the rest stays elastic.
  - Dampers reduce maximum drift by up to 22.7 % (Y) and base shear by up to 12.1 % (Y).
  - Dampers dissipate 10.44 % of energy.
  - **Peak damper strokes [L5 Table 4.9]: 1F 77.46 mm; 3F 36.00; 4F 39.38; 5F 37.85; 6F 30.91; 7F 23.64; 8F 16.84 mm.**
  - 1F drift ratio about 1.0 % (X).
- Ch. 4: an "interstory-drift weight-coefficient" damper re-allocation method. It gives 55 dampers with 11 on 1F, and beats the original layout under 2011-03-09 by up to 6.7 % in drift, but not under 3/11.
- Outlook: under rare earthquakes the 1F damper stroke is very large, so another device or isolation should be used at 1F. [L5 §5]

**(4) Tang H., Xue S., Xie L. 唐和生, 薛松涛, 谢丽宇 (2014), "Lessons Learned from Damage Events of Passive Dampers During the Tohoku-oki Earthquake."** — [Semantic Scholar](https://www.semanticscholar.org/paper/Lessons-Learned-from-Damage-Events-of-Passive-the-%E5%94%90%E5%92%8C%E7%94%9F-%E8%96%9B%E6%9D%BE%E6%B6%9B/0251280a06dce000f978d2bc47340e456c6c60e5) (Corpus ID 125507856)
- A PDF is hosted at vibcon.tongji.edu.cn/Upload/file/20190115/201901152123299217703.pdf, which was blocked here.
- Venue, pages, DOI and content are **not verified**. It probably reviews this building plus other Tohoku damper damage cases.

**(5) Xie L., Cao M., Funaki N., Tang H., Xue S. (2015), "Performance Study of an Eight-story Steel Building Equipped with Oil Dampers Damaged During the 2011 Great East Japan Earthquake, Part 1: Structural Identification and Damage Reasoning," J. Asian Architecture and Building Engineering 14(1):181–188. DOI 10.3130/jaabe.14.181. Received 7 April 2014; accepted 27 Oct 2014.** — [L3]; [T&F](https://www.tandfonline.com/doi/abs/10.3130/jaabe.14.181)
- Building data: 48 m × 9.6 m × **34.2 m**; RC basement; 1F and 2F merged into an **8 m** space; 56 dampers on V-braces.
  - The main frame was finished in June 2002.
  - Dampers measure 424 × 328 mm. Stroke 16 mm (1F) and 8 mm (3–8F); cushion 8 mm and 5 mm.
  - Damper displacement is taken as equal to interstory drift (rigid braces assumed).
  - The pistons are fixed to a U-type abutment on the floor; the cylinder is attached to the brace. [L3 §2]
- Damage:
  - All 8 dampers on 1F were destroyed: pistons torn from the cylinder, U-abutments opened wider.
  - **16 dampers on 3F and 4F had severe oil leakage** (worn VE seal) but no mechanical deformation.
  - No cracks at beam-column joints and no other structural damage. The building returned to use without retrofit after a quick evaluation.
  - Monitoring failed in the mainshock because of a power failure. Free-field record about 50 m away: PGA EW 354 gal, NS 280 gal. [L3 §2.4]
- Model: SAP2000 with no basement and no SSI. Bilinear steel; shell slabs; equipment as lumped mass on the slabs.
  - **Damper model F = C|u̇|^α sgn(u̇)** as a SAP2000 damper link. [L3 §3.1]
- Two-step identification:
  1. Fit C and α to measured damper force–displacement.
  2. Tune slab mass density to match resonant frequencies and maximum accelerations, weighting the lower modes.
  - Neither identified parameter values nor uncertainties are reported. [L3 §3.2]
- Records: the foreshock (PGA 32 / 26 gal EW/NS; the text once mis-dates it as "March 11") and the 2011-04-07 aftershock (176 / 289 gal).
  - For the aftershock the 1F, 3F and 4F dampers were removed from the model and the mass distribution changed (fallen bookshelves). [L3 §4.1–4.3]
- Mainshock simulation:
  - Mass as before the event.
  - **1F, 3F and 4F dampers "not in operation from the beginning"**; aftershock-identified damper models used for the others. [L3 §4.4]
  - The first period in the aftershock is longer than in the foreshock "because of the absence of the dampers on the first, third, and fourth floors". [L3 §4.4]
- Limit state:
  - Displacement limit state, per Miyamoto et al. 2010. The normalized index (drift / (stroke + cushion)) at 4F is **2.6**. Applied to 1F this gives a destructive limit of **59.8 mm**.
  - **1F dampers "most likely destroyed in about 90 s"** (EW).
  - Main cause: insufficient stroke. Total range 24 mm, which equals an interstory drift angle of 0.3 % against the code's 0.5 % elastic limit. [L3 §4.5, §5]
- Stated flaws: the number of collisions cannot be determined; breakage is assumed at the maximum-displacement impact; the damper model has no limit state, so the simulated maximum drift ≠ the real one. [L3 §4.5]
- Not done:
  - no uncertainty treatment;
  - no record other than 03-09 and 04-07 (beyond 3/11 input);
  - no separation of stiffness versus damper loss (both are lumped in "absence of dampers");
  - no NS limit-state analysis.

**(6) Cao M., Xie L., Tang H., Funaki N., Xue S. (2016), "Performance Study of an 8-story Steel Building Equipped with Oil Damper Damaged During the 2011 Great East Japan Earthquake, Part 2: Novel Retrofit Strategy," JAABE 15(2):303–310 (May 2016). DOI 10.3130/jaabe.15.303.** — [J-STAGE](https://www.jstage.jst.go.jp/article/jaabe/15/2/15_303/_article/-char/en); [T&F PDF](https://www.tandfonline.com/doi/pdf/10.3130/jaabe.15.303); [Structurae](https://structurae.net/en/literature/journal-article/performance-study-of-an-8-story-steel-building-equipped-with-oil-damper-damaged-during-the-2011-great-east-japan-earthquakepart-2-novel-retrofit-strategy)
- **[abstract only]**
  - Proposes a hybrid retrofit in which tin-rubber bearings (isolator-type devices that tolerate larger drift) replace the damaged 1F oil dampers, "tested within the size requirement and cost budget".
  - Structural identification and nonlinear dynamic analyses were used to verify it.
  - "The retrofitted building with tin-rubber isolators is proved by a recent earthquake to have a better seismic performance than the original building with oil dampers."
  - Flags "safety issues of the structural frame and retrofit procedure after the failure or degradation of the damping devices". — [Semantic Scholar](https://www.semanticscholar.org/paper/Performance-Study-of-an-8-story-Steel-Building-with-Cao-Xie/3f9f06f08cae1dc584c9cd0120373b114e432b5c)
- Full text, bearing properties and the identity of the "recent earthquake" (probably 2013-08-04; see (7)) are **not verified**.

**(7) Tong Y. [Yunjia], Xie L., Xue S., Tang H. (2017), "Performance of a Passively-controlled Steel Building Before and After the 2011 Great East Japan Earthquake," Structural Health Monitoring 2017 (Proc. 11th IWSHM, Stanford, Sept 2017), DEStech, pp. 2385–2392. DOI 10.12783/shm2017/14134.** [L4]
- **The first author is "Yunjia Tong" (童云佳?), not "Yuqing".** The Semantic Scholar listing for the JBE paper also gives "Yunjia Tong".
- Building timeline:
  - 3F and 4F oil dampers reassembled and reinstalled in **Sep 2012**.
  - **Tin-rubber bearings at 1F completed mid-Feb 2013.**
  - 5F–8F dampers kept unchanged.
- Eight records in four work conditions:
  - A (original): 2003-05-26, 2005-08-16, 2010-06-13, 2011-03-09
  - B (damaged): 2011-03-24, 2011-04-07
  - C (3F/4F reinstalled): 2012-12-07
  - D (retrofitted): 2013-08-04
- EW peaks (1F / 8F gal; AMR):

  | Record | 1F | 8F | AMR |
  |---|---|---|---|
  | 2003-05-26 | 97.1 | 160.0 | 1.65 |
  | 2005-08-16 | 114.0 | 152.4 | 1.34 |
  | 2010-06-13 | 31.3 | 37.1 | 1.18 |
  | 2011-03-09 | 31.2 | 128.2 | **4.11 "abnormally large"** |
  | 2011-03-24 | 29.4 | 66.9 | 2.28 |
  | 2011-04-07 | 189.9 | 331.3 | 1.74 |
  | 2012-12-07 | 41.2 | 93.6 | 2.27 |
  | 2013-08-04 | 75.3 | 36.9 | **0.49** |

- Methods: FRF peak-picking with half-power bandwidth (Welch, Hanning window); SIMO ARX with stabilization diagram and MAC > 0.8, MPC > 0.9. 1F is the input; 4F and 8F are outputs. Band-pass 0.01–25 Hz.
- **ARX results, EW** [L4 Tables IV–V]:

  | Record | f1 (Hz) | f2 (Hz) | f3 (Hz) | ζ1 |
  |---|---|---|---|---|
  | 2003-05-26 | 0.891 | 2.904 | 5.394 | 0.034 |
  | 2005-08-16 | 0.865 | 2.824 | 5.306 | 0.037 |
  | 2010-06-13 | 0.866 | 2.831 | 5.320 | 0.034 |
  | 2011-03-09 | 0.851 | 2.751 | 5.644 | 0.031 |
  | 2011-03-24 | **0.760** | 2.412 | 4.637 | **0.017** |
  | 2011-04-07 | 0.756 | 2.326 | 4.585 | 0.019 |
  | 2012-12-07 | 0.762 | 2.413 | 4.631 | 0.019 |
  | 2013-08-04 | 0.808 | 2.542 | 4.797 | 0.020 |

- FRF results:
  - EW f1: 0.879 → 0.830 (2010–03-09) → 0.732 (03-24) → 0.684 (04-07) → 0.757 → 0.806 Hz.
  - NS f1: 0.781, 0.732, 0.830, 0.732, 0.684, 0.684, 0.708, 0.732 Hz.
  - The 0.024–0.05 Hz FFT resolution is evident.
- Interpretation:
  - The frequency drop is attributed to loss of the damper's "addition of dynamic stiffness", and the damping drop to loss of supplemental damping. Recovery after retrofit is explained the same way.
  - "Little bit extension along time" of periods before 2011 is noted.
- Limitations stated: noise contamination in earthquake-excited identification.
- Not done:
  - only EW reported in detail;
  - no uncertainty;
  - no physical model;
  - no attempt to separate frame stiffness from damper stiffness.

**(8) Tong Y., Xue S., Xie L., Tang H. (2023), "Long-Term Seismic Monitoring of a Passively-Controlled Steel Building on Performance Assessment under Strong Earthquake," Structural Control and Health Monitoring, vol. 2023, Article ID 8091965. DOI 10.1155/2023/8091965.** — [Wiley](https://onlinelibrary.wiley.com/doi/10.1155/2023/8091965)
- **[abstract only]** Uses data-driven stochastic subspace identification with a different strategy for removing spurious modes, applied to recorded floor accelerations. Assesses seismic performance from the estimated characteristics and model parameters.
- **[abstract only]** "The identified first two fundamental frequencies decreased by **12.6 % and 11.7 %** on the average in longitudinal and transverse directions after the earthquake", suggesting that the dampers also add stiffness. This came from search-engine summaries of the Wiley abstract; a later search could not reconfirm the exact numbers.
- The record list (whether it extends beyond 2013, e.g. 2015 or 2021–2022 Fukushima-oki), the damping values and the author order are **not verified**.

**(9) Tong Y., Xie L., Xue S., Tang H. (2023), "Identification of a monitoring nonlinear oil damper using particle filtering approach," Mechanical Systems and Signal Processing 189:110020 (April 2023).** — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327022010883)
- The DOI is probably 10.1016/j.ymssp.2022.110020 (inferred from PII S0888327022010883; **not verified**).
- **[abstract only]**
  - A particle filter identifies a nonlinear model of the novel oil (VE-sealed) damper and quantifies model uncertainty.
  - It re-parameterizes the joint posterior of states and parameters without augmented-state estimation, combined with MCMC.
  - The identified models with uncertainty are used to study hysteresis and damping under various earthquakes.
  - It uses measured damper force and displacement from the building (per a 2026 MSSP paper's description: "particle filtering approach to oil damper parameters in an eight-story passively-controlled steel building under seismic excitation").
- The model form (Maxwell vs power law), the records used and the numbers are **not verified**.

**(10) Tong Y., Xue S., Xie L., Tang H. (2023), "Damping evaluation of an eight-story steel building with nonlinear oil damper under strong earthquakes," Journal of Building Engineering 67:106004 (May 2023).** — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S2352710223001833)
- The DOI is probably 10.1016/j.jobe.2023.106004 (**not verified**).
- **[abstract only]**
  - SHM of the building and dampers since 2003.
  - ARX with Bayesian order selection extracts dynamic properties.
  - The damper analytical model is estimated with a particle filter improved by Metropolis–Hastings, then used for model updating and response prediction.
  - **Formulas for the additional effective damping ratio of the oil damper are derived via modal strain energy**, together with the steel frame's own damping ratio. The effective damping ratio of the dampers on each floor is estimated from actual ground-motion data.
- The numbers are not verified.

**(11) Funaki N. et al., Japanese conference presentations (titles from search-result snippets; texts not seen):**
- 2010, Japan Society for Natural Disaster Science (日本自然災害学会): 「乱流ダンパーを用いた8層鉄骨造制振建物の地震観測記録」 (earthquake observation records of an 8-story steel response-controlled building with turbulent-flow dampers).
- Sept 2011, lecture at Tokyo Tech: 「東北地方太平洋沖地震における東北工業大学八木山キャンパス内建物の観測記録について」.
- Aug 2017, JSNDS: Funaki N., Hatanaka T., Xue S., 「東北地方太平洋沖地震を経験した制振建物の地震観測記録に基づく振動特性評価」 (vibration-characteristic evaluation of a response-controlled building that experienced the Tohoku earthquake, based on observation records). — [researchmap Funaki](https://researchmap.jp/read0162089); [TIT Funaki lab](https://www.tohtech.ac.jp/dept/teacher/arch/arch3/funaki/)
- The TIT lab page says the turbulent damper developed in the lab is installed in Building 10 and that shaking is about half that of other buildings.
- Pages, proceedings volume and content are **not verified**.

**(12) Citing and related works, 2024–2026 (not on this building's data, as far as could be checked):**
- Yang et al. (2026), "Sparsity-Constrained Online Identification of Parameter Degradation in Multidamper Systems," Struct. Control Health Monit., DOI 10.1155/stc/4646314. Uses a sparse EKF with unknown input and l1 regularization. Validated on an 8-story shear frame, a truss and a 3-story benchmark, all numerical. — [Wiley](https://onlinelibrary.wiley.com/doi/10.1155/stc/4646314)
- "Non-parametric failure identification of in-service multi-damper systems based on sparse constraint," MSSP (2026), DOI 10.1016/j.ymssp.2026.114081. Treats damper failure forces as unknown inputs (sparse KF plus substructuring) and cites the Tong PF work on this building. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327026002384)
- I did not verify whether either paper is from the Tongji group or uses TIT records.

### Inferences
- The literature is a single lineage. There are four Japanese pieces (L6 and the talks), five Tongji-led analyses up to 2017 (WCEE, thesis, Part 1, Part 2, IWSHM), and three methods papers in 2023 (PF damper identification, PF-MH damping evaluation, SSI long-term monitoring).
- No paper uses an explicit-damper reduced-order model fitted jointly to floor accelerations *and* damper force across 2005–2015. No paper does a probabilistic mainshock reconstruction or a formal before/after hypothesis test.
- The user's draft says "Yuqing Tong". The verified sources ([L4]; Semantic Scholar) give **Yunjia Tong**. The citation list should be corrected.
- Cao is first author of 15WCEE (with Tang, Funaki, Xue; no Xie) and of JAABE Part 2. Xie is first author of Part 1.

### Gaps
- Full texts of JAABE Part 2, SCHM 2023, MSSP 2023, JBE 2023 and the 2014 "Lessons Learned" paper could not be retrieved; J-STAGE, Wiley, ScienceDirect and vibcon.tongji.edu.cn were blocked. Their records, numbers and limitations must be checked by hand before the new paper claims anything specific about them.
- No AIJ (日本建築学会) Taikai or Journal paper on this building was found. The Funaki outputs seem to be at JSNDS and in the HRC report. AIJ Tohoku-branch reports were not searched successfully.
- No semi-active retrofit, inerter retrofit or response-control redesign paper on this building was found.
- The earlier HRC report (平成14年5月, May 2002), cited by [L6] as the predecessor report, was not located.

---

## Q2. Which records, and what each study found on frequency, damping, damper behaviour, failure cause and retrofit

### Takeaway
Records used per study:

| Study | Records |
|---|---|
| WCEE 2012 / Part 1 | 2003-05-26 (WCEE only), 2011-03-09, 2011-04-07, plus the 3/11 free-field input |
| Qiu 2013 | 2003-05-26, 03-09, 03-24, 04-07, 3/11 input |
| IWSHM 2017 | 2003-05-26, 2005-08-16, 2010-06-13, 2011-03-09, 03-24, 04-07, 2012-12-07, 2013-08-04 |

No verified study uses the 2008 Iwate–Miyagi record or any 2015 or later record (SCHM 2023 might; not verified).

On the post-3/11 frequency drop, studies disagree:
- about 11 % (IWSHM ARX, EW f1);
- 12.6 % / 11.7 % average (SCHM 2023 abstract);
- only 1.2 % / 4.2 % for f1 (Qiu SSI, X/Y).

Everyone attributes the drop to loss of damper stiffness, yet Qiu's own FE model shows that removing the dampers moves f1 by less than 1 %.

Failure cause is uniformly the displacement (stroke) limit state. Estimated 1F demand:
- about 60–62 mm destructive threshold, reached at about 85–90 s (WCEE / Part 1);
- 77.5 mm peak stroke with intact dampers (Qiu).

### Cited Findings
- **Pre-damper vs with-damper stiffness (micro-amplitude):** forced vibration gives f1 long side 1.025 → 1.100 Hz (+7.3 %), short side 1.050 → 1.125 Hz (+7.1 %). The response is dominated by the VE seal; turbulent resistance was not mobilised. [L6 Table 6; L3 §2.1; L1 §2.1]
- **Earthquake-level f1 is much lower than forced-vibration f1** (amplitude dependence):
  - about 0.87–0.89 Hz (EW, ARX) in 2003–2010 [L4];
  - about 0.85 / 0.82 Hz (SSI 2011-03-09) [L5];
  - period "about 1.1 s" in 2003 [L6].
  - The pre-2011 drift is also visible: 0.891 → 0.851 Hz from 2003 to 2011-03-09 (−4.5 %). [L4 Table IV]
- **Conflicting peak frequency:** WCEE reports the 2011-03-09 8F/1F transfer-function peak at 1.13 Hz EW and 1.27 Hz NS [L1 §4.1]. Every other study puts f1 at about 0.83–0.85 Hz for the same record [L4, L5]. The WCEE value may reflect the SAP model or a plotting issue. Not resolvable from the text.
- **Frequency drop across 3/11:**
  - IWSHM ARX EW f1 0.851 → 0.760 (−10.7 %, 03-24) and → 0.756 (−11.2 %, 04-07). f2 2.751 → 2.412 (−12.3 %). [L4]
  - Qiu SSI f1 −1.18 % (X), −4.15 % (Y); f2 −9.72 % / −8.14 % (03-09 vs 03-24). [L5 Table 2.8]
  - SCHM 2023: −12.6 % / −11.7 % average for the first two frequencies **[abstract only]**.
- **Damping:** IWSHM ARX EW ζ1 is 3.1–3.7 % before (2003–2011-03-09) and 1.7–1.9 % after 3/11. It stays at 1.9–2.0 % after the 3F/4F reinstallation and the 1F tin-rubber retrofit. [L4 Table V]
- **Damper behaviour and models:**
  - Turbulent orifice (pressure ∝ v²) with a VE seal, modelled as 4-element plus Maxwell fluid [L6].
  - Power law F = C|v|^α [L3].
  - Kelvin chosen; SLS fitted best [L5].
  - Particle-filter nonlinear model with uncertainty [MSSP 2023, abstract only].
  - The measured 2003 1F damper peak was 22 mm / 70 kN [L6; L5 Table 2.5]. The measured 2011-03-09 1F peak was 17.0 mm / 63 kN [L5].
  - **No source documents a relief valve or bilinear force law for this damper.** It is a turbulent-orifice device with a displacement limiter, not a standard relief-valve oil damper. [L6]
- **Damper state after 3/11:**
  - 1F (8 dampers) destroyed, abutment opened. [L1, L3, L5, L4]
  - Oil leakage at 3F only per WCEE [L1]; at 3F and 4F per Part 1, Qiu and IWSHM [L3, L5, L4].
  - 1F damper transducers gave "invalid" output after 3/11. [L5 Table 2.5]
- **Failure cause:**
  - Insufficient stroke: 16 + 8 = 24 mm total, i.e. 0.3 % drift over 8 m. The central cylinder pounded the abutment until breakage. [L3 §4.5, §5]
  - Destructive threshold extrapolated from the 3F/4F ratio of 2.6: 62 mm (WCEE) or 59.8 mm (Part 1). [L1, L3]
  - Time of failure about 85 s [L1] or about 90 s [L3].
  - Qiu's intact-damper elastoplastic simulation gives a 1F peak stroke of 77.46 mm; 3F–5F exceed 35 mm against a 13 mm limit. [L5 Table 4.9]
- **Mainshock ground motion:** EW 354 gal, NS 280 gal [L1, L3]. Qiu gives 353.8 / 258.8 / UD 146.6 gal [L5]. The NS value conflicts (280 vs 259 gal).
- **Retrofit:**
  - 3F/4F dampers reassembled and reinstalled Sep 2012.
  - 1F tin-rubber bearings installed by mid-Feb 2013.
  - 2013-08-04 record: AMR 0.49 and f1 0.808 Hz (partial recovery). [L4]
  - Part 2: hybrid tin-rubber retrofit verified by identification, nonlinear analysis and "a recent earthquake" [J-STAGE abstract].

### Inferences
- **Agreement with v2 (mainshock demand).** Prior estimates of 1F demand bracket v2's Monte Carlo median of about 69 mm against the 24 mm capacity: 59.8–62 mm threshold (Part 1 / WCEE) and 77.5 mm peak with intact dampers (Qiu). All are deterministic single-model estimates, and none reports a probability. v2's force-exceedance probability of 0.65 and its progressive-rupture model have no precedent.
- **Conflict with prior interpretation (cause of the frequency drop).**
  - IWSHM 2017, Part 1, WCEE and (by abstract) SCHM 2023 attribute the post-3/11 frequency drop and period elongation to removal of damper stiffness.
  - v2 finds damper loss explains only about 1/8 of an about 15 % equal-amplitude drop.
  - Qiu's own FE result (f1 change < 1 % when the 1F, 3F and 4F dampers are removed; dampers add only 1.6 % stiffness) independently supports v2 and contradicts the group's later interpretation. Worth citing explicitly.
  - Part 1 also reports no visible structural damage. The new paper should frame the 20–23 % effective frame-stiffness loss as non-visible degradation (nonstructural partitions, connections, slab–beam composite action, or SSI) and not as member damage.
- **Amplitude dependence.** The forced-vibration +7 % frequency gain with dampers is at micro amplitude, where the VE seal is stiff. Earthquake-amplitude f1 is about 20 % lower. This supports v2's use of equal-amplitude comparisons, which no prior study did. IWSHM compares records of very different amplitude (29–190 gal) directly.
- **Damping.** IWSHM shows ζ1 halving after 3/11 and *not* recovering after the 3F/4F reinstallation and the 1F retrofit (1.9–2.0 %). This is consistent with v2's finding that 1F damper efficiency η ≈ 0, and it raises a question about the effectiveness of the replaced dampers.
- **Pre-event damper displacement is a warning sign.** The measured 1F damper peaks were 22 mm in 2003 (about 100–130 gal) and 17 mm on 2011-03-09 (about 32 gal). Either the 1F dampers were already working close to the 16 mm stroke and into the cushion in moderate events, or the transducer has offset or drift. The 17 mm under a 32 gal foreshock is implausible next to 22 mm at about 100 gal and suggests offset. No prior study checks this. v2 should state how it treats the 1F damper channel.

### Gaps
- No verified prior study analyses 2008-06-14 Iwate–Miyagi or any post-2013 record (2015, 2021-02-13, 2022-03-16 Fukushima-oki). This could not be confirmed for SCHM 2023 or JBE 2023.
- No study reports NS-direction or torsional identification in detail. Qiu's FE has mode 1 as Y translation (0.830 Hz) and mode 3 as torsion (0.929 Hz), closely spaced. Qiu also reports corner-column yielding from torsion under 3/11. IWSHM skips NS and says it is "similar".
- Tin-rubber bearing properties and the post-retrofit identification numbers in Part 2 are unverified.

---

## Q3. Remaining gaps and how v2 positions against prior work

### Takeaway
Prior work never does any of the following:
- quantifies uncertainty on the mainshock demand (all deterministic SAP2000 runs; the PF-based UQ in MSSP 2023 concerns damper-model parameters, not mainshock demand);
- embeds an explicit damper model inside global identification that is fitted jointly to floor accelerations across many records;
- separates damper loss from frame-stiffness loss;
- tests post-event hypotheses formally;
- treats the frame as nonlinear in identification;
- covers NS or torsion;
- evaluates the replaced or retrofitted dampers quantitatively.

v2 occupies most of these gaps. The closest competitors are the 2023 Tong papers (PF damper identification; modal strain energy damping), whose details must still be checked.

### Cited Findings
- **Uncertainty:**
  - Part 1 admits that collision count and limit state are not modelled and that the simulated drift ≠ the real one. [L3 §4.5]
  - WCEE / Part 1 use a single scaling ratio of 2.6 from 3F/4F. [L1, L3]
  - MSSP 2023 quantifies damper-model uncertainty only [abstract].
- **Explicit damper in global identification:**
  - Part 1 identifies only slab mass after fitting the damper separately. [L3 §3.2]
  - WCEE identifies masses against f1 only. [L1 §3.2]
  - Qiu fits a Kelvin damper separately, then validates the FE. [L5]
  - IWSHM uses black-box ARX/FRF. [L4]
- **Damper vs stiffness separation:** none. Part 1 changes damper configuration and mass simultaneously for 04-07 [L3 §4.3]. IWSHM attributes everything to dampers [L4].
- **Damping evaluation:** JBE 2023 uses modal strain energy formulas for the damper's effective damping per floor [abstract]. This is the closest prior to v2's damper-efficiency η.
- **Retrofit and replaced dampers:** IWSHM gives ζ1 about 1.9–2.0 % after the reinstallation and retrofit [L4]. Part 2 claims better performance with tin-rubber [abstract]. Nobody identifies the reinstalled 3F/4F dampers' parameters.
- **Design-level comparison:** design stroke 24 mm (1F) ≈ 0.3 % drift, against a 0.5 % elastic limit [L3]. Qiu recommends isolation or another device at 1F [L5].

### Inferences
Where v2 agrees with prior work:
- 1F stroke demand far exceeds 24 mm (v2 ≈ 69 mm vs 60–77 mm).
- The stroke limit state is the failure mode.
- Supplemental damping fell after 3/11.
- 1F dampers carry most damper energy (Qiu: about 58–62 %).

Where v2 conflicts:
- (a) The cause of the frequency drop: prior work says damper stiffness; v2 says mostly frame effective stiffness. Qiu's FE supports v2.
- (b) The size of the f1 drop. v2's about 15 % equal-amplitude figure is larger than IWSHM's 11 % and the SCHM abstract's 12.6 %, and far larger than Qiu's 1.2 % (X). v2 should explain this through its amplitude matching and record choice.
- (c) Prior work assumes the 1F, 3F and 4F dampers were "not in operation from the beginning" of 3/11 [L3]. v2's progressive rupture model is a more physical alternative.

Recommended framing:
- "First probabilistic reconstruction of the demand."
- "First explicit-damper joint identification across 2005–2015."
- "First formal separation of damper-loss vs frame-stiffness contributions."
- Note: the "first in the world" claim about real oil dampers failing in service is the authors' own claim [L1, L3]. Do not repeat it unqualified.

Remaining gaps even after v2 (if v2 does not cover them):
- Bayesian posterior for frame stiffness change.
- Nonlinear (degrading) frame identification for the 3/11 window.
- NS / torsional coupling. The modes are closely spaced (0.830 Y, 0.881 X, 0.929 torsion in Qiu's FE).
- Explicit modelling of the displacement limiter's hardening behaviour [L6].
- Identification of the reinstalled 3F/4F dampers and the 1F tin-rubber bearings.
- Validation of the 1F damper displacement channel, given the suspicious 22 mm / 17 mm pre-event peaks.
- SSI and basement effects (Part 1 fixes the base without SSI).

Inconsistencies in building metadata the new paper must settle and state:

| Item | Values in the literature |
|---|---|
| Height | 34.2 m [L3] vs 30.8 m above-ground framing [L5] (34.2 may include the penthouse or parapet) |
| Atrium height | 6 m [L1] vs 8 m [L3, L5] |
| Damper design force | 200 / 100 kN [L5, L6 table] vs 300 / 200 kN [L6 text] |
| Oil leakage | 3F [L1] vs 3F and 4F [L3, L5, L4] |
| NS PGA at 3/11 | 280 gal [L1, L3] vs 258.8 gal [L5] |
| Building name | "Administration Building" [L1, L3, L4] vs "10号館 / 環境情報工学科研究棟" [L6] |

### Gaps
- Without the full texts of SCHM 2023, MSSP 2023 and JBE 2023, I cannot confirm whether Tong et al. already:
  - reconstruct the 3/11 response probabilistically;
  - separate stiffness from damper effects;
  - use records after 2013.
- These three papers are the main novelty risk and should be read in full before submission.
- I found no independent or external studies (e.g., by Kasai, Takewaki, or the JSSI response-control damage survey) that analyse this specific building quantitatively. Kasai's JSSI 2011–2013 reports on passive-control performance in the Tohoku earthquake might mention it; not verified.
