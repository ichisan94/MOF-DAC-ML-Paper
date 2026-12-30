from common import *
from lightgbm import LGBMRegressor
from sklearn.metrics import r2_score
from scipy.stats import spearmanr
def met(i,a,p):
 k=int(np.ceil(len(a)/100));sg=sign[i]
 return [r2_score(a,p),np.mean(abs(a-p)),np.mean((a-p)**2)**.5,spearmanr(a,p).statistic,k,len(set(np.argsort(-sg*a,kind='stable')[:k])&set(np.argsort(-sg*p,kind='stable')[:k]))]
def work(i):
 out=[];imp=[];rng=np.random.default_rng(177)
 def fit(label,Z,a=tr,b=te):
  m=LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127)
  m.fit(Z[a],y[i,a]);v=Z[b];p=m.booster_.predict(v,num_threads=1)
  out.append([keys[i],label,len(a),len(b),*met(i,y[i,b],p)])
  if b is te:np.save(f'scan/{keys[i]}_{label}',p)
  print(out[-1],flush=True)
  if label=='compact':
   g=rng.choice(len(v),3000,replace=False);base=v[g];t=y[i,b[g]];s=r2_score(t,p[g])
   for key,c in [(n,[j]) for j,n in enumerate(names)]+[('geometry',range(10)),('weighted',range(10,34)),('plain',range(34,40)),('allRDF',range(10,40))]:
    delta=[]
    for rep in range(5):
     r=base.copy();r[:,c]=base[rng.permutation(len(g))][:,c];delta.append(s-r2_score(t,m.booster_.predict(r,num_threads=1)))
    imp.append([keys[i],key,np.mean(delta),np.std(delta),*delta])
   pd.DataFrame(imp,columns='key feature loss sd p1 p2 p3 p4 p5'.split()).to_csv(f'results/imp{i}.csv',index=False)
  pd.DataFrame(out,columns='key route train test R2 MAE RMSE rho k hits'.split()).to_csv(f'results/scale{i}.csv',index=False)
 fit('compact',x)
 fit('geom',x[:,:10]);fit('unweighted',x[:,np.r_[0:10,34:40]]);fit('RDF',x[:,10:])
 for n in [4000,20000,80000]:fit(str(n),x,np.random.RandomState(42).permutation(tr)[:n])
 for db in sorted(D.source_db.unique()):
  b=np.flatnonzero(D.source_db.values==db);a=np.flatnonzero(D.source_db.values!=db)
  fit(db,x,a,b)
if __name__=='__main__':
 with Pool(2) as pool:pool.map(work,[5,4,0,1,2,3])
