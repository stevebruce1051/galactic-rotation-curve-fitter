"""Run plain Python notebook cells without a Jupyter installation."""
from pathlib import Path
import json,io,contextlib
for path in sorted(Path('notebooks').glob('*.ipynb')):
    notebook=json.loads(path.read_text(encoding='utf8'))
    namespace={}
    n=0
    for cell in notebook['cells']:
        if cell['cell_type']!='code':
            continue
        n+=1
        out=io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(compile(''.join(cell['source']),str(path),'exec'),namespace)
        cell['execution_count']=n
        cell['outputs']=[dict(output_type='stream',name='stdout',text=out.getvalue().splitlines(True))]
        print(path,n,out.getvalue()[:120])
    path.write_text(json.dumps(notebook,indent=1),encoding='utf8')
