"""Package only the reviewed source, data, analysis and documentation files."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
FILES = """
.gitattributes
.github/workflows/checks.yml
.gitignore
.streamlit/config.toml
DEPLOY.md
Explore.html
LICENSE
README.md
analysis/__init__.py
analysis/fitting.py
app.py
batch.py
benchmark.py
catalog.py
check_scipy.py
data/processed/galaxies.csv
data/processed/rings.csv
data/raw/MassModels_Lelli2016c.mrt
data/raw/SPARC_Lelli2016c.mrt
data/sources.md
documentation/Methods.md
documentation/Validation.md
figures/Figure1.pdf
figures/Figure2.pdf
figures/Figure3.pdf
figures/Figure4.pdf
figures/Figure5.pdf
lab.html
laboratory.png
mobile.png
models/__init__.py
notebooks/01_Rings.ipynb
notebooks/02_Population.ipynb
offline.py
package_release.py
population.png
population.py
portable.py
report.py
requirements-research.txt
requirements.txt
research_report/Rotation.pdf
results/counts.csv
results/fits.csv
results/rankings.csv
results/replay.csv
results/residuals.csv
results/simulation.txt
results/summary.txt
results/synthetic.csv
results/tests.txt
results/viewer.txt
run_notebooks.py
simulation.py
tests/__init__.py
tests/browser_check.py
tests/test_physics.py
tests/test_pipeline.py
tests/viewer.cjs
trial.js
visualization.py
""".splitlines()

def build():
    paths = [ROOT / name for name in FILES if name]
    for path in paths:
        if not path.is_file() or not path.resolve().is_relative_to(ROOT):
            raise ValueError(path)
    manifest = ROOT / "SHA256SUMS.txt"
    manifest.write_bytes("".join(
        f"{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n"
        for p in paths
    ).encode())
    output = ROOT / "Galactic-Rotation-Curve-Fitter.zip"
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in paths + [manifest]:
            archive.write(path, "galactic-rotation-curve-fitter/" + path.relative_to(ROOT).as_posix())
    with ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("Archive integrity check failed")
        print(len(archive.namelist()), "files", output.stat().st_size, "bytes")

if __name__ == "__main__":
    build()
