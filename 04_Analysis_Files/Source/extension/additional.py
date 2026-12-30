from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import rankdata,spearmanr
root=Path('results')
def read(n):return pd.read_csv(root/(n+'.csv'))
keys=['Qc','Kc','Qw','Kw','S','U']
def save(data,n,head):
 d=pd.DataFrame(data,columns=head.split());d.to_csv('extension/'+n+'.csv',index=False);return d
def top(x,n):return np.argsort(-np.asarray(x),kind='stable')[:n]
def pct(a):return (rankdata(a)-1)/(len(a)-1)
def common(a,b):return len(np.intersect1d(a,b))
if __name__=='__main__':
 t=read('inventory').set_index('ID').loc[pd.read_csv("targets.csv",usecols=[0]).iloc[:,0]].reset_index()
 n=len(t);xx=t.U.values;s=t.S.values;u=top(xx,2405);v=top(s,2405);both=np.intersect1d(u,v);data=[]
 for j in [10,100,500,2405,12022,24044,120218,n]:
  i=top(t.Kc,j);d=t.iloc[i]
  data.append([j,common(i,top(xx,j)),*np.quantile(d.U_over_40K,[.1,.5,.9]),sum(d.U_over_40K<.5),sum(d.U_over_40K>2),d.U.median()])
 save(data,'henry','k overlap p10 median p90 below above U')
 data=[]
 for lab,b in [('U only',np.setdiff1d(u,v)),('Both',both),('S only',np.setdiff1d(v,u)),('Neither',np.setdiff1d(np.arange(n),np.union1d(u,v))),('Joint',top(t.score,100))]:
  z=t.iloc[b];data.append([lab,len(z),*[z[k].median() for k in keys+['PLD','LCD','density','AVF']],sum(z.ASA==0),sum(z.Qw>-44),sum(z.S>1)])
 save(data,'classes','group N Qc Kc Qw Kw S U PLD LCD density AVF zeroArea water passesOne')
 a=[]
 for db in t.source.unique():
  z=t[t.source==db];m=int(np.ceil(len(z)/100));du=top(z.U,m);ds=top(z.S,m)
  a.append([db,len(z),sum(t.source.iloc[u]==db),sum(t.source.iloc[v]==db),sum(t.source.iloc[both]==db),m,common(du,ds),spearmanr(z.U,z.S).statistic])
 save(a,'collections','source N U S both k localBoth rho')
 a=[]
 for name,mask in [('None',np.ones(n,bool)),('Area',t.ASA>0),('Water',t.Qw>-44),('Both',(t.ASA>0)&(t.Qw>-44)),('PLD35',(t.ASA>0)&(t.Qw>-44)&(t.PLD>=3.5)),('PLD40',(t.ASA>0)&(t.Qw>-44)&(t.PLD>=4))]:
  y=t[mask];k=int(np.ceil(len(y)/100));z=y.nsmallest(100,'overall')
  a.append([name,len(y),sum(z.overall<=100),sum(mask.iloc[both]) if hasattr(mask,'iloc') else len(both),k,common(top(y.U,k),top(y.S,k)),z.overall.max(),z.U.median(),z.S.median(),z.iloc[0].ID])
 save(a,'gates_new','rule N top100 both k localBoth last U S winner')
 z=read('development_candidates');n=len(z);data=[];err=[];routes=[]
 for j,key in enumerate(keys+['Joint']):
  if j==6:y=-z.joint_rank.values;p=-z.joint_pred_rank.values
  else:
   sg=[-1,1,1,-1,1,1][j];y=z[key].values*sg;p=z[key+'_pred'].values*sg
   if j in (1,3,4,5):y=sg*np.log10(abs(y));p=sg*np.log10(abs(p))
  r=top(y,n);g=top(p,n)
  for b in [10,25,50,100,200,300,481,500,1000,2000,2405,5000,10000,n]:
   data.append([key,b,common(r[:100],g[:b]),common(r[:481],g[:b])])
  for l,h in zip([0,10,100,481,2405,12022],[10,100,481,2405,12022,n]):
   e=(y-p)[r[l:h]];err.append([key,l+1,h,e.mean(),abs(e).mean(),*np.quantile(e,[.1,.5,.9])])
  if key in ['S','U']:
   alt=np.log10(z.Kc_pred.values/(z.Kw_pred.values if key=='S' else .025))
   for k in [10,100,481,2405]:
    h=set(top(alt,k));a=set(r[:k]);b=set(g[:k]);routes.append([key,k,len(a&b),len(a&h),len(b&h),len(a&b&h),len(a&(b|h)),len(b|h),common(r[:k],g[:len(b|h)]),common(r[:k],top(alt,len(b|h)))])
 save(data,'budget','key budget hits100 hits481');save(err,'residual','key start end mean mae lo median hi');save(routes,'routing','key k direct indirect overlap both union cost expandedD expandedI')
 d=read('development');c=read('cv');out=[]
 for model in c.model.unique():
  a=c[c.model==model];b=d[d.model==model];out.append([model,a.R2.mean(),b.R2.mean(),a.hit100.mean(),b.hit100.mean(),b.hit1.mean(),sum(c.loc[c.groupby('key').R2.idxmax()].model==model)])
 save(out,'models','model cvR2 devR2 cv100 dev100 dev481 wins')
 sc=pd.concat([read('scale'+str(i)) for i in range(6)]);t=read('source_dev');t=t[(t.model=='Compact')&(t.source!='All')].merge(sc,left_on=['key','source'],right_on=['key','route'],suffixes=['_random','_out']);t.to_csv('extension/transfer.csv',index=False)
