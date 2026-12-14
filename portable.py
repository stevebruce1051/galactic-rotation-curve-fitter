"""Build a self-contained viewer from the two nominal fit tables."""
from catalog import ROOT,load,sample
from population import read
from models import MODELS,parameters,predict
import json,math

def build():
    info,curves=load()
    store={}
    for row in read('fits.csv'):
        case=row['case']
        if case not in ['fixed','free']:
            continue
        g=row['galaxy']
        data=sample(curves[g],info[g])
        obj=store.setdefault(g+str(case=='free').lower(),dict(galaxy=g,properties=info[g],data=data,results=[]))
        a={}
        for k,v in row.items():
            if k in ['model','flags','status']:
                a[k]=v
            elif k not in ['case','galaxy'] and v and math.isfinite(float(v)):
                a[k]=float(v)
        if a['status']=='ok':
            p={k:a[k] for k in parameters(a['model'],case=='free')}
            a['curve']=[predict(a['model'],x,**p) for x in data]
        obj['results'].append(a)
    assert len(store)==350
    page=(ROOT/'lab.html').read_text(encoding='utf8').replace('GALAXIES',json.dumps(list(info)))
    page=page[:page.index(' const r=await fetch')]+"""
 const result=JSON.parse(JSON.stringify(cache[g+get('free').checked]));
 if(t){
 let a=result.results.find(a=>a.model===t.model),p=t.values;
 if(!a.curve||Object.values(p).some(x=>!(x>0))||p.alpha!=null&&(p.alpha<.08||p.alpha>1))throw Error();
 a.curve=result.data.map(row=>velocity(a.model,p,row));
 a.displayChi=a.curve.reduce((s,v,i)=>s+((v-result.data[i][1])/result.data[i][2])**2,0);
 }
 obj=result;
 """+page[page.index(' const m=obj.properties;'):]
    page=page.replace('Fit all models','Load saved fits').replace('Fitting…','Loading…').replace('or server connection','and fit status').replace('OBSERVATIONAL ASTROPHYSICS','OFFLINE VIEWER • SAVED OPTIMA').replace('get(\'gal\').onchange=',(ROOT/'trial.js').read_text()+'\nconst cache='+json.dumps(store,separators=(',',':'),allow_nan=False)+';\n'+"get('gal').onchange=")
    page=page.replace('href="/','href="')
    (ROOT/'Explore.html').write_text(page,encoding='utf8')
if __name__=='__main__':
    build()

