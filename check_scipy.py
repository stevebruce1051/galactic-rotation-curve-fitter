"""Optional independent cross-check. Requires NumPy and SciPy."""
import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import quad
from catalog import load,sample
from models import BOUNDS,MODELS,mass,density,parameters,predict
from analysis.fitting import fit

def check():
    m,c=load()
    for g in ('DDO154','NGC3198','NGC7814'):
        rows=sample(c[g],m[g])
        for j in MODELS[1:4]:
            a=fit(j,rows)
            keys=parameters(j,False)
            p={k:a[k] for k in keys}
            for r in (.1,1.,10.):
                integ=quad(lambda t:4*np.pi*t*t*density(j,t,**p),0,r)[0]
                np.testing.assert_allclose(mass(j,r,**p),integ,rtol=1e-6)
            def fun(x):
                params=dict(zip(keys,np.exp(x)))
                return [(row[1]-predict(j,row,**params))/row[2] for row in rows]
            bounds=np.log([BOUNDS[k] for k in keys]).T
            res=least_squares(fun,np.clip(np.log(list(p.values())),*bounds),bounds=bounds)
            print(g,j,'simplex chi2',a['chi2'],'local SciPy refinement',2*res.cost,res.success)
if __name__=='__main__':
    check()
