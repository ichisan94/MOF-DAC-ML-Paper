from benchmark import *
from pathlib import Path
import json,traceback
from sklearn.metrics import r2_score
def save(arg):
 i,j,f=arg;k=keys[i];group='Fold'+str(f)
 path=Path('fitted')/group/k/('%02d_'%j+labels[j].replace(' ','_')+'.joblib')
 if path.with_suffix('.json').exists():return
 path.parent.mkdir(exist_ok=True,parents=True)
 try:
  a,b=folds[f];r=np.random.RandomState(42).permutation(a)[:1500 if j==6 else 4000];A=x[r];B=y[i,r]
  m=fit_mlp(A,B,k,f) if j==9 else model(j,A,B)
  if j not in [4,9]:m.fit(A,B)
  joblib.dump(m,path,compress=1);del m
  m=joblib.load(path);ref=np.load(f'scan/{k}_{j:02}_{f}.npy')
  pred=predict(m,j,x[b])
  meta=dict(group=group,response=k,estimator=labels[j],features=40,train_rows=len(r),test_rows=len(b),R2=r2_score(y[i,b],pred),original_R2=r2_score(y[i,b],ref),max_abs_diff=float(np.abs(ref-pred).max()),match=bool(np.allclose(ref,pred,rtol=1e-5,atol=1e-5)),path=path.as_posix())
  path.with_suffix('.json').write_text(json.dumps(meta));print(group,k,j,meta['match'],flush=True)
 except Exception:print('ERROR',arg,traceback.format_exc(),flush=True)
if __name__=='__main__':
 with Pool(int(sys.argv[1])) as pool:pool.map(save,[(i,j,f) for f in range(5) for j in range(23) for i in range(6)],chunksize=1)
