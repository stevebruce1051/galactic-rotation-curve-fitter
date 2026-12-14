import unittest,threading,json,http.client,math
from offline import Handler,ThreadingHTTPServer,analyze
from catalog import *
from models import *
from population import read
from analysis.fitting import fit

class Pipeline(unittest.TestCase):
    def test_http(self):
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            try:
                conn=http.client.HTTPConnection('127.0.0.1',server.server_port)
                for path in ['/','/fit?g=DDO154&free=true','/results/counts.csv']:
                    try:
                        conn.request('GET',path)
                    except PermissionError as exc:
                        self.skipTest('Loopback denied: '+str(exc))
                    resp=conn.getresponse()
                    self.assertEqual(resp.status,200)
                    content=resp.read()
                    if path.startswith('/fit'):
                        self.assertEqual(len(json.loads(content)['results']),5)
                conn.close()
            finally:
                server.shutdown()
                thread.join()

    def test_geometry(self):
        info,curves=load()
        m=info['NGC3198']
        a,b=[sample(curves['NGC3198'],m,d=i)[0] for i in (0,1)]
        self.assertAlmostEqual(bary(a)/a[0],bary(b)/b[0])

    def test_mond(self):
        self.assertAlmostEqual(A0,3702.8131,3)
        for s,expected in [(1e-6,1e-6*sqrt(A0)),(1e5,1e10)]:
            self.assertAlmostEqual(predict('MOND',(1,0,1,s,0,0))**2/expected,1,6)

    def test_inventory(self):
        a=read('fits.csv')
        self.assertEqual(len(set((x['case'],x['galaxy'],x['model']) for x in a)),6125)
        for x in a:
            if x['status']=='ok':
                self.assertAlmostEqual(float(x['AIC']),float(x['chi2'])+2*int(x['k']))
                self.assertTrue(math.isfinite(float(x['BIC'])))
        for x in read('residuals.csv'):
            self.assertAlmostEqual(float(x['z']),(float(x['v'])-float(x['pred']))/float(x['err']))

    def test_ml(self):
        a=fit('Stars+gas',[(i,i*sqrt(.63),.1,0,i,0) for i in range(1,11)],True)
        self.assertAlmostEqual(a['ml'],.63,4)
        self.assertTrue(a['ml_lo']<.63<a['ml_hi'])

    def test_trial(self):
        obj=analyze('DDO154',False,dict(model='Burkert',values={'rs':2.1}))
        self.assertNotEqual(obj['results'][2]['displayChi'],obj['results'][2]['chi2'])
