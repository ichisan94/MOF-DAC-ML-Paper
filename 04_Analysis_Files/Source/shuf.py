from common import *
g=pd.factorize(D.source_db)[0]*10000+pd.qcut(x[:,0],20,labels=False)*100+pd.qcut(x[:,3],10,labels=False)
f=np.zeros(len(D),int);f[np.argsort(-R[5],kind='stable')[:2405]]=1
np.savetxt('null.in',np.c_[R[1],R[3],g,f,np.arange(len(D))][np.argsort(g,kind='stable')],fmt='%.17g %.17g %d %d %d')
