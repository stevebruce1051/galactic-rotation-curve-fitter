"""Seeded parametric experiment on a synthetic Burkert halo."""
from random import Random
from statistics import median
from models import predict
from analysis.fitting import fit
from catalog import save

def experiment(reps=100):
    rng=Random(2026)
    truth=dict(rho=2e7,rs=4)
    rows=[]
    for coverage,end in [('extended',30.),('inner',1.5)]:
        for trial in range(reps):
            data=[]
            for i in range(24):
                r=.1*(end/.1)**(i/23)
                v=predict('Burkert',(r,0,2,0,0,0),**truth)
                data.append((r,v+rng.gauss(0,2),2.,0,0,0))
            a=fit('Burkert',data)
            rows.append(dict(coverage=coverage,trial=trial,**a))
        for k,v in truth.items():
            complete=[a for a in rows if a['coverage']==coverage and k+'_lo' in a]
            hits=sum(a[k+'_lo']<=v<=a[k+'_hi'] for a in complete)
            print(coverage,k,'median',round(median(a[k] for a in complete),3),'covered',hits,'of',len(complete),'intervals,',reps-len(complete),'unavailable')
    save('results/synthetic.csv',rows)
if __name__=='__main__':
    experiment()
