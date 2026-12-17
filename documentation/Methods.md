# Rotation curve models and statistical protocol

The [SPARC tables](../data/sources.md) provide circular speeds at measured radii. All fits use the original rings, with distances in Mpc, radii in kpc, speeds in km/s and masses in solar masses. The [report](../research_report/Rotation.pdf) gives the physical background, analytical mass functions and references.

## Force decomposition

For $S(v)=v|v|$, the baryonic squared speed is

$$B=S(V_g)+uS(V_d)+1.4uS(V_b).$$

Gas includes helium. A negative template encodes an outward force. At 3.6 μm the baseline disk and bulge mass-to-light ratios are 0.5 and 0.7 in solar units. The free case fits one shared disk normalization $0.1\le u\le1.2$ with the bulge tied to $1.4u$. The stellar and gas templates retain their disk geometry.

For $x=r/r_s$, each spherical halo contributes $GM(<r)/r$ to $V^2$, with $G=4.30091727\times10^{-6}$ kpc (km/s)² per solar mass and

$$M(<r)=4\pi\int_0^r \rho(t)t^2\,dt.$$

| Profile | Density | Parameter convention |
|---|---|---|
| NFW | $\rho_s/[x(1+x)^2]$ | Scale density and scale radius |
| Burkert | $\rho_s/[(1+x)(1+x^2)]$ | Central density and core scale |
| Einasto | $\rho_s\exp[2(1-x^\alpha)/\alpha]$ | Density at the slope −2 radius, shape $0.08\le\alpha\le1$ |

The solver uses analytic NFW and Burkert masses and a lower incomplete gamma series for Einasto. Nominal bounds are 0.05–300 kpc and $10^3$–$10^{11}$ solar masses/kpc³. The wide scenario extends these to 0.01–1,000 kpc and $10^2$–$10^{12}$ solar masses/kpc³.

The algebraic MOND model uses $V^2=B/[1-\exp(-\sqrt{B/(ra_0)})]$ with $a_0=3702.81$ (km/s)²/kpc and a continuous zero limit. The model omits external fields. A negative total squared speed invalidates that parameter set. Rings are never removed to rescue a prediction.

## Fit and selection

The residual is $z_i=(V_{obs,i}-V_{model,i})/\sigma_i$. The bounded Nelder–Mead search minimizes $\chi^2=\sum_i z_i^2$ from three initial points in log parameters. Fixed baryon and MOND curves are evaluated directly. The iteration cap is 600 and the simplex tolerance is $10^{-5}$. The likelihood assumes independent Gaussian velocity errors with known scales. Common additive terms are dropped within each galaxy and scenario.

$$\chi^2_\nu=\chi^2/(n-k),\quad AIC=\chi^2+2k,\quad BIC=\chi^2+k\ln n.$$

$$AICc=AIC+2k(k+1)/(n-k-1),\qquad n>k+1.$$

The baseline parameter counts are 0, 2, 2, 3 and 0 for baryons, NFW, Burkert, Einasto and MOND. Free stellar normalization adds one to each. Local log covariance approximates $(J^T J)^{-1}$ for the standardized residual Jacobian. Limits exponentiate the log estimate plus or minus 1.96 standard errors. Correlated rings, boundaries, multimodality and weak identification can invalidate the intervals and nominal penalties.

## Population and sensitivity

The primary sample requires Q below 3 and inclination at least 30°. Rankings require finite AICc for all five models. Scenario comparisons use matching galaxy IDs. The near and far cases scale radii and squared baryonic speeds by the distance ratio. The face and edge cases scale observed speeds and errors by the original-to-perturbed sine ratio. Each varies one catalog error, capping inclination at 90°. These perturbations do not jointly marginalize systematic uncertainty.

The inner comparison requires at least three rings within 2 kpc and uses residuals from global fits. The brightness split uses the baseline median effective surface brightness. The baryonic mass proxy is $0.5L+1.33M_{HI}$ in matched solar units and omits molecular gas and bulge corrections. The rank correlations are descriptive.

## Result fields



- fits.csv has one row per galaxy, case and model. For a fixed parameter, an empty fitted column means it was held constant. Missing scores are undefined. See status before sorting. All cases have the same ring set within each galaxy.
- residuals.csv gives the two nominal cases at every usable ring. Positive z means underprediction.
- rankings.csv contains only complete five-way AICc comparisons after quality cuts. Gap is second minus first AICc. Delta is NFW minus Burkert AICc. Inner is their standardized RMS difference within 2 kpc where at least three rings exist. Poor means every reduced chi-square exceeds two.
- counts.csv compares each case on its intersection with the baseline. The switches column follows the named metric. Close always refers to AICc, poor always to reduced chi-square. The summary.txt file records the released population run.
- `*_se` gives a local standard error in physical units. `*_lo` and `*_hi` are approximate 95% limits. `*_corr` refers to the correlation between fitted log parameters. A blank interval can indicate extremely poor precision.
- Flags include bound (within 0.001 natural-log units), starts (objective range above 0.01), correlated (absolute local correlation above 0.98), weak (log standard error above one), singular (local inversion failed). These can coexist. A successful numerical evaluation does not guarantee a physically well determined fit.
