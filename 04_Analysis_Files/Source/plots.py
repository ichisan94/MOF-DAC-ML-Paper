from evaluate import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.ticker import MaxNLocator
from matplotlib.backends.backend_pdf import PdfPages
import string
def read(f):return pd.read_csv('results/'+f+'.csv')
blue='#16435b';teal='#007f7d';red='#bd4827';gold='#dd982e'
titles=['CO₂ heat (kJ mol⁻¹)','log₁₀ CO₂ Henry constant','H₂O heat (kJ mol⁻¹)','log₁₀ H₂O Henry constant','log₁₀ selectivity','log₁₀ uptake']
short=['CO₂ heat','CO₂ K','H₂O heat','H₂O K','Selectivity','Uptake']
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlecolor':blue,'axes.labelcolor':blue,'axes.edgecolor':blue,'axes.grid':False,'figure.dpi':100,'savefig.dpi':310,'pdf.fonttype':42})
def fig(n=2,m=3,w=10,h=6):
 f,a=plt.subplots(n,m,figsize=(w,h),layout='constrained',squeeze=False);return f,a.flatten()
def save(f,name):
 f.savefig('figures/'+name+'.png',bbox_inches='tight',pad_inches=.09);plt.close(f)
def panel(a,i,title):a.set_title(string.ascii_lowercase[i]+'   '+title,fontsize=11,pad=7)
def parity(a,i,p):
 v=y[i,te];lo,hi=min(v.min(),p.min()),max(v.max(),p.max());gap=.04*(hi-lo)
 a.hexbin(v,p,gridsize=66,mincnt=1,bins='log',cmap='viridis',rasterized=True);a.plot([lo,hi],[lo,hi],lw=1,ls='--',c=red);a.set(xlim=(lo-gap,hi+gap),ylim=(lo-gap,hi+gap));panel(a,i,titles[i]);a.text(.04,.94,'R² = %.3f'%r2_score(v,p),ha='left',va='top',transform=a.transAxes,fontsize=9,bbox=dict(facecolor='white',alpha=.9,edgecolor='none'));a.xaxis.set_major_locator(MaxNLocator(5));a.yaxis.set_major_locator(MaxNLocator(5))
def screening():
 t=read('pareto');f,a=fig(1,2,10,4)
 a[0].hexbin(y[5],y[4],gridsize=90,bins='log',mincnt=1,cmap='viridis');a[0].axvline(np.log10(.0346),c=red,lw=1);a[0].axhline(np.log10(15.80248),c=red,lw=1)
 a[0].set(xlabel='log₁₀ CO₂ uptake (mmol g⁻¹)',ylabel='log₁₀ CO₂/H₂O selectivity');panel(a[0],0,'Full database')
 a[1].step(t.S,t.U,where='pre',c=teal);a[1].scatter(t.S,t.U,c=np.where(t.ASA==0,red,blue),s=45,zorder=3)
 a[1].set(xlabel='Minimum CO₂/H₂O selectivity',ylabel='Best CO₂ uptake (mmol g⁻¹)',ylim=(0,3));panel(a[1],1,'Eight nondominated frameworks')
 save(f,'front')
 f,a=fig(1,2,10,3.7)
 z=read('overlap');z=z[(z.a=='U')&z.b.isin(['Kc','S'])]
 for j,l in enumerate(['Kc','S']):
  v=z[z.b==l];a[0].plot(v.k,100*v.shared/v.k,'o-',c=[teal,red][j],label=['CO₂ Henry constant','Selectivity'][j])
 a[0].set(xscale='log',ylim=(-3,105),xlabel='List size',ylabel='Uptake list recovered (%)');a[0].legend(frameon=False,fontsize=9);panel(a[0],0,'Overlap depends on list size')
 z=read('conditional');a[1].barh(np.arange(5),z['mean'],color=teal,xerr=[z['mean']-z.lo,z.hi-z['mean']],capsize=3);a[1].set_yticks(range(5),['Random','Source','+ PLD','+ density','Finer + LCD']);a[1].axvline(368,c=red);a[1].text(360,2,'Observed  368',ha='right',color=red);a[1].set(xlabel='Shared frameworks per 2,405',xlim=(0,380));panel(a[1],1,'Conditional overlap')
 save(f,'overlap')
 f,a=fig(1,2,10,4);v=read('weights').iloc[:21];a[0].plot(np.arange(21)/20,v.hits100,'o-',color=teal);a[0].set(xlabel='Weight assigned to uptake',ylabel='Equal-weight top 100 retained',ylim=(0,105));panel(a[0],0,'Preference sensitivity')
 z=read('gates')
 for p,c in zip([0,3.3,3.5,4],[blue,teal,gold,red]):
  v=z[(z.PLD==p)&(z.water<90)];a[1].plot(v.water,v.shared100,'o-',label='No floor' if p==0 else f'{p:g} Å',color=c)
 a[1].set(xlabel='Water heat magnitude ceiling (kJ mol⁻¹)',ylabel='Original top 100 eligible',ylim=(0,105));a[1].legend(frameon=False,ncol=2,fontsize=8);panel(a[1],1,'Pore and water criteria');save(f,'gates')
 f,a=fig(2,3,10,5.7);df=read('bins_PLD')
 for i,k in enumerate(keys):
  ax=a[i];ax.plot(df.center,df[k],'o-',c=teal);panel(ax,i,short[i]);ax.set_xlabel('Median PLD (Å)')
  if i in logs:ax.set_yscale('log')
 save(f,'pore')
 f,a=fig(1,2,10,4);ax=a[0];ax.hexbin(y[1]+np.log10(40),y[5],gridsize=80,bins='log',mincnt=1,cmap='viridis');ax.plot([-5,3.2],[-5,3.2],'--',c=red);ax.set(xlabel='log₁₀ Henry estimate',ylabel='log₁₀ simulated uptake');panel(ax,0,'CO₂ uptake at 40 Pa')
 ax=a[1];ax.hexbin(y[3],y[4],gridsize=80,bins='log',mincnt=1,cmap='viridis');ax.set(xlabel='log₁₀ H₂O Henry constant',ylabel='log₁₀ selectivity');panel(ax,1,'Water affinity and selectivity');save(f,'henry')
 f,a=fig(1,2,10,4)
 for j,name in enumerate(['association','within']):
  d=read(name).set_index(read(name).columns[0]).loc[['PLD','LCD','density','ASA','AVF','EN_2','VdW_2','Pol_2','Mass_2','Plain_2'],keys]
  ax=a[j];b=ax.imshow(d,cmap='RdBu_r',vmin=-.85,vmax=.85,aspect='auto');ax.set_xticks(range(6),keys);ax.set_yticks(range(10),d.index);panel(ax,j,['Database ranks','Within matched groups'][j])
  for (r,c),z in np.ndenumerate(d.values):ax.text(c,r,f'{z:.2f}',va='center',ha='center',color='white' if abs(z)>.5 else 'black',fontsize=8)
 save(f,'corr')
def modelplots():
 d=read('development')
 f,a=fig(2,3,10.2,6.2)
 for i in range(6):parity(a[i],i,compact(i))
 f.supxlabel('Simulation reference',fontsize=11);f.supylabel('Model prediction',fontsize=11);save(f,'parity')
 f,a=fig(2,3,10,6.3)
 for i in range(6):
  z=read('imp'+str(i)).iloc[:40].nlargest(5,'loss').iloc[::-1];ax=a[i];ax.barh(z.feature,z.loss,xerr=z.sd,color=[blue if c in names[:10] else teal for c in z.feature],capsize=2);panel(ax,i,short[i]);ax.xaxis.set_major_locator(MaxNLocator(4))
 f.supxlabel('Loss in development R² after permutation',fontsize=11);save(f,'importance')
 sc=pd.concat([read('scale'+str(i)) for i in range(6)])
 f,a=fig(1,2,10,4.2)
 for j,(ls,tt) in enumerate([(['geom','unweighted','RDF','compact'],['Geometry','+ plain RDF','RDF only','Combined']),(['ARCMOF','MixedCollection','QMOF','AnionPillared'],['ARC','Mixed','QMOF','Pillared'])]):
  v=sc.pivot(index='key',columns='route',values='R2').loc[keys,ls];ax=a[j];ax.imshow(v,cmap='RdBu',vmin=-1,vmax=1,aspect='auto');ax.set_yticks(range(6),short);ax.set_xticks(range(4),tt,rotation=20,ha='right');panel(ax,j,['Descriptor comparison','Source withheld'][j])
  for (r,c),z in np.ndenumerate(v.values):ax.text(c,r,f'{z:.3f}',ha='center',va='center',color='white' if abs(z)>.6 else 'black',fontsize=9)
 save(f,'transfer')
 f,a=fig(1,2,10,4)
 for i,k in enumerate(keys):
  v=sc[sc.key==k].set_index('route').loc[['4000','20000','80000','compact']]
  for j,m in enumerate(['R2','hits']):a[j].plot(v.train,v[m],marker='o',label=short[i],color=[blue,teal,gold,red,'#714889','#639344'][i])
 for j,lab in enumerate(['Development R²','Top 481 recovered']):
  a[j].set(xscale='log',xlabel='Training frameworks',ylabel=lab);panel(a[j],j,lab)
 a[1].legend(fontsize=8,ncol=2,frameon=False);save(f,'learning')
 f,a=fig(1,2,10,8)
 for i,field in enumerate(['R2','hit1']):
  v=d.pivot(index='model',columns='key',values=field).loc[labels+['Large LGBM'],keys];ax=a[i];ax.imshow(v,cmap='Blues',aspect='auto',vmin=0,vmax=[1,260][i]);ax.set_xticks(range(6),keys);ax.set_yticks(range(24),v.index if not i else ['']*24,fontsize=9);panel(ax,i,['Development R²','Leaders recovered out of 481'][i])
  for (r,c),z in np.ndenumerate(v.values):ax.text(c,r,f'{z:.2f}' if i==0 else str(int(z)),ha='center',va='center',fontsize=8,color='white' if z>[.6,156][i] else 'black')
 save(f,'matrix')
if __name__=='__main__':
 if 'screen' in sys.argv:screening()
 if 'models' in sys.argv:modelplots()
 if 'atlas' in sys.argv:
  with PdfPages('figures/Parity_atlas.pdf') as pdf:
   for j,l in enumerate(labels):
    f,a=fig(2,3,11,7)
    for i in range(6):parity(a[i],i,pred(i,j))
    f.suptitle(f'{j+1:02}    {l}    |    48,087 development frameworks',fontsize=15,color=blue);f.supxlabel('Simulation reference');f.supylabel('Prediction');pdf.savefig(f,dpi=180);plt.close(f)
