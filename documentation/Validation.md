# Numerical validation and integration tests

## Reference calculation

The reference run used CPython 3.15 on Windows for the standard-library solver and a separate ReportLab environment for vector PDFs. [Continuous integration](https://github.com/stevebruce1051/galactic-rotation-curve-fitter/actions/workflows/checks.yml) runs on Linux with Python 3.12.

The 175 galaxies, five models and seven scenarios yielded 6,125 evaluations. Of these, 6,094 succeeded, 21 were invalid, six reached the iteration cap and four lacked sufficient observations. Failures remain in [fits.csv](../results/fits.csv). The primary rankings include finite fits with warnings.

## Numerical checks

- Midpoint integration of the density at three radii tests the halo mass expressions. Noiseless synthetic curves test parameter recovery for all three halos and a separate stellar normalization test checks interval ordering.
- The [seeded experiment](../simulation.py) uses 100 synthetic Burkert curves per radial range, 24 measurements each and a true scale radius of 4 kpc. With coverage to 30 kpc, the median estimate was 4.012 kpc and 91 of 100 scale intervals covered the truth. With coverage to 1.5 kpc, only 79 scale intervals were available and 72 covered the truth. The latter median of 3.276 kpc is conditional on interval availability. See [simulation results](../results/simulation.txt).
- [check_scipy.py](../check_scipy.py) provides optional quadrature and local least-squares refinements. These checks are separate from the standard test run.

## Software verification

The [initial Windows test record](../results/tests.txt) contains 11 passes and one loopback permission skip. [Subsequent Linux checks](https://github.com/stevebruce1051/galactic-rotation-curve-fitter/actions/runs/49208463660) passed the Python suite, Streamlit workspaces and Chromium smoke tests. Visual smoke tests check availability of controls and plots. They do not establish parameter identifiability.

The [JavaScript check](../tests/viewer.cjs) compares 33,584 velocities to Python within 0.0001 km/s across 350 galaxy and stellar-normalization combinations. The two analysis notebooks execute through `run_notebooks.py` with separate Python namespaces. The [test suite](../tests/) also checks the catalog, geometry scalings, residuals and information scores.

## Published benchmark


Li, McGaugh, Lelli & Schombert (2018), A&A 615 A3, equation 6 and individual-fit table, https://arxiv.org/pdf/1803.00022 . The four bulgeless examples use their rounded disk M/L, distance and inclination. Radius cancels from (gobs - gmodel)/sigma_g = (Vobs² - Vmodel²)/(2 Vobs sigma_v). Divide the sum of squares by n - 3. See results/replay.csv.

| Galaxy | Published | Replay |
|---|---:|---:|
| DDO154 | 3.482 | 3.4565 |
| NGC3741 | 0.767 | 0.7738 |
| UGCA444 | 0.330 | 0.3173 |
| NGC3893 | 0.997 | 0.9938 |

Small differences are compatible with rounded input parameters, though their cause was not isolated. These are forward evaluations at published parameter estimates. No MCMC posterior was reproduced. Compare only under that acceleration convention. The main analysis uses a velocity likelihood.

## Further reading

- McGaugh, Lelli & Schombert (2016), https://doi.org/10.1103/PhysRevLett.117.201101
- Li et al. (2020), https://doi.org/10.3847/1538-4365/ab700e
- Navarro, Frenk & White (1997), https://doi.org/10.1086/304888
- Burkert (1995), https://doi.org/10.1086/309560
