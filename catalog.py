"""Read the published SPARC tables, keeping raw signs and all quality classes."""
from pathlib import Path
import csv
from math import sin, radians, sqrt, isfinite

ROOT = Path(__file__).resolve().parent
RAW = ROOT/'data/raw'
FIELDS = 'T D eD method inc einc L eL Re SB Rd SB0 HI RHI flat eflat Q'.split()
COLUMNS = 'Dmodel r v err gas disk bulge SBdisk SBbulge'.split()

def load():
    info, curves = {}, {}
    for line in (RAW/'SPARC_Lelli2016c.mrt').read_text(encoding='utf8').splitlines()[98:]:
        name,*row = line.split()
        assert len(row)==18
        info[name] = dict(zip(FIELDS,map(float,row[:-1])),refs=row[-1])
        curves[name] = []
    for line in (RAW/'MassModels_Lelli2016c.mrt').read_text().splitlines()[25:]:
        name,*row = line.split()
        x = tuple(map(float,row))
        assert len(x)==9 and all(map(isfinite,x)) and x[1]>0 and x[3]>0
        curves[name].append(x)
    assert len(info)==175 and sum(map(len,curves.values()))==3391 and all(curves.values())
    return info,curves

def sample(rows,meta,d=0,i=0):
    scale = 1+d*meta['eD']/meta['D']
    angle = min(90,meta['inc']+i*meta['einc'])
    if scale<=0 or angle<=0:
        raise ValueError('Invalid geometry')
    f = sin(radians(meta['inc']))/sin(radians(angle))
    return [(r*scale,v*f,e*f,g*sqrt(scale),s*sqrt(scale),b*sqrt(scale))
            for _,r,v,e,g,s,b,*_ in rows]

def save(path,rows):
    path = ROOT/path
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf8') as out:
        writer = csv.DictWriter(out,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    info,curves=load()
    save('data/processed/galaxies.csv',[dict(galaxy=g,**m) for g,m in info.items()])
    save('data/processed/rings.csv',[dict(galaxy=g,**dict(zip(COLUMNS,x))) for g,c in curves.items() for x in c])
    print(len(info),sum(map(len,curves.values())),sum(m['Q']<3 and m['inc']>=30 for m in info.values()))
    print('distance discrepancies > 0.1 Mpc',[(g,m['D'],curves[g][0][0]) for g,m in info.items() if abs(m['D']-curves[g][0][0])>.101])
