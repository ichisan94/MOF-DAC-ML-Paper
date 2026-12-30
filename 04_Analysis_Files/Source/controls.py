from rank import *
rng=np.random.default_rng(4502)
def save(dat,cols,name):pd.DataFrame(dat,columns=cols.split()).to_csv('results/'+name+'.csv',index=False)
U,S=R[5],R[4];db=pd.factorize(D.source_db)[0]
def bins(z,n):return np.asarray(pd.qcut(z,n,labels=False,duplicates='drop'))
sel=np.zeros((len(D),2),int)
for j,v in enumerate([U,S]):sel[top(v,2405),j]=1
null=[]
for typ,c in [('random',np.zeros(len(D),int)),('source',db),('pore',db*100+bins(x[:,0],20)),('matched',db*10000+bins(x[:,0],20)*100+bins(x[:,3],10)),('fine',db*100000+bins(x[:,0],40)*1000+bins(x[:,3],20)*10+bins(x[:,1],10))]:
 n=np.bincount(c);a,b=[np.bincount(c,weights=v).astype(int) for v in sel.T];m=(a*b)>0
 z=sum(rng.hypergeometric(k,l-k,h,10000) for l,k,h in zip(n[m],a[m],b[m]))
 null.append([typ,sum(n>0),sum(sel.prod(1)),sum(a[m]*b[m]/n[m]),*np.quantile(z,[.025,.5,.975]),max(z),(1+sum(z>=sum(sel.prod(1))))/10001])
save(null,'null groups observed mean lo median hi maximum upperP','conditional')
def resid(z):
 s=np.bincount(g,weights=rankdata(z))/np.maximum(1,np.bincount(g))
 return rankdata(z)-s[g]
g=db*10000+bins(x[:,0],20)*100+bins(x[:,3],10)
A=np.array([resid(z) for z in y]);A/=np.linalg.norm(A,axis=1)[:,None]
assoc=[]
for name,z in zip(names,x.T):
 b=resid(z);assoc.append([name,*((A@b)/np.linalg.norm(b))])
save(assoc,'feature '+' '.join(keys),'within')
by=[]
for n in [10,100,2405]:
 for z in [U,S,R[1]]:
  th=np.sort(z)[-n];print(n,th,sum(z>th),sum(z>=th))
 for typ,subset in [('all',np.arange(len(D))),*[(l,np.where(D.source_db==l)[0]) for l in D.source_db.unique()]]:
  m=min(len(subset),n);u=U[subset];s=S[subset];by.append([typ,n,len(subset),np.corrcoef(rankdata(u),rankdata(s))[0,1],len(set(top(u,m))&set(top(s,m))),m*m/len(subset)])
save(by,'db k N rho shared expected','by_source')
# Geometry-matched ratio contrast for property-weighted RDFs, standardized within strata.
rows=[]
for j in range(10,34):
 v=np.divide(x[:,j],x[:,34+(j-10)%6],out=np.full(len(D),np.nan),where=x[:,34+(j-10)%6]>0)
 df=pd.DataFrame({'g':g,'v':v}).dropna();r=df.groupby('g').v.rank(pct=True,method='average');ct=df.groupby('g').v.transform('size')
 lo=df[(ct>=40)&(r<=.25)];hi=df[(ct>=40)&(r>.75)]
 for i,key in enumerate(keys):
  def agg(d):return pd.Series(y[i,d.index],index=d.index).groupby(d.g).agg(['mean','size'])
  l=agg(lo);h=agg(hi);d=(h['mean']-l['mean']).dropna();w=np.minimum(h['size'],l['size']).loc[d.index];rows.append([key,names[j],len(d),sum(w),np.average(d,weights=w),np.average(d>0,weights=w)])
save(rows,'key feature strata pairs difference positive','contrast')
