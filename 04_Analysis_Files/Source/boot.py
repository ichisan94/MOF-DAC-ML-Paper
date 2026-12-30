from rank import *
rows=[]
for i in [4,5]:
 def load(j):return np.load('scan/'+keys[j]+'_compact.npy')
 a=y[i,te];d=load(i);h=load(1)-load(3) if i==4 else load(1)+np.log10(40)
 orders=[top(v,len(a)) for v in [a,d,h]]
 for tag in ['Row','Block']:
  g=np.arange(len(a)) if tag=='Row' else np.load('audit/Block.npy')[te]
  g=pd.factorize(g)[0];n=g.max()+1;rng=np.random.default_rng(398)
  m=np.stack([np.bincount(g,weights=q) for q in [np.ones(len(a)),a,a*a,(a-d)**2,(a-h)**2]])
  v=[]
  for rep in range(1001):
   c=np.ones(n,int) if rep==0 else np.bincount(rng.integers(n,size=n),minlength=n)
   N,t,q,D1,H=m@c
   delta=[(D1-H)/(q-t*t/N)]
   wt=c[g]
   idx=[np.repeat(o[:4000],wt[o[:4000]]) for o in orders]
   for k in (100,481):
    A,B,C=[np.bincount(o[:k],minlength=len(a)) for o in idx];z=np.maximum(B,C);b=z.sum()
    assert min(map(len,idx))>=b
    hits=lambda ch:np.minimum(ch,A).sum()
    delta.extend([hits(C)-hits(B),hits(z)-max(hits(np.bincount(o[:b],minlength=len(a))) for o in idx[1:])])
   v.append(delta)
  for j,key in enumerate(['R2','d100','union100','d481','union481']):
   z=np.array(v)[:,j];rows.append([keys[i],tag,key,z[0],*np.quantile(z[1:],[.025,.975])])
pd.DataFrame(rows,columns='target unit measure delta low high'.split()).to_csv('audit/boot.csv',index=False)
