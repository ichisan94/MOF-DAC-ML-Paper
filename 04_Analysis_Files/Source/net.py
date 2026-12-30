from rank import *
from scale import *
from sklearn.model_selection import GroupShuffleSplit
t=D.FrameworkName.str.extract(r'^(?:DB0-|bwdb_str_)(m\d+)_(o\d+)_(o\d+)(?:_f\d+)?_([a-z]{3})(?:[._]sym[.]?\d+)?$')
idx=np.flatnonzero(t[0].notna())
print(len(idx),t[3].value_counts().head(8),flush=True)
u=np.intersect1d(top(R[4],2405),top(R[5],2405));s=D.FrameworkName.str.replace(r'_No\d+$','',regex=True)
for i,(a,b,c,d) in zip(idx,t.iloc[idx].values):s.iat[i]='_'.join([a,*sorted([b,c]),d])
g=pd.factorize(s)[0]
print('groups common max test leakage',len(set(g)),len(set(g[u])),np.bincount(g[u]).max(),np.isin(g[te],g[tr]).sum(),len(np.intersect1d(idx,u)),flush=True)
a,b=next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42).split(x,groups=g))
np.save('audit/Net',g)
out=[]
for i in [4,5,0,1,2,3]:
 m=LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127)
 m.fit(x[a],y[i,a]);p=m.predict(x[b]);out.append(['Net',keys[i],len(a),len(b),*met(i,y[i,b],p)])
 pd.DataFrame(out,columns='group target train test r2 mae rmse rho k hits'.split()).to_csv('audit/net.csv',index=False)
