from scale import *
good=abs(R[4]*R[3]/R[1]-1)<=.01
a=np.where(D.source_db!='ARCMOF')[0];b=np.where((D.source_db=='ARCMOF')&good)[0];out=[]
for i in np.random.default_rng(919).choice(a[good[a]],20,replace=False):
 h=a[a!=i]
 m=LGBMRegressor(n_estimators=200,num_leaves=63,learning_rate=.1,n_jobs=1,random_state=42,verbosity=-1,max_bin=127)
 m.fit(x[h],y[4,h]);p=m.predict(x[b]);out.append([i,*met(4,y[4,b],p)])
 pd.DataFrame(out,columns='index r2 mae rmse rho k hits'.split()).to_csv('supplement/control.csv',index=False)
