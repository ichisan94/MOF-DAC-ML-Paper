import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd,numpy as np
blue='#163c56';red='#a83920';teal='#007369';gold='#ad7000'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlecolor':blue,'axes.labelcolor':blue,'axes.edgecolor':blue})
def save(n):
 plt.savefig('supplement/'+n+'.png',dpi=320,bbox_inches='tight',pad_inches=.11);plt.close()
z=pd.read_csv('audit/shuffle.csv').overlap
f,ax=plt.subplots(1,2,figsize=(10,3.85),layout='constrained')
a,b=ax
for i,(n,l,h,c) in enumerate([(702.47,666,740,red),(139.82,119,161,teal),(24.06,15,34,blue)]):
 a.plot([l,h],[i,i],lw=5,c=c);a.scatter(n,i,color=c,s=80);a.text(n,i+.15,f'{n:.1f}',ha='center',color=c,fontweight='bold')
a.set(yticks=[0,1,2],yticklabels=['Shuffle water','Match pores','Random'],ylim=(-.4,2.6),xlim=(-40,790),xlabel='Shared identifiers',title='a   Reference distributions')
a.axvline(368,c=blue,ls='--');a.text(380,1.9,'Observed\n368',va='center',color=blue)
b.hist(z,bins=np.arange(624,783,5),color=teal,edgecolor='white');b.set(title='b   Water reassignment',xlabel='Shared identifiers',ylabel='Permutations');b.axvline(702.47,color=blue,ls='--')
b.set_xlabel('Shared identifiers (observed 368 lies off scale)')
b.text(.04,.96,'Mean 702.47',transform=b.transAxes,va='top',color=blue,fontsize=10)
save('null')
f,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
d=pd.read_csv('audit/fronts.csv')
for a,sub in zip(ax,[['All','Area','A35'],['AW','AW35','AW40']]):
 for gate,c,m in zip(sub,[blue,teal,red],['o','s','^']):
  t=d[d.gate==gate]
  a.step(np.r_[0,t.S],np.r_[t.U.iloc[0],t.U],where='pre',color=c,lw=1.5,label={'AW':'AW   Area > 0, |Qw| < 44 kJ/mol','AW35':'AW35   AW, PLD ≥ 3.5 Å','AW40':'AW40   AW, PLD ≥ 4.0 Å'}.get(gate,gate),marker=m,ms=5,alpha=.88)
 a.set(xlim=(0,202),ylim=(.04,3.3),yscale='log',xlabel='Minimum ideal CO₂/H₂O selectivity',ylabel='Maximum uptake (mmol g⁻¹)')
 a.legend(fontsize=8.5,frameon=True,framealpha=.96,loc='lower left');a.set_yticks([.05,.1,.2,.5,1,2,3],labels=['0.05','0.1','0.2','0.5','1','2','3'])
ax[0].set_title('a   Probe area and aperture');ax[1].set_title('b   Area and water criteria')
save('pareto')
f=plt.figure(figsize=(12,5.25),facecolor='#f4f8f8')
f.text(.04,.875,'CO₂ uptake and CO₂/H₂O selectivity in 240,435 frameworks',fontsize=19,weight='bold',color=blue)
f.text(.04,.795,'40 Pa CO₂   /   298 K   /   Top 1% per response   /   2,405 identifiers per list',fontsize=13,color=teal)
a=f.add_axes([.29,.20,.64,.53],facecolor='#f4f8f8')
for j,(n,name,c) in enumerate([(702.47,'Water affinity shuffled',red),(368,'Observed',teal),(139.82,'Source and pore matching',blue),(24.06,'Independent lists',blue)]):
 a.barh(j,n,color=c,height=.56);a.text(n+11,j,f'{n:.0f}',fontsize=14,weight='bold',color=c,va='center')
a.set(yticks=range(4),yticklabels=['Expected, water shuffled','Observed','Expected, matched pores','Expected, independent'],xlim=(0,780),xticks=[]);a.tick_params(axis='y',labelsize=13,length=0,pad=9)
for v in a.spines.values():v.set_visible(False)
f.text(.04,.11,'Observed overlap was 2.63× the matched expectation and 0.524× the water-shuffle mean.',color=blue,fontsize=13,weight='bold')
f.text(.04,.04,'Five of eight frontier structures had zero probe-accessible area.',color=red,weight='bold',fontsize=13)
save('abstract')
