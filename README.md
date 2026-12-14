# Galactic Rotation Curve Fitter

**Stephen Amakye · Howard University — Undergraduate Physics Student**

Independent work. This project is not an official Howard University research product.

[Research report](research_report/Rotation.pdf) · [Mathematical guide](documentation/Guide.md) · [Deployment and maintenance](DEPLOY.md) · [Data attribution](data/sources.md)

An independent computational astrophysics study of 175 SPARC disk galaxies. Fit Newtonian stars and gas, NFW, Burkert, Einasto and an algebraic MOND relation to the same observed velocities. Inspect every residual and ask how stable the lowest information score is.

[Open the Streamlit application](https://galactic-rotation-curve-fitter.streamlit.app/) · [Browser test run](https://github.com/stevebruce1051/galactic-rotation-curve-fitter/actions/runs/49208463660)

![DDO154 in the Streamlit laboratory](laboratory.png)

[Population workspace](population.png) · [Mobile layout](mobile.png) · Chromium screenshots captured in GitHub Actions.

## Start in one minute

Extract the ZIP first. Open **Explore.html** in a modern browser. It embeds both nominal result sets and runs trial calculations locally. Pick DDO154, hide Stars+gas and MOND using the legend, then compare Burkert and Einasto. Turn on Fit stellar M/L to load the second set. The CSV links need the extracted directory structure.

The standalone viewer loads precomputed optima. For fresh Python optimization with no third-party dependencies use Python 3.11+ from the repository root.

    python offline.py

It opens a loopback-only server on a dynamically selected port. Stop it with Ctrl+C. Alternatively use the full Streamlit application with the population filters. Python 3.12 is recommended for dependencies.

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

On macOS/Linux activate with `source .venv/bin/activate`. No API key or remote database is needed. Use the Plotly camera for images. The HTML report download includes the interactive plot and tables. Trial curves never replace the optimized statistics.

## Findings and interpretation

The fixed-stellar comparison has 148 complete galaxies. Burkert has the lowest AICc in 84, but 50 galaxies have a first-to-second margin below two and 91 winners have a warning. Changing stellar normalization changes the winner for 47/142 paired galaxies. Do not infer a particle identity or a universal gravity law. Read research_report/Rotation.pdf and figures/Figure5.pdf before reporting counts.

## Reproduce

Run these from the extracted directory. The first group uses only standard Python. Batch overwrites the supplied result CSVs, uses five worker processes and can take several minutes. Preserve a copy before modifying assumptions.

    python catalog.py
    python batch.py
    python population.py
    python benchmark.py
    python simulation.py
    python portable.py
    python run_notebooks.py
    python -m unittest discover -v

Additional checks and outputs with the full environment installed

    python -m pip install -r requirements-research.txt
    python -m pytest -q
    python check_scipy.py
    python visualization.py
    python guides.py
    python -m jupyter lab notebooks

Optional JavaScript consistency test with Node 20+ from the repository root

    node tests/viewer.cjs

The report generator contains reviewed narrative and numerical summaries for this release. Update the text, tables and checks before applying it to a changed dataset or method. The embedded viewer must be rebuilt after refits. If the force law changes, update trial.js too.

## Where to look

| Location | Purpose |
|---|---|
| data/sources.md | Provenance, units, selection and attribution |
| catalog.py | Parse, validate, rescale and export both tables |
| models/__init__.py | Parameter lists, force law, density and mass |
| analysis/fitting.py | Bounded search, covariance, statistics and flags |
| batch.py | Seven scenario runs and nominal residuals |
| population.py | Paired scores, inner RMS, rank correlations |
| benchmark.py | Replay published acceleration fits |
| app.py | Streamlit and Plotly research interface |
| offline.py, lab.html | Python server and SVG laboratory |
| portable.py, trial.js | Assemble the standalone viewer |
| report.py, visualization.py | ReportLab vector charts and PDF |
| notebooks/ | Worked Python cells with captured output |
| documentation/ | Learning guide, interview practice, validation record |

## Reading the results

- fits.csv has one row per galaxy, case and model. For a fixed parameter, an empty fitted column means it was held constant. Missing scores are undefined. See status before sorting. All cases have the same ring set within each galaxy.
- residuals.csv gives the two nominal cases at every usable ring. Positive z means underprediction.
- rankings.csv contains only complete five-way AICc comparisons after quality cuts. Gap is second minus first AICc. Delta is NFW minus Burkert AICc. Inner is their standardized RMS difference within 2 kpc where at least three rings exist. Poor means every reduced chi-square exceeds two.
- counts.csv compares each case on its intersection with the baseline. The switches column follows the named metric. Close always refers to AICc, poor always to reduced chi-square. The summary.txt file records the released population run.
- *_se gives a local standard error in physical units. *_lo and *_hi are approximate 95% limits. *_corr refers to the correlation between fitted log parameters. A blank interval can indicate extremely poor precision.
- Flags include bound (within 0.001 natural-log units), starts (objective range above 0.01), correlated (absolute local correlation above 0.98), weak (log standard error above one), singular (local inversion failed). These can coexist. A successful numerical evaluation does not guarantee a physically well determined fit.

## Validation status

See documentation/Validation.md. The Python analysis and standalone JavaScript comparisons were executed. GitHub Actions subsequently passed the Python suite, offline viewer checks, Streamlit AppTest for both views and Chromium checks at desktop and mobile widths on Python 3.12. The optional SciPy script, live Jupyter UI and pytest were not part of that run. The cloud environment also supports a separate NumPy pin for Python 3.13.

## Attribution

Use the original SPARC citation and consult each galaxy's source references. Observational tables by Lelli, McGaugh and Schombert, [SPARC](https://doi.org/10.5281/zenodo.16284118), are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This repository reformats them and includes derived models. The MIT license applies to this project's code only. This is an AI-assisted educational investigation with no institutional endorsement. ChatGPT generated substantial portions of the implementation, analysis scripts, tests, interface and explanatory materials. The project does not claim independent peer review or a discovery.
