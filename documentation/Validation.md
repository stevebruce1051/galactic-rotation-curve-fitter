# Verification log

The batch ran with CPython 3.15 on Windows. ReportLab in a separate bundled Python environment generated the vector PDFs. Dependency ranges are installation guidance, not a frozen recreation of that machine.

- 175 catalog rows and 3,391 rings. All seven cases completed. See results/summary.txt for status counts and results/tests.txt for the unittest log.
- Six initial tests passed before adding Einasto and MOND. The final Python test suite ran 12 tests. Eleven passed. The loopback HTTP request was denied by Windows socket policy (10013) and is recorded as skipped. The test remains active on machines permitting loopback.
- The integration test compares midpoint quadrature of density against closed-form masses at three radii. The noiseless recovery test uses 30 radii, known density and scale, and Einasto shape 0.27. This checks implementation, not coverage of intervals on noisy data.
- The standalone JavaScript test executes the drawing code against a minimal DOM substitute and checks every nominal velocity against Python within 0.0001 km/s. See results/viewer.txt. This is not end-to-end browser testing.
- Both notebook files were executed cell by cell in separate namespaces with run_notebooks.py. No Jupyter kernel launch was tested. PDF pages were rasterized and visually inspected.
- app.py was compiled, but Streamlit and Plotly could not be installed here. SciPy and pytest were also unavailable. check_scipy.py provides an optional local least-squares and integration cross-check. The core runs use a pure Python solver.
- The nominal and perturbed rankings include flagged but finite fits. Flagged winners must be inspected individually. The charts omit weak intervals only when explicitly stated.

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
