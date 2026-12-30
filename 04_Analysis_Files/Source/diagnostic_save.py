from scale import *
from benchmark import model,labels
from sklearn.model_selection import GroupShuffleSplit
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.tree import DecisionTreeRegressor
import joblib,json,traceback,sys
from pathlib import Path
def save(task):
 try:
  name,i,row=task
  k=keys[i];a,b=tr,te;Z=x;t=y[i];opts={};ref=None;m=None;algo='LightGBM'
  path=Path('fitted')/name/k
  if next(path.glob('*.json'),None):return
  if name.startswith('Scale_'):
   z=row.route
   if z=='geom':Z=x[:,:10]
   elif z=='unweighted':Z=x[:,np.r_[0:10,34:40]]
   elif z=='RDF':Z=x[:,10:]
   elif z.isdigit():a=np.random.RandomState(42).permutation(tr)[:int(z)]
   else:a,b=np.where(D.source_db!=z)[0],np.where(D.source_db==z)[0]
   if b is te:ref=np.load(f'scan/{k}_{z}.npy')
  elif name.startswith('Group_'):
   c=np.load('audit/'+row.group+'.npy')
   a,b=next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42).split(x,groups=c))
  elif name.startswith('Leaf_'):
   a=np.random.RandomState(42).permutation(tr)[:4000];algo=row.model
   m=(DecisionTreeRegressor(random_state=42,min_samples_leaf=row.leaf) if algo=='Tree' else ExtraTreesRegressor(n_estimators=40,min_samples_leaf=row.leaf,random_state=42,n_jobs=1))
  elif name.startswith(('Repeat_','Replicate_')):
   a=np.random.RandomState(row.seed).permutation(tr)[:4000]
   if name.startswith('Repeat_'):algo=row.model;m=model(labels.index(algo),x[a],t[a])
   else:opts=dict(random_state=row.seed,feature_fraction=1);ref=np.load(f'audit/r{row.seed}_{i}.npy')
  elif name.startswith('Fraction_'):
   if row.variables==575:Z=X
   opts=dict(feature_fraction=row.fraction)
  else:
   good=abs(R[4]*R[3]/R[1]-1)<=.01
   if name.startswith('Control_') or row.source=='ARCMOF':a,b=np.where(D.source_db!='ARCMOF')[0],np.where(D.source_db=='ARCMOF')[0]
   if name.startswith('Control_'):a=a[a!=row['index']];b=b[good[b]]
   elif row.fit=='Clean fit':a,b=a[good[a]],b[good[b]]
   else:t=y[1]-y[3]
  if m is None:m=LGBMRegressor(**(dict(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127)|opts))
  path.mkdir(exist_ok=True,parents=True);p=path/(algo+'.joblib')
  m.fit(Z[a],t[a]);joblib.dump(m,p,compress=2);del m
  v=joblib.load(p).predict(Z[b]);r=r2_score(t[b],v)
  target=float(row.get('R2',row.get('r2')))
  delta=None if ref is None else float(np.max(abs(ref-v)))
  ok=bool(abs(r-target)<1e-7 and (ref is None or np.allclose(ref,v,rtol=1e-5,atol=1e-5)))
  meta=dict(group=name,response=k,estimator=algo,features=Z.shape[1],train_rows=len(a),test_rows=len(b),R2=r,original_R2=target,max_abs_diff=delta,match=ok,path=p.as_posix())
  p.with_suffix('.json').write_text(json.dumps(meta));print(name,k,ok,r-target,flush=True)
 except Exception:print('ERROR',task[:2],traceback.format_exc(),flush=True)
if __name__=='__main__':
 tasks=[]
 for i in range(6):
  for _,r in pd.read_csv('results/scale%d.csv'%i).iterrows():
   if r.route!='compact':tasks.append(('Scale_'+r.route,i,r))
 for file,tag in [('group','Group'),('net','Group'),('repeat','Repeat'),('replicates','Replicate'),('leaf','Leaf'),('fraction','Fraction'),('transfer','Transfer'),('control','Control')]:
  for _,r in pd.read_csv(('supplement/' if file=='control' else 'audit/')+file+'.csv').iterrows():
   if file=='transfer' and r.fit not in ['Clean fit','New label']:continue
   suffix={'Group':r.get('group'),'Leaf':str(r.get('model'))+'_'+str(r.get('leaf')),'Fraction':r.get('variables'),'Repeat':str(r.get('model'))+'_'+str(r.get('seed')),'Replicate':r.get('seed'),'Control':r.get('index'),'Transfer':str(r.get('source'))+'_'+str(r.get('fit'))}[tag]
   tasks.append((tag+'_'+str(suffix).replace(' ','_'),keys.index(r.get('target','S')),r))
 print(len(tasks),flush=True)
 with Pool(int(sys.argv[1])) as pool:pool.map(save,tasks,chunksize=1)
