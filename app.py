"""Streamlit front end. Run with python -m streamlit run app.py."""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from catalog import ROOT,load,sample
from analysis.fitting import fit
from models import MODELS,parameters,predict,BOUNDS
from math import log10,sqrt

st.set_page_config(page_title="Galactic Rotation Curve Fitter",layout="wide")
st.title("Galactic Rotation Curve Fitter")
st.caption("SPARC  /  175 disk galaxies   ·   3.6 µm photometry   ·   velocities in km/s")
st.caption('Stephen Amakye · Howard University — Undergraduate Physics Student')
st.caption('Independent project · No university endorsement · AI-assisted development')
st.caption('SPARC data by [Lelli, McGaugh & Schombert (2016)](https://doi.org/10.5281/zenodo.16284118) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Reformatted and modeled')

@st.cache_data(max_entries=1)
def catalog_data():
    return load()

@st.cache_data(max_entries=1)
def population_data():
    return pd.read_csv(ROOT/'results/fits.csv').merge(
        pd.read_csv(ROOT/'data/processed/galaxies.csv'),on='galaxy',validate='many_to_one')

info,curves=catalog_data()
g=st.sidebar.selectbox("Galaxy",list(info),index=list(info).index("DDO154"))
free=st.sidebar.toggle("Fit stellar M/L",False)
sel=st.sidebar.multiselect("Models",MODELS,default=MODELS)
manual=st.sidebar.toggle("Explore parameters")
m=info[g]
data=sample(curves[g],m)
view=st.radio("Workspace",["Galaxy laboratory","Population"],horizontal=True)

@st.cache_data(max_entries=256)
def solve(model,data,free):
    return fit(model,data,free)

if view=='Galaxy laboratory':
    st.subheader(g)
    if not sel:
        st.info('Choose a model in the sidebar to compare predictions.')
    st.caption('Open the sidebar to change galaxy, models and stellar normalization.')
    for col,k,label in zip(st.columns(5),['D','inc','L','SB','Q'],['Distance / Mpc','Inclination / deg','L / billion solar','SB / solar pc⁻²','Quality']):
        col.metric(label,m[k])
    with st.expander("Catalog and rings"):
        st.json(m)
        rings=pd.DataFrame(data,columns=['kpc','observed','sigma','gas','disk_unit','bulge_unit'])
        st.dataframe(rings)
        st.download_button("Rings CSV",rings.to_csv(index=False),g+"-rings.csv")
    fig=make_subplots(rows=2,cols=1,shared_xaxes=True,row_heights=[.7,.3],vertical_spacing=.05)
    x,v,e,gas,disk,bulge=zip(*data)
    fig.add_trace(go.Scatter(x=x,y=v,error_y=dict(array=e),mode='markers',name='Observed',marker_color='#263749'),1,1)
    if st.checkbox('Reference baryonic components (M/L 0.5 and 0.7)',True):
        for label,y,scale in [('Gas',gas,1),('Disk',disk,.5),('Bulge',bulge,.7)]:
            fig.add_trace(go.Scatter(x=x,y=[a*sqrt(scale) for a in y],name=label,line=dict(dash='dot')),1,1)
    results=[]
    for j,color in zip(MODELS,['#758496','#e26931','#00877d','#7862c4','#bd4874']):
        if j not in sel:
            continue
        a=solve(j,data,free)
        results.append(a)
        if a['status']!='ok':
            st.warning(j+' · '+a['status'])
            continue
        p={k:a[k] for k in parameters(j,free)}
        if manual:
            p.setdefault('ml',.5)
            for k,val in p.items():
                lo,hi=BOUNDS[k]
                value=st.sidebar.slider(j+' / log10 '+k,log10(lo),log10(hi),max(log10(lo),min(log10(hi),log10(val))),.001,key=f'{g}{j}{k}{free}')
                p[k]=10**value
        try:
            y=[predict(j,row,**p) for row in data]
        except ValueError:
            st.warning(j+' has outward acceleration at these settings')
            continue
        z=[(b-c)/s for b,c,s in zip(v,y,e)]
        label=j+(f' trial χ² {sum(t*t for t in z):.2f}' if manual else '')
        fig.add_trace(go.Scatter(x=x,y=y,name=label,line_color=color),1,1)
        fig.add_trace(go.Scatter(x=x,y=z,showlegend=False,name=j,line_color=color),2,1)
    fig.add_hline(y=0,row=2,col=1,line_dash='dot')
    fig.update_yaxes(title_text='Speed (km/s)',row=1,col=1)
    fig.update_yaxes(title_text='Residual / σ',row=2,col=1)
    fig.update_xaxes(title_text='Radius (kpc)',row=2,col=1)
    fig.update_layout(height=620,hovermode='x unified',title=g,margin=dict(l=5,r=5,t=50,b=10),legend=dict(orientation='h',y=-.16))
    st.plotly_chart(fig,use_container_width=True)
    st.caption('Table always shows optimized fits. Trial curves use sidebar settings. Density in solar masses/kpc³, rs in kpc. Intervals are local 95% approximations. Inspect flags before interpreting them.')
    df=pd.DataFrame(results)
    if not df.empty:
        columns=['model','status','flags','chi2','reduced','AIC','AICc','BIC']
        st.dataframe(df.reindex(columns=columns),hide_index=True)
        with st.expander('Parameters, intervals and convergence'):
            st.dataframe(df,hide_index=True)
            st.write('Bound indicates a search limit. Weak or correlated parameters may be poorly determined. Starts indicates disagreement among initial guesses. Singular indicates unavailable covariance.')
    
    left,right=st.columns(2)
    left.download_button('Fit statistics CSV',df.to_csv(index=False),g+'-fits.csv')
    if right.checkbox('Prepare HTML report'):
        html='<meta charset="utf-8"><h1>'+g+'</h1><p>Stephen Amakye · Independent project. SPARC data by Lelli, McGaugh and Schombert. Reformatted and modeled. https://doi.org/10.5281/zenodo.16284118 · https://creativecommons.org/licenses/by/4.0/</p>'
        html+=fig.to_html(include_plotlyjs=True,full_html=False)+'<h2>Optimized fits (independent of trial curves)</h2>'+df.to_html(index=False)+pd.DataFrame([m]).to_html(index=False)
        right.download_button('Interactive figure and report',html,g+'.html','text/html')
else:
    st.subheader('Galaxy population')
    st.caption('Precomputed fits · SB in solar luminosities/pc², L and HI in billions of solar units, T is Hubble type, inclination in degrees, D in Mpc. Compare information scores within each galaxy.')
    table=population_data()
    st.caption('Near/far change distance by −/+ one catalog error. Face/edge change inclination. Wide expands halo search limits.')
    case=st.selectbox('Scenario',table['case'].unique())
    table=table[table['case']==case]
    if st.checkbox('Quality 1–2, inclination ≥ 30°',True):
        table=table[table.primary==1]
    prop=st.selectbox('Property',['SB','L','HI','T','inc','D'])
    a,b=st.slider('Property range',float(table[prop].min()),float(table[prop].max()),(float(table[prop].min()),float(table[prop].max())))
    table=table[table[prop].between(a,b)]
    metric=st.selectbox('Quantity',['reduced','AICc','BIC','bias','rho','rs','alpha','ml'])
    st.caption(f"{table.galaxy.nunique()} galaxies · {int((table.status!='ok').sum())} unsuccessful rows · {int(table['flags'].notna().sum())} flagged fits")
    if len(table) and table[metric].notna().any():
        st.plotly_chart(px.scatter(table,x=prop,y=metric,color='model',hover_name='galaxy',hover_data=['flags']))
        st.plotly_chart(px.histogram(table,x=metric,color='model',barmode='overlay'))
        st.dataframe(table.groupby('model')[metric].describe())
        st.write('Within-model Pearson correlations')
        st.dataframe(pd.DataFrame([dict(model=j,r=t[prop].corr(t[metric])) for j,t in table.groupby('model') if t[metric].count()>2]))
    else:
        st.info('No estimates in this range. Select free for M/L.')
    st.download_button('Filtered sample CSV',table.to_csv(index=False),'sample.csv')
