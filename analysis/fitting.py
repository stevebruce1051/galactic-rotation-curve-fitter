"""Multistart bounded Nelder-Mead in log coordinates, with local Fisher errors."""
from math import exp,log,sqrt,inf,isfinite
from models import parameters,BOUNDS,predict

def simplex(fun,start,bounds):
    n=len(start)
    def point(x):
        x=[min(b,max(a,v)) for v,(a,b) in zip(x,bounds)]
        return fun(x),x
    pts=[point(start)]+[point([v+(.25 if i==j else 0) for i,v in enumerate(start)]) for j in range(n)]
    for it in range(600):
        pts.sort()
        best,x=pts[0]
        if not isfinite(best):
            break
        if max(abs(u-v) for _,z in pts for u,v in zip(x,z))<1e-5:
            return best,x,it,True
        c=[sum(col)/n for col in zip(*(z for _,z in pts[:-1]))]
        def step(t):
            return point([a+t*(a-b) for a,b in zip(c,pts[-1][1])])
        ref=step(1)
        if ref[0]<best:
            pts[-1]=min(ref,step(2))
        elif ref[0]<pts[-2][0]:
            pts[-1]=ref
        else:
            con=step(.5 if ref[0]<pts[-1][0] else -.5)
            if con[0]<min(ref[0],pts[-1][0]):
                pts[-1]=con
            else:
                pts=[pts[0]]+[point([(a+b)/2 for a,b in zip(x,z)]) for _,z in pts[1:]]
    return *min(pts),it,False

def covariance(res,x):
    n=len(x)
    cols=[]
    for i in range(n):
        a,b=x.copy(),x.copy()
        a[i]+=1e-5
        b[i]-=1e-5
        cols.append([(u-v)/2e-5 for u,v in zip(res(a),res(b))])
    mat=[[sum(u*v for u,v in zip(c,d)) for d in cols]+[float(i==j) for j in range(n)] for i,c in enumerate(cols)]
    for i in range(n):
        p=mat[i][i]
        if p<1e-10:
            raise ArithmeticError
        mat[i]=[v/p for v in mat[i]]
        for j in range(n):
            if j!=i:
                mat[j]=[a-mat[j][i]*b for a,b in zip(mat[j],mat[i])]
    return [row[n:] for row in mat]

def fit(model,data,free=False,bounds=BOUNDS):
    keys=parameters(model,free)
    n,k=len(data),len(keys)
    out=dict(model=model,n=n,k=k,status='insufficient')
    if n<=k:
        return out
    box=[tuple(map(log,bounds[key])) for key in keys]
    def physical(x):
        return dict(zip(keys,map(exp,x)))
    def residual(x):
        p=physical(x)
        return [(row[1]-predict(model,row,**p))/row[2] for row in data]
    def objective(x):
        try:
            return sum(v*v for v in residual(x))
        except (ArithmeticError,ValueError):
            return inf
    starts=[dict(rho=a,rs=b,ml=c,alpha=d) for a,b,c,d in
            [(1e8,1,.25,.16),(1e7,10,.5,.3),(1e6,50,.9,.6)]]
    runs=[simplex(objective,[log(s[j]) for j in keys],box) for s in starts] if k else [(objective([]),[],0,True)]
    chi,x,it,ok=min(runs)
    out.update(iterations=it,converged=sum(t[3] for t in runs),trials=len(runs))
    if not isfinite(chi) or not ok:
        out['status']='invalid' if not isfinite(chi) else 'iteration limit'
        return out
    flags=[]
    spread=max(t[0] for t in runs)-chi
    if spread>.01:
        flags.append('starts')
    if any(min(v-a,b-v)<.001 for v,(a,b) in zip(x,box)):
        flags.append('bound')
    z=residual(x)
    inner=[v for row,v in zip(data,z) if row[0]<=2]
    aic=chi+2*k
    out.update(status='ok',**physical(x),spread=spread,chi2=chi,reduced=chi/(n-k),
               AIC=aic,AICc=aic+2*k*(k+1)/(n-k-1) if n>k+1 else None,
               BIC=chi+k*log(n),bias=sum(z)/n,innerN=len(inner),
               innerRMS=sqrt(sum(v*v for v in inner)/len(inner)) if inner else None)
    try:
        cov=covariance(residual,x)
        for i,key in enumerate(keys):
            se=sqrt(cov[i][i])
            if se>1:
                flags.append('weak')
            out[key+'_se']=exp(x[i])*se
            if se<10:
                out[key+'_lo']=exp(x[i]-1.96*se)
                out[key+'_hi']=exp(x[i]+1.96*se)
            for j in range(i):
                corr=cov[i][j]/(se*sqrt(cov[j][j]))
                out[key+'_'+keys[j]+'_corr']=corr
                if abs(corr)>.98:
                    flags.append('correlated')
    except (ValueError,ArithmeticError):
        flags.append('singular')
    out['flags']=' '.join(sorted(set(flags)))
    return out
