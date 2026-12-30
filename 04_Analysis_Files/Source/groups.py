from scale import *
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import MiniBatchKMeans
from sklearn.model_selection import GroupShuffleSplit
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import re
# descriptor clusters, separate explicit identifier families
n=len(x)
from sklearn.tree import DecisionTreeRegressor
z=StandardScaler().fit_transform(x)
# recursively partition standardized fingerprints at median on maximum variance dimension
g=np.empty(n,int)
def partition(idx,t=1):
 if t>=4096:g[idx]=t-4096;return
 v=z[idx];k=v.var(axis=0).argmax();a=idx[np.argsort(v[:,k],kind='stable')];l=len(a)//2;partition(a[:l],2*t);partition(a[l:],2*t+1)
partition(np.arange(n))
f=pd.factorize(D.FrameworkName.str.replace(r'_No\d+$','',regex=True))[0]
from rank import top
w=np.intersect1d(top(R[4],2405),top(R[5],2405))
print('n,common,max,random leakage')
out=[]
for label,c in [('Stem',f),('Block',g)]:
 a,b=next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42).split(x,groups=c))
 print(label,len(set(c)),len(set(c[w])),np.bincount(c[w]).max(),np.isin(c[te],c[tr]).sum(),len(b),flush=True)
 np.save('audit/'+label,c)
 for i in [4,5,0,1,2,3]:
  m=LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127)
  m.fit(x[a],y[i,a]);p=m.predict(x[b]);out.append([label,keys[i],len(a),len(b),*met(i,y[i,b],p)])
  pd.DataFrame(out,columns='group target train test r2 mae rmse rho k hits'.split()).to_csv('audit/group.csv',index=False)
