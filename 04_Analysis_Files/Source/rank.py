from common import *
def ranks(a):return rankdata(-a,method='average')
def pct(a):return (len(a)-ranks(a))/(len(a)-1)
def top(a,n):return np.argsort(-a,kind='stable')[:n]
def front(u,s):
 idx=np.lexsort((-s,-u)); ids=idx[np.r_[True,s[idx][1:]>np.maximum.accumulate(s[idx])[:-1]]];return np.where(np.isin(u+1j*s,u[ids]+1j*s[ids]))[0]
if __name__=='__main__':
 q,k,w,h,s,u=R;n=len(s);b=2405;ratio=k/h
 def out(a,f):a.to_csv('results/'+f+'.csv',index=False)
 t=D.copy();t.columns=['ID','source','flag',*keys];t=t.drop(columns='flag')
 for j,col in enumerate(names[:10]):t[col]=x[:,j]
 t['ratio']=ratio;t['U_over_40K']=u/(40*k)
 for a,key in zip(R*sign[:,None],keys):t[key+'_rank']=ranks(a)
 pu,ps=pct(u),pct(s);score=np.sqrt(pu*ps);t['score']=score;t['overall']=ranks(score)
 t['recomputed_rank']=ranks(np.sqrt(pu*pct(ratio)));t['pareto']=np.isin(np.arange(n),front(u,s))
 out(t.sort_values('overall'),'inventory');out(t[t.pareto].sort_values('U',ascending=False),'pareto')
 out(pd.concat([t.iloc[top(a,100)].assign(endpoint=l) for a,l in zip([*list(R*sign[:,None]),score],keys+['Joint'])]),'leaders')
 err=np.abs(s/ratio-1);out(t[err>.01].assign(relative_error=err[err>.01]).sort_values('relative_error',ascending=False),'discrepancies')
 print('mismatch',[(c,(err>c).sum()) for c in [.01,.05,.1,1]],'front',sum(t.pareto),'joint',sum((pu>=.99)&(ps>=.99)))
 print(t.nsmallest(8,'overall')[['ID','U','S','U_rank','S_rank','recomputed_rank','pareto']].to_string(index=False))
 print(t.nlargest(3,'ratio')[['ID','Kc','Kw','S','ratio']])
 print(t[t.pareto][['ID','U','S']].head(20))
 rng=np.random.default_rng(216);base=top(score,100);a0=top(score,b);scenarios=[]
 def scenario(label,v):
  st=top(v,b);scenarios.append([label,t.ID.iloc[st[0]],len(np.intersect1d(st[:100],base)),len(np.intersect1d(st,a0)),np.median(u[st[:100]]),np.median(s[st[:100]])])
 for wt in np.arange(0,1.01,.05):scenario(f'uptake_{wt:.2f}',pu**wt*ps**(1-wt))
 scenario('recomputed',np.sqrt(pu*pct(ratio)));scenario('maximin',np.minimum(pu,ps));scenario('arithmetic',(pu+ps)/2);scenario('raw_product',u*s)
 for threshold in [3.3,3.5,4]:scenario(f'PLD_{threshold}',np.where(x[:,0]>=threshold,score,-1))
 out(pd.DataFrame(scenarios,columns='rule winner hits100 hits2405 medianU medianS'.split()),'weights')
 overlap=[]
 for m in [10,100,500,b,12022]:
  for ka,a in zip(keys,[*R*sign[:,None]]):
   for kb,c in zip(keys,[*R*sign[:,None]]):
    overlap.append([m,ka,kb,len(np.intersect1d(top(a,m),top(c,m)))])
 out(pd.DataFrame(overlap,columns='k a b shared'.split()),'overlap')
 sim=[];freq=np.zeros(n,int);ff=np.zeros(n,int)
 for rep in range(500):
  v=u*rng.uniform(.95,1.05,n);z=s*rng.uniform(.95,1.05,n)
  r=top(pct(v)*pct(z),100);freq[r]+=1
  idx=front(v,z);ff[idx]+=1
  sim.append([rep,len(np.intersect1d(base,r)),len(idx),sum(t.pareto.values[idx]),t.ID.iloc[r[0]]])
 out(pd.DataFrame(sim,columns='run retained100 frontier retainedFront winner'.split()),'perturb')
 out(t[['ID']].assign(top100=freq,front=ff).loc[(freq+ff)>0],'frequency')
