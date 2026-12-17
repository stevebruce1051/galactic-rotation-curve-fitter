# Runtime and deployment

[Public application](https://galactic-rotation-curve-fitter.streamlit.app/) · [Continuous integration](https://github.com/stevebruce1051/galactic-rotation-curve-fitter/actions/workflows/checks.yml)

Streamlit Community Cloud serves `app.py` from the repository root on `main`. The public application reads bundled observations and precomputed population tables. No paid API, external database or secrets are required. The optional `offline.py` server binds only to loopback.

## Configuration

Use the [local setup](README.md#local-execution) for development. Python 3.12 is used in CI. The cloud configuration also supports Python 3.13 through the conditional NumPy pin in `requirements.txt`. The theme and server settings are in `.streamlit/config.toml`. Research dependencies are isolated in `requirements-research.txt`.

In [Community Cloud](https://share.streamlit.io/), a fresh deployment uses **Create app**, **Deploy from repo**, repository `stevebruce1051/galactic-rotation-curve-fitter`, branch `main`, entry point `app.py`. Select the Python version in Advanced settings. Check the effective runtime in the build logs.

## Verification and updates

The [workflow](.github/workflows/checks.yml) installs dependencies, checks their compatibility, runs the Python and JavaScript suites, exercises both workspaces through Streamlit AppTest and captures desktop and mobile Chromium screenshots. The artifact includes the application log.

For local browser checks, start Streamlit and run the following in a second terminal from the same environment.

    python -m pip install playwright
    python -m playwright install chromium
    python tests/browser_check.py

After a model or data change, regenerate the outputs in the [reproduction sequence](README.md#reproducibility) and reconcile the report tables against the new results. Run `python package_release.py` to generate the source archive and checksums. New distribution files require explicit inclusion in the packaging list.

Changes on main trigger deployment. Verify the public URL after the build, including DDO154, stellar normalization, population filters and CSV export. For the bundled release the fixed Burkert chi-square for DDO154 is approximately 12.44. If a deployment regresses, inspect the logs and revert the affected commit through a new commit.
