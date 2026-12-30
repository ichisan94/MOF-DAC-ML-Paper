from common import *
from benchmark import labels
import csv,zipfile
from pathlib import Path
def check(k):
 i=keys.index(k)
 d=pd.read_csv('results/development.csv');cv=pd.read_csv('results/cv.csv');assert len(cv)==138
 saved=np.load(f'predictions/{k}.npz')
 for j,l in enumerate(labels):
  p=np.full(len(D),np.nan)
  for f,(_,b) in enumerate(folds):p[b]=np.load(f'scan/{k}_{j:02}_{f}.npy')
  assert np.isfinite(p).all() and np.allclose(saved['m%02d'%j],p,rtol=1e-6)
  for a,t in [(te,d),(tr,cv)]:
   r=t[(t.model==l)&(t.key==k)].iloc[0];v=y[i,a];e=v-p[a];assert np.allclose([r.RMSE,r.MAE,r.R2],[np.sqrt(e@e/len(e)),abs(e).mean(),1-e@e/np.sum((v-v.mean())**2)])
   for n,h in [(10,r.hit10),(100,r.hit100),(int(np.ceil(len(v)*.01)),r.hit1)]:
    if n==10:order=np.argsort(-sign[i]*v,kind='stable');guess=np.argsort(-sign[i]*p[a],kind='stable')
    assert len(set(order[:n])&set(guess[:n]))==h
 return k
if __name__=='__main__':
 assert len(set(tr)&set(te))==0 and len(tr)+len(te)==len(D)
 assert len(pd.read_csv('results/folds.csv'))==690
 with Pool(4) as pool:print(pool.map(check,keys))
 print('Checked fitting partition separation, all five folds, all 138 OOF and development error triplets and top 10, 100 and 1% counts.')
