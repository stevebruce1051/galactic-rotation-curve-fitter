"""Vector report and reusable figure sheets. Run after population.py."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from population import read
from catalog import ROOT,load,sample
from models import MODELS,parameters,density,mass
from math import log10,sqrt,asinh
from collections import Counter

navy='#17334A'
teal='#007C78'
colors=['#697B89','#CB571A',teal,'#7355B9','#B6386D']
info,curves=load()
fits=read('fits.csv')
assert len(fits)==6125
base=[a for a in read('rankings.csv') if a['case']=='fixed']
assert len(base)==148 and sum(a['AICc']=='Burkert' for a in base)==84
f={(a['galaxy'],a['model']):a for a in fits if a['case']=='fixed'}
res=read('residuals.csv')
(ROOT/'figures').mkdir(exist_ok=True)
(ROOT/'research_report').mkdir(exist_ok=True)
pdf=Canvas(str(ROOT/'research_report/Rotation.pdf'),pagesize=(612,792))
pdf.setTitle('Galactic Rotation Curve Fitter | SPARC research report')
c=pdf
def txt(x,y,string,size=10,col=navy,font='Helvetica',align='left'):
    c.setFillColor(HexColor(col))
    c.setFont(font,size)
    getattr(c,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x,y,str(string))
def line(x,y,u,v,color='#D6E1E5',width=.5):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    c.line(x,y,u,v)
def page(i,title):
    global y
    txt(46,751,'SPARC    /    COMPUTATIONAL ASTROPHYSICS',9,teal,'Helvetica-Bold')
    txt(566,751,f'RESEARCH NOTE     {i:02}   /   08',9,navy,align='right')
    line(46,738,566,738,teal,1)
    txt(46,701,title,24,navy,'Helvetica-Bold')
    line(46,44,566,44)
    txt(46,28,'GALACTIC ROTATION CURVE FITTER     /     Independent computational study',8)
    txt(566,28,'SPARC 2016   •   3.6 µm',8,align='right')
    y=672
def h(s):
    global y
    txt(46,y,s,13,teal,'Helvetica-Bold')
    y-=20
def para(s,size=11):
    global y
    for a in simpleSplit(s,'Helvetica',size,518):
        txt(46,y,a,size)
        y-=size*1.39
    y-=11
def end():
    assert y>36,y
    c.showPage()
def table(rows,widths):
    global y
    for j,row in enumerate(rows):
        if j%2==0:
            c.setFillColor(HexColor('#EDF4F5'))
            c.rect(46,y-6,520,20,fill=1,stroke=0)
        x=53
        for val,w in zip(row,widths):
            txt(x,y,val,9.8,navy,'Helvetica-Bold' if j==0 else 'Helvetica')
            x+=w
        y-=20
    y-=14
def plot(top,label,xlab,ylab,series,scatter=False):
    # Series: label, color, [(x,y,vertical error), ...]
    x0,x1=99,548
    y0,y1=top-173,top-34
    vals=[r for _,_,pts in series for r in pts]
    xmin,xmax=min(x for x,v,e in vals),max(x for x,v,e in vals)
    ymin,ymax=min(v-e for x,v,e in vals),max(v+e for x,v,e in vals)
    pad=.06*(ymax-ymin)
    ymin-=pad
    ymax+=pad
    if ylab=='Fraction at or below':
        ymin,ymax=0,1
    X=lambda a:x0+(x1-x0)*(a-xmin)/(xmax-xmin)
    Y=lambda a:y0+(y1-y0)*(a-ymin)/(ymax-ymin)
    txt(46,top,label,11,navy,'Helvetica-Bold')
    xx=98
    for name,col,pts in series:
        line(xx,top-16,xx+11,top-16,col,1.8)
        txt(xx+15,top-19,name,8.5,col)
        xx+=29+c.stringWidth(name,'Helvetica',8.5)
    for i in range(5):
        v=ymin+(ymax-ymin)*i/4
        x=xmin+(xmax-xmin)*i/4
        line(x0,Y(v),x1,Y(v))
        txt(x0-6,Y(v)-3,f'{v:.3g}',8,align='right')
        txt(X(x),y0-13,f'{x:.3g}',8,align='center')
    if ymin<0<ymax:
        line(x0,Y(0),x1,Y(0),'#8798A0')
    txt(320,y0-27,xlab,9,align='center')
    c.saveState()
    c.translate(56,(y0+y1)/2)
    c.rotate(90)
    txt(0,0,ylab,9,align='center')
    c.restoreState()
    for name,col,pts in series:
        last=None
        for x,v,e in pts:
            a,b=X(x),Y(v)
            if e:
                line(a,Y(v-e),a,Y(v+e),col,.8)
            if e or scatter:
                c.setFillColor(HexColor(col))
                c.circle(a,b,1.85,fill=1,stroke=0)
            elif last:
                line(*last,a,b,col,1.4)
            last=(a,b)
def sheet(no,title,draw,caption):
    global c,y
    page(no,title)
    draw()
    y=189
    para(caption,10.5)
    end()
    c=Canvas(str(ROOT/f'figures/Figure{no-3}.pdf'),pagesize=(612,792))
    page(no,title)
    draw()
    y=189
    para(caption,10.5)
    end()
    c.save()
    c=pdf

page(1,'Galactic Rotation Curve Fitter')
h('Abstract')
para('How often does changing a stellar assumption change the preferred rotation model? I compare five prescriptions on the 175 SPARC galaxies [1]. Of 148 galaxies with comparable small-sample scores after quality cuts, Burkert has the lowest AICc in 84. Einasto minimizes raw chi-square in 91. Allowing a shared stellar mass normalization to vary changes 47 of 142 paired AICc choices. In 50 of 148 baseline cases the two leading scores differ by less than two. Rankings describe these modeling choices, not evidence for a specific particle.')
h('Introduction and scientific background')
para('At fixed enclosed mass, a circular orbit in a spherical potential slows as radius increases. Many measured disk speeds instead remain high outside the luminous center. SPARC supplies separate Newtonian force templates, so the test can use flattened stellar disks directly. A spherical halo adds inward acceleration. An alternative changes the relation between baryonic and observed acceleration.')
h('Literature review')
para('McGaugh, Lelli and Schombert [2] reported an acceleration relation across 2,693 measurements in 153 galaxies. Li et al. [3] varied distance, inclination and stellar normalization using Bayesian inference. Li et al. [4] compared seven halo families and generally favored cores over NFW. The central slope, residuals, mass scaling and sensitivity to stellar assumptions are established research topics. This targeted review does not establish a novel gap.')
h('Research questions and scope')
para('The practical extension is a paired audit of changes in the lowest score under six perturbations. I also ask whether selection tracks brightness, luminosity, morphology or estimated baryonic mass, whether the inner residuals favor a core, and how often none of the fits passes a descriptive adequacy screen. The sample is heterogeneous and cannot estimate cosmic model frequencies.')
end()
page(2,'From light to orbital speed')
h('Data acquisition and preprocessing')
para('The official SPARC text tables [1] contain 175 catalog entries and 3,391 rings. Web text snapshots preserve table lines and headers, with possible whitespace normalization. The parser checks identifiers, finite ring values, positive radii and positive velocity errors. No smoothing, interpolation, clipping or extra helium correction was applied. All rows enter the fits. Quality Q < 3 and inclination at least 30 degrees define the primary 153 systems. Five further systems lack a complete baseline AICc comparison.')
h('Mathematical framework')
para('Use kpc, km/s and solar masses. Write S(v) = v |v|. The baryonic squared speed B = S(gas) + u S(disk) + 1.4 u S(bulge). Templates are for unit stellar M/L. Negative signs encode an outward radial contribution. For spherical halos, integrating shells gives M(r) = 4 pi integral from 0 to r of density(t) t² dt. Equating centripetal and gravitational acceleration gives V² = B + GM/r, with G = 4.30091727 x 10^-6 kpc (km/s)² per solar mass.')
para('Let x = r / rs and M = 4 pi rho rs³ F(x). For NFW [5], density = rho / [x(1+x)²] and F = ln(1+x) - x/(1+x). For Burkert [6], density = rho / [(1+x)(1+x²)] and 4F = 2 ln(1+x) + ln(1+x²) - 2 atan(x). The former diverges as 1/r. The latter has finite central density rho.')
para('For Einasto [4,7], density = rho exp[2(1 - x^a)/a]. Here rs is the slope -2 radius, rho its density and a the curvature. Substitution z = 2 x^a / a gives F = exp(2/a) (a/2)^(3/a) gamma(3/a,z) / a with lower incomplete gamma. A positive series evaluates the integral. The far tail uses the complete gamma above z = 160.')
h('Algebraic MOND prescription')
para('Using the empirical interpolation in [2], V² = B / [1 - exp(-sqrt(B/(r a0)))], a0 = 1.2 x 10^-10 m/s² or 3702.81 (km/s)²/kpc. At B = 0 the limit is zero. Outward net forces invalidate a circular prediction. This isolated algebraic approximation omits external fields and is only one MOND prescription.')
end()
page(3,'Estimation and comparison')
h('Computational methodology')
para('Three bounded Nelder-Mead searches in natural log parameters minimize weighted squared velocity errors. Starts span scale radii of 1, 10 and 50 kpc. A simplex extent below 10^-5 ends a search, with a 600-iteration cap. The lowest objective is retained, with unsuccessful optima recorded separately. Deterministic models are evaluated directly. Clipping at bounds can cause premature convergence.')
para('Search limits bracket sub-kpc cores through extended galaxy halos. Density spans 10³ to 10^11 solar masses/kpc³ and rs spans 0.05 to 300 kpc. Positive Einasto a spans 0.08 to 1, covering gradual to exponential curvature. Stellar u is fixed to 0.5 or varied from 0.1 to 1.2 solar units at 3.6 µm, allowing large population differences while tying the bulge to 1.4u. These are exploratory numerical limits, not cosmological priors.')
h('Statistical methodology')
para('For independent Gaussian errors with known standard deviations, z = (observed - model)/sigma. Chi-square is the sum of z² and its reduced value divides by n - k. The baseline k values are 0, 2, 2, 3 and 0 in model order below. Fitting u adds one to each. Local covariance in log parameters is (J transpose J)^-1 from finite differences of z. Exponentiated plus or minus 1.96 standard errors give approximate 95% intervals, unreliable near boundaries or along flat directions.')
para('AIC = chi-square + 2k. AICc adds 2k(k+1)/(n-k-1) when n > k+1. BIC = chi-square + k ln(n). Common likelihood constants cancel within each galaxy and scenario. The small-sample correction is heuristic for these nonlinear models. Comparisons require all five AICc scores. Each galaxy counts once. No pooled likelihood is inferred.')
h('Baseline results   /   148 galaxies')
table([['Lowest score','Stars + gas','NFW','Burkert','Einasto','MOND'],['Chi-square',0,1,56,91,0],['AIC',0,19,83,44,2],['AICc',1,22,84,36,5],['BIC',0,22,86,37,3]],[119,94,73,77,74,60])
end()

def rotation():
    g='DDO154'
    d=sample(curves[g],info[g])
    def lines(key):
        return [(j,col,[(float(a['r']),float(a[key]),0) for a in res if a['galaxy']==g and a['case']=='fixed' and a['model']==j]) for j,col in zip(MODELS,colors)]
    plot(663,'A    Circular speed','Radius (kpc)','Velocity (km/s)',lines('pred')+[('Observed',navy,[(x[0],x[1],x[2]) for x in d])])
    plot(425,'B    Halo residuals','Radius (kpc)','Residual / sigma',lines('z')[1:4])
sheet(4,'DDO154  /  observed and fitted',rotation,'Figure 1. Fixed stellar normalization. Points show SPARC observations with one standard error. Lines connect predictions at the measured radii. For clarity the residual panel isolates the three halos. Their chi-squares are 117.71, 12.44 and 7.79 for NFW, Burkert and Einasto. At 12 rings, the AICc penalty substantially narrows the difference between the last two. A positive residual means the model underpredicts the velocity.')
def profile():
    for i,fun in enumerate([density,mass]):
        series=[]
        for j,col in zip(MODELS[1:4],colors[1:4]):
            a=f['DDO154',j]
            p={k:float(a[k]) for k in parameters(j,False)}
            series.append((j,col,[(x/40,log10(fun(j,10**(x/40),**p)),0) for x in range(-40,49)]))
        plot(663-i*238,['A    Halo density','B    Enclosed halo mass'][i],'log10 radius (kpc)',['log10 density (solar masses/kpc³)','log10 mass (solar masses)'][i],series)
sheet(5,'DDO154  /  halo structure',profile,'Figure 2. Theoretical spherical profiles from the fixed-M/L fits. The measured rotation curve starts at 0.49 kpc. Values inside that radius and beyond the last measured ring extrapolate the model. In particular, an apparently sharp separation of central densities does not correspond to direct density measurements. Disk and gas are excluded from enclosed halo masses.')
def properties():
    for i,k in enumerate(['SB','L']):
        plot(663-i*238,['A    Effective surface brightness','B    Luminosity'][i],['log10 SB (solar luminosities/pc²)','log10 L (billion solar luminosities)'][i],'asinh(AICc NFW - AICc Burkert)',[('Burkert lower',teal,[(log10(float(a[k])),asinh(float(a['delta'])),0) for a in base if float(a['delta'])>0]),('NFW lower',colors[1],[(log10(float(a[k])),asinh(float(a['delta'])),0) for a in base if float(a['delta'])<=0])],True)
sheet(6,'Where does a core help?',properties,'Figure 3. Each dot is one baseline galaxy. The inverse hyperbolic sine compresses extreme differences and preserves their sign. Spearman rank correlations of the untransformed difference are -0.097 with brightness, -0.124 with luminosity, -0.139 with the baryonic proxy 0.5 L + 1.33 MHI, and +0.102 with Hubble type T. These are weak marginal associations. The proxy ignores bulge corrections and molecular gas.')
def diagnostics():
    g='NGC7814'
    d=sample(curves[g],info[g])
    plot(663,'A    NGC7814   /   reference baryonic decomposition','Radius (kpc)','Signed speed (km/s)',[(j,col,[(x[0],x[i]*sqrt(scale),0) for x in d]) for i,(j,col,scale) in enumerate(zip(['Gas','Disk','Bulge'],colors[1:4],[1,.5,.7]),3)])
    series=[]
    for j,col in zip(MODELS[1:3],colors[1:3]):
        pts=[]
        for r in base:
            a=f[r['galaxy'],j]
            if a['rs_lo'] and 'bound' not in a['flags'] and 'weak' not in a['flags']:
                pts.append((log10(float(a['rho'])),log10(float(a['rs'])),log10(float(a['rs_hi'])/float(a['rs']))))
        series.append((j,col,pts))
    plot(425,'B    Fitted scales and conditional precision','log10 density scale (solar masses/kpc³)','log10 rs (kpc)',series,True)
sheet(7,'Light and halo parameters',diagnostics,'Figure 4. Top, the signed SPARC templates scaled to stellar M/L of 0.5 and 0.7. Components combine in signed squared speed. Bottom, each point represents one fit with local 95% vertical intervals. Boundary and weak fits and missing intervals are omitted here only. NFW and Burkert define density scales differently. The population trend mixes physical variation with within-fit parameter degeneracy.')
page(8,'Sensitivity and interpretation')
h('Results   /   changes from fixed-M/L AICc')
table([['Change','Paired N','New leader','All reduced chi² > 2'],['Adjust stellar M/L',142,47,22],['Distance -1 / +1 error',148,'23 / 22','39 / 43'],['Inclination -1 / +1 error',148,'19 / 14','42 / 40'],['Wider halo bounds',148,1,39]],[178,85,99,152])
para('Distance rescales radii and squared baryon speeds by Dnew/D. Observed speeds and errors scale by sin(i)/sin(inew), capped at 90 degrees for the angle. The wide run uses rs = 0.01 to 1,000 kpc and density 100 to 10^12. These one-at-a-time tests do not marginalize uncertainties.',10)
h('Discussion')
para('Below the sample median effective brightness of 113.46 solar luminosities/pc², Burkert leads 47/74 and Einasto 8/74. Above it the counts are 37/74 and 28/74. Among 75 galaxies with at least three rings within 2 kpc, Burkert has smaller inner standardized RMS than NFW in 56. The median paired improvement is 0.40 sigma. Radial coverage and resolution vary across galaxies.',10)
para('Median galaxy-mean residuals in model order are +9.35, -0.12, +0.01, -0.02 and -0.91 sigma. The baseline leaves 39 systems above the descriptive threshold for every model, including NGC2403 and NGC7331. AIC, AICc and BIC disagree in 15 systems. Of 148 AICc leaders, 91 carry a diagnostic flag. Einasto hits bounds in 73 fits and start-dependent objectives occur in 59.',10)
h('Validation, limitations and future work')
para('Of 6,125 evaluations, 21 were invalid, six reached the iteration limit and four lacked degrees of freedom. Replaying rounded parameters from [3] under its acceleration statistic gives 3.457 versus 3.482 for DDO154 and 0.774 versus 0.767 for NGC3741. This checks the force law and geometry, not the original posterior. Ring correlations, fixed geometry, unknown systematics and parameter degeneracies limit inference. Next steps include joint nuisance priors and held-out radial blocks.',10)
h('Conclusion')
para('Burkert leads most often under baseline AICc, consistent in direction with [4]. Stellar normalization materially changes the ranking. These comparisons cannot identify a particle or resolve gravity theory.',10)
h('References')
para('[1] Lelli, McGaugh & Schombert 2016, AJ 152, 157.   [2] McGaugh et al. 2016, PRL 117, 201101.\n[3] Li et al. 2018, A&A 615, A3.   [4] Li et al. 2020, ApJS 247, 31.   [5] Navarro et al. 1997, ApJ 490, 493.\n[6] Burkert 1995, ApJL 447, L25.   [7] Einasto 1965, Trudy Astrofizicheskogo Instituta Alma-Ata 5, 87.',8.7)
end()
pdf.save()
