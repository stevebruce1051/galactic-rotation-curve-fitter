"""Replay rounded published RAR parameters under Li et al. 2018 eq. 6."""
from catalog import load, sample,save
from models import predict
targets=[('DDO154',.19,3.87,61.2,3.482),('NGC3741',.31,3.35,72.8,.767),
         ('UGCA444',.49,.84,67.2,.330),('NGC3893',.45,19.4,49.5,.997)]
def check():
    m,c=load()
    results=[]
    for g,ml,d,inc,expected in targets:
        a=m[g]
        data=sample(c[g],a,(d-a['D'])/a['eD'],(inc-a['inc'])/a['einc'])
        assert all(x[-1]==0 for x in data)
        z=[(x[1]**2-predict('MOND',x,ml)**2)/(2*x[1]*x[2]) for x in data]
        value=sum(t*t for t in z)/(len(z)-3)
        print(g,round(value,4),expected)
        results.append(dict(galaxy=g,ml=ml,D=d,inc=inc,replay=value,published=expected))
    save('results/replay.csv',results)
if __name__=='__main__':
    check()
