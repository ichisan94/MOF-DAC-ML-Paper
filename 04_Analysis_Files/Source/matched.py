from rank import *
v=x[:,22]/x[:,34]
rows=[]
for cols,nb in [([0,3],[20,10]),([0,3,1],[20,10,5]),([0,3,1,6],[20,10,5,4])]:
 for source in ['All','ARCMOF','MixedCollection','QMOF','AnionPillared']:
  d=pd.DataFrame({'src':D.source_db,'v':v})
  for c,n in zip(cols,nb):d[str(c)]=pd.qcut(x[:,c],n,labels=False,duplicates='drop')
  if source!='All':d=d[d.src==source]
  g=d.groupby(['src']+list(map(str,cols))).ngroup();count=g.groupby(g).transform('size');r=d.v.groupby(g).rank(pct=True);lo=(r<=.25)&(count>=40);hi=(r>.75)&(count>=40)
  def agg(mask):
   a=pd.DataFrame(y.T,columns=keys).loc[mask.index[mask]];m=a.groupby(g);return m.mean(),m.size()
  a,n=agg(lo);b,m=agg(hi);w=np.minimum(n,m);z=(b-a).dropna();w=w[z.index]
  if not len(w):continue
  rng=np.random.default_rng(993)
  averages=np.average(z,weights=w,axis=0)
  sims=[]
  for rep in range(1000):
   idx=rng.integers(len(w),size=len(w));sims.append(np.average(z.values[idx],weights=w.values[idx],axis=0))
  for k,mu,l,h in zip(keys,averages,*np.quantile(sims,[.025,.975],axis=0)):rows.append([len(cols),source,len(w),w.sum(),k,mu,l,h])
pd.DataFrame(rows,columns='dimensions source groups weight key delta lo hi'.split()).to_csv('results/matched.csv',index=False)
