from benchmark import *
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import r2_score
from pathlib import Path
import json
def work(task):
 i,seed=task;k=keys[i]
 path=Path('fitted')/('Seed'+str(seed))/k/'MLP.joblib';path.parent.mkdir(exist_ok=True,parents=True)
 m=TransformedTargetRegressor(regressor=make_pipeline(StandardScaler(),MLPRegressor(hidden_layer_sizes=(128,64),batch_size=512,max_iter=80,early_stopping=True,n_iter_no_change=6,random_state=seed)),transformer=StandardScaler()).fit(x[tr],y[i,tr])
 joblib.dump(m,path,compress=2);pred=joblib.load(path).predict(x[te]);ref=np.load(f'supplement/{seed}_{k}.npy')
 meta=dict(group='Seed'+str(seed),response=k,estimator='MLP',features=40,train_rows=len(tr),test_rows=len(te),R2=r2_score(y[i,te],pred),original_R2=r2_score(y[i,te],ref),max_abs_diff=float(np.abs(ref-pred).max()),match=bool(np.allclose(ref,pred,rtol=1e-5,atol=1e-5)),path=path.as_posix())
 path.with_suffix('.json').write_text(json.dumps(meta));print(meta,flush=True)
if __name__=='__main__':
 with Pool(2) as p:p.map(work,[(4,43),(5,43),(4,44),(5,44)])
