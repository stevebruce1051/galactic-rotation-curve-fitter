"""Run from project root. Each worker handles one galaxy and scenario."""
from concurrent.futures import ProcessPoolExecutor
from catalog import load,sample,save
from models import MODELS,BOUNDS,parameters,predict
from analysis.fitting import fit

SCENARIOS={'fixed':(0,0),'free':(0,0),'near':(-1,0),'far':(1,0),'face':(0,-1),'edge':(0,1),'wide':(0,0)}
def run(job):
    g,m,rows,case=job
    data=sample(rows,m,*SCENARIOS[case])
    bounds=BOUNDS if case!='wide' else dict(BOUNDS,rho=(1e2,1e12),rs=(.01,1000))
    fits=[]
    residuals=[]
    for model in MODELS:
        result=fit(model,data,case=='free',bounds)
        fits.append(dict(galaxy=g,case=case,primary=int(m['Q']<3 and m['inc']>=30),**result))
        if result['status']=='ok' and case in ('fixed','free'):
            p={k:result[k] for k in parameters(model,case=='free')}
            for row in data:
                r,v,e=row[:3]
                pred=predict(model,row,**p)
                residuals.append(dict(galaxy=g,case=case,model=model,r=r,v=v,err=e,pred=pred,z=(v-pred)/e))
    return fits,residuals

if __name__=='__main__':
    info,curves=load()
    fits=[]
    residuals=[]
    with ProcessPoolExecutor(5) as pool:
        for case in SCENARIOS:
            for f,z in pool.map(run,[(g,m,curves[g],case) for g,m in info.items()]):
                fits.extend(f)
                residuals.extend(z)
            save('results/fits.csv',fits)
            if case in ('fixed','free'):
                save('results/residuals.csv',residuals)
            print(case,len(fits),flush=True)
