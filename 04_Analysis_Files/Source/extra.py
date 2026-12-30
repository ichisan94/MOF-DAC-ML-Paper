from evaluate import *
from scale import met
rng=np.random.default_rng(349);extra=[];by=[];bs=[];pairs=[]
for i,key in enumerate(keys):
 a=y[i,te];p=compact(i);raw=R[i,te];z=native(i,p);order=top(a*sign[i],len(a));b=top(sign[i]*p,len(a));c=top(sign[i]*np.load('scan/'+key+'_geom.npy'),len(a))
 for lab,pr in [('Compact',p),('Uncompressed',np.load(f'scan/{key}_full.npy'))]:
  for sub in ['All',*D.source_db.unique()]:
   idx=np.arange(len(te)) if sub=='All' else np.where(D.source_db.values[te]==sub)[0]
   by.append([key,lab,sub,len(idx),*met(i,a[idx],pr[idx]),*errors(raw[idx],native(i,pr[idx]))])
 for cut in [10,100,481,2405]:
  h=order[:cut];g=b[:cut]
  extra.append([key,cut,len(set(h)&set(g)),np.median(raw[h]),np.median(raw[g]),np.mean(abs(raw[h]-z[h])),np.mean(abs(a[h]-p[h])),np.median(z[h]),np.median(raw[h]-z[h])])
 # Fixed-prediction paired bootstrap with multiplicities at the two cutoffs.
 def hit(counts,idx,k=481):
  tmp=counts[idx[:1200]];n=tmp.cumsum();assert n[-1]>=k
  return np.repeat(idx[:1200],tmp)[:k]
 for rep in range(500):
  count=np.bincount(rng.integers(len(a),size=len(a)),minlength=len(a))
  v,g,j=[hit(count,idx) for idx in [order,b,c]]
  def common(h,t):return np.minimum(np.bincount(h,minlength=len(a)),np.bincount(t,minlength=len(a))).sum()
  err=np.sum(count*(a-p)**2);ss=np.sum(count*a*a)-(count@a)**2/len(a)
  bs.append([key,rep,1-err/ss,common(v,g),common(v,j),common(v,g)-common(v,j)])
 print(key,flush=True)
out(by,'key model source N R2 MAE RMSE rho k hits rawR2 rawRMSE rawMAE','source_dev')
out(extra,'key k hits reference selected tail_raw_MAE tail_model_MAE predicted bias_native','tail')
out(bs,'key rep R2 combined geometry difference','bootstrap')
for case in ['compact','full','geom','unweighted','4000','20000','80000']:
 p=lambda i:np.load(f'scan/{keys[i]}_{case}.npy')
 pairs.append([case,*joint_eval(p(5),p(4))])
out(pairs,'model joint100 joint481 trueBoth predBoth bothHits bothIn100 Umed Smed trueUmed trueSmed','joint_extra')
preds=pd.DataFrame({'ID':D.FrameworkName.values[te],'source':D.source_db.values[te]})
for i,key in enumerate(keys):
 preds[key]=R[i,te];preds[key+'_pred']=native(i,compact(i))
preds['joint_rank']=rankdata(-joint(y[5,te],y[4,te]));preds['joint_pred_rank']=rankdata(-joint(compact(5),compact(4)))
preds.to_csv('results/development_candidates.csv',index=False)
