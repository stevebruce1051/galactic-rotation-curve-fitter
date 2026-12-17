# Galactic Rotation Curve Fitter

**Stephen Amakye · Howard University — Undergraduate Physics Student**

[Live application](https://galactic-rotation-curve-fitter.streamlit.app/) · [Research report](research_report/Rotation.pdf) · [Methods](documentation/Methods.md) · [Data sources](data/sources.md) · [Validation](documentation/Validation.md)

How sensitive is the preferred galaxy rotation model to the stellar mass assigned to the observed light? This analysis compares five predictions at 3,391 measured radii across 175 SPARC galaxies. The models use Newtonian baryons alone, baryons with an NFW, Burkert or Einasto halo, or an algebraic MOND relation.

## Results

Of 153 galaxies meeting the quality and inclination criteria, 148 have finite AICc scores for all five models at fixed stellar mass-to-light ratios. Each row counts galaxies with the lowest score under the stated criterion.

| Criterion | Baryons | NFW | Burkert | Einasto | MOND |
|---|---:|---:|---:|---:|---:|
| χ² | 0 | 1 | 56 | 91 | 0 |
| AIC | 0 | 19 | 83 | 44 | 2 |
| AICc | 1 | 22 | 84 | 36 | 5 |
| BIC | 0 | 22 | 86 | 37 | 3 |

Fitting the stellar normalization changes the lowest-AICc model for **47 of 142** galaxies with complete comparisons in both runs. The two leading baseline scores differ by less than two in 50 cases. In 91 cases the leading fit has at least one diagnostic warning. The rankings depend on parameter bounds, radial coverage and the assumed velocity errors. They cannot identify a dark matter particle or establish a universal gravity law.

[Galaxy rankings](results/rankings.csv) · [Scenario counts](results/counts.csv) · [Sensitivity figure](figures/Figure5.pdf)

## Application

The galaxy laboratory displays measured speeds, uncertainties, signed component velocities, residuals and fitted parameters. Manual trials leave the fitted statistics unchanged. The population workspace filters precomputed results by scenario and galaxy properties.

![Observed DDO154 velocities and model predictions](laboratory.png)

[Population view](population.png) · [Mobile view](mobile.png) · [Deployment](DEPLOY.md)

### Local execution

Run from the repository root with Python 3.12 in a virtual environment.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

For Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. The application uses local data and requires no credentials. For a standard-library server, run `python offline.py`. Opening `Explore.html` directly loads saved nominal fits and evaluates trial parameters in JavaScript. Keep the extracted directory structure for CSV links.

## Reproducibility

The following commands regenerate the processed observations, fits, population comparisons, benchmarks, simulations, browser viewer and notebook outputs. The batch uses five processes and replaces the result tables. Run in a clean checkout to preserve the distributed results.

    python catalog.py
    python batch.py
    python population.py
    python benchmark.py
    python simulation.py
    python portable.py
    python run_notebooks.py

The standard-library tests use the bundled results. The JavaScript comparison requires Node.js 20 or later.

    python -m unittest discover -v
    node tests/viewer.cjs

For the optional SciPy cross-check, PDF generation, pytest and JupyterLab, install the research dependencies.

    python -m pip install -r requirements-research.txt
    python check_scipy.py
    python visualization.py
    python -m pytest -q
    python -m jupyter lab notebooks

The report contains fixed narrative summaries and tables for this dataset. A change to the sample or model requires updating those passages and their assertions. Changes to the Python force laws also require matching changes in `trial.js` and regeneration of the standalone viewer.

## Software architecture

| Module | Responsibility |
|---|---|
| `catalog.py` | Parse the SPARC tables, check units and apply geometry perturbations |
| `models/__init__.py` | Evaluate signed baryonic forces, halo densities, enclosed masses and speeds |
| `analysis/fitting.py` | Optimize parameters, estimate local covariance and compute fit diagnostics |
| `batch.py`, `population.py` | Run seven scenarios and pair results by galaxy |
| `benchmark.py`, `simulation.py` | Evaluate published parameter sets and synthetic recovery |
| `app.py`, `offline.py`, `lab.html` | Streamlit and standard-library interfaces |
| `portable.py`, `trial.js` | Generate the portable viewer and calculate trial curves |
| `report.py`, `visualization.py` | Generate the scientific report and vector figures |
| [Notebooks](notebooks/) | Ring-level predictions, paired rankings and radial coverage |
| [Tests](tests/) | Physical limits, numerical integration, recovery, data integrity and interface checks |

## Attribution

Lelli, McGaugh & Schombert (2016), [AJ 152, 157](https://doi.org/10.3847/0004-6256/152/6/157). The [SPARC release](https://doi.org/10.5281/zenodo.16284118) is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tables are reformatted and used to calculate derived model quantities. Original rotation-curve reference codes are retained in the catalog. The [MIT license](LICENSE) covers project code.
