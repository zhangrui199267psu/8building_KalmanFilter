[Date]

Editor-in-Chief
*Mechanical Systems and Signal Processing*

Dear Editor,

We submit the manuscript **"Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake"** by Rui Zhang, Songtao Xue, Kangqian Xu, Zhuoran Yi and Liyu Xie for consideration as a **Long Research Article** in *Mechanical Systems and Signal Processing*.

**Subject area.** J. Structural/system identification (including parameter estimation). Secondary areas: I. Structural Health Monitoring; L. Uncertainty quantification.

**Summary.** An instrumented eight-story steel building in Sendai lost all its first-story oil dampers during the 2011 Great East Japan Earthquake, the first documented in-service oil-damper failure in an earthquake. A power outage prevented the recording of the mainshock response. Using six records from 2005–2015, including direct measurements of damper force and deformation, the manuscript proposes a Bayesian forensic framework for passively controlled buildings whose monitoring failed during a strong earthquake. Its core is a chain of five stages, each passing a posterior to the next: device diagnosis and Bayesian damper-law selection, TMCMC identification with explicit dampers, posterior-predictive reconstruction of the unrecorded event with stroke-end contact and rupture conditioned on the observed damage, Bayesian model-class selection with a hierarchical amplitude-dependent model, and blind cross-event prediction with the identified stiffness variability embedded. Substructure identification, Kalman filtering and sensitivity analyses serve as clearly separated independent checks. Applied to the building, the framework answers what happened to the dampers, why the frequency dropped and how far these answers can be trusted. It shows the following:

1. The first-story dampers were stroke-limited: the reconstructed piston travel was about 2.3 times the allowable value, with rupture about 87 s into the record.
2. The data decisively reject both "damper loss only" and "frame softening only". They require the loss of the first-story dampers together with a distributed reduction of about 20% in effective stiffness, in both horizontal directions.
3. The post-earthquake frequency drop is therefore caused mainly by distributed stiffness loss, not by the damper failure, contrary to earlier interpretations of this building.

**Fit to the journal.** The work addresses structural identification and uncertainty quantification with real, incomplete field data. In line with the journal's guidelines, it states the problem precisely, reviews the method families with their limitations, and verifies every component on synthetic data and held-out records (blind cross-event prediction, leave-one-sensor-out tests, predictive-interval calibration, error-model sensitivity and an independent second direction).

**Justification for the Long Research Article format.** The extra length is needed for three reasons.

1. The forensic conclusions rest on several independent lines of evidence: sensor kinematics, device-level model selection, structure-level model-class selection, substructuring, a hierarchical model and the mainshock reconstruction. Removing any one of them would leave the alternative explanations open.
2. MSSP requires clear verification and demonstration. The validation programme (Sections 4.8–4.9) and the independent north–south analysis (Section 4.10) are essential to show that the conclusions do not depend on the error model, the priors or the direction analysed.
3. For reproducibility, every method is formulated in Appendices A–I, and the code is released.

The core framework is summarized in one figure and one table (Figure 5, Table 3), which separate the core methods from the supporting checks; detailed formulations are given in the appendices.

**Relation to previous work.** The building was studied earlier by members of our group [7–13 in the manuscript]. The present manuscript is not under consideration elsewhere. It differs from those studies in [authors to confirm after checking the full texts of the 2023 papers]: probabilistic reconstruction of the mainshock conditioned on the observed damage, Bayesian separation of damper loss and stiffness change, the hierarchical and substructure analyses, within-record tracking, the validation programme with calibrated blind predictions that embed the identified stiffness variability, and the north–south analysis. It also corrects inconsistencies of an earlier implementation (Section 3.8).

**Declarations.** All authors have approved the manuscript. The use of generative AI tools is declared in the manuscript. Data availability follows the journal's Option C [authors to complete].

Yours sincerely,

Kangqian Xu (corresponding author), on behalf of all authors
School of Civil Engineering, Qingdao University of Technology, Qingdao 266520, China
E-mail: xukangqian@qut.edu.cn
