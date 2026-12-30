from rank import *
from scipy.stats import spearmanr,hypergeom
t=pd.read_csv('results/inventory.csv');q,k,w,h,s,u=R
def out(a,f):a.to_csv('results/'+f+'.csv',index=False)
a=t[(t.U>.5)&(t.Qc< -40)];b=a[a.Qw> -44];out(a,'source_gate');print('criteria',len(a),len(b),sum(b.PLD<4),sum(b.overall<=100),sum(b.pareto));print(b[['ID','U','S','Qw','PLD','overall']].head().to_string(index=False))
print(t.head(2).T.to_string())
for n in [100,2405]:
 p=t.head(n);print(n,p.source.value_counts().to_dict(),sum(p.ASA==0),sum(p.PLD<4),sum(p.Qw> -44),sum(p.S>1))
 print('independent',n*n/len(t))
print(pd.read_csv('results/discrepancies.csv').source.value_counts())
for j in [1,4,5]:
 a=t.nsmallest(2405,keys[j]+'_rank');print(keys[j],a[['U','S','Kc','Kw','PLD','LCD','density','U_over_40K']].median().to_dict(),sum(a.ASA==0))
print('ratio',[(m,np.median(t.nsmallest(m,'Kc_rank').U_over_40K)) for m in [10,100,2405]])
print('front gate',t[t.pareto][['ID','Qw','PLD','ASA','overall']].to_string(index=False))
rows=[]
for l in [0,1,5,10,20,40,60,80,100,120,150,160,180,185,190]:
 g=t[t.S>=l];best=g.nlargest(1,'U').iloc[0];rows.append([l,len(g),best.ID,best.U,best.S,100*(1-best.U/u.max())])
out(pd.DataFrame(rows,columns='floor count ID U S loss'.split()),'constraints')
gates=[]
for l in [35,40,44,45,50,55,60,90]:
 for p in [0,3.3,3.5,4]:
  g=t[(t.Qw> -l)&(t.PLD>=p)];r=g.iloc[0];gates.append([l,p,len(g),sum(g.overall<=100),sum(g.pareto),r.ID,r.overall,r.U,r.S])
out(pd.DataFrame(gates,columns='water PLD count shared100 frontier ID rank U S'.split()),'gates')
summary=[]
for l,d in [('all',t),*t.groupby('source')]:
 for c in keys+['PLD','LCD','density','U_over_40K']:
  summary.append([l,c,len(d),*d[c].quantile([0,.01,.25,.5,.75,.99,1]).values,d[c].mean(),d[c].std()])
out(pd.DataFrame(summary,columns='source key N min P1 P25 P50 P75 P99 max mean sd'.split()),'distribution')
out(pd.DataFrame(R.T,columns=keys).corr(method='spearman').reset_index(),'corr')
df=pd.DataFrame(x,columns=names);df[keys]=R.T
out(df.corr(method='spearman')[keys].reset_index(),'association')
for c in ['PLD','density','AVF','LCD','EN_2','Pol_2','Mass_2']:
 z=df.groupby(pd.qcut(df[c],10,duplicates='drop'),observed=True)
 a=z[keys].median();a['N']=z.size();a['center']=z[c].median();out(a.reset_index(),'bins_'+c)
print('100 U,S/1pct',pd.read_csv('results/overlap.csv').query("a=='U' and b in ['Kc','S']"))
