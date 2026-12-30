from rank import *
import subprocess,io
a=x[:,4]>0;w=abs(R[2])<44;p=x[:,0];out=[]
for j,(name,t) in enumerate([('Area',a),('PLD35',p>=3.5),('AW',a&w),('AW35',a&w&(p>=3.5)),('AW40',a&w&(p>=4))]):
 n=sum(t);k=int(np.ceil(n/100));g=pd.factorize(D.source_db[t])[0]*10000+pd.qcut(p[t],20,labels=False)*100+pd.qcut(x[t,3],10,labels=False)
 f=np.zeros(n,int);f[top(R[5,t],k)]=1
 ratio=R[1,t]/R[3,t]
 obs=sum(f[top(ratio,k)])
 np.savetxt('part.in',np.c_[R[1,t],R[3,t],g,f,np.arange(n)][np.argsort(g,kind='stable')],fmt='%.17g %.17g %d %d %d')
 with open('part.in') as h,open('audit/water_'+name+'.csv','w') as o:subprocess.run(['./restricted'],stdin=h,stdout=o,check=True)
 z=pd.read_csv('audit/water_'+name+'.csv').overlap
 mu=sum(pd.Series(f).groupby(g).mean().values*pd.Series(np.isin(np.arange(n),top(ratio,k))).groupby(g).sum().values)
 out.append([name,n,k,obs,mu,z.mean(),*z.quantile([.025,.975]),min(z),max(z),sum(z<=obs)])
 pd.DataFrame(out,columns='gate n k obs matched mean lo hi minimum maximum below'.split()).to_csv('audit/restricted.csv',index=False);print(out[-1],flush=True)
