from scale import *
out=[]
def fit(i,a,b,t=None,X=x,ff=1,seed=42):
 if t is None:t=y[i]
 m=LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=seed,verbosity=-1,max_bin=127,feature_fraction=ff)
 m.fit(X[a],t[a]);return m.predict(X[b])
def dump(rows,head,file):pd.DataFrame(rows,columns=head.split()).to_csv('audit/'+file+'.csv',index=False)
r=y[1]-y[3];good=abs(R[4]*R[3]/R[1]-1)<=.01
for src in ['Random','ARCMOF','QMOF','AnionPillared','MixedCollection']:
 a,b=(tr,te) if src=='Random' else (np.where(D.source_db!=src)[0],np.where(D.source_db==src)[0])
 c=fit(1,a,b);w=fit(3,a,b);s=fit(4,a,b);cov=np.cov(c-y[1,b],w-y[3,b])[0,1]
 for j,p in [('Direct',s),('Ratio',c-w)]:out.append([src,j,len(a),len(b),*met(4,y[4,b],p),cov])
 if src in ['Random','ARCMOF']:
  h=a[good[a]];l=b[good[b]]
  for j,z,v,q,p in [('Clean ref',a,l,y[4],s[good[b]]),('Clean fit',h,l,y[4],fit(4,h,l)),('New label',a,b,r,fit(4,a,b,r))]:
   out.append([src,j,len(z),len(v),*met(4,q[v],p),cov])
 dump(out,'source fit train test R2 MAE RMSE rho k hits cov','transfer')
 print(src,flush=True)
rows=[]
for seed in range(51,56):
 a=np.random.RandomState(seed).permutation(tr)[:4000]
 for i in [1,3,4,5]:
  p=fit(i,a,te,seed=seed);np.save(f'audit/r{seed}_{i}',p)
  rows.append([seed,keys[i],*met(i,y[i,te],p)])
 dump(rows,'seed target R2 MAE RMSE rho k hits','replicates')
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.tree import DecisionTreeRegressor
leaf=[]
for i in [4,5]:
 a=np.random.RandomState(42).permutation(tr)[:4000]
 for v in [1,2,5,10,25,50,100,181]:
  for j,m in [('Tree',DecisionTreeRegressor(random_state=42,min_samples_leaf=v)),('ET',ExtraTreesRegressor(n_estimators=40,min_samples_leaf=v,random_state=42,n_jobs=1))]:
   m.fit(x[a],y[i,a]);p=m.predict(x[te]);leaf.append([keys[i],j,v,*met(i,y[i,te],p)])
  dump(leaf,'target model leaf R2 MAE RMSE rho k hits','leaf')
rows=[]
for i in [4,5]:
 for ff,Z in [(.2,x),(1,X)]:
  p=fit(i,tr,te,X=Z,ff=ff);rows.append([keys[i],Z.shape[1],ff,*met(i,y[i,te],p)])
  dump(rows,'target variables fraction R2 MAE RMSE rho k hits','fraction')
