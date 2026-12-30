from benchmark import *
import lightgbm as l, json
from sklearn.metrics import r2_score
from pathlib import Path
opts=dict(num_leaves=63,learning_rate=.1,max_bin=127,num_threads=1,seed=42,verbosity=-1,objective='regression',force_col_wise=True,feature_fraction=.2)
ds=l.Dataset(X[tr],label=y[0,tr],params=opts).construct();V=X[te]
for i in [5,4,0,1,2,3]:
 k=keys[i];path=Path('fitted/Full575')/k/'LightGBM.joblib';path.parent.mkdir(exist_ok=True,parents=True)
 ds.set_label(y[i,tr]);m=l.train(opts,ds,num_boost_round=200)
 joblib.dump(m,path,compress=2);pred=joblib.load(path).predict(V,num_threads=1);ref=np.load('scan/'+k+'_full.npy')
 meta=dict(group='Full575',response=k,estimator='LightGBM',features=575,train_rows=len(tr),test_rows=len(te),R2=r2_score(y[i,te],pred),original_R2=r2_score(y[i,te],ref),max_abs_diff=float(np.abs(ref-pred).max()),match=bool(np.allclose(ref,pred,rtol=1e-5,atol=1e-5)),path=path.as_posix())
 path.with_suffix('.json').write_text(json.dumps(meta));print(meta,flush=True)
