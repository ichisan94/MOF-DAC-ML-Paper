from benchmark import *
from pathlib import Path
import traceback,sys
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import r2_score
def run(arg):
 group,i,j=arg;k=keys[i];ts=time.time()
 try:
  path=Path('fitted')/group/k/(('%02d_'%j+labels[j].replace(' ','_') if type(j)==int else j)+'.joblib')
  if path.with_suffix('.json').exists():return
  path.parent.mkdir(exist_ok=True,parents=True)
  small=group=='Benchmark';wide=group=='Full575'
  r=np.random.RandomState(42).permutation(tr)[:1500 if j==6 else 4000] if small else tr
  V=(X if wide else x)[te];A=(X if wide else x)[r];B=y[i,r]
  if small and j==9:m=fit_mlp(A,B,k,5)
  elif j=='MLP':
   m=TransformedTargetRegressor(regressor=make_pipeline(StandardScaler(),MLPRegressor(hidden_layer_sizes=(128,64),batch_size=512,max_iter=80,early_stopping=True,n_iter_no_change=6,random_state=42)),transformer=StandardScaler()).fit(A,B)
  elif j=='LightGBM':
   import lightgbm as l
   if wide:
    opts=dict(num_leaves=63,learning_rate=.1,max_bin=127,num_threads=1,seed=42,verbosity=-1,objective='regression',force_col_wise=True,feature_fraction=.2)
    ds=l.Dataset(A,label=y[0,r],params=opts).construct();ds.set_label(B);m=l.train(opts,ds,num_boost_round=200)
   else:m=l.LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127).fit(A,B)
  else:
   m=model(j,A,B)
   if j!=4:m.fit(A,B)
  joblib.dump(m,path,compress=2);del m
  m=joblib.load(path)
  pred=predict(m,j,V) if j in [6,7,8] else m.predict(V)
  assert np.all(np.isfinite(pred))
  ref=np.load(f'scan/{k}_{j:02}_5.npy' if small else f'scan/{k}_full.npy' if wide else f'scan/{k}_compact.npy' if j=='LightGBM' else f'audit/{j}_{k}.npy')
  import json
  meta=dict(group=group,response=k,estimator=labels[j] if type(j)==int else j,features=A.shape[1],train_rows=len(r),test_rows=len(te),R2=r2_score(y[i,te],pred),original_R2=r2_score(y[i,te],ref),max_abs_diff=float(np.abs(ref-pred).max()),match=bool(np.allclose(ref,pred,rtol=1e-5,atol=1e-5)),path=path.as_posix())
  path.with_suffix('.json').write_text(json.dumps(meta,indent=2))
  print(group,k,j,meta['match'],meta['max_abs_diff'],round(time.time()-ts,1),flush=True)
 except Exception:
  print('ERROR',arg,traceback.format_exc(),flush=True)
if __name__=='__main__':
 tasks=[('Large40',i,j) for j in [18,21,17,'MLP','LightGBM'] for i in [4,5,0,1,2,3]]
 bench=[('Benchmark',i,j) for j in range(23) for i in range(6)]
 wide=[('Full575',i,'LightGBM') for i in range(6)]
 with Pool(int(sys.argv[2])) as pool:pool.map(run,dict(large=tasks,bench=bench,wide=wide)[sys.argv[1]],chunksize=1)
