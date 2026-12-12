# Bayesian Model Updating and Uncertainty Quantification for Post-Earthquake Assessment of a Damped Building from Sparse Records

Scope: an 8-story steel building with oil dampers, a 7-DOF shear model with explicit dampers, 4 channels (2 floor accelerations and 2 damper deformations), 6 earthquake records (2005-2015), and an unknown mainshock response (only the base input was recorded). The aims are (i) parameter UQ, (ii) propagation to the mainshock demand and P(exceedance), (iii) model class selection between "damper lost" and "frame softened", and (iv) amplitude-dependent parameters.

**How the items were verified (read this first).** During this session doi.org, arxiv.org and university PDF hosts could not be reached from the sandbox. Only web-search snippets and indexed repository records were available. Items are tagged as follows:
- **[V]**: the citation or DOI was confirmed in this session from a repository or indexed record.
- **[K]**: taken from the researcher's prior knowledge. This includes standard, widely cited references whose DOIs follow the usual ASCE or Elsevier patterns. These were *not re-verified this session* and should be checked before formal citation.

---

## Q1. Foundations and algorithms: what methods exist, and what are their strengths, limits and costs?

### Takeaway
The best-established route for this problem is the Beck-school framework:
- a Bayesian "probability-logic" likelihood built from time-domain prediction errors;
- posterior sampling plus evidence computed in one run with TMCMC (or the improved variants BASIS and TEMCMC);
- hierarchical Bayesian modelling (HBM) on top, to pool 6 events while letting parameters vary from event to event, for example with amplitude.

With a 7-DOF shear model, one forward simulation costs milliseconds. Direct sampling with roughly 10^4-10^5 model runs per model class is therefore affordable, and surrogates are optional rather than required.

### Cited Findings

**Foundational framework**
- Beck & Katafygiotis (1998), "Updating models and their uncertainties. I: Bayesian statistical framework", J. Eng. Mech. 124(4):455-461, doi:10.1061/(ASCE)0733-9399(1998)124:4(455). This paper sets out the framework of model class, prediction-error likelihood, posterior, asymptotic (Laplace-type) approximation, and robust predictive PDF. The companion paper on identifiability is Katafygiotis & Beck (1998), J. Eng. Mech. 124(4):463-467. **[K]** — [DOI](https://doi.org/10.1061/(ASCE)0733-9399(1998)124:4(455))
- Beck & Au (2002), "Bayesian updating of structural models and reliability using Markov chain Monte Carlo simulation", J. Eng. Mech. 128(4):380-391, doi:10.1061/(ASCE)0733-9399(2002)128:4(380). It uses adaptive Metropolis-Hastings with simulated-annealing-like intermediate PDFs for unidentifiable or multimodal posteriors, and updates reliability (posterior failure probability) directly. **[K]** — [DOI](https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380))
- Beck (2010), "Bayesian system identification based on probability logic", Struct. Control Health Monit. 17(7):825-847, doi:10.1002/stc.424. This is the conceptual review: the prediction-error model as a probability model, robust predictions, model class selection, and the Ockham factor. **[K]** — [DOI](https://doi.org/10.1002/stc.424)
- Yuen (2010), *Bayesian Methods for Structural Dynamics and Civil Engineering*, Wiley, doi:10.1002/9780470824566. This textbook covers model class selection, modal and time-domain updating, and real-time updating. **[K]** — [DOI](https://doi.org/10.1002/9780470824566)

**Samplers**
- Ching & Chen (2007), "Transitional Markov chain Monte Carlo method for Bayesian model updating, model class selection, and model averaging", J. Eng. Mech. 133(7):816-832, doi:10.1061/(ASCE)0733-9399(2007)133:7(816). It moves through tempered intermediate PDFs from prior to posterior. The product of the mean plausibility weights gives an estimate of the log-evidence as a by-product. It parallelises easily. **[K]** — [DOI](https://doi.org/10.1061/(ASCE)0733-9399(2007)133:7(816))
- Muto & Beck (2008) applied TMCMC to Masing hysteretic models with seismic data. They showed identification and model class selection remain possible "even when the class of models is unidentifiable based on the data". The paper is "Bayesian updating and model class selection for hysteretic structural models using stochastic simulation", J. Vib. Control 14(1-2):7-34, doi:10.1177/1077546307079400. **[V]** — [Caltech Authors](https://authors.library.caltech.edu/18236)
- Betz, Papaioannou & Straub (2016), "Transitional Markov chain Monte Carlo: observations and improvements", J. Eng. Mech. 142(5):04016016, doi:10.1061/(ASCE)EM.1943-7889.0001066. It found TMCMC evidence estimates to be biased and proposed corrected tempering (a target coefficient of variation of the weights), better proposal scaling, and burn-in. **[K]** — [DOI](https://doi.org/10.1061/(ASCE)EM.1943-7889.0001066)
- Wu, Angelikopoulos, Papadimitriou & Koumoutsakos proposed BASIS (Bayesian Annealed Sequential Importance Sampling), a method "that removes the bias of the original TMCMC and at the same time increases its parallel efficiency". **[V for existence; exact citation K]** It appeared in ASCE-ASME J. Risk Uncertainty Eng. Syst. Part B (2018). The DOI was not verified. — [Harvard CSE-lab sampling page](https://cse-lab.seas.harvard.edu/research-numerics-sampling-algorithms)
- Lye, Cicirello & Patelli (2022), "An efficient and robust sampler for Bayesian inference: Transitional Ensemble Markov Chain Monte Carlo", MSSP 167(B):108471, doi:10.1016/j.ymssp.2021.108471. It replaces the MH move in TMCMC with the affine-invariant ensemble sampler. The authors report it "could be significantly faster than standard TMCMC on badly scaled and highly skewed distributions". It was validated on numerical benchmarks and an experimental aluminium frame. **[V]** — [Strathprints](https://strathprints.strath.ac.uk/id/eprint/78598); [TU Delft](https://research.tudelft.nl/en/publications/an-efficient-and-robust-sampler-for-bayesian-inference-transition)
- Cheung & Beck (2009), "Bayesian model updating using hybrid Monte Carlo simulation with application to structural dynamic models with many uncertain parameters", J. Eng. Mech. 135(4):243-255. It uses gradient-based Hamiltonian MC for high-dimensional parameter spaces. **[K]**
- Del Moral, Doucet & Jasra (2006), "Sequential Monte Carlo samplers", J. R. Stat. Soc. B 68(3):411-436, doi:10.1111/j.1467-9868.2006.00553.x. This is the general SMC-sampler theory that TMCMC and BASIS are special cases of. **[K]** — [DOI](https://doi.org/10.1111/j.1467-9868.2006.00553.x)
- Straub & Papaioannou (2015), "Bayesian updating with structural reliability methods" (BUS), J. Eng. Mech. 141(3):04014134, doi:10.1061/(ASCE)EM.1943-7889.0000839. It recasts Bayesian updating as a reliability problem solved with Subset Simulation, which pairs naturally with rare-event P(exceedance). **[K]** — [DOI](https://doi.org/10.1061/(ASCE)EM.1943-7889.0000839)

**Prediction-error modelling**
- Simoen, Papadimitriou & Lombaert (2013), "On prediction error correlation in Bayesian model updating", J. Sound Vib. 332(18):4136-4152, doi:10.1016/j.jsv.2013.03.019. Ignoring spatial or temporal correlation of the errors gives overconfident (too narrow) posteriors. The paper also shows how to include correlation. **[K]** — [DOI](https://doi.org/10.1016/j.jsv.2013.03.019)
- Kennedy & O'Hagan (2001), "Bayesian calibration of computer models", J. R. Stat. Soc. B 63(3):425-464, doi:10.1111/1467-9868.00294. This is the model-discrepancy (GP bias) formulation. **[K]** — [DOI](https://doi.org/10.1111/1467-9868.00294)
- In classical Bayesian model updating, "the prediction error is assumed as a stationary, zero-mean Gaussian white noise process". The adaptive variational Bayes (VB) approach of Nabiyan et al. (2023, Frontiers in Built Environment, doi:10.3389/fbuil.2023.1143597) instead jointly approximates the posterior of the parameters and of the prediction-error statistics. It was verified on nonlinear cases with time-variant noise. **[V]** — [Frontiers](https://frontiersin.org/articles/10.3389/fbuil.2023.1143597/full)

**Hierarchical Bayesian modelling (HBM) across datasets**
- Behmanesh, Moaveni, Lombaert & Papadimitriou (2015), "Hierarchical Bayesian model updating for structural identification", MSSP 64-65:360-376, doi:10.1016/j.ymssp.2015.03.026. Parameters vary across datasets according to a hyper-distribution, so HBM estimates the "underlying variability of updating parameters in addition to their estimation uncertainty". It was demonstrated on a 3-story shear building, including damage identification. **[V]** — [UTH repository](https://ir.lib.uth.gr/xmlui/handle/11615/26226)
- Sedehi, Papadimitriou & Katafygiotis (2019), "Probabilistic hierarchical Bayesian framework for time-domain model updating and robust predictions", MSSP 123:648-673, doi:10.1016/j.ymssp.2018.09.041. This is the time-domain HBM. It includes a Laplace/asymptotic approximation that makes HBM tractable, and robust predictions that propagate both estimation and dataset-to-dataset variability. **[V via secondary citation]** — [arXiv 1912.02966 reference list](https://arxiv.org/pdf/1912.02966)
- Sedehi, Papadimitriou & Katafygiotis (2020), "Data-driven uncertainty quantification and propagation in structural dynamics through a hierarchical Bayesian framework", Prob. Eng. Mech. 60:103047, doi:10.1016/j.probengmech.2020.103047. **[V via secondary citation]** — [arXiv 1912.02966](https://arxiv.org/pdf/1912.02966)
- Song, Moaveni, Papadimitriou & Stavridis (2019), "Accounting for amplitude of excitation in model updating through a hierarchical Bayesian approach: Application to a two-story reinforced concrete building", MSSP 123:68-83, doi:10.1016/j.ymssp.2018.12.049. In this paper the mean of the effective stiffness hyper-distribution is a *function of vibration amplitude*. It was applied to a 2-story RC infilled building with ambient and shaker data. Uncertainties were propagated to response time histories and gave improved confidence bounds. This is the template most directly matched to need (iv). **[V]** — [UTH repository](https://ir.lib.uth.gr/xmlui/handle/11615/79197)
- Other HBM extensions exist. One recent paper uses a three-layer HBM with a time-invariant upper hyperparameter controlling time-varying stiffness driven by environmental variables. Another uses a nonlinear (Bouc-Wen) multi-dataset HBM. Both are reported in search summaries only; the bibliographic details were not retrieved. **[V existence / details unverified]** — [Cambridge core-reader](https://www.cambridge.org/core/product/4371F2E739F703EA76B961E6695E29BC/core-reader)
- Recent arXiv HBM work includes "Hierarchical Bayesian Modeling for Uncertainty Quantification and Reliability Updating using Data" (arXiv:2412.20416) and "Hierarchical Bayesian Operational Modal Analysis" (arXiv:1908.06370). The search also returned "Bayesian Learning in Structural Dynamics: A Comprehensive Review and Emerging Trends" (arXiv:2505.22223, 2025). Contents could not be fetched because arxiv.org was blocked. **[V existence only]** — [arXiv 2412.20416](https://arxiv.org/pdf/2412.20416); [arXiv 2505.22223](https://arxiv.org/pdf/2505.22223)
- Jia, Sedehi, Papadimitriou, Katafygiotis & Moaveni (2022), "Hierarchical Bayesian modeling framework for model updating and robust predictions in structural dynamics using modal features", MSSP 170:108784. **[K, DOI not verified]**
- Nagel & Sudret (2016), "A unified framework for multilevel uncertainty quantification in Bayesian inverse problems", Prob. Eng. Mech. 43:68-84. **[K]**

**Operational modal analysis (Bayesian)**
- Au (2011), "Fast Bayesian FFT method for ambient modal identification with separated modes", J. Eng. Mech. 137(3):214-226. The book is Au (2017), *Operational Modal Analysis: Modeling, Bayesian Inference, Uncertainty Laws*, Springer, doi:10.1007/978-981-10-4118-1. **[K]**
  - Note: BAYOMA assumes stationary broadband *ambient* excitation. With measured base input, input-output formulations are more appropriate.

**Approximations**
- Laplace/asymptotic approximations are covered in Beck & Katafygiotis 1998 and in the Laplace approximation of HBM in Sedehi et al. 2019 (see above).
- Variational Bayes (VB) is a deterministic alternative to MCMC (Nabiyan et al. 2023, above). A multimodal variational autoencoder (VAE) approach to Bayesian structural updating was benchmarked on a 1-story frame. It was described as promising for few observations but "computationally demanding". **[V]** — [arXiv 2406.09051](https://arxiv.org/pdf/2406.09051v2)

**Surrogate-accelerated updating**
- Angelikopoulos, Papadimitriou & Koumoutsakos (2015), "X-TMCMC: Adaptive kriging for Bayesian inverse modeling", Comput. Methods Appl. Mech. Eng. 289:409-428, doi:10.1016/j.cma.2015.01.015. It replaces full simulations in TMCMC stages with kriging estimates built from earlier-stage neighbours. Variants are K-TMCMC, L-TMCMC (Langevin) and KL-TMCMC. **[V]** — [Harvard CSE-lab PDF listing](https://cse-lab.seas.harvard.edu/sites/projects.iq.harvard.edu/files/cse-lab/files/research_numerics_sampling_algorithms_2015.pdf)
- Marzouk, Najm & Rahn (2007), "Stochastic spectral methods for efficient Bayesian solution of inverse problems", J. Comput. Phys. 224(2):560-586. This is the polynomial chaos (PCE) surrogate approach. **[K]**
- A 2026 arXiv paper presents a "parallelized latent space-based Bayesian framework" for FE model updating of buildings under seismic excitation. This is an example of ML-latent surrogates. **[V existence only]** — [arXiv 2604.22305](https://arxiv.org/pdf/2604.22305)

**Filters (SMC / particle / Kalman)**
- Ching, Beck & Porter (2006), "Bayesian state and parameter estimation of uncertain dynamical systems", Prob. Eng. Mech. 21(1):81-96. A companion paper is Ching, Beck, Porter & Shaikhutdinov (2006), "Bayesian state estimation method for nonlinear systems and its application to recorded seismic response", J. Eng. Mech. 132(4):396-410, which applied filters to a real instrumented building. **[K]**
- Chatzi & Smyth (2009), "The unscented Kalman filter and particle filter methods for nonlinear structural system identification with non-collocated heterogeneous sensing", Struct. Control Health Monit. 16(1):99-123, doi:10.1002/stc.290. **[K]**
- Kontoroupi & Smyth (2017), "Online Bayesian model assessment using nonlinear filters", Struct. Control Health Monit. 24(3):e1880. It gives model-class probabilities online from the filter's marginal likelihood. **[K]**

**ABC (Approximate Bayesian Computation)**
- Chiachio, Beck, Chiachio & Rus (2014), "Approximate Bayesian computation by subset simulation", SIAM J. Sci. Comput. 36(3):A1339-A1358. Abdessalem, Dervilis, Wagg & Worden (2018), "Model selection and parameter estimation in structural dynamics using approximate Bayesian computation", MSSP 99:306-325, doi:10.1016/j.ymssp.2017.06.017. **[K]**

**Reviews**
- Simoen, De Roeck & Lombaert (2015), "Dealing with uncertainty in model updating for damage assessment: A review", MSSP 56-57:123-149, doi:10.1016/j.ymssp.2014.11.001. **[K]**
- Huang, Shao, Wu, Beck & Li (2019), "State-of-the-art review on Bayesian inference in structural system identification and damage assessment", Adv. Struct. Eng. 22(6):1329-1351, doi:10.1177/1369433218811540. **[K]**
- Lye, Cicirello & Patelli (2021), "Sampling methods for solving Bayesian model updating problems: A tutorial", MSSP 159:107760, doi:10.1016/j.ymssp.2021.107760. **[K]**
- Yuen & Kuok (2011), "Bayesian methods for updating dynamic models", Appl. Mech. Rev. 64(1):010802. **[K]**

**Reliability or demand propagation**
- Papadimitriou, Beck & Katafygiotis (2001), "Updating robust reliability using structural test data", Prob. Eng. Mech. 16(2):103-113, doi:10.1016/S0266-8920(00)00012-6. It derives the posterior robust failure probability, i.e. P(exceedance | data), averaged over the posterior. **[K]**
- Straub, Papaioannou & Betz (2016), "Bayesian analysis of rare events", J. Comput. Phys. 314:538-556. **[K]**

### Methods map (synthesis; costs are order-of-magnitude for our 7-DOF model)

| Method | Key refs | Strengths | Limitations | Cost (model runs) | Fit to our case |
|---|---|---|---|---|---|
| Laplace / asymptotic (MAP + Hessian) | Beck & Katafygiotis 1998; Papadimitriou et al. 2001 | Very cheap; gives an evidence approximation (Ockham factor) | Fails for unidentifiable, multimodal or boundary posteriors (e.g. eta at 0 = "damper lost") | ~10^2-10^3 | Quick screening only |
| Adaptive MH / MCMC | Beck & Au 2002 | Simple; handles reliability updating | Poor mixing on correlated k-c trade-offs; no evidence | ~10^4-10^5 | Usable, but TMCMC is better |
| TMCMC / BASIS / TEMCMC (SMC) | Ching & Chen 2007; Betz et al. 2016; Wu et al. 2018; Lye et al. 2022 | Posterior plus evidence in one run; multimodal; parallel | Evidence bias (fixed in BASIS/Betz); curse of dimension above ~30 params | ~N_samples x stages = 10^4-10^5 per model class | **Primary recommendation** |
| HMC / NUTS | Cheung & Beck 2009 | High-dimension efficiency | Needs gradients (autodiff through ODE solver); no evidence by itself | ~10^3-10^4 grad evals | Useful for the HBM joint (6 x params + hyper) |
| Hierarchical Bayes (HBM) | Behmanesh 2015; Sedehi 2019/2020; Song 2019; Jia 2022 | Pools 6 events; separates estimation uncertainty from inherent variability; amplitude regression | More parameters; hyperparameter identifiability with only 6 events | Laplace-HBM: cheap; full MCMC-HBM: 10^5-10^6 | **Recommended for (iv)** |
| Particle filter / UKF / EKF | Ching et al. 2006; Chatzi & Smyth 2009; Kontoroupi & Smyth 2017 | Time-varying within-event parameters; online evidence | Degeneracy for static parameters; tuning; Gaussian assumptions (EKF/UKF) | ~N_p x N_t | Complements the existing Kalman pipeline in the repo; within-event drift |
| Surrogates (kriging/GP, PCE, NN) | Angelikopoulos et al. 2015; Marzouk et al. 2007 | Cut cost by 10-100x for expensive FE | Surrogate error; unnecessary for 7-DOF | Training 10^2-10^3 | Low priority |
| VB / VAE | Nabiyan et al. 2023; arXiv 2406.09051 | Fast; learns noise statistics | Underestimates posterior variance; evidence via ELBO is only a bound | Optimization | Secondary cross-check |
| ABC (ABC-SubSim) | Chiachio et al. 2014; Abdessalem et al. 2018 | No explicit likelihood; tolerant of misfit in feature space | Tolerance choice; weak evidence calibration | 10^4-10^6 | Only if the likelihood is intractable (not our case) |
| BUS / Subset Simulation | Straub & Papaioannou 2015 | Rare-event P(exceedance) under the posterior | Implementation effort | 10^3-10^4 per level | **For (ii)** if P_f << 1e-2 |

### Inferences
- For a 7-DOF shear model with explicit nonlinear oil-damper elements (Maxwell/Kelvin-Voigt with a relief valve), one time-history over about 60-300 s takes milliseconds to tens of milliseconds. TMCMC with 2,000-5,000 samples over about 10-20 stages (roughly 10^5 runs) is feasible in minutes to hours per model class. Surrogates are therefore not needed. *(inference, not sourced)*
- With 4 channels and no direct storey-drift measurement at most floors, the frame stiffness profile (7 values) and damper parameters will be partly unidentifiable. Sampling-based methods such as TMCMC and Muto & Beck-style analysis, which treat unidentifiability explicitly, are preferable to Laplace approximations.
- The damper deformation channels give near-direct information on damper force-velocity behaviour (via c, alpha and relief). The acceleration channels mainly constrain frequencies. This argues for channel-specific prediction-error variances, which should be inferred as parameters.

### Gaps
- Exact DOIs and bibliographic details for BASIS (Wu et al. 2018), Jia et al. 2022, and several [K] items were not confirmed in this session because doi.org was blocked.
- The content of the 2025 arXiv review (2505.22223) could not be read. Its taxonomy and recommendations are unknown.

---

## Q2. Applications to real buildings with earthquake data, including damped or isolated buildings and time-varying stiffness across events

### Takeaway
Bayesian and Bayesian-filter updating has been demonstrated on real seismic data:
- the 7-story UCSD-NEES building slice;
- Millikan Library (Yorba Linda 2002);
- CSMIP-instrumented buildings.

Most importantly, the *same 8-story oil-damper steel building in Sendai (Tohoku Institute of Technology)* has already been studied. That work used a particle filter improved with Metropolis-Hastings and Bayesian ARX order selection, with MCMC in long-term monitoring. This is directly relevant prior work that our study must position itself against.

### Cited Findings

**The Sendai 8-story oil-damper building (likely the same or a closely related building)**
- A 2012 WCEE paper describes an 8-story administration steel building at the Tohoku Institute of Technology, Sendai, built in 2003. It reports that some oil dampers "had been destroyed in the 2011 Great East Japan Earthquake". **[V]** — [WCEE2012_4702](https://www.iitk.ac.in/nicee/wcee/article/WCEE2012_4702.pdf)
- "Damping evaluation of an eight-story steel building with nonlinear oil damper under strong earthquakes", J. Building Eng. 67 (2023) 106004. It uses Bayesian-based order selection of an auto-regressive exogenous (ARX) model on recorded earthquake responses. The nonlinear oil damper model, a Kelvin-Voigt type, is estimated "by particle filter improved with Metropolis-Hastings algorithm". The focus is effective damping ratios per floor. SHM sensors are installed on both the frame and the dampers. **[V; authors not confirmed]** — [Structurae](https://structurae.net/en/literature/journal-article/damping-evaluation-of-an-eight-story-steel-building-with-nonlinear-oil-damper-under-strong-earthquakes)
- "Identification of a monitoring nonlinear oil damper using particle filtering approach", MSSP 189 (2023) 110020. It studies a nonlinear oil damper with viscoelastic polymer-packing soft links. The particle filter can "re-parameterize joint posterior distributions" and quantify model uncertainty, and damper behaviour is examined under excitations with different spectral content. **[V; authors not confirmed]** — [Peeref](https://www.peeref.com/works/27519788)
- A companion long-term monitoring study of the same building reportedly applies MCMC to approximate parameter distributions. **[V from search summary only; citation not retrieved]** — [Tongji PDF](https://vibcon.tongji.edu.cn/Upload/file/20231223/202312231630331108855.pdf)
- "Damping Estimation of an Eight-Story Steel Building Equipped with Oil Dampers", Applied Sciences 10(24):8989 (2020). It uses a strain-energy method to estimate the supplemental damping from the oil dampers under earthquakes. **[V]** — [MDPI](https://mdpi.com/2076-3417/10/24/8989)

**Other damper or energy-dissipation applications**
- A Tsinghua conference paper (IOS Press ATDE, doi:10.3233/ATDE220888) uses Bayesian updating with adaptive importance sampling and a Gaussian mixture to update viscous damper parameters from small-earthquake data. Small events cause no structural damage, so they isolate damper behaviour. **[V existence; details from snippet]** — [IOS Press](https://ebooks.iospress.nl/pdf/doi/10.3233/ATDE220888)
- A Caltrans-funded project developed joint system-input identification from earthquake responses aimed at separating inherent damping from other energy-dissipation sources. **[V existence]** — [ROSAP dot_56462](https://rosap.ntl.bts.gov/view/dot/56462/dot_56462_DS1.pdf)

**Nonlinear FE updating with real or large-scale data (UCSD / Conte group)**
- Astroza, Ebrahimian & Conte describe batch and recursive Bayesian estimation that uses earthquake input-output data to update mechanics-based nonlinear FE models (Springer chapter, doi:10.1007/978-3-319-52425-2_15). **[V]** — [Springer](https://rd.springer.com/chapter/10.1007/978-3-319-52425-2_15)
- Astroza, Ebrahimian, Li & Conte (2017), "Bayesian nonlinear structural FE model and seismic input identification for damage assessment of civil structures", MSSP 93:661-687, doi:10.1016/j.ymssp.2017.01.040. It identifies the model and the *unknown input* jointly. This is relevant to our case, where the mainshock response is unknown but the input is known. **[V existence via Caltech; journal/DOI K]** — [CaltechAUTHORS](https://resolver.caltech.edu/CaltechAUTHORS:20170504-111546307)
- Ebrahimian, Astroza, Conte & de Callafon (2017), "Nonlinear finite element model updating for damage identification of civil structures using batch Bayesian estimation", MSSP 84:194-222. **[V existence via citation list; volume/DOI K]**
- Ebrahimian, Astroza, Conte & Papadimitriou (2018), "Bayesian optimal estimation for output-only nonlinear system and damage identification of civil structures", Struct. Control Health Monit. 25(4):e2128. **[V existence]** — [CaltechAUTHORS](https://resolver.caltech.edu/CaltechAUTHORS:20180329-110905347)
- The user's brief cites "Ebrahimian et al. 2017 J Eng Mech". The search did **not** confirm a J. Eng. Mech. 2017 paper by this group using real earthquake data. The closest confirmed items are the MSSP papers listed above. **[flag]**
- Moaveni, He, Conte & Restrepo (2010), "Damage identification study of a seven-story full-scale building slice tested on the UCSD-NEES shake table", Struct. Saf. 32(5):347-356, doi:10.1016/j.strusafe.2010.03.006. This is deterministic and modal-based, with uncertainty studies. **[K]**

**Millikan Library and CSMIP buildings**
- Ebrahimian, Taha, Ghahari, Asimaki & Taciroglu (2023), "Estimation of Soil-Structure Model Parameters for the Millikan Library Building Using a Sequential Bayesian Finite Element Model Updating Technique", Buildings 13(1):28. It uses an OpenSees FE model with sequential Bayesian joint parameter and input estimation from the 2002 Yorba Linda records. It runs in two steps: fixed-base structure (E, mass, Rayleigh damping) first, then soil-structure interaction (SSI) parameters. **[V]** — [MDPI Buildings](https://mdpi.com/2075-5309/13/1/28)
- Ching, Beck, Porter & Shaikhutdinov (2006) applied Bayesian state estimation to recorded seismic response of an instrumented building, the Van Nuys hotel (CSMIP). **[K]**

### Inferences
- The Sendai studies (2020-2023) appear to focus on damping and damper model identification per event, using particle filters and ARX. From the snippets, no evidence-based *model class selection* between "damper lost" and "frame softened" was found. Nor was a *hierarchical cross-event* model or a *posterior-predictive reconstruction of the 2011 mainshock demand* with fragility. These are the likely novelty margins for our study, but confirm them against the full texts.
- Joint input-state-parameter methods (Astroza et al. 2017) are relevant mainly as a robustness check. In our case the base input is recorded, so input identification is not strictly needed, although input uncertainty or SSI could be treated similarly.

### Gaps
- No peer-reviewed study was found that applies HBM or Bayesian model class selection to a *real damper-equipped building across multiple earthquakes*.
- Author lists for the two 2023 Sendai papers were not confirmed (full texts were unreachable).
- No Bayesian study was located on base-isolated buildings with earthquake records. The search effort here was limited.

---

## Q3. Model class selection for damage hypotheses: key references and how the evidence is computed

### Takeaway
Bayesian model class selection compares hypotheses such as "damper lost" (M1) and "frame softened" (M2) through their posterior probabilities, P(M_j | D) ∝ p(D | M_j) P(M_j). The evidence p(D | M_j) automatically trades data fit against complexity (the Ockham factor). In practice it is computed with TMCMC or BASIS stage weights, Laplace approximation, or posterior-sample estimators. Damage localisation is done by giving each damage pattern its own model class.

### Cited Findings
- Beck & Yuen (2004), "Model selection using response measurements: Bayesian probabilistic approach", J. Eng. Mech. 130(2):192-203, doi:10.1061/(ASCE)0733-9399(2004)130:2(192). It decomposes the evidence into a data-fit term and an Ockham (information-gain) term, using an asymptotic evidence approximation. **[K]** — [DOI](https://doi.org/10.1061/(ASCE)0733-9399(2004)130:2(192))
- Ching & Chen (2007): the TMCMC evidence is the product over stages of the mean plausibility weights. Betz et al. (2016) showed this estimate is biased and corrected it. **[K]** (see Q1)
- Muto & Beck (2008) ran TMCMC model class selection among hysteretic model classes using seismic response. **[V]** — [Caltech Authors](https://authors.library.caltech.edu/18236)
- Beck & Muto (2009, CRC Press chapter), "Bayesian updating and model class selection of deteriorating hysteretic structural models using seismic response data". **[V existence]** — [CaltechAUTHORS](https://resolver.caltech.edu/CaltechAUTHORS:20120904-162643704)
- Cheung & Beck (2010), "Calculation of posterior probabilities for Bayesian model class selection and averaging from posterior samples based on dynamic system data", CACAIE 25(5):304-321. It computes the evidence from posterior samples, i.e. the stationarity-based estimator. **[K]**
- Papadimitriou and colleagues proposed damage localisation by model class selection. Each class encodes a damage-location pattern, the classes are ranked by posterior probability, and severity is estimated from the most probable class's posterior. A follow-up studied a 9-story building with modal data and modelling errors (unverified). **[V existence]** — [Southampton eprint](https://eprints.soton.ac.uk/430694/); [UTH](https://ir.lib.uth.gr/xmlui/handle/11615/31691)
- A 2024 Engineering with Computers paper (doi:10.1007/s00366-024-01972-6) notes that the most common approaches to model selection are information criteria and Bayesian evidence. Evidence is "more sophisticated but more computationally intensive". **[V]** — [Springer](https://link.springer.com/10.1007/s00366-024-01972-6)
- Mthembu, Marwala, Friswell & Adhikari (2011), "Model selection in finite element model updating using the Bayesian evidence statistic", MSSP 25(7):2399-2412. **[K]**
- Yuen (2010), "Recent developments of Bayesian model class selection and applications in civil engineering", Struct. Saf. 32(5):338-346. **[K]**
- Online alternative: Kontoroupi & Smyth (2017) compute model-class probabilities recursively from filter marginal likelihoods. **[K]**

### Inferences (how to set up (iii) for our building)
- **Model classes, defined on the post-mainshock records (e.g. events after March 2011) relative to a pre-mainshock reference posterior:**
  - M0: no change;
  - M1: damper efficiency eta in [0,1] free, frame stiffness fixed at its pre-event posterior ("damper lost or degraded");
  - M2: frame stiffness factor (global, or per-storey groups) free, eta = 1 ("frame softened");
  - M3: both free;
  - M1a/M1b: the damper loss localised to specific storeys, which gives damage localisation à la Papadimitriou.
- **Evidence computation:** run TMCMC or BASIS per class, using the Betz et al. corrections, with about 3-5 repeated runs to report Monte Carlo scatter in log-evidence. Cross-check with Laplace evidence for the unimodal classes, and with a posterior-sample estimator (Cheung & Beck 2010).
- **Reporting:** give Bayes factors, B12 = p(D|M1)/p(D|M2). Also split the log-evidence into the mean log-likelihood (data fit) and the expected information gain (the KL divergence from prior to posterior, which is the Ockham penalty).
- **Caveat:** evidence is sensitive to prior widths and to the prediction-error model. Ignoring error correlation inflates the Bayes factors (Simoen et al. 2013). Run a prior-sensitivity study.

### Gaps
- No published Bayes-factor comparison of "damper loss" versus "frame softening" for a damper-equipped building was found.

---

## Q4. Practical recommendation for our case, and the additional results it would yield

### Takeaway
Recommended pipeline:
1. A per-event Bayesian updating stage (TMCMC, BASIS or TEMCMC, time-domain likelihood on the 4 channels, channel-wise error variances).
2. A hierarchical stage across the 6 events, with amplitude-dependent hyper-means (Song et al. 2019 style).
3. Model class selection by evidence for "damper lost" versus "frame softened".
4. Posterior-predictive simulation of the mainshock using the recorded base input, which gives P(capacity exceedance) and damper fragility.

The existing Kalman-filter work in the repository can serve as a within-event cross-check for time-variation (a UKF or particle filter with online evidence).

### Cited Findings (supporting elements)
- HBM separates estimation uncertainty from event-to-event variability (Behmanesh et al. 2015) and supports amplitude-dependent stiffness (Song et al. 2019). **[V]** — [UTH 26226](https://ir.lib.uth.gr/xmlui/handle/11615/26226); [UTH 79197](https://ir.lib.uth.gr/xmlui/handle/11615/79197)
- TEMCMC is robust for skewed and badly scaled posteriors, as expected for eta near 0 or 1. **[V]** — [Strathprints](https://strathprints.strath.ac.uk/id/eprint/78598)
- Kriging-based X-TMCMC is available if the model becomes expensive, for example a full 3-D FE model. **[V]** — [CSE-lab](https://cse-lab.seas.harvard.edu/research-numerics-sampling-algorithms)
- The prior Sendai work identified the oil damper via particle filtering with MCMC moves. This supports parameterising dampers with nonlinear Kelvin-Voigt or Maxwell elements and treating their parameters as uncertain. **[V]** — [Structurae](https://structurae.net/en/literature/journal-article/damping-evaluation-of-an-eight-story-steel-building-with-nonlinear-oil-damper-under-strong-earthquakes)
- Robust reliability updating (Papadimitriou, Beck & Katafygiotis 2001) and BUS (Straub & Papaioannou 2015) give P(exceedance | data) integrated over the posterior. **[K]**

### Inferences (concrete design for our study)

**1. Parameters θ (about 6-12 per event)**
- Frame stiffness factors, grouped: for example lower, middle and upper storeys, or a single global factor.
- Damper parameters: c, the velocity exponent alpha or relief force, support stiffness kb in a Maxwell element, and the efficiency factor eta.
- Modal damping ζ1.
- Channel-wise prediction-error σ (4 values).
- Priors: lognormal for the stiffness factors centred on design values; Beta for eta.

**2. Likelihood**
- Gaussian on time histories, with one σ per channel. Optionally use an AR(1) error model for temporal correlation (Simoen et al. 2013).
- Weight the damper-deformation channels separately because their units and SNR differ.
- Use the measured base input directly.

**3. Stage 1, per event:** TMCMC or TEMCMC with 2,000-5,000 samples. This gives 6 posteriors p(θ | D_k) and 6 log-evidences.

**4. Stage 2, hierarchical:** θ_k ~ N(μ(a_k), Σ), with μ(a) = μ0 + μ1·log(a_k), where a_k is a response amplitude measure such as peak damper stroke or peak floor acceleration.
- Use the Laplace-HBM shortcut (Sedehi et al. 2019) by reusing the Stage-1 samples (importance reweighting), or run full Gibbs/HMC.
- Include an indicator for pre- versus post-2011 events to test for a step change.
- With only 6 events, keep Σ diagonal and use weakly informative priors.

**5. Stage 3, model class selection:** M0, M1, M2 and M3 on the post-mainshock events (and localised variants). Report P(M_j | D) and Bayes factors.

**6. Stage 4, mainshock reconstruction**
- Draw θ from the hierarchical posterior predictive at the mainshock amplitude level (extrapolation; the amplitude regression must be bounded and treated with caution).
- Simulate with the recorded 2011 base input. This gives posterior-predictive distributions of storey drifts, floor accelerations, damper strokes, velocities and forces.
- Compute P(stroke > stroke capacity), P(force > relief or design force) and P(drift > limit), with credible intervals.
- Run separately under M1 and M2, and do Bayesian model averaging.

**7. Damper fragility:** P(damper failure | IM), either by repeating Stage 4 over scaled inputs or other records, or by a logistic fit on the posterior-predictive stroke distribution. Under the posterior it becomes a "Bayesian fragility" with epistemic bands.

**8. New outputs this provides beyond deterministic or Kalman filter (KF) identification**
- Posterior marginals of eta and the stiffness factor per event.
- The eta-k correlation, showing the trade-off and identifiability.
- Hyperparameter trends with amplitude.
- Bayes factors for damper loss versus frame softening.
- Posterior-predictive mainshock demand with credible bands.
- P(capacity exceedance).
- Posterior-weighted damper fragility.

**Cost estimate**
- A 7-DOF nonlinear ODE takes about 1-10 ms per 100 s record when compiled or vectorised.
- 6 events × 4 model classes × 5 repeats × 10^5 runs is about 1.2×10^7 runs, or roughly 3-30 CPU-hours, which parallelises easily.
- No surrogate is needed. *(inference)*

**Risks**
- Identifiability of eta versus kb versus storey stiffness with only 2 damper channels.
- Extrapolating the amplitude law to the mainshock.
- Sensitivity of the evidence to priors and to the error model.

**Mitigations**
- Fix poorly informed parameters, or group them.
- Run a prior-sensitivity analysis.
- Run posterior predictive checks on held-out channels or events (leave-one-event-out).

### Gaps
- It is not confirmed whether the Sendai group's data include damper force; their channel layout may differ from ours.
- No published amplitude-dependent HBM for *damper* parameters (as opposed to frame stiffness) was found.
- Software was not researched in this session. Candidates from prior knowledge are TMCMC in UQLab, OpenCOSSAN, Pi4U/Korali (BASIS), PyMC and NumPyro. **[K]**
