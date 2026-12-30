from scale import *
import lightgbm as lgb
if __name__=='__main__':
 params=dict(num_leaves=63,learning_rate=.1,max_bin=127,num_threads=1,seed=42,verbosity=-1,objective='regression',force_col_wise=True,feature_fraction=.2)
 d=lgb.Dataset(X[tr],label=y[0,tr],params=params).construct()
 out=[];features=[]
 for i in [5,4,0,1,2,3]:
  d.set_label(y[i,tr]);m=lgb.train(params,d,num_boost_round=200)
  p=m.predict(X[te],num_threads=1);np.save(f'scan/{keys[i]}_full',p)
  g=m.feature_importance('gain');s=m.feature_importance('split')
  for n,z,t in zip(cols,g/g.sum(),s):features.append([keys[i],n,z,t])
  out.append([keys[i],*met(i,y[i,te],p)]);print(out[-1],flush=True)
  pd.DataFrame(out,columns='key R2 MAE RMSE rho k hits'.split()).to_csv('results/full.csv',index=False)
  pd.DataFrame(features,columns='key feature gain splits'.split()).to_csv('results/gain.csv',index=False)
