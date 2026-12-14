"""Assemble a source and results snapshot, excluding local environments."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
folders='analysis data documentation figures models notebooks research_report results tests'.split()
paths=list(Path('.').glob('*.py'))+[Path(x) for x in '.gitignore .gitattributes .streamlit/config.toml .github/workflows/checks.yml DEPLOY.md requirements-research.txt laboratory.png mobile.png population.png README.md requirements.txt LICENSE Explore.html lab.html trial.js'.split()]
for folder in folders:
    paths.extend(p for p in Path(folder).rglob('*') if p.is_file() and not any(part.startswith('.') or part=='__pycache__' for part in p.parts))
paths=sorted(paths)
manifest=Path('SHA256SUMS.txt')
manifest.write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.as_posix()+'\n' for p in paths),encoding='utf8')
name='Galactic-Rotation-Curve-Fitter.zip'
with ZipFile(name,'w',compression=ZIP_DEFLATED) as z:
    for p in paths+[manifest]:
        z.write(p,'galactic-rotation-curve-fitter/'+p.as_posix())
with ZipFile(name) as z:
    assert z.testzip() is None
    print(len(z.namelist()),'files',Path(name).stat().st_size,'bytes')

