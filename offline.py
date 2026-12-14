"""Dependency-free browser laboratory on loopback only."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse,parse_qs
import json,webbrowser,math
from catalog import ROOT,load,sample
from models import MODELS,parameters,predict
from analysis.fitting import fit
info,curves=load()

def analyze(g,free=False,trial=None):
    data=sample(curves[g],info[g])
    rows=[]
    for j in MODELS:
        a=fit(j,data,free)
        if a['status']=='ok':
            p={k:a[k] for k in parameters(j,free)}
            if trial and j==trial['model']:
                p.update(trial['values'])
            try:
                a['curve']=[predict(j,x,**p) for x in data]
                a['displayChi']=sum(((x[1]-v)/x[2])**2 for x,v in zip(data,a['curve']))
            except ValueError:
                a['status']='invalid trial'
        rows.append({k:v for k,v in a.items() if not isinstance(v,float) or math.isfinite(v)})
    return dict(galaxy=g,properties=info[g],data=data,results=rows)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url=urlparse(self.path)
        if url.path=='/':
            body=(ROOT/'lab.html').read_text(encoding='utf8').replace('GALAXIES',json.dumps(list(info))).encode()
            mime='text/html'
        elif url.path=='/fit':
            args=parse_qs(url.query)
            try:
                obj=analyze(args['g'][0],args['free'][0]=='true',json.loads(args.get('trial',['null'])[0]))
                body=json.dumps(obj,allow_nan=False).encode()
            except (KeyError,ValueError,TypeError,ArithmeticError):
                return self.send_error(400)
            mime='application/json'
        elif url.path in ['/results/fits.csv','/results/rankings.csv','/results/counts.csv','/data/processed/rings.csv']:
            body=(ROOT/url.path[1:]).read_bytes()
            mime='text/csv'
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    url='http://127.0.0.1:'+str(server.server_port)
    print(url,flush=True)
    webbrowser.open(url)
    server.serve_forever()
