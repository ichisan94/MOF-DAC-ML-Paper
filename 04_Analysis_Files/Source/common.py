import numpy as np,pandas as pd,os,time
from multiprocessing import Pool
from sklearn.model_selection import train_test_split,KFold
from scipy.stats import rankdata
D=pd.read_csv('targets.csv');R=D.iloc[:,3:].values.T.copy();y=R.copy()
logs=[1,3,4,5];y[logs]=np.log10(y[logs])
keys=['Qc','Kc','Qw','Kw','S','U'];sign=np.array([-1,1,1,-1,1,1])
tr,te=train_test_split(np.arange(len(D)),test_size=.2,random_state=42)
folds=[(tr[i],tr[j]) for i,j in KFold(5,shuffle=True,random_state=43).split(tr)]+[(tr,te)]
X=np.load('X.npy',mmap_mode='r') if os.path.exists('X.npy') else None;cols=open('cols').read().splitlines()
names=['PLD','LCD','GCD','density','ASA','NASA','AVF','AV','NAVF','NAV']
if not os.path.exists('compact.npy'):
 z=[*X[:,:10].T];r=np.array([float(c.split('_')[-1]) for c in cols[10:123]])
 for j,ch in enumerate(['EN','VdW','Pol','Mass','Plain']):
  for l,h in zip([2,3,4,5,7,10],[3,4,5,7,10,31]):
   z.append(X[:,10+113*j+np.where((r>=l)&(r<h))[0]].mean(1));names.append(f'{ch}_{l}')
 np.save('compact',np.array(z,dtype=float).T.copy());np.savetxt('names',names,fmt='%s')
x=np.load('compact.npy');names=np.loadtxt('names',dtype=str)
def xgb(depth=8):
 from xgboost import XGBRegressor
 return XGBRegressor(n_estimators=200,max_depth=depth,learning_rate=.1,colsample_bytree=.7,max_bin=128,tree_method='hist',n_jobs=1,random_state=42)
