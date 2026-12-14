# Nonlinear Modeling, Identification and Capacity/Failure of Oil (Fluid Viscous) Dampers in Buildings, and Nonlinear Model Updating with Real Data

Scope note: this covers the forensic upgrade of an equivalent-linear (Kelvin) oil-damper model for the 8-story steel building. The first-story dampers (16 mm stroke + 8 mm cushion = 24 mm allowable, 200 kN rated force; upper stories 13 mm / 100 kN) ruptured in 2011 after reconstructed demands of about 70 mm.

Method and access caveats:
- About 17 search and fetch calls were made. Full-text fetches failed because these hosts are not allowed in this session's network settings: vibcon.tongji.edu.cn, opensees.berkeley.edu and www.jstage.jst.go.jp. Most details below therefore come from search-result abstracts and repository metadata, not full text.
- Items marked **[UNVERIFIED]** come from background knowledge and were not confirmed by a source retrieved in this session. Check their bibliographic details (DOI, volume, pages) before citing.
- Items marked **[VERIFIED-META]** had their title, venue and DOI confirmed from search metadata or a publisher URL.

---

## Q1. Constitutive models for oil and fluid viscous dampers (Maxwell + brace, bilinear relief valve, fractional power law, temperature, stroke-end impact, failure modes, tests to failure)

### Takeaway
The literature agrees that a Maxwell element is the right baseline for both Japanese bilinear (relief-valve) oil dampers and US-style power-law viscous dampers. The Maxwell element is a spring for the brace, clevis/pin and oil-column flexibility, in series with a nonlinear dashpot. Both forms are implemented in OpenSees, with robust adaptive integrators validated against E-Defense full-scale tests. Damper limit states (stroke-end impact, force overload, seal and rod failure) have been characterized by Miyamoto et al. (2010) and Scozzese et al. (2021). The Sendai 8-story building in this study is the documented first case of in-service oil dampers destroyed by an earthquake: the pistons overran the stroke and cushion limits and pounded the abutments.

### Cited Findings

**Maxwell model and brace flexibility**
- Oil dampers are commonly idealized as a spring in series with a dashpot. The spring is needed because damping performance depends on the stiffness of the oil, the clevises and the cylinder rod. A relief valve caps the force, producing a "swelled parallelogram" hysteresis loop. Above relief, the internal viscous coefficient drops to a small post-relief value. — [13WCEE paper 13_1427](https://iitk.ac.in/nicee/wcee/article/13_1427.pdf); [13WCEE paper 13_1283](https://wcee.nicee.org/wcee/article/13_1283.pdf)
- A Maxwell model (spring in series with dashpot) is more appropriate than a Kelvin model because it captures both the stiffness dependency and the frequency dependency of fluid viscous devices. — Akcelyan, S., Lignos, D.G., Hikino, T. (2018). "Adaptive numerical method algorithms for nonlinear viscous and bilinear oil damper models subjected to dynamic loading." *Soil Dynamics and Earthquake Engineering* 113:488–502. DOI: 10.1016/j.soildyn.2018.06.021 [VERIFIED-META] — [EPFL Infoscience record](https://infoscience.epfl.ch/record/255988); [PDF](https://infoscience.epfl.ch/record/255988/files/Akcelyan_etAl-2018_Adaptive_Algorithms_Dampers.pdf?version=1)
- Akcelyan et al. (2018) validated their algorithms against component tests and against full-scale E-Defense shake-table tests of a 5-story steel building with nonlinear viscous and with bilinear oil dampers. The algorithms converge well across a wide range of velocity exponents and axial stiffnesses. — [EPFL Infoscience](https://infoscience.epfl.ch/record/255988)
- **OpenSees BilinearOilDamper**:
  - Inputs: K (elastic brace + damper stiffness), Cd (pre-relief coefficient), Fr (relief load), p (post-relief coefficient ratio) and a pin-gap length.
  - It integrates the Maxwell element adaptively, with Dormand–Prince 5(4) as the default.
  - Developed by Akcelyan and Lignos (McGill).
  - Source: [OpenSees wiki: BilinearOilDamper](https://opensees.berkeley.edu/wiki/index.php/BilinearOilDamper_Material) (metadata via search; the page itself was not reachable)
- **OpenSees ViscousDamper** (Maxwell: linear spring in series with a power-law dashpot):
  - Signature: `uniaxialMaterial('ViscousDamper', tag, K_el, Cd, alpha, LGap=0.0, NM=1, RelTol=1e-6, AbsTol=1e-10, MaxHalf=15)`.
  - K is "the combined stiffness of the supporting brace and internal damper portion".
  - The documentation cites Oohara & Kasai (2002) on time-history models of nonlinear viscous dampers.
  - Sources: [OpenSeesPy docs](https://openseespydoc.readthedocs.io/en/latest/src/ViscousDamper.html); [OpenSees wiki: ViscousDamper](https://opensees.berkeley.edu/wiki/index.php/ViscousDamper_Material); [OpenSees wiki: Calibration of Maxwell Material](https://opensees.berkeley.edu/wiki/index.php/Calibration_of_Maxwell_Material)
- One review summarized in search results reports that a brace stiffness equal to the first-story stiffness gives significant response reduction for Maxwell-model systems, but that the effect with nonlinear dampers is less clear. — via [par.nsf.gov 10344054](https://par.nsf.gov/servlets/purl/10344054) (summary only; not verified in full text)
- Dong, Sause and Ricles present a nonlinear Maxwell model for large-scale nonlinear viscous dampers, intended for nonlinear response history analysis and validated with real-time hybrid simulation (RTHS) and 0.6-scale three-story tests. — Dong, B., Sause, R., Ricles, J.M. (2022). "Modeling of nonlinear viscous damper response for analysis and design of earthquake-resistant building structures." *Bulletin of Earthquake Engineering*. DOI: likely 10.1007/s10518-021-01306-7 [DOI UNVERIFIED-MATCH] — [Springer link](https://link.springer.com/10.1007/s10518-021-01306-7)
- Related Dong/Sause/Ricles papers:
  - "Accurate real-time hybrid earthquake simulations on large-scale MDOF steel structure with nonlinear viscous dampers" (design-basis and MCE levels). — [NSF PAR 10344054](https://par.nsf.gov/servlets/purl/10344054)
  - "Online explicit model updating of nonlinear viscous dampers for real time hybrid simulation." *Soil Dynamics and Earthquake Engineering* 154. — [NSF PAR 10344049](https://par.nsf.gov/biblio/10344049)

**Bilinear relief-valve oil dampers (Japanese practice)**
- The E-Defense March 2009 full-scale 5-story steel building tests (Kasai et al.) tested the building repeatedly with steel, oil (bilinear), viscous and viscoelastic dampers installed in turn. One AIJ paper covers the test "conducted with bilinear oil dampers". Velocity-dependent (oil and viscous) dampers raised the damping ratio. The steel-damper case showed high floor accelerations because the dampers stayed elastic. — [Kasai et al., PEER ICAESE-3 2009](https://apps.peer.berkeley.edu/events/2009/icaese3/cd/files/pdf/KASAI_etal_63.pdf); [14WCEE 14_S17-01-013](https://www.iitk.ac.in/nicee/wcee/article/14_S17-01-013.pdf); [AIJ J. Struct. Constr. Eng. 76(663):997](https://www.jstage.jst.go.jp/article/aijs/76/663/76_663_997/_article/-char/en); [Taylor Devices: full-scale shake table tests](https://www.taylordevices.com/wp-content/uploads/82-Full-Scale-Shake-Table-Tests-1.pdf)
- Sources disagree on the number of dampers in the E-Defense building: 12 in one, 16 per damper type in a 2008 preliminary paper. — [PEER E-Defense blind analysis 2009](https://apps.peer.berkeley.edu/pdf/news_E-Defense_Blind_Analysis_2009-article.pdf)
- The design reference is the JSSI *Design and Construction Manual for Passively Controlled Buildings* (Japan Society of Seismic Isolation; 2003 1st ed., later editions 2005/2013). It gives the Maxwell model with a bilinear dashpot for oil dampers and the "added component" design method (Kasai et al.). [UNVERIFIED: edition years and section contents not confirmed in this session]
- Related background: Kasai, K., Ito, H., Watanabe, A. (Kasai, Fu, Watanabe 1998 / Kasai & Ito) on design of dampers with Maxwell/elastic-brace systems, J. Struct. Constr. Eng. AIJ. [UNVERIFIED]

**Fractional-power viscous law F = C|v|^α sgn(v)**
- Seleemah & Constantinou (1997), NCEER-97-0004, "Investigation of seismic response of buildings with linear and nonlinear fluid viscous dampers." [Title VERIFIED from NIST PDF header; report number UNVERIFIED] — [NIST PB98-109002](https://nehrpsearch.nist.gov/static/files/NSF/PB98109002.pdf)
- Constantinou & Symans (1992), NCEER-92-0032, "Experimental and analytical investigation of seismic response of structures with supplemental fluid viscous dampers." [UNVERIFIED that this is the NIST PB93-191435 file returned by search] — [NIST PB93-191435](https://nehrpsearch.nist.gov/static/files/NSF/PB93191435.pdf)
- Makris, N., Constantinou, M.C. (1991). "Fractional-derivative Maxwell model for viscous dampers." *J. Struct. Eng.* 117(9):2708–2724. DOI 10.1061/(ASCE)0733-9445(1991)117:9(2708). [UNVERIFIED]

**Temperature / viscous heating**
- Makris (1998), Part I, small-amplitude motions: the power input is modeled as a distributed heat source at the piston head. The paper gives closed-form solutions for the steady-state temperature under long-duration, small-amplitude motion. — *J. Eng. Mech.* 124(11):1210. [VERIFIED-META] [ASCE](https://ascelibrary.com/doi/10.1061/%28ASCE%290733-9399%281998%29124%3A11%281210%29)
- Makris, Roussos, Whittaker & Kelly (1998), Part II, long-stroke motions: the temperature rise is nearly uniform throughout the fluid, with closed-form expressions for several damper types. — *J. Eng. Mech.* 124(11):1217. [VERIFIED-META] [ASCE](https://ascelibrary.com/doi/10.1061/%28ASCE%290733-9399%281998%29124%3A11%281217%29)
- Black, C.J., Makris, N. (2007). "Viscous heating of fluid dampers under small and large amplitude motions: experimental studies and parametric modeling." *J. Eng. Mech.* 133(5):566–577. DOI 10.1061/(ASCE)0733-9399(2007)133:5(566). The paper measured casing and fluid temperatures and proposed a two-parameter cooling law to infer internal oil temperature from casing temperature. [VERIFIED-META] — [ASCE](https://ascelibrary.com/doi/10.1061/%28ASCE%290733-9399%282007%29133%3A5%28566%29)
- Recent full-scale tests: temperature rise is negligible for short-duration seismic loads but significant for long-duration loading. Thermal expansion of the oil can raise internal pressure excessively. — attributed to Lak & Zahrai, [MDPI Machines 12(6):366](https://mdpi.com/2075-1702/12/6/366) (the search attributed this to 2023, but the URL indicates a 2024 *Machines* issue; check the year and authors)
- In a Takenaka study of long-period ground motion, oil-damper force–displacement loops barely changed and no oil leaked, although the oil temperature exceeded its allowable value. — [15WCEE WCEE2012_1979](https://www.iitk.ac.in/nicee/wcee/article/WCEE2012_1979.pdf) (summary only)

**Limit states, stroke-end impact, failure modes, tests to failure**
- Miyamoto, H.K., Gilani, A.S.J., Wada, A., Ariyaratana, C. (2010). "Limit states and failure mechanisms of viscous dampers and the implications for large earthquakes." *Earthquake Engineering & Structural Dynamics* 39(11):1279–1297. DOI 10.1002/eqe.993. [VERIFIED-META]
  - Note: this is EESD, not *Earthquake Spectra*.
  - Dampers perform satisfactorily at design level and MCE, but no extensive database exists for very large events.
  - The paper develops and verifies a damper model that includes limit states, calibrated to laboratory tests.
  - Sources: [Structurae](https://structurae.net/en/literature/journal-article/limit-states-and-failure-mechanisms-of-viscous-dampers-and-the-implications-for-large-earthquakes); [zendy](https://zendy.io/title/10.1002/eqe.993)
- A companion 15WCEE paper reports that scaling the 1994 Kobe record to just 125% drove the damper into its limit states. — [WCEE2012_0327](https://www.iitk.ac.in/nicee/wcee/article/WCEE2012_0327.pdf)
- [UNVERIFIED, from background knowledge of Miyamoto et al. 2010] The modeled limit states are:
  - Seal failure / pressure over-capacity: a force limit, after which the device acts as a lower-c or zero-force element.
  - Stroke bottoming-out: a high-stiffness contact element at the end of stroke.
  - Buckling or yielding of the rod, clevis or brace under the resulting impact force.
- Scozzese, F., Gioiella, L., Dall'Asta, A., Ragni, L., Tubaldi, E. (2021). "Influence of viscous dampers ultimate capacity on the seismic reliability of building structures." *Structural Safety* 91:102096. DOI 10.1016/j.strusafe.2021.102096. [VERIFIED-META]
  - The FVD model includes end-of-stroke impact forces and brittle failure once the maximum force is reached.
  - The coupled damper + structure system behaves in a potentially brittle way.
  - Code-conforming structures may fall short of target reliability.
  - Sources: [UNIVPM post-print](https://iris.univpm.it/bitstream/11566/299441/5/STRUCS-D-20-00313_R2.pdf); [Strathprints](https://strathprints.strath.ac.uk/id/eprint/75933)
- **This building**: Xie, Y., Cao, P., Funaki, N., Tang, Y., Xue, S. (2015). "Performance study of an eight-story steel building equipped with oil dampers damaged during the 2011 Great East Japan Earthquake, Part 1: Structural identification and damage reasoning." *J. Asian Architecture and Building Engineering* 14(1):181–188. DOI likely 10.3130/jaabe.14.181 [DOI UNVERIFIED]. — [J-STAGE](https://www.jstage.jst.go.jp/article/jaabe/14/1/14_181/_article); [Structurae](https://structurae.net/en/literature/journal-article/performance-study-of-an-eight-story-steel-building-equipped-with-oil-dampers-damaged-during-the-2011-great-east-japan-earthquake-part-1-structural-identification-and-damage-reasoning)
  - The building is the Administration Building of Tohoku Institute of Technology, Sendai. All 8 first-floor damper sets were destroyed.
  - The pistons on both sides were torn from the central cylinder. The U-type abutments were pried open as the pistons exceeded the stroke and cushion limits and pounded the abutments.
  - The conclusion is a displacement (stroke) limit state: the "insufficient stroke limit is the main cause of the collision."
  - The authors describe this as the first time in the world that real in-service oil dampers failed in an earthquake.
  - The main frame had no other structural damage. Part 2 covers a retrofit that replaces the first-floor dampers with rubber bearings.
  - Companion papers from the same group on damage process, limit states and lessons learned: [Tongji PDF 201901142158471865175](https://vibcon.tongji.edu.cn/Upload/file/20190114/201901142158471865175.pdf); [Tongji PDF 201901142154422303218](https://vibcon.tongji.edu.cn/Upload/file/20190114/201901142154422303218.pdf); ["Lessons Learned from Damage Events of Passive Dampers During the Tohoku-oki Earthquake"](https://vibcon.tongji.edu.cn/Upload/file/20190115/201901152123299217703.pdf) (not fetched)
- JSSI post-Tohoku survey covered 327 base-isolated and 130 supplementally damped buildings. Superstructures generally performed well. Lead-damper cracking and expansion-joint damage were the main reported problems. — [15WCEE WCEE2012_1896](https://www.iitk.ac.in/nicee/wcee/article/WCEE2012_1896.pdf); [Kasai SMIP13 paper](https://www.conservation.ca.gov/cgs/documents/program-smi/seminar/smip13/P2_Paper_Kasai.pdf); [EERI Tohoku LFE report](https://www.eeri.org/images/archived/wp-content/uploads/Tohoku_Japan_March_11_2011_EERI_LFE_Engineered_Structures.pdf)

### Inferences
- **The amplitude trend in the measured data points away from both a power-law dashpot and a relief-valve dashpot as the cause.** The data show the Kelvin-equivalent cd rising from 171 to 367 kN·s/m and kd from 1.6 to 3.4 MN/m between 4 mm and 15 mm. Both a power law with α < 1 and a bilinear relief valve give equivalent c that falls with amplitude. A rising trend instead fits lost motion at small amplitudes: pin/clevis gap, oil-column compressibility or entrained air, or seal friction. This supports adopting the BilinearOilDamper pin-gap parameter, or a gap element in series.
- **The ratio cd/kd is almost constant (about 0.107 s at 4 mm and 0.108 s at 15 mm).** This is consistent with a single Maxwell relaxation time plus an amplitude-dependent "effective participation" factor, which is what a series gap or slack produces. This calculation comes from the user-supplied numbers, not from a source.
- **Maxwell series flexibility matters most where brace stiffness is low compared with the dashpot.** In that case series flexibility reduces the damper stroke for a given story drift. So a Maxwell model would generally predict less damper stroke than Kelvin for the same drift, but similar or larger drift. The net effect on the reconstructed 70 mm must be checked numerically.

### Gaps
- The full manufacturer laws for the actual dampers could not be retrieved: relief force Fr, relief velocity, post-relief ratio p, cushion stiffness and seal-pressure rating. Neither could the details of Xie et al. or the Tongji companion papers, because the hosts were blocked.
- The "Kasai, Ooki, Ito" bilinear relief-valve papers and the Takewaki oil-damper optimization papers were not located with DOIs in this session.
- The numeric limit-state parameters in Miyamoto et al. (2010) could not be confirmed; the paper is paywalled.

---

## Q2. Identifying nonlinear dampers in structures from field data (particle filter, UKF, Bayesian, SINDy) and nonlinear model updating (Ebrahimian, Astroza, Conte)

### Takeaway
Two 2023 papers already identify a nonlinear (Maxwell/bilinear-type) model for an oil damper in an 8-story steel building from monitoring data, using particle filtering. One of them adds a Metropolis–Hastings step. They are the direct predecessors for this study. For nonlinear FE model updating, the UKF/EKF and sequential Monte Carlo framework of Astroza, Ebrahimian and Conte is mature, but it has mostly been validated on simulated data or lab specimens. Bayesian sparse regression (SINDy variants) is a credible route to discovering the damper force law, but no damper-specific field application was found.

### Cited Findings
- **Tong et al.? (2023 MSSP).** "Identification of a monitoring nonlinear oil damper using particle filtering approach." *Mechanical Systems and Signal Processing* 189:110020. DOI 10.1016/j.ymssp.2022.110020 (online 29 Dec 2022). [VERIFIED-META; author list NOT confirmed]
  - A vibration monitoring system was installed on nonlinear oil dampers in a steel building.
  - A particle filter identifies the nonlinear damper model and quantifies model uncertainty, comparing Maxwell and Kelvin–Voigt forms.
  - Sources: [Peeref](https://www.peeref.com/works/27519788); [Tongji PDF](https://vibcon.tongji.edu.cn/Upload/file/20231223/202312231631005642793.pdf)
  - The search tool could not confirm "Tong" as an author. One listing suggests "Xiaoying Hu et al.", but that appears in a reference list.
- **Tong, Y., et al. (2023).** "Damping evaluation of an eight-story steel building with nonlinear oil damper under strong earthquakes." *Journal of Building Engineering* 67:106004. Uses a particle filter improved with Metropolis–Hastings and strong-earthquake monitoring data of the 8-story steel building. DOI probably 10.1016/j.jobe.2023.106004 [DOI UNVERIFIED]. — [Tongji PDF](https://vibcon.tongji.edu.cn/Upload/file/20231223/202312231630331108855.pdf)
- **Astroza, Ebrahimian & Conte.** UKF-based estimation of material parameters in distributed-plasticity frame FE models from earthquake input–output data. — [Springer chapter 2015](https://rd.springer.com/chapter/10.1007/978-3-319-15224-0_7); [NSF PAR 10278188](https://par.nsf.gov/servlets/purl/10278188)
  - [UNVERIFIED] Astroza, R., Ebrahimian, H., Conte, J.P. (2015). "Material parameter identification in distributed plasticity FE models of frame-type structures using nonlinear stochastic filtering." *J. Eng. Mech.* 141(5):04014149. DOI 10.1061/(ASCE)EM.1943-7889.0000851.
  - [UNVERIFIED] Ebrahimian, H., Astroza, R., Conte, J.P. (2015). "Extended Kalman filter for material parameter estimation in nonlinear structural finite element models using direct differentiation method." *EESD* 44(10):1495–1522. DOI 10.1002/eqe.2532.
  - [UNVERIFIED] Ebrahimian, H., Astroza, R., Conte, J.P., de Callafon, R.A. (2017). "Nonlinear finite element model updating for damage identification of civil structures using batch Bayesian estimation." *MSSP* 84:194–222. DOI 10.1016/j.ymssp.2016.02.002.
- **Output-only extension** (Ebrahimian, Astroza, Conte, Papadimitriou): unknown input and nonlinear FE parameters are estimated jointly. It was validated on simulated 3D five-story RC building response with artificial noise, plus a 2015 SPIE paper on recorded earthquake data. — [SPIE 9438 943819](https://ebooks.spiedigitallibrary.org/conference-proceedings-of-spie/9438/943819/Output-only-identification-of-civil-structures-using-nonlinear-finite-element/10.1117/12.2084573.full); [eScholarship](https://escholarship.org/content/qt75r661d1/qt75r661d1.pdf)
- Ramancha, Astroza, Conte et al. used sequential Monte Carlo for nonlinear FE updating of a full-scale RC bridge column. A review notes that only a few real-world applications of nonlinear model updating exist. — [NSF PAR 10148154](https://par.nsf.gov/servlets/purl/10148154)
- Ebrahimian, Asimaki and coauthors applied nonlinear FE updating to soil–structure interaction using recorded data. — [SMIP17 paper](https://www.conservation.ca.gov/cgs/documents/program-smi/seminar/SMIP17_P4_Paper%20by%20Asimaki.pdf)
- Unknown-input + nonlinear FE parameter identification via an autoregressive input model in a Kalman filter (Castiglione, Astroza et al.). — via search summary of [eScholarship qt3q64g54h](https://escholarship.org/content/qt3q64g54h/qt3q64g54h.pdf?t=rfd1oz)
- **Bayesian system ID with SINDy as a special case**: a UKF inside MCMC gives posteriors. SINDy and DMD are recovered under the zero-measurement-noise assumption, and the process and measurement covariances are learned hierarchically. — Galioto, N., Gorodetsky, A.A. (2020), [arXiv 2003.02359](https://arxiv.org/pdf/2003.02359) (journal version in *Nonlinear Dynamics* 2020 [UNVERIFIED])
- Bayesian SINDy with sparsity priors: [arXiv 2103.05090](https://arxiv.org/pdf/2103.05090). BINDy (reversible-jump MCMC over model terms): [arXiv 2408.08062](https://arxiv.org/pdf/2408.08062).
- Original SINDy: Brunton, Proctor, Kutz (2016) *PNAS* 113(15):3932–3937. DOI 10.1073/pnas.1517384113. [UNVERIFIED in session]
- Review of nonlinear damping identification methods: [PMC7766474, "A critical review of nonlinear damping identification in structural dynamics"](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7766474/)
- Multiple local particle filter for high-dimensional system ID. — [Politecnico di Milano](https://re.public.polimi.it/bitstream/11311/1278752/1/Multiple%20local%20particle%20filter%20for%20high-dimensional%20system%20identification.pdf)

### Inferences
- A defensible pipeline for this study has three stages:
  1. **Candidate force laws.** Run sparse regression (SINDy) on the measured single-damper force–deformation–velocity data with a Maxwell-aware library: terms in v, |v|^α, relief-capped v, gap-indicator × v, and the internal-spring state.
  2. **Uncertain parameters.** Embed the selected law in the 8-story model and estimate the uncertain parameters (K_brace, Cd, Fr, p, gap) jointly with structural states, using UKF or a particle filter with MCMC moves, following Tong et al. 2023.
  3. **Comparison.** Compare Kelvin, Maxwell, Maxwell+relief and Maxwell+relief+gap with Bayesian evidence or marginal likelihood.
- The Tong et al. damper posterior (MSSP 2023, JOBE 2023) gives a prior for the forensic reconstruction. Check whether the monitored dampers are the same units or type as those that ruptured.

### Gaps
- Exact authors, model equations and identified parameter values of the two 2023 Tong et al. papers. Full-text fetches were blocked; the user likely has these locally.
- No field application of SINDy specifically to building oil dampers was found.
- No published nonlinear FE updating with real earthquake records of a building with ruptured dampers was found.

---

## Q3. Modeling progressive damper failure and stroke limits in response history analysis; code checks; reliability and fragility of overstroke

### Takeaway
Stroke-end behavior is best modeled in OpenSees as layered elements:
- a Maxwell damper (ViscousDamper or BilinearOilDamper),
- in parallel with a gap/impact contact element that engages at the stroke + cushion limit,
- wrapped in a force- or deformation-limit (MinMax-type) element for rupture,
- with explicit nonlinearity in the brace or abutment.

Codes such as ASCE 7 Chapter 18 require prototype tests at MCE displacement, velocity and force. Reliability studies (Dall'Asta, Tubaldi, Ragni, Scozzese) show that code safety factors on stroke and velocity may leave reliability below target, and that end-stroke impact makes system failure brittle.

### Cited Findings
- Scozzese et al. (2021) is the most directly relevant reliability study. It uses an FVD model with end-stroke impact and brittle failure at maximum force to compute damper and system fragility and seismic risk. Safety factors applied to stroke and velocity are "not homogeneous among seismic codes". Code-conforming FVD structures may have reliability below target. — DOI 10.1016/j.strusafe.2021.102096, [post-print](https://iris.univpm.it/bitstream/11566/299441/5/STRUCS-D-20-00313_R2.pdf)
- Dall'Asta, A., Scozzese, F., Ragni, L., Tubaldi, E. (2017). "Effect of the damper property variability on the seismic reliability of linear systems equipped with viscous dampers." *Bulletin of Earthquake Engineering*. DOI 10.1007/s10518-017-0233-4. [VERIFIED-META via Springer URL] — [Strathprints PDF](https://strathprints.strath.ac.uk/62843/1/DallAsta_etal_BEE2017_Effect_of_the_damper_property_variability_on_the_seismic_reliability.pdf)
- Tubaldi, E., Ragni, L., Dall'Asta, A. (2015). Probabilistic seismic response of linear systems equipped with nonlinear viscous dampers. *EESD*. [Venue and DOI UNVERIFIED] — [post-print](https://iris.univpm.it/bitstream/11566/225408/5/Paper_Tubaldi-Ragni-DallAsta_2015_post-print.pdf). Related: Altieri et al. (2017), reliability-based optimal design of nonlinear viscous dampers. — [Strathprints](https://pureportal.strath.ac.uk/en/publications/reliability-of-systems-equipped-with-viscous-dampers-with-variabl/)
- Fail-safe optimization of viscous dampers for retrofitting, which considers damper failure scenarios. — [arXiv 2004.03442](https://arxiv.org/pdf/2004.03442)
- Gidaris, I., Taflanidis, A.A. (2015). "Performance assessment and optimization of fluid viscous dampers through life-cycle cost criteria and comparison to alternative design approaches." *Bulletin of Earthquake Engineering* 13:1003–1028. DOI 10.1007/s10518-014-9646-5. [UNVERIFIED]
- Miyamoto et al. (2010) and the 15WCEE follow-up model damper limit states explicitly and show that a modest 125% scaling of a Kobe record triggers them. — DOI 10.1002/eqe.993; [WCEE2012_0327](https://www.iitk.ac.in/nicee/wcee/article/WCEE2012_0327.pdf)
- **ASCE 7-16 Chapter 18**: damping devices must be designed and prototype-tested for the displacements, velocities and forces corresponding to the maximum considered earthquake. Dampers supplement, and cannot replace, the seismic force-resisting system. — [FEMA P-1050 / NEHRP design example copy](https://www.scribd.com/document/462640576/CH16-en-fema-p-1050) (secondary copy); [MCEER 15-0005](https://www.eng.buffalo.edu/mceer-reports/15/15-0005.pdf)
- A practice example: about 20 cycles of MCE-displacement tests were run without degradation of properties. — [Viscous wall damper document](https://www.scribd.com/document/544263306/Viscous-Wall-Damper)
- **[UNVERIFIED] Stroke amplification rules.**
  - ASCE 7-05/-10 §18.2.2.2 (approximately) is recalled to require, where fewer than 4 damping devices per story per principal direction are used, that devices accommodate 130% of the maximum calculated MCE displacement and velocity (and force).
  - ASCE 7-16/-22 use property-modification factors (λ_max/λ_min) on nominal device properties.
  - EN 15129 applies a γ_x amplification on displacement (with reliability factor γ_b). Scozzese et al. state that the stroke and velocity factors differ between codes.
  - The specific 130% figure could not be confirmed from a retrieved source. Check ASCE 7 §18.2.
- **[UNVERIFIED, standard OpenSees materials from background knowledge] Stroke-end modeling toolkit:**
  - `ElasticPPGap` or `ImpactMaterial` (Hertz-damp style) for a contact spring that engages when |u_d| ≥ stroke + cushion.
  - `MinMax` wrapper to drop the damper's force to zero once a deformation or force limit is exceeded (rupture).
  - `Parallel`/`Series` material combinations.
  - Nonlinear truss or force-based brace elements (e.g., with `Steel02` and corotational geometry for buckling) for the supporting brace and abutment.
  - The `LGap` / pin-gap parameters in ViscousDamper and BilinearOilDamper model lost motion at small amplitudes. — [OpenSeesPy ViscousDamper](https://openseespydoc.readthedocs.io/en/latest/src/ViscousDamper.html)
- In this building, the failure physics was pistons overrunning the stroke (16 mm) and cushion (8 mm) limits, pounding and prying open the U-shaped abutments, and tearing from the central cylinder. — [Xie et al. 2015, J-STAGE](https://www.jstage.jst.go.jp/article/jaabe/14/1/14_181/_article)

### Inferences
- Under the Kelvin model the reconstructed ~70 mm is a "free-stroke" kinematic demand. Physically, the damper cannot exceed 24 mm without:
  - (a) rigid contact that transfers large force into the brace and abutment, which then yield, open or buckle, and
  - (b) once ruptured, loss of first-story damping, which further increases first-story drift.
- A forensic model should therefore output the time of contact, the contact force, and the time of rupture, not only peak deformation. Drift beyond 24 mm is accommodated by abutment and brace deformation and then by a damper-free story.
- Fragility framing: the ratio of demand (~70 mm) to capacity (24 mm) is about 2.9. With typical record-to-record dispersion (β about 0.3–0.5, an assumption and not sourced), this places failure probability near unity for the reconstructed motion, whatever the model refinement. The model refinements mainly change the post-contact force and drift sequence, not the failure verdict, unless they reduce first-story drift by more than about a factor of 2.

### Gaps
- No verified primary text of the current ASCE 7-22 §18 or ASCE 41-17/-23 Chapter 14 stroke-capacity provisions was retrieved.
- No published OpenSees implementation of an "oil damper with cushion and abutment-failure" element matching this building was found.
- Fragility parameters for oil-damper overstroke specifically, as opposed to FVD force failure, were not found.

---

## Q4. Which model improvements would most change the reconstructed mainshock demand, and what data are needed

### Takeaway
The likely ranking is (1) stroke-end contact plus progressive failure, (2) Maxwell series flexibility with a gap, and (3) the relief valve (bilinear). This order is driven by the physics of the measured data and the documented failure mode; no source states it directly.
- Contact and progressive failure govern what happens physically beyond 24 mm and the post-rupture first-story drift.
- The measured amplitude-increasing cd and kd look like lost motion (gap or compliance), not relief.
- A relief valve caps damper force near the rated 200 kN and therefore increases drift compared with an uncapped linear dashpot at high velocity. Its significance depends on whether 70 mm-level velocities exceed the relief velocity, which is very likely for a 2011-level demand.

### Cited Findings
- A relief valve limits excessive damping force. Once relief is reached, the effective c drops to p·Cd, producing a "swelled parallelogram" loop. — [13WCEE 13_1427](https://iitk.ac.in/nicee/wcee/article/13_1427.pdf)
- Maxwell spring stiffness K should represent the combined brace + damper internal stiffness. — [OpenSees ViscousDamper](https://opensees.berkeley.edu/wiki/index.php/ViscousDamper_Material)
- BilinearOilDamper requires K, Cd, Fr, p and the pin-gap length. These are exactly the data to obtain from the manufacturer. — [OpenSees BilinearOilDamper](https://opensees.berkeley.edu/wiki/index.php/BilinearOilDamper_Material)
- End-stroke impact forces and brittle failure at maximum force make the coupled system response brittle. — [Scozzese et al. 2021](https://iris.univpm.it/bitstream/11566/299441/5/STRUCS-D-20-00313_R2.pdf)
- The damage reasoning for this building concluded that the stroke limit was the main cause, through collision with the abutment. — [Xie et al. 2015](https://www.jstage.jst.go.jp/article/jaabe/14/1/14_181/_article)
- Temperature effects are negligible for short-duration seismic loading but matter for long-duration loading. The 2011 Tohoku motion in Sendai lasted more than 2 minutes, so heating should be checked but is probably second-order. — [Makris 1998 Part II](https://ascelibrary.com/doi/10.1061/%28ASCE%290733-9399%281998%29124%3A11%281217%29); [Black & Makris 2007](https://ascelibrary.com/doi/10.1061/%28ASCE%290733-9399%282007%29133%3A5%28566%29); [MDPI Machines](https://mdpi.com/2075-1702/12/6/366)

### Inferences
**Recommended model hierarchy to test (each nested):**
- **M0**: Kelvin, amplitude-independent (current model).
- **M1**: Maxwell (K_b in series with linear Cd), calibrated to the 15 mm test.
- **M2**: M1 + pin gap / lost motion (BilinearOilDamper `gap`), which should reproduce the 4 mm → 15 mm amplitude dependence.
- **M3**: M2 + relief valve (Fr ≈ rated force, for example near 200 kN for the 1st story and 100 kN above, p ≈ 0.01–0.1; values to be confirmed from the manufacturer).
- **M4**: M3 + stroke-end contact at ±16 mm (cushion start) and ±24 mm (hard stop). Contact stiffness comes from the abutment and brace, with yielding, opening or buckling of the U-abutment and brace.
- **M5**: M4 + rupture (MinMax removal at an abutment-failure force or deformation), to reproduce the observed sequence.

**Expected effects:**
- M3 caps force, so drift rises compared with M0.
- M4 sharply raises force transfer and lowers drift locally until abutment failure.
- M5 then raises first-story drift after rupture.
- A Kelvin-model 70 mm "damper deformation" should be reinterpreted as the first-story drift component along the damper axis, not achievable damper stroke.

**Data needed:**
- Manufacturer performance curves: F–v law with relief velocity and force, p, and rated pressure.
- Internal stiffness, oil bulk modulus and pin clearances.
- Cushion stiffness, stroke-end geometry and the abutment/clevis drawings and capacities.
- Brace section and connection details.
- Factory or acceptance test reports at several amplitudes and frequencies, with temperature.
- Remaining-damper re-tests: the measured single-damper data, extended to larger amplitude and with frequency sweeps.
- Post-earthquake damage photos and measurements of abutment opening, to calibrate M4/M5.
- The building's 2011 records and those used by Tong et al. (2023) for joint updating.

**Validation strategy:**
1. Identify M1–M3 on the smaller-earthquake records with UKF or particle filter (where dampers remained within stroke).
2. Forward-predict the mainshock with M4/M5.
3. Check against the damage evidence: timing of the drift-record anomaly, and abutment deformation.

### Gaps
- The relief force, relief velocity and p for the actual dampers are unknown in this session. No public manufacturer data was found.
- No source quantifies how much Maxwell vs Kelvin changes peak drift for this building. That requires running the models.
- Whether the monitored damper in Tong et al. 2023 is the same model or batch as the ruptured first-story units is not determined.
- To fetch the primary papers, these hosts must be allowed in the session's network settings: vibcon.tongji.edu.cn, opensees.berkeley.edu and www.jstage.jst.go.jp.
