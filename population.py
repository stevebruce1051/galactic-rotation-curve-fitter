"""Paired comparisons. Each galaxy receives one vote."""
from catalog import ROOT,load,save
from models import MODELS
from collections import Counter,defaultdict
from statistics import median,correlation
from csv import DictReader
from math import log10

def read(name):
    with (ROOT/'results'/name).open() as f:
        return list(DictReader(f))

def rank(x):
    s=sorted(x)
    return [s.index(v)+(s.count(v)-1)/2 for v in x]

def summarize():
    info,_=load()
    rows=read('fits.csv')
    groups=defaultdict(dict)
    for a in rows:
        if a['primary']=='1':
            groups[a['case'],a['galaxy']][a['model']]=a
    result=[]
    for (case,g),models in groups.items():
        if len(models)!=5 or not all(a['AICc'] for a in models.values()):
            continue
        m=info[g]
        entry=dict(case=case,galaxy=g,L=m['L'],SB=m['SB'],T=m['T'],mass=.5*m['L']+1.33*m['HI'])
        for key in ('AIC','AICc','BIC','chi2'):
            values=sorted((float(a[key]),j) for j,a in models.items())
            entry[key]=values[0][1]
            if key=='AICc':
                entry['gap']=values[1][0]-values[0][0]
                entry['flags']=models[entry[key]]['flags']
        entry['poor']=int(min(float(a['reduced']) for a in models.values())>2)
        entry['delta']=float(models['NFW']['AICc'])-float(models['Burkert']['AICc'])
        if int(models['NFW']['innerN'])>=3:
            entry['inner']=float(models['NFW']['innerRMS'])-float(models['Burkert']['innerRMS'])
        result.append(entry)
    save('results/rankings.csv',result)
    base={r['galaxy']:r for r in result if r['case']=='fixed'}
    stats=[]
    for case in dict.fromkeys(a['case'] for a in rows):
        sub=[a for a in result if a['case']==case and a['galaxy'] in base]
        for key in ['AIC','AICc','BIC','chi2']:
            counts=Counter(a[key] for a in sub)
            stats.append(dict(case=case,metric=key,N=len(sub),**{j:counts[j] for j in MODELS},
                              switches=sum(a[key]!=base[a['galaxy']][key] for a in sub),
                              close=sum(a['gap']<2 for a in sub),poor=sum(a['poor'] for a in sub)))
    save('results/counts.csv',stats)
    b=list(base.values())
    print('attempts',Counter(a['status'] for a in rows))
    for r in stats:
        if r['metric']=='AICc' or r['case']=='fixed':
            print(*r.values())
    print('disagree, flagged, poor',sum(len({r[k] for k in ('AIC','AICc','BIC')})>1 for r in b),sum(bool(r['flags']) for r in b),[r['galaxy'] for r in b if r['poor']])
    for key in ('L','mass','SB','T'):
        x=[r[key] for r in b]
        print(key,median(x),round(correlation(rank(x),rank([r['delta'] for r in b])),3))
    for low in (True,False):
        sub=[r for r in b if (r['SB']<median(a['SB'] for a in b))==low]
        print('low' if low else 'high',len(sub),Counter(r['AICc'] for r in sub))
    z=[r['inner'] for r in b if 'inner' in r]
    print('inner',len(z),sum(v>0 for v in z),median(z))
    for j in MODELS:
        sub=[groups['fixed',g][j] for g in base]
        print(j,*[round(median(float(a[k]) for a in sub),3) for k in ('reduced','bias')],sum('bound' in a['flags'] for a in sub),sum('starts' in a['flags'] for a in sub))
    return b

if __name__=='__main__':
    summarize()
