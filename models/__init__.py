"""Radii in kpc, masses in solar masses, speeds in km/s."""
from math import pi, log1p, atan, sqrt, exp, expm1, lgamma, log
A0=1.2e-10*3.08567758149e16/1000
G = 4.30091727e-6
MODELS = ['Stars+gas','NFW','Burkert','Einasto','MOND']
BOUNDS = {'rho':(1e3,1e11),'rs':(.05,300),'ml':(.1,1.2)}

BOUNDS['alpha']=(.08,1.)
def parameters(model,free):
    return (['rho','rs'] if model in MODELS[1:4] else [])+(['alpha'] if model=='Einasto' else [])+(['ml'] if free else [])

def density(model,r,rho,rs,alpha=.2):
    x=r/rs
    if model=='NFW':
        return rho/(x*(1+x)**2)
    if model=='Burkert':
        return rho/((1+x)*(1+x*x))
    if model=='Einasto':
        return rho*exp(2*(1-x**alpha)/alpha)
    raise ValueError(model)

def mass(model,r,rho,rs,alpha=.2):
    x=r/rs
    if model=='NFW':
        f=log1p(x)-x/(1+x)
    elif model=='Burkert':
        f=x**3/3-x**4/4 if x<.001 else (2*log1p(x)+log1p(x*x)-2*atan(x))/4
    elif model=='Einasto':
        # Positive series for lower incomplete gamma, saturating in far tail.
        a=3/alpha
        z=2*x**alpha/alpha
        if z>160:
            f=exp(2/alpha+a*log(alpha/2)+lgamma(a))/alpha
        else:
            term=total=1.
            for j in range(1,500):
                term*=z/(a+j)
                total+=term
                if term<1e-13*total:
                    break
            f=x**3*exp(2/alpha-z)*total/3
    else:
        raise ValueError(model)
    return 4*pi*rho*rs**3*f

def bary(row,ml=.5):
    r,v,e,g,s,b=row
    return g*abs(g)+ml*(s*abs(s)+1.4*b*abs(b))

def predict(model,row,ml=.5,**halo):
    r=row[0]
    u=bary(row,ml)
    if model=='MOND' and u>0:
        u/=-expm1(-sqrt(u/(A0*r)))
    elif model not in ('Stars+gas','MOND'):
        u+=G*mass(model,r,**halo)/r
    if u<0:
        raise ValueError('outward net acceleration')
    return sqrt(u)
