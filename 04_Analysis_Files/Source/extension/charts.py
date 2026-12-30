import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
from pathlib import Path
def read(n):
 p=Path('extension/'+n+'.csv');return pd.read_csv(p if p.exists() else Path('results/'+n+'.csv'))
b,t,r,g=['#144662','#007e7e','#b74522','#c99626']
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlecolor':b,'axes.edgecolor':b,'legend.frameon':False,'legend.fontsize':9,'axes.labelcolor':b})
def start(a,c,h=3.9):
 global f,ax
 f,ax=plt.subplots(1,2,figsize=(9.7,h),layout='constrained')
 for i,s in enumerate([a,c]):ax[i].set_title('ab'[i]+'   '+s,fontsize=11,pad=10)
def save(n):
 f.savefig('extension/'+n+'.png',bbox_inches='tight',dpi=300);plt.close(f)
start('Deviation from the Henry estimate','Disagreement by more than twofold')
d=read('henry')
ax[0].fill_between(d.k,d.p10,d.p90,color='#d4ecea');ax[0].plot(d.k,d['median'],'o-',color=t);ax[0].axhline(1,ls='--',lw=1,c=r);ax[0].set(yscale='log',ylabel='Simulated / estimated uptake')
for c,n,l in [(r,'below','Below half'),(b,'above','Above double')]:ax[1].plot(d.k,100*d[n]/d.k,'o-',color=c,label=l)
for a in ax:a.set(xlabel='Number selected by CO₂ Henry constant',xscale='log')
ax[1].set_ylabel('Share of the list (%)');ax[1].legend();save('henry_error')
start('Representation in global lists','Overlap within each collection')
d=read('collections');labs=['Mixed','QMOF','ARC','Pillared'];i=np.arange(4)
for j,(c,n,l) in enumerate([(b,'U','Uptake'),(r,'S','Selectivity'),(t,'both','Both')]):
 ax[0].bar(i+(j-1)*.25,(d[n]/d[n].sum())/(d.N/d.N.sum()),width=.24,label=l,color=c)
ax[0].axhline(1,c='gray',ls='--');ax[0].set_ylabel('Share of list / share of database');ax[0].legend()
for j,(c,n,l) in enumerate([(b,100*d.both/d.U,'Global thresholds'),(t,100*d.localBoth/d.k,'Local thresholds')]):
 ax[1].bar(i+(j-.5)*.34,n,width=.33,color=c,label=l)
for a in ax:a.set_xticks(i,labs)
ax[1].set_ylabel('Uptake leaders shared (%)');ax[1].set_ylim(0,33);ax[1].legend();save('sources')
start('Shared frameworks per 2,405','Median Henry constants')
keys=['Qc','Kc','Qw','Kw','S','U'];z=read('overlap');d=z[z.k==2405].pivot(index='a',columns='b',values='shared').loc[keys,keys].values
a=ax[0];a.imshow(d,cmap='Blues',aspect='auto');a.set_xticks(range(6),keys);a.set_yticks(range(6),keys)
for (i,j),v in np.ndenumerate(d):a.text(j,i,str(v),ha='center',va='center',color='white' if v>1300 else 'black',fontsize=9)
d=read('classes').iloc[:4];i=np.arange(4)
for j,(n,c,l) in enumerate([('Kc',t,'CO₂'),('Kw',r,'H₂O')]):ax[1].scatter(i+(j-.5)*.15,d[n],s=60,color=c,label=l)
ax[1].set(yscale='log',ylabel='Henry constant (mol kg⁻¹ Pa⁻¹)');ax[1].set_xticks(i,d.group);ax[1].legend(ncol=2);save('groups')
start('Selectivity contrast','Uptake contrast',4.3)
d=read('matched');labs=['All sources','ARC','Mixed','QMOF','Pillared','+ LCD','+ LCD and AVF']
for a,k in zip(ax,['S','U']):
 z=d[(d.key==k)&((d.dimensions==2)|(d.source=='All'))];i=np.arange(len(z));m=10**z.delta;a.axvline(1,c='gray',ls='--');a.errorbar(m,i,xerr=[m-10**z.lo,10**z.hi-m],fmt='o',color=t,capsize=3);a.set_yticks(i,labs);a.invert_yaxis();a.set(xscale='log',xlabel='Ratio of geometric means');a.axhline(4.5,color='lightgray',lw=1)
save('matched')
start('Retention of original candidates','Size of the Pareto frontier')
z=read('perturb')
for a,n,l,c in zip(ax,['retained100','frontier'],['Original top 100 retained','Number of nondominated structures'],[t,b]):
 d=z[n].value_counts().sort_index();a.bar(d.index,d.values,color=c);a.set_xticks(d.index);a.set(xlabel=l,ylabel='Number of scenarios');a.bar_label(a.containers[0]);a.set_ylim(0,d.max()*1.2)
save('variation')
start('Survivors at a fixed budget','Cost of filling 100 positions')
d=read('gates_new');i=np.arange(len(d));labs=['All','Area','Water','Both','3.5 Å','4.0 Å']
for j,(n,l,c) in enumerate([(d.top100,'Joint top 100',t),(d.both/368*100,'Dual qualifiers',b)]):ax[0].bar(i+(j-.5)*.36,n,width=.35,label=l,color=c)
ax[0].set(ylim=(0,132),ylabel='Original list retained (%)');ax[0].legend(ncol=2)
ax[1].bar(i,d['last'],color=b);ax[1].bar_label(ax[1].containers[0]);ax[1].set(ylim=(0,305),ylabel='Last original rank inspected')
for a in ax:a.set_xticks(i,labs,rotation=20)
save('filter')
start('Recovery of the first 100','Recovery of the first 481')
z=read('selection');i=np.arange(6)
for a,name in zip(ax,['hit100','hit1']):
 for j,(c,s,l) in enumerate([(b,'error','RMSE'),(t,'recall','Top 1%'),(r,'hundred','Top 100')]):
  a.bar(i+(j-1)*.25,z[z.rule==s][name],width=.24,color=c,label=l)
 a.set_xticks(i,keys);a.legend(ncol=3,loc='upper center');a.set_ylim(0,a.get_ylim()[1]*1.2);a.set_ylabel('Recovered frameworks')
save('selection')
start('Signed heat errors','Logarithmic errors')
z=read('residual');i=np.arange(6)
for a,ls,ys in zip(ax,[['Qc','Qw'],['U','Kc','Kw','S']],['Favorable-direction gap (kJ mol⁻¹)','Favorable-direction gap (decades)']):
 for k,c in zip(ls,[b,t,g,r]):a.plot(i,z[z.key==k]['mean'],'o-',label=k,color=c)
 a.set_xticks(i,['1–10','11–100','101–481','482–2,405','2,406–12,022','Remaining'],rotation=32,ha='right');a.axhline(0,c='gray',lw=.8);a.legend(ncol=2);a.set_ylabel(ys)
save('residual')
start('Reference top 100','Reference top 481')
z=read('budget')
for j,a in enumerate(ax):
 for k,c in zip(['Joint','U','S'],[b,t,r]):
  d=z[(z.key==k)&(z.budget<=10000)];a.plot(d.budget,d[['hits100','hits481'][j]],'.-',color=c,label=k)
 a.set(xscale='log',xlabel='Predicted candidates checked',ylabel='Reference candidates found');a.legend()
save('budget')
start('Uptake leaders','Selectivity leaders')
z=read('routing')
for a,k in zip(ax,['U','S']):
 d=z[z.key==k];i=np.arange(4)
 for j,(s,c,l) in enumerate([('union',b,'Union'),('expandedD',t,'Direct'),('expandedI',r,'Henry')]):a.bar(i+(j-1)*.25,100*d[s]/d.k,width=.24,label=l,color=c)
 a.set_xticks(i,[f'{x:,} / {y:,}' for x,y in zip(d.k,d.cost)],rotation=18);a.set(ylabel='Reference leaders found (%)',xlabel='Target size / verification budget',ylim=(0,90));a.legend(ncol=3)
save('routes')
start('Joint percentile ranking','Dual qualification')
z=read('joint_extra').iloc[[2,3,4,5,6,0,1]];labs=['Geometry','+ Plain','4,000','20,000','80,000','Compact','Full'];i=np.arange(7)
for a,pairs in zip(ax,[[('joint100',100,'Top 100'),('joint481',481,'Top 481')],[('bothHits',z.predBoth,'Precision'),('bothHits',79,'Recall')]]):
 for j,(field,n,l) in enumerate(pairs):a.barh(i+(j-.5)*.34,100*z[field]/n,height=.34,color=[b,t][j],label=l)
 a.set_yticks(i,labs);a.invert_yaxis();a.set(xlabel='Percentage',xlim=(0,70));a.legend(loc='upper right')
save('joint')
start('Selectivity','CO₂ uptake')
z=read('transfer')
for a,k in zip(ax,['S','U']):
 d=z[z.key==k].set_index('source').loc[['ARCMOF','MixedCollection','QMOF','AnionPillared']];i=np.arange(4)
 for j,(c,n,l) in enumerate([(b,'R2_random','Mixed split'),(r,'R2_out','Source withheld')]):a.bar(i+(j-.5)*.36,d[n],width=.36,color=c,label=l)
 a.set_xticks(i,['ARC','Mixed','QMOF','Pillared']);a.axhline(0,color='gray',lw=.8);a.set(ylabel='R² on log₁₀ response',ylim=(-.32,1.12));a.legend(ncol=2)
save('shift')
