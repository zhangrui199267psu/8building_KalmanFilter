
# Appendix A. Adaptive extended Kalman filter

The AEKF follows the strong-tracking formulation used in [@r43]. The augmented state is $\mathbf{z}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T},\boldsymbol\theta^{\mathsf T}]^{\mathsf T}$ with $\boldsymbol\theta$ the log-parameters of Section 3.4, modelled as a random walk. With the state matrix $\mathbf{A}(\boldsymbol\theta)$ of Eq. (1), the structural part is propagated exactly over one sample $\Delta t$:

$$\mathbf{s}_{k}=e^{\mathbf{A}\Delta t}\mathbf{s}_{k-1}+\mathbf{A}^{-1}\left(e^{\mathbf{A}\Delta t}-\mathbf{I}\right)\mathbf{b}\,\ddot{x}_{g,k-1},\qquad \mathbf{s}=[\mathbf{x}^{\mathsf T},\dot{\mathbf{x}}^{\mathsf T}]^{\mathsf T} \qquad (A1)$$

and the transition Jacobian $\mathbf{\Phi}_{k-1}$ with respect to $\boldsymbol\theta$ is evaluated by finite differences. The measurement equation $\mathbf{y}_k=h(\mathbf{z}_k)+\mathbf{v}_k$ contains the absolute accelerations at DOFs 2 and 6 and the drifts of stories 1 and 7. The prediction covariance is inflated by the fading factor

$$\mathbf{P}_k^-=\lambda_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}+\mathbf{Q},\qquad \lambda_k=\max\left(1,\frac{\mathrm{tr}\left[\mathbf{V}_k-\mathbf{H}_k\mathbf{Q}\mathbf{H}_k^{\mathsf T}-\mathbf{R}\right]}{\mathrm{tr}\left[\mathbf{H}_k\mathbf{\Phi}_{k-1}\mathbf{P}_{k-1}^+\mathbf{\Phi}_{k-1}^{\mathsf T}\mathbf{H}_k^{\mathsf T}\right]}\right) \qquad (A2)$$

where $\mathbf{V}_k=(\rho\mathbf{V}_{k-1}+\boldsymbol\varepsilon_k\boldsymbol\varepsilon_k^{\mathsf T})/(1+\rho)$ is the innovation covariance with forgetting factor $\rho=0.95$ [@r39], and $\lambda_k$ is limited to 1.002. The update is

$$\mathbf{K}_k=\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}\left(\mathbf{H}_k\mathbf{P}_k^-\mathbf{H}_k^{\mathsf T}+\mathbf{R}\right)^{-1},\quad \hat{\mathbf{z}}_k^+=\hat{\mathbf{z}}_k^-+\mathbf{K}_k\boldsymbol\varepsilon_k,\quad \mathbf{P}_k^+=(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)\mathbf{P}_k^-(\mathbf{I}-\mathbf{K}_k\mathbf{H}_k)^{\mathsf T}+\mathbf{K}_k\mathbf{R}\mathbf{K}_k^{\mathsf T} \qquad (A3)$$

The filter was run at 50 Hz with $\mathbf{R}$ corresponding to 5% RMS noise per channel, $\mathbf{Q}=10^{-9}$ for the log-parameters and an initial parameter standard deviation of 0.5 (in log units) around $k_i=1.5\times10^8$ N/m and $\zeta_f=0.02$.

# Acknowledgements

The authors gratefully acknowledge Tongji University for providing the research environment, monitoring data and academic support during the first author's master's study, in which the data acquisition and the initial methodological development of this work were carried out. The authors also acknowledge the support of the Shandong Provincial Natural Science Foundation (Project No. ZR2025QC505). The first author is currently a postdoctoral researcher at ETH Zürich.

**Data and code availability.** The analysis code, including verification tests, is available in the project repository (analysis/). The monitoring records are available from the corresponding author upon reasonable request. [Authors to confirm]

**Declaration of competing interest.** The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. [Authors to confirm]

**CRediT authorship contribution statement.** [Authors to complete.]

# References

<!--REFERENCES-->
