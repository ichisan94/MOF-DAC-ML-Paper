from rank import *
n=len(te);rng=np.random.default_rng(671)
models=['truth','MLP','17','c','18','21']
data=[y[[5,4]][:,te]]+[[np.load('audit/'+m+'_'+k+'.npy' if m!='c' else 'scan/'+k+'_compact.npy') for k in ['U','S']] for m in models[1:]]
code=np.array([[np.unique(-v,return_inverse=True)[1] for v in a] for a in data])
out=[]
for i in range(1001):
 ids=np.sort(rng.integers(n,size=n)) if i else np.arange(n)
 counts=np.bincount(ids,minlength=n)
 for j,c in enumerate(code):
  vals=[]
  for v in c:
   z=np.bincount(v,weights=counts,minlength=n)
   vals.append(((n-.5-z.cumsum()+.5*z)/(n-1))[v[ids]])
  r=top(vals[0]*vals[1],481);d=set(top(vals[0],481))&set(top(vals[1],481))
  if not j:ref=r;dual=d;continue
  out.append([i,models[j],*[len(set(ref[:k])&set(r[:k])) for k in (100,481)],len(d&dual),len(set(r[:100])&dual),len(dual)])
 if i%100==0:pd.DataFrame(out,columns='draw model j100 j481 both within100 truth'.split()).to_csv('supplement/paired.csv',index=False);print(i,flush=True)
