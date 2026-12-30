import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
mpl.rcParams.update({'font.family':'Liberation Sans','pdf.fonttype':42,'font.size':8,'axes.linewidth':.6,'xtick.major.width':.55,'ytick.major.width':.55,'axes.spines.right':False,'axes.spines.top':False,'axes.labelpad':3,'xtick.major.size':2.5,'ytick.major.size':2.5})
ink='#182128';gray='#495965';teal='#00766D';coral='#C3491D';blue='#32669B';grid='#D7DEE0'
W,H=700,490
fig=plt.figure(figsize=(7,4.9))
def txt(x,y,s,size=8.3,b=False,c=ink,ha='left'):
 fig.text(x/W,1-y/H,s,fontsize=size,weight='bold' if b else 'regular',color=c,ha=ha,va='center')
def line(x,y,u,v,c=grid,w=.65,ls='-'):
 fig.add_artist(plt.Line2D([x/W,u/W],[1-y/H,1-v/H],transform=fig.transFigure,color=c,lw=w,ls=ls))
def panel(x,y,letter,head):
 txt(x,y,letter,12,True);txt(x+20,y,head,9.7,True)
txt(3,13,'CO₂ affinity shapes the overlap between adsorption shortlists',13.4,True)
txt(4,38,'240,435 metal–organic frameworks     |     298 K     |     40 Pa CO₂     |     Top 1% per response (2,405 frameworks)',8.9,False,gray)
line(4,55,694,55)
panel(4,75,'a','Uptake and selectivity')
panel(320,75,'b','Shared leaders under three reference models')
t=pd.read_csv('targets.csv',usecols=[7,8]);t.columns=['S','U']
for k in ('U','S'):t[k+'_rank']=t[k].rank(method='first',ascending=False)
z=t[(t.U_rank<=12022)&(t.S_rank<=12022)]
u,s=[100*(1-(z[k]-.5)/len(t)) for k in ['U_rank','S_rank']]
hit=(z.U_rank<=2405)&(z.S_rank<=2405)
print(len(z),sum(hit),sum((t.U_rank<=2405)&(t.S_rank<=2405)))
assert hit.sum()==368
ax=fig.add_axes([56/W,1-253/H,226/W,148/H])
ax.set(xlim=(95,100),ylim=(95,100),xticks=range(95,101),yticks=range(95,101),xlabel='CO₂ uptake percentile',ylabel='CO₂/H₂O selectivity percentile')
ax.tick_params(pad=2,labelsize=7.7)
ax.scatter(u[~hit],s[~hit],s=2.4,c=blue,alpha=.44,linewidth=0)
ax.scatter(u[hit],s[hit],s=3,c=coral,alpha=.82,linewidth=0)
ax.axvline(99,color=gray,ls=(0,(3,3)),lw=.7);ax.axhline(99,color=gray,ls=(0,(3,3)),lw=.7)
txt(56,94,'Full library   ρ = 0.036',8,False,gray)
txt(281,94,'368 in both lists',8.4,True,coral,'right')
txt(329,103,'Expected overlap',8.2,False,gray)
x0=485;fac=.25
for v in range(0,801,200):
 x=x0+v*fac;line(x,119,x,234,grid,.45);txt(x,246,str(v),7.6,False,gray,'center')
for y,name,n,l,h in [(132,'Independent lists',24.06,15,34),(177,'Matched groups',139.82,119,161),(222,'Water shuffled',702.47,666,740)]:
 txt(329,y,name,8.6);txt(466,y,str(round(n)),9.2,True,teal,'right')
 line(x0+fac*l,y,x0+fac*h,y,teal,1.6)
 for xx in [l,h]:line(x0+fac*xx,y-4,x0+fac*xx,y+4,teal,.85)
 fig.add_artist(mpl.patches.Ellipse(((x0+n*fac)/W,1-y/H),6/W,6/H,color=teal,transform=fig.transFigure))
xo=x0+368*fac
line(xo,116,xo,234,coral,1.05,(0,(3,2)))
txt(xo,103,'Observed 368',8.6,True,coral,'center')
txt(585,264,'Shared frameworks (95% ranges)',8.2,False,ink,'center')
txt(329,258,'Matched by source,',7.6,False,gray);txt(329,271,'aperture and density.',7.6,False,gray)
txt(329,291,'Observed / expected',8.4,True)
txt(474,291,'2.63× matched',8.3,True,coral)
txt(578,291,'0.524× shuffled',8.3,True,coral)
line(4,310,694,310)
panel(4,330,'c','Pore and water criteria reduce maximum CO₂ uptake')
txt(24,352,'Cumulative screening criteria',8.2,False,gray)
txt(248,352,'Maximum uptake (mmol g$^{-1}$)',8.2,False,gray)
for i,(label,n) in enumerate([('All frameworks',2.740),('Positive probe-accessible area',2.58556),('Add |Q$\\mathrm{_w}$| < 44 kJ mol$^{-1}$',1.82847),('Add pore-limiting diameter ≥ 4.0 Å',.590)]):
 y=377+28*i;txt(24,y,label,8.5)
 x=248+68*n
 fig.add_artist(plt.Rectangle((248/W,1-(y+6)/H),(x-248)/W,12/H,transform=fig.transFigure,color=blue if i<3 else teal,lw=0))
 txt(x+9,y,f'{n:.3f}',8.4,True)
line(248,364,248,474,gray,.5)
txt(504,370,'78.5% lower',13.5,True,teal)
txt(504,391,'maximum simulated uptake',8.5)
txt(504,407,'after all three restrictions.',8.5)
txt(504,434,'Five of eight original Pareto',8.5)
txt(504,450,'leaders had zero probe-',8.5)
txt(504,466,'accessible area.',8.5)
for typ,dpi in [('png',600),('pdf',600)]:fig.savefig('nature/sorbaMOF_Graphical_Abstract.'+typ,dpi=dpi,transparent=True)
fig.savefig('nature/sample.png',dpi=160)
