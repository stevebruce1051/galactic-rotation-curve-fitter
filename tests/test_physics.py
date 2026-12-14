import unittest
from models import *
from analysis.fitting import fit
from catalog import load,sample

class Physics(unittest.TestCase):
    def test_catalog(self):
        m,c=load()
        self.assertEqual(sum(t['inc']>=30 and t['Q']<3 for t in m.values()),153)
        self.assertEqual(len(c),175)

    def test_integral(self):
        for model in MODELS[1:4]:
            for r in (.02,2,50):
                dr=r/10000
                radii=[(i+.5)*dr for i in range(10000)]
                numeric=sum(4*pi*x*x*density(model,x,2e7,3)*dr for x in radii)
                self.assertAlmostEqual(mass(model,r,2e7,3)/numeric,1,places=5)

    def test_recovery(self):
        for model in MODELS[1:4]:
            p=dict(rho=2e7,rs=4)
            if model=='Einasto':
                p['alpha']=.27
            rows=[]
            for j in range(30):
                r=.15*1.23**j
                v=predict(model,(r,0,1,0,0,0),**p)
                rows.append((r,v,1,0,0,0))
            result=fit(model,rows)
            for key in p:
                self.assertAlmostEqual(result[key]/p[key],1,places=3)

    def test_nfw(self):
        from math import log
        self.assertAlmostEqual(mass('NFW',1,1,1),4*pi*(log(2)-.5))

    def test_sign(self):
        self.assertEqual(bary((1,0,1,-2,4,0)),4)

    def test_failure(self):
        self.assertEqual(fit('NFW',[])['status'],'insufficient')
        self.assertEqual(fit('Stars+gas',[(1,2,1,-1,0,0)])['status'],'invalid')
