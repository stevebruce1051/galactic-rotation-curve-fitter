"""Additional distribution and selection figures, using report plotting functions."""
import report as r
from math import log10
from reportlab.pdfgen.canvas import Canvas

r.c=Canvas('figures/Figure5.pdf',pagesize=(612,792))
r.txt(46,740,'Model selection across SPARC',23,r.navy,'Helvetica-Bold')
series=[]
for j,col in zip(r.MODELS,r.colors):
    values=sorted(log10(float(r.f[a['galaxy'],j]['reduced'])) for a in r.base)
    series.append((j,col,[(v,(i+1)/len(values),0) for i,v in enumerate(values)]))
r.plot(686,'A    Cumulative distribution of fit errors','log10 reduced chi-square','Fraction at or below',series)
r.txt(46,432,'B    How often does the preferred model change?',12,r.navy,'Helvetica-Bold')
for i,a in enumerate(x for x in r.read('counts.csv') if x['metric']=='AICc' and x['case']!='fixed'):
    y=399-32*i
    label={'free':'Free stellar M/L','near':'Lower distance','far':'Higher distance','face':'Lower inclination','edge':'Higher inclination','wide':'Wider bounds'}[a['case']]
    r.txt(46,y,label,10)
    v=int(a['switches'])/int(a['N'])
    r.line(170,y+3,470,y+3,'#E3EBEF',12)
    r.line(170,y+3,170+750*v,y+3,r.teal,12)
    r.txt(481,y,f"{a['switches']}/{a['N']}  ({v:.1%})",9)
for i in range(5):
    r.txt(170+i*75,209,str(i*10)+'%',9,align='center')
r.y=155
r.para('Figure 5. The upper panel counts each of the 148 baseline galaxies once per model. Leftward curves indicate smaller reduced chi-square. At log10 = 0 the reduced chi-square equals one. The lower panel shows the fraction switching AICc leader relative to fixed M/L, using galaxies with complete scores in both scenarios. Geometry changes are one catalog error at a time.')
r.c.save()
