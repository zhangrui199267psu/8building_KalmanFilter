# Input-State Estimation, Virtual Sensing, Substructure Identification and ROMs for a Sparsely Instrumented Oil-Damper Building

Scope: methods for identifying an 8-story oil-damper steel building (7-DOF shear model) instrumented at base, 4F and 8F (accelerations), plus force and deformation of one damper at story 1 and one at story 7. The mainshock response was not recorded, but base acceleration was. After the mainshock the story-1 damper was disconnected. Our earlier augmented Kalman filter (AKF) drifted when it estimated the story-1 damper force from 2 accelerations and 1 drift.

How to read this note:
- **Verification legend.** "[verified]" means a web search during this task confirmed the title, venue and DOI (or URL). "[DOI from memory, unverified]" means the bibliographic data comes from the researcher's prior knowledge and could not be checked, because the Crossref and OpenAlex APIs were blocked in this session. These items must be checked before they are cited.
- **Case-specific reasoning.** Statements under "Inferences" are the researcher's technical reasoning about our case. They are not claims taken from the sources.

---

## Q1. Joint input-state estimation: which variant could make story-damper force estimation work, and how to validate it

### Takeaway
The drift we saw is the documented failure mode of AKF and joint input-state filters when they use acceleration-only (or nearly acceleration-only) data, and it has known fixes:
- position-level information, either real displacement/drift or "dummy" zero-displacement measurements;
- an informative prior on the force, such as a GP latent force model with tuned hyperparameters, adaptive noise, or EM-identified noise;
- a dual or smoother formulation.

For our case the structurally stronger fix is not to treat the story-1 damper force as an unknown arbitrary input at all. The damper's own deformation is measured, so the force can be written as a parametric oil-damper (Maxwell/relief-valve) constitutive law driven by the measured or estimated drift. That turns an ill-posed input-estimation problem into a well-posed parameter-estimation problem.

### Cited Findings

**Augmented Kalman filter (AKF)**
- Lourens, Reynders, De Roeck, Degrande & Lombaert (2012), "An augmented Kalman filter for force identification in structural dynamics," *MSSP* 27:446–460, DOI 10.1016/j.ymssp.2011.09.025 [verified]. Method: appends the unknown forces, modelled as a random walk, to the state vector and runs a standard KF.
  - It requires at least one collocated measurement.
  - It is reported to be numerically unstable when only accelerations are measured.
  - Sources: [Semantic Scholar](https://www.semanticscholar.org/paper/An-augmented-Kalman-filter-for-force-identification-Lourens-Reynders/7da51739369e61842834076aa2ee3411d30a594c); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327011003931).

**Dummy displacement measurements**
- Naets, Cuadrado & Desmet (2015), "Stable force identification in structural dynamics using Kalman filtering and dummy-measurements," *MSSP* 50–51:235–248, DOI 10.1016/j.ymssp.2014.05.042 [verified].
  - They analyse why acceleration-only Kalman force estimation is unreliable.
  - Their fix adds position-level dummy measurements that pull the estimate toward an undeformed state, which suppresses low-frequency drift.
  - Sources: [Semantic Scholar](https://www.semanticscholar.org/paper/Stable-force-identification-in-structural-dynamics-Naets-Cuadrado/39509babcf2d85d9d92fac7c93264d8b15b3f842); [ResearchGate](https://www.researchgate.net/publication/264981893_Stable_force_identification_in_structural_dynamics_using_Kalman_filtering_and_dummy-measurements).
  - A 2020 follow-up applies dummy displacement measurements to joint load and parameter identification: [Wang et al., Shock & Vibration 2020](https://www.hindawi.com/journals/sv/2020/8886714/).
- Sparse-constraint (regularized) AKF variants also exist: ["Improved force identification with augmented Kalman filter based on the sparse constraint"](https://ouci.dntb.gov.ua/en/works/lD6o3bo7/). Authors, venue and DOI were not confirmed.

**Gillijns–De Moor (GDF) unbiased minimum-variance filters**
- Gillijns & De Moor (2007a), "Unbiased minimum-variance input and state estimation for linear discrete-time systems," *Automatica* 43(1):111–116, DOI 10.1016/j.automatica.2006.08.002 [verified via publisher/ACM]. Sources: [ACM DL](https://dl.acm.org/doi/10.1016/j.automatica.2006.08.002); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0005109806003189).
  - Academia.edu lists a conflicting DOI (…2006.11.016), but the publisher's DOI is the one above.
- Gillijns & De Moor (2007b), "…with direct feedthrough," *Automatica* 43(5):934–937 [verified title/venue; DOI not confirmed — from memory 10.1016/j.automatica.2006.11.016, unverified]. Source: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0005109807000222).
  - Its state and input estimates are interconnected in a recursive minimum-variance unbiased filter.
- Lourens, Papadimitriou, Gillijns, Reynders, De Roeck & Lombaert (2012), "Joint input-response estimation for structural systems based on reduced-order models and vibration data from a limited number of sensors," *MSSP* [title/authors verified via citing reference lists]. Volume and DOI from memory: 29:310–327, 10.1016/j.ymssp.2012.01.011 [unverified]. Source: [search listing](https://link.springer.com/article/10.1007/s13349-021-00476-x).
  - This is the structural-dynamics adaptation of GDF onto modally reduced models.

**Invertibility conditions and sensor design**
- Maes, Lourens, Van Nimmen, Reynders, De Roeck & Lombaert (2015), "Design of sensor networks for instantaneous inversion of modally reduced order models in structural dynamics," *MSSP* 52–53:628–644 [verified title/venue/pages]. DOI from memory: 10.1016/j.ymssp.2014.07.018 [unverified].
  - It gives conditions for invertibility of linear system models and guidelines for designing sensor networks for system inversion. The key one is that the direct-feedthrough matrix must have full column rank for instantaneous inversion, with no system zeros or transmission zeros causing instability.
  - Sources: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327014003070); [KU Leuven full text](https://lirias.kuleuven.be/server/api/core/bitstreams/dcf3d212-16af-412d-b968-4463fd3bc387/content).
- Maes, Smyth, De Roeck & Lombaert (2016), "Joint input-state estimation in structural dynamics," *MSSP* 70–71:445–466, DOI 10.1016/j.ymssp.2015.07.025 [DOI from memory, unverified].
  - It extends the framework to smoothing (time-delayed estimation) and correlated noise, and covers the case where the inputs are only invertible with a delay.
- A 2020 *MSSP* paper unifies simultaneous input-state estimation with direct feedthrough under an MMSE framework, with experimental validation: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327020304696). Authors and DOI not captured.

**Dual Kalman filter (DKF)**
- Eftekhar Azam, Chatzi & Papadimitriou (2015), "A dual Kalman filter approach for state estimation via output-only acceleration measurements," *MSSP* 60–61:866–886, DOI 10.1016/j.ymssp.2015.02.001 [verified]. Source: [ADS](https://ui.adsabs.harvard.edu/abs/2015MSSP...60..866E/abstract).
  - The authors claim it avoids the drift in estimated input and displacement that is common to joint input-state filters.
- Experimental validation: Eftekhar Azam, Chatzi, Papadimitriou & Smyth (2017), *J. Vib. Control* 23(15), DOI 10.1177/1077546315617672 [verified]. Source: [SAGE](https://journals.sagepub.com/doi/abs/10.1177/1077546315617672).

**Gaussian-process latent force models (GPLFM)**
- Nayek, Chakraborty & Narasimhan (2019), "A Gaussian process latent force model for joint input-state estimation in linear structural systems," *MSSP* 128:497–530, DOI 10.1016/j.ymssp.2019.03.048 [verified DOI; one reference lists pages 1–38]. Sources: [arXiv 1904.00093](https://arxiv.org/abs/1904.00093); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327019302286).
  - The GP prior on the force is written as extra states, which gives an augmented state-space model solved with a KF or RTS smoother.
  - Demonstrated on a 10-DOF shear building and the 76-storey ASCE benchmark.
- Rogers, Worden & Cross (2020), "On the application of Gaussian process latent force models for joint input-state-parameter estimation: with a view to Bayesian operational identification," *MSSP* [accepted manuscript verified at White Rose]. DOI from memory: 10.1016/j.ymssp.2019.106580 [unverified]. Source: [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/157049/1/mssp19_1540_accepted_manuscript.pdf).
- Rogers et al. (2020), "Bayesian joint input-state estimation for nonlinear systems," *Vibration* 3(3), DOI 10.3390/vibration3030020 [verified]. Source: [MDPI](https://doi.org/10.3390/vibration3030020).
- Assessment of alternative covariance functions (Matérn, etc.) for GPLFM joint input-state estimation: [arXiv 2306.16302](https://arxiv.org/html/2306.16302v1).
- GPLFM-based virtual sensing of subsoil strain in offshore monopiles: [arXiv 2207.05901](https://arxiv.org/pdf/2207.05901). Open code: [GitHub GPLFM](https://github.com/joannajzou/GPLFM).

**Bayesian expectation-maximization (BEM) and noise identification**
- Teymouri, Sedehi, Katafygiotis & Papadimitriou (2023), "Input-state-parameter-noise identification and virtual sensing in dynamical systems: a Bayesian expectation-maximization (BEM) perspective," *MSSP* 185:109758 [venue verified; journal DOI not captured, arXiv DOI 10.48550/arXiv.2207.01828]. Source: [arXiv](https://arxiv.org/abs/2207.01828).
  - Noise covariances are identified from data, which addresses the Q/R tuning problem that drives AKF drift.
- An earlier BEM joint input-state paper appeared in *MSSP* (PII S088832702100933X; DOI likely 10.1016/j.ymssp.2021.108602 [unverified]): [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S088832702100933X).
- BEM combined with modal reduction for force and response reconstruction, *J. Eng. Mech.*, DOI 10.1061/JENMDT.EMENG-7023 [verified URL]. Source: [ASCE](https://ascelibrary.org/doi/abs/10.1061/JENMDT.EMENG-7023).

**Unknown-input EKF/UKF (Lei and co-workers)**
- Lei and co-workers' EKF-UI / GKF-UI family:
  - Huang, Rao, Qiu & Lei (2020), "Generalized algorithms for the identification of seismic ground excitations to building structures based on generalized Kalman filtering under unknown input," *Adv. Struct. Eng.*, DOI 10.1177/1369433220906225 [verified]. Source: [SAGE](https://doi.org/10.1177/1369433220906225).
  - Lei et al. (2021), "Identification of model-free hysteretic forces of magnetorheological dampers embedded in buildings under unknown excitations using incomplete structural responses," *SCHM*, DOI 10.1002/stc.2715 [verified]. This is directly analogous to identifying an embedded damper force from incomplete building responses. Source: [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/stc.2715).
  - Lei, Luo & He (2017), "Identification of model-free structural nonlinear restoring forces using partial measurements of structural responses," *Adv. Struct. Eng.*, DOI 10.1177/1369433216646006 [verified]. Source: [SAGE](https://journals.sagepub.com/doi/10.1177/1369433216646006).
- Further Lei-group references [DOI from memory, unverified]:
  - Lei, Jiang & Xu (2012), "Structural damage detection with limited input and output measurement signals," *MSSP* 28:229–243, DOI 10.1016/j.ymssp.2011.07.026 (EKF-UI).
  - Lei, Xia, Erazo & Nagarajaiah (2019), "A novel unscented Kalman filter for recursive state-input-system identification of nonlinear systems," *MSSP* 127:120–135, DOI 10.1016/j.ymssp.2019.03.013 (UKF-UI).
  - Yang, Pan & Huang (2007), "An adaptive extended Kalman filter for structural damage identifications II: unknown inputs," *SCHM* 14(3):497–521, DOI 10.1002/stc.171.

**Adaptive-noise AKF, deconvolution and reviews**
- Adaptive-noise AKF: Vettori, Di Lorenzo, Peeters, Luczak & Chatzi (2023), "An adaptive-noise augmented Kalman filter approach for input-state estimation in structural dynamics," *MSSP* 184:109654, DOI 10.1016/j.ymssp.2022.109654 [DOI from memory, unverified].
- Deconvolution alternatives [DOI from memory, unverified]:
  - Bernal & Ussia (2015), "Sequential deconvolution input reconstruction," *MSSP* 50–51:41–55, DOI 10.1016/j.ymssp.2014.04.015.
  - Review: Sanchez & Benaroya (2014), "Review of force reconstruction techniques," *J. Sound Vib.* 333(14):2999–3018, DOI 10.1016/j.jsv.2014.02.025.
- A 2025 review of Bayesian learning in structural dynamics (filters, GPLFM, virtual sensing): [arXiv 2505.22223](https://arxiv.org/pdf/2505.22223).
- A 2025 "SaPINN" physics-informed network for input-state-parameter estimation under natural-hazard excitation: [arXiv 2511.06621](https://arxiv.org/pdf/2511.06621).

### Inferences (case-specific)

**Why the earlier AKF drifted**
- **No direct feedthrough at the measured floors.** In a shear model the story-1 damper force acts on DOF 1 (and the base). The feedthrough of that force into 4F and 8F absolute acceleration is S_a·M⁻¹·S_p, which is zero because DOF 1 is not instrumented.
  - The Maes et al. (2015) instantaneous-invertibility rank condition therefore fails, and the input can at best be estimated with a delay. The delay is set by the first non-zero Markov parameter C·A^k·B.
  - The input is weakly identifiable at higher frequencies.
  - GDF without feedthrough, or a smoother with a lag of at least a few steps, is the theoretically appropriate structure. A filter (lag 0) is not.
- **Low-frequency (quasi-static) unobservability.** The acceleration-to-force transfer function vanishes at DC, so with a random-walk force model the static and very-low-frequency force components and the displacement are unobservable. That is the Naets/Lourens drift mechanism.
  - One drift channel restores low-frequency observability only if that drift is the drift of story 1, the story where the force acts. A drift at another story leaves a null space.
  - If our "1 drift" was the story-1 damper deformation, the remaining drift points to one of two causes: Q/R mis-tuning (random-walk Q too large), or a mismatch between damper-stroke deformation and story drift. Brace and connection flexibility in series with the oil damper makes damper stroke differ from story drift.
- **The measured validation force contains low-frequency content the filter cannot see.** The measured story-1 force is a strong validation target, but any unobservable component will show up as a bias against it.

**Candidate fixes, ranked by expected payoff**
1. **Parametric damper model instead of a free input.** Replace the unknown input by an oil-damper constitutive model, f = Maxwell(k_b, c_d, relief force/velocity, post-relief c), driven by the story-1 relative velocity. Then estimate the parameters by UKF/EKF parameter augmentation or batch Bayesian (MAP/MCMC) using 4F/8F accelerations plus the story-1 deformation.
   - The force then becomes a predicted output and can be validated against the measured force. The parameter is time-invariant and not subject to drift.
   - Lei et al. 2021 (model-free MR-damper force) is the closest unknown-input analogue. The parametric route is better posed.
   - The measured story-7 damper force and deformation give a direct, independent test of the identified constitutive law.
2. **GPLFM with a Matérn-3/2 or 5/2 prior plus an RTS smoother.** Give it a finite length scale and a bounded variance, which stops random-walk drift. Learn the hyperparameters by marginal likelihood or EM (Nayek 2019; Rogers 2020; Teymouri 2023). Include the story-1 deformation channel, and add a weak dummy-displacement pseudo-measurement on story-1 drift (Naets 2015) only if the deformation sensor is unavailable.
3. **Dual KF (Eftekhar Azam 2015) or GDF with a smoothing lag (Maes 2016)** as comparison baselines.
4. **Sparse or Tikhonov-regularized batch deconvolution** over the full record, with an L-curve or GCV choice of regularization parameter. This is a deterministic cross-check.

**Validation protocol**
- Hold out the measured story-1 force. Report time-domain NRMSE and the peak error.
- Report band-limited spectral error ratios. This separates the unobservable band below about 0.2·f1 from the observable band.
- Check innovation whiteness and the normalized innovation squared (NIS) test.
- Run sensitivity tests on Q/R and on the length scale.
- Run leave-one-sensor-out checks, for example predicting 8F acceleration from base + 4F + damper data.
- Predict the story-7 damper force as an independent virtual-sensor test.
- Repeat across several aftershocks of different intensity.

### Gaps
- The DOIs for Gillijns & De Moor 2007b, Lourens et al. 2012 (MSSP 29), Maes et al. 2015/2016, Rogers et al. 2020 and Teymouri et al. 2023 (journal) could not be confirmed online.
- No paper was found that estimates an **oil-damper force in a building from earthquake records with a joint input-state filter**. The closest is the MR-damper work by Lei et al. 2021. A targeted search of Japanese literature (AIJ journals, e.g., Kasai and co-workers on damper-building identification) was not done.

---

## Q2. Substructure identification of buildings

### Takeaway
Substructure identification began with Koh et al. (1991) and was developed by Yun & Lee, Hou et al., Zhang & Johnson, and Lei et al. It is well suited to our sensor layout. For a shear model, the stories above an instrumented floor are driven exactly by that floor's absolute acceleration, so stories 5–8 can be identified with 4F acceleration as input and 8F acceleration plus the story-7 damper channels as outputs, and stories 1–4 with base input and 4F output.

The main pitfalls are:
- noise in the measured interface acceleration that is used as input (errors-in-variables bias);
- integration drift of interface velocity and displacement;
- poor identifiability of individual-story parameters inside a substructure that has only one output.

### Cited Findings

**Origin and early methods**
- Koh, See & Balendra (1991), "Estimation of structural parameters in time domain: a substructure approach," *EESD* 20(8):787–801, DOI 10.1002/eqe.4290200806 [verified]. Source: [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/eqe.4290200806).
  - EKF with weighted global iteration on subsystems, with and without overlapping members.
  - It studies how noise and the required response observations affect identification.
- Koh, Hong & Liaw (2003), "Substructural and progressive structural identification methods," *Eng. Struct.* 25(12):1551–1563 [title verified via [Semantic Scholar](https://www.semanticscholar.org/paper/Substructural-and-progressive-structural-methods-Koh-Hong/c2db82296b6f368712373ee238174700f1c14d57); DOI from memory 10.1016/S0141-0296(03)00122-1, unverified].
- Yun & Lee (1997), "Substructural identification for damage estimation of structures," *Structural Safety* 19(1):121–140 [DOI from memory 10.1016/S0167-4730(96)00024-6, unverified].
- Hou, Jankowski & Ou (2011), "A substructure isolation method for local structural health monitoring," *SCHM* 18(6):601–618 [DOI from memory 10.1002/stc.393, unverified].
  - Virtual supports and fixed boundaries are constructed numerically from measured responses.

**Zhang & Johnson series (shear structures)**
- Zhang & Johnson (2013), "Substructure identification for shear structures with nonstationary structural responses," *J. Eng. Mech.* 139(12):1769–1779, DOI 10.1061/(ASCE)EM.1943-7889.0000626 [verified]. Source: [ASCE](https://ascelibrary.org/doi/10.1061/(ASCE)EM.1943-7889.0000626).
  - It identifies story stiffness and damping from the top story down.
- Companion papers:
  - "Substructure identification for shear structures I," *SCHM* 2013, DOI 10.1002/stc.1497 [verified]. Source: [ResearchGate](https://www.researchgate.net/publication/264722468_Substructure_identification_for_shear_structures_I_Substructure_identification_method).
  - Cross-power spectral density method, *Smart Mater. Struct.* 21(5):055006 (2012), DOI 10.1088/0964-1726/21/5/055006 [verified]. Source: [OSTI](https://www.osti.gov/etdeweb/biblio/22181690).
  - Experimental verification on shear buildings, DOI 10.1061/(ASCE)EM.1943-7889.0000929 [verified]. Source: [ASCE](https://doi.org/10.1061/(ASCE)EM.1943-7889.0000929).
  - Extension to plane frames. Source: [Semantic Scholar](https://www.semanticscholar.org/paper/Substructure-identification-for-plane-frame-Zhang-Johnson/020a9e4c18055449bf772623cba754b4e5ba7f74).

**Lei and co-workers (unknown interface forces)**
- Lei et al. treat interface forces between sub-buildings as additional unknown inputs and estimate them by an extended Kalman estimator, *Sci. China Tech. Sci.* (2014), DOI 10.1007/s11431-014-5755-2 [verified]. Source: [Springer](https://link.springer.com/article/10.1007/s11431-014-5755-2).
- "Substructural identification with weighted global iteration considering unknown interfacial forces and external excitation" (EKF-SSI-UIF), *Measurement* 2021 [verified URL; DOI not captured]. Source: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0263224121005157).
- Parallel substructure identification of linear and nonlinear structures using only partial output measurements, *J. Eng. Mech.*, DOI 10.1061/(ASCE)EM.1943-7889.0002117 [verified]. Source: [ASCE](https://ascelibrary.org/doi/10.1061/(ASCE)EM.1943-7889.0002117).
- Lei et al. (2025), "Substructural damage identification by reduced-order substructural boundaries and improved particle filter with unknown input for non-Gaussian measurement noises," *SCHM*, DOI 10.1155/stc/8548188 [verified]. Source: [Wiley](https://onlinelibrary.wiley.com/doi/10.1155/stc/8548188).

**Related applications**
- Substructural damage identification with an adaptive KF (Xing et al. 2014), *J. Civil Struct. Health Monit.*, DOI 10.1007/s13349-013-0054-3 [verified]. Source: [Springer](https://link.springer.com/article/10.1007/s13349-013-0054-3).
- Strain prediction at unmeasured locations of a substructure from sparse response-only measurements, *J. Civil Struct. Health Monit.* (2021), DOI 10.1007/s13349-021-00476-x [verified]. Source: [Springer](https://link.springer.com/article/10.1007/s13349-021-00476-x).

### Inferences (case-specific)

**Exact decomposition for our layout**
- The sensor layout gives an exact shear-model decomposition:
  - **Substructure A:** stories 1–4, input = base acceleration, output = 4F acceleration plus the story-1 damper force/deformation.
  - **Substructure B:** stories 5–8, input = 4F acceleration, output = 8F acceleration plus the story-7 damper force/deformation.
- In substructure B the story-7 damper force is a measured quantity. It can be used either as a known input, which removes the damper from the unknowns, or as an output that constrains the damper model.
- For a shear model no unknown interface force is needed, because the story-5 force depends only on 4F and 5F relative motion. That contrasts with the Lei-style frameworks needed for frames or 3D models.

**Benefits**
- Fewer parameters per estimation problem, which gives better conditioning.
- Damage, or a configuration change such as the story-1 damper disconnection, is localized to substructure A, while B serves as a control.
- B can be identified both before and after the disconnection to check that its parameters do not change. That is a useful consistency check for the paper.

**Pitfalls**
- **Errors-in-variables.** Using measured 4F acceleration as input means its noise enters as process input, which biases damping estimates. Mitigations: total-least-squares-style treatment, or including input noise in Q.
- **Single output per substructure.** With one acceleration output for four stories, the individual story stiffnesses inside a substructure are not uniquely identifiable without priors such as a mass distribution and stiffness ratios from design. Report identifiability, for example the Fisher-information rank or posterior correlations.
- **Inconsistency between substructure and global models.** Parameters identified separately must reproduce global modes. Check this against the full-model modal frequencies.
- **Non-shear behaviour.** Flexural (axial-column) deformation in an 8-story steel frame breaks the exact shear decomposition. This is a model-form error; see Q3.

### Gaps
- The bibliographic data for Yun & Lee 1997, Hou et al. 2011 and Koh et al. 2003 are from memory.
- Wang/Xu-group substructural work (e.g., Xu, He et al. on model-free nonlinear restoring force with substructuring) was not retrieved, so no citation is given.
- No paper was found that applies substructure identification to a **damper-equipped building with a damper removed mid-life**.

---

## Q3. Reduced-order modelling and model-form error

### Takeaway
Modal reduction and CMS (Craig–Bampton) are the standard ROMs that make Bayesian updating of large FE models tractable (Papadimitriou & Papadioti 2013). POD and parametric MOR extend them to nonlinear and parameter-dependent cases.

A 7-DOF shear model is itself an extreme ROM of the 3D steel frame: lumped floor mass, rigid diaphragm, no flexural or torsional modes. Its model-form error should be quantified explicitly, by one of:
- a Kennedy–O'Hagan discrepancy term;
- an embedded model-error formulation;
- inflated, correlated prediction-error covariance.

Otherwise the identified story stiffness and damping, including the damper parameters, absorb the error and become biased.

### Cited Findings

**CMS and model reduction for updating**
- Papadimitriou & Papadioti (2013), "Component mode synthesis techniques for finite element model updating," *Computers & Structures* 126:15–28, DOI 10.1016/j.compstruc.2012.10.018 [verified]. Note: the journal is *Computers & Structures*, not *Probabilistic Engineering Mechanics* as suggested in the brief. Sources: [ACM DL](https://dl.acm.org/doi/10.1016/j.compstruc.2012.10.018); [author PDF](http://heraclitus.uth.gr/main/sites/default/files/phd_public_uploads/1-s2.0-S0045794912002520-main.pdf).
  - CMS carries out repeated re-analyses in a much smaller space of generalized coordinates.
  - The demonstration is a bridge FE model with a very large number of DOFs.
- On the potential of dynamic substructuring methods for model updating: [arXiv 2006.16596](https://arxiv.org/pdf/2006.16596).
- [DOI from memory, unverified]:
  - Craig & Bampton (1968), "Coupling of substructures for dynamic analyses," *AIAA J.* 6(7):1313–1319, DOI 10.2514/3.4741.
  - Jensen, Millas, Kusanovic & Papadimitriou (2014), "Model-reduction techniques for Bayesian finite element model updating using dynamic response data," *CMAME* 279:301–324, DOI 10.1016/j.cma.2014.06.032.

**POD and parametric MOR**
- [DOI from memory, unverified]:
  - Kerschen, Golinval, Vakakis & Bergman (2005), "The method of proper orthogonal decomposition for dynamical characterization and order reduction of mechanical systems: an overview," *Nonlinear Dyn.* 41:147–169, DOI 10.1007/s11071-005-2803-2.
  - Benner, Gugercin & Willcox (2015), "A survey of projection-based model reduction methods for parametric dynamical systems," *SIAM Rev.* 57(4):483–531, DOI 10.1137/130932715.
  - Vlachas, Tatsis, Agathos, Brink & Chatzi (2021), "A local basis approximation approach for nonlinear parametric model order reduction," *J. Sound Vib.* 502:116055, DOI 10.1016/j.jsv.2021.116055.
- Modal reduction inside input-state estimation:
  - Maes et al. 2015 (modally reduced models) [verified title], [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327014003070).
  - BEM plus modal reduction, *J. Eng. Mech.*, DOI 10.1061/JENMDT.EMENG-7023 [verified], [ASCE](https://ascelibrary.org/doi/abs/10.1061/JENMDT.EMENG-7023).

**Model-form error and discrepancy**
- Kennedy–O'Hagan and successors [DOI from memory, unverified]:
  - Kennedy & O'Hagan (2001), "Bayesian calibration of computer models," *JRSS-B* 63(3):425–464, DOI 10.1111/1467-9868.00294.
  - Brynjarsdóttir & O'Hagan (2014), "Learning about physical parameters: the importance of model discrepancy," *Inverse Problems* 30:114007, DOI 10.1088/0266-5611/30/11/114007. It shows that ignoring discrepancy biases the physical parameters.
  - Sargsyan, Huan & Najm (2019), "Embedded model error representation for Bayesian model calibration," *Int. J. Uncertainty Quantification* 9(4):365–394.
  - Simoen, Papadimitriou & Lombaert (2013), "On prediction error correlation in Bayesian model updating," *J. Sound Vib.* 332(18):4136–4152, DOI 10.1016/j.jsv.2013.03.019.
- Building-specific example (from memory, unverified): Ghahari, Sargsyan, Çelebi & Taciroglu (2022), "Quantifying modeling uncertainty in simplified beam models for building response prediction," *SCHM* 29(11):e3078, DOI 10.1002/stc.3078. It applies embedded model error to simplified (Timoshenko-beam) building models identified from earthquake records. This makes it the closest analogue to treating a shear model as a ROM.
- Kalman methods often assume a fixed stiffness matrix and static conditions, which makes them unsuitable for nonlinear behaviour. This limitation motivates hybrid and learning approaches: [hybrid model–data reconstruction, ResearchGate](https://www.researchgate.net/publication/378934912_A_hybrid_model-data_method_for_seismic_response_reconstruction_of_instrumented_buildings).

### Inferences (case-specific)

**When the 7-DOF shear model is a valid ROM**
- It is a valid ROM of a 3D FE model when four conditions hold:
  - rigid diaphragms;
  - negligible torsion, because the sensors are on one line or at the centre;
  - column axial (flexural) deformation small relative to shear racking;
  - the response dominated by the first two or three translational modes.
- This can be tested quantitatively in three steps:
  1. Condense a 3D or 2D frame FE model by static (Guyan) condensation onto the floor lateral DOFs, giving a full 8×8 coupled stiffness, or 7×7 if the roof is lumped.
  2. Compare it with the tri-diagonal shear stiffness. The off-tridiagonal energy fraction is a measure of non-shear behaviour.
  3. Compare the modal frequencies and MAC of the two models.

**Recommended treatment of model-form error**
- **Additive, frequency-dependent discrepancy on the 4F/8F accelerations.** For example, a GP in the time or frequency domain, or a correlated prediction-error covariance in the sense of Simoen et al. 2013.
- **Embedded error in story stiffness.** Story stiffness is treated as random with a learned variance, à la Sargsyan/Ghahari. This propagates naturally into predictions of the unrecorded mainshock.

**Nonlinear ROM**
- The only strong nonlinearity is the oil-damper relief valve, which is localized. A hybrid "linear shear ROM + local nonlinear damper element" is preferable to a POD or neural ROM.

### Gaps
- No paper was found that specifically quantifies the shear-building model-form error for a damper-equipped steel building.
- Bibliographic data for most items in this section are from memory, apart from Papadimitriou & Papadioti 2013, which was verified.

---

## Q4. Response reconstruction (virtual sensing) when records are missing

### Takeaway
Virtual sensing methods fall into three families:
- **Modal expansion and kriging**, which are fast but need good mode shapes.
- **Kalman-type methods** (Papadimitriou et al. 2011; Lourens et al. 2012; Kullaa), which are the most widely used and give uncertainty.
- **Data-driven or physics-guided ML** (GP regression, PhyCNN, neural EKF), which needs training events.

Our mainshock situation is unusual: the base input is known and every structural channel is missing. "Virtual sensing" therefore becomes **model-based forward prediction with uncertainty propagation**, using a model identified from other events and adjusted for the configuration of each period. The story-1 damper was connected during the mainshock and disconnected afterwards. Credible reconstruction hinges on validating the predictor on events where the outputs are known.

### Cited Findings

**Kalman-based virtual sensing**
- Papadimitriou, Fritzen, Kraemer & Ntotsios (2011), "Fatigue predictions in entire body of metallic structures from a limited number of vibration sensors using Kalman filtering," *SCHM* 18(5):554–573 [verified title/volume/pages; DOI from memory 10.1002/stc.395, unverified]. Source: [search listing](https://link.springer.com/chapter/10.1007/978-3-319-04552-8_4).
  - It compares KF, kriging and modal expansion for full-field estimation.
- Lourens et al. 2012 joint input-response estimation; see Q1.

**Kullaa**
- Kullaa (2016), "Virtual sensing of structural vibrations using dynamic substructuring," *MSSP* 79:203–, DOI 10.1016/j.ymssp.2016.02.045 [verified]. Source: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327016000960).
  - It compares model-based (modal expansion) and data-based (GP regression) virtual sensing.
- Kullaa (2018), "Bayesian virtual sensing in structural dynamics," *MSSP*, DOI 10.1016/j.ymssp.2018.06.010 [verified]. Source: [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327018303467).
- Kullaa (2017), Procedia Eng., DOI 10.1016/j.proeng.2017.09.138 [verified]. Source: [Mendeley](https://www.mendeley.com/catalogue/c9e816fa-6ea6-3c5c-be7d-30144033aa7b/).

**Other model-based reconstruction**
- Strain estimation with a KF under non-zero-mean input, experimental validation. Source: [KoreaScience](https://koreascience.or.kr/article/JAKO201507158234638.page).
- Bernal & Nasseri, "An approach for response reconstruction in seismic applications," SMIP09 seminar [verified PDF]. Source: [PDF](https://www.researchgate.net/profile/Dionisio_Bernal/publication/289644147_An_approach_for_response_reconstruction_in_seismic_applications/links/5f07485a4585155050985819/An-approach-for-response-reconstruction-in-seismic-applications.pdf).
- **Nonlinear model-based observer (Van Nuys hotel).** It combines a nonlinear FE model with acceleration data to reconstruct full building response, including drifts, demand-to-capacity ratios and element dissipated energy. Source: [arXiv 2002.12426](https://arxiv.org/pdf/2002.12426).
  - A companion paper on performance-based post-earthquake decisions for instrumented buildings: [arXiv 2002.11702](https://arxiv.org/pdf/2002.11702).

**Learning-based reconstruction**
- Physics-guided neural network that reconstructs non-instrumented floor responses from base and roof records, compared against Kalman and transmissibility methods (2025): [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S2352710225032097).
- Hybrid model–data seismic response reconstruction for instrumented buildings: [ResearchGate](https://www.researchgate.net/publication/378934912_A_hybrid_model-data_method_for_seismic_response_reconstruction_of_instrumented_buildings).
- Neural extended Kalman filter trained on CESMD records of a six-story San Bernardino hotel: [arXiv 2210.04165](https://arxiv.org/pdf/2210.04165).
- EKF-SINDy: [arXiv 2404.07536](https://arxiv.org/pdf/2404.07536).
- Diffusion-model data fusion for full-range response reconstruction: [arXiv 2502.00795](https://arxiv.org/pdf/2502.00795).
- Calibrated probabilistic virtual sensing under changing operating conditions (MoRF-AST, 2026): [arXiv 2608.24531](https://arxiv.org/pdf/2608.24531).
- Comparison of model-based and data-based virtual sensing for SHM: [ResearchGate](https://www.researchgate.net/publication/376526461_On_the_use_of_model-based_versus_data-based_approaches_for_virtual_sensing_in_SHM).
- From memory, unverified: Zhang, Liu & Sun (2020), "Physics-guided convolutional neural network (PhyCNN) for data-driven seismic response modeling," *Eng. Struct.* 215:110704, DOI 10.1016/j.engstruct.2020.110704.

**Ground-motion and building identification under unknown or sparse input**
- Identification of multistory shear buildings under unknown earthquake excitation from partial outputs, numerical and experimental. Source: [ResearchGate](https://www.researchgate.net/publication/260409241_Identification_of_multistory_shear_buildings_under_unknown_earthquake_excitation_using_partial_output_measurements_Numerical_and_experimental_studies).
- Ground motion estimation from absolute floor accelerations. Source: [ResearchGate](https://www.researchgate.net/publication/356816002_Earthquake_ground_motion_estimation_for_buildings_using_absolute_floor_acceleration_response_data).
- **Sparse-instrumentation framework.** It uses flexible-base Timoshenko beam models with an EKF for joint state, parameter and input estimation, validated on records from Millikan Library and the ANX building in Japan. This was reported in search-result summaries only; the primary paper was not retrieved, so its authors and DOI are unconfirmed.

### Inferences (case-specific)

**Reconstruction recipe for the missing mainshock**
1. Identify the model, including a parametric story-1 and story-7 oil-damper law and a discrepancy model, from events where the story-1 damper was still connected. Those are foreshocks, or any pre-mainshock records if they exist.
2. If only post-mainshock records exist, identify the frame and the story-7 damper from those records. Then reinsert the story-1 damper using the law identified at story 7 and the measured story-1 damper data from before the disconnection, if any.
3. Propagate the parameter posterior and model error with the recorded base acceleration. The outputs are the 4F/8F accelerations, all story drifts and damper forces, with credible bands.
4. Check whether the mainshock exceeded the relief-valve threshold or stiffness-degradation levels seen in the calibration events. That is extrapolation, and it must be flagged.

**Validation by "pseudo-missing" tests**
- On every recorded event, hide 4F and 8F and predict them from the base alone.
- Report the error as a function of event intensity (PGA or peak drift). This shows the extrapolation trend toward the mainshock amplitude, which is a form of transfer across earthquakes.
- For physical consistency, compare the predicted mainshock drift against any post-event residual deformation or damage observations. Damper stroke markers or inspection data would serve.

### Gaps
- No published building case was found in which a **missing mainshock structural response was reconstructed from a recorded base motion and a model identified from other events**, with a damper configuration change.
- The Van Nuys and NEESWood-type studies reconstruct unmeasured locations during a recorded event, not an unrecorded event. A literature gap like this is a potential novelty claim, but it should be confirmed with a targeted search (CESMD/SMIP proceedings, AIJ).

---

## Q5. Recommendation: what would most strengthen the paper

### Takeaway
Highest value for the lowest risk comes from three additions:
1. **Parametric damper identification** in place of free-force AKF, validated against the measured story-1 and story-7 damper forces.
2. **Substructure identification** (stories 1–4 from base→4F, stories 5–8 from 4F→8F), compared before and after the story-1 damper disconnection.
3. **Mainshock reconstruction with uncertainty**, validated by pseudo-missing tests across events.

A GPLFM smoother or dual KF should be reported as the improved input-estimation baseline. It shows that the earlier AKF failure is understood (no feedthrough, low-frequency unobservability) rather than an unexplained negative result.

### Cited Findings
- AKF drift with acceleration-dominated data is documented, and it is fixed by position-level information or by a better input prior. Sources: Naets et al. 2015 ([ResearchGate](https://www.researchgate.net/publication/264981893_Stable_force_identification_in_structural_dynamics_using_Kalman_filtering_and_dummy-measurements)); Eftekhar Azam et al. 2015 ([ADS](https://ui.adsabs.harvard.edu/abs/2015MSSP...60..866E/abstract)); Nayek et al. 2019 ([arXiv](https://arxiv.org/abs/1904.00093)).
- Invertibility depends on sensor placement relative to the input locations. Source: Maes et al. 2015 ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0888327014003070)).
- Damper forces embedded in buildings can be identified from incomplete responses. Source: Lei et al. 2021 ([Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/stc.2715)).
- Top-down substructure identification of shear structures is established. Source: Zhang & Johnson 2013 ([ASCE](https://ascelibrary.org/doi/10.1061/(ASCE)EM.1943-7889.0000626)).
- Noise parameters can be identified from data instead of hand-tuned. Source: Teymouri et al. 2023 ([arXiv](https://arxiv.org/abs/2207.01828)).

### Inferences (prioritized plan with data needs and outputs)

| # | Method | Data required | Expected output | Effort/risk |
|---|---|---|---|---|
| 1 | Parametric oil-damper (Maxwell + relief) identification inside a UKF, or batch Bayesian (MAP + Laplace/MCMC) | Base, 4F, 8F accelerations; story-1 deformation (input to the damper law); measured story-1/-7 forces kept for validation | Damper parameters with posterior; predicted vs measured damper force (NRMSE, hysteresis loops); story-1 vs story-7 law consistency | Low–medium; high payoff |
| 2 | Substructure ID: A (1–4: base→4F) and B (5–8: 4F→8F, story-7 damper force known) | Same; events before and after the disconnection | Story stiffness/damping per substructure; B unchanged across the disconnection (control); A shows the damper removal | Low; strong narrative |
| 3 | Improved input estimation baseline: GPLFM (Matérn) + RTS smoother with EM/ML hyperparameters, and/or dual KF, GDF with a smoothing lag | Same, story-1 drift included | Story-1 force estimate with credible band; band-wise error showing the observable vs unobservable range; explanation of the AKF failure via feedthrough/observability analysis (rank of J, Markov parameters, transfer function at low frequency) | Medium |
| 4 | Model-form error: correlated prediction error or GP discrepancy; optional check against a condensed 2D/3D FE model | Design drawings or an FE model (for the condensation check) | Discrepancy magnitude; de-biased parameters; quantitative statement of when the shear ROM is adequate | Medium |
| 5 | Mainshock reconstruction: forward UQ with the recorded base motion, story-1 damper reinstated | Identified model and posterior; mainshock base record | Peak drifts, accelerations, damper forces and strokes with credible intervals; flag if outside the calibrated amplitude range | Low once 1–4 are done |
| 6 | Validation suite: hold out the measured force; leave-one-sensor-out; pseudo-missing per event; innovation whiteness/NIS | All events | Validation tables; error vs intensity trend | Low |

Further notes on the plan:
- **Optional extension:** physics-guided ML or transfer learning (PhyCNN, neural EKF). This only makes sense with many recorded events. With few events it adds risk without clear benefit over item 5.
- **Expected headline for the paper:** "free-input AKF is structurally ill-posed for this layout (no feedthrough at story 1, low-frequency unobservability); a constitutive-model formulation plus substructuring makes damper identification well-posed and validated against measured damper force, enabling credible reconstruction of the unrecorded mainshock with quantified uncertainty."

### Gaps
- The expected accuracy gains are inferences, not results from the literature.
- Whether pre-mainshock (foreshock) records with the story-1 damper connected exist is unknown. It determines whether item 5 is interpolation or extrapolation in configuration.
- Several DOIs are flagged above as unverified and need checking: Crossref was blocked in this session.
