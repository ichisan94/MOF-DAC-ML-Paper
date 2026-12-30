from rank import *
U,S=R[5],R[4];ratio=R[1]/R[3];a=x[:,4]>0;w=abs(R[2])<44;p=x[:,0];src=D.source_db.values;rng=np.random.default_rng(218)
def out(file,cols,l):pd.DataFrame(l,columns=cols.split()).to_csv('audit/'+file+'.csv',index=False)
def calc(idx,label,s=S):
 n=len(idx);k=int(np.ceil(n*.01));u=top(U[idx],k);v=top(s[idx],k);h=len(set(u)&set(v))
 g=pd.factorize(src[idx])[0]*10000+pd.qcut(p[idx],20,labels=False)*100+pd.qcut(x[idx,3],10,labels=False)
 N=np.bincount(g);b=np.bincount(g[u],minlength=len(N));c=np.bincount(g[v],minlength=len(N));m=b*c>0
 mu=(b[m]*c[m]/N[m]).sum()
 z=sum(rng.hypergeometric(i,l-i,j,10000) for i,j,l in zip(b[m],c[m],N[m]))
 return [label,n,k,h,mu,h/mu,*np.quantile(z,[.025,.975]),(1+(z>=h).sum())/10001]
L=[];F=[]
for label,mask in [('All',p>=-1),('Area',a),('PLD33',p>=3.3),('PLD35',p>=3.5),('Water',w),('A33',a&(p>=3.3)),('A35',a&(p>=3.5)),('AW',a&w),('AW35',a&w&(p>=3.5)),('AW40',a&w&(p>=4)),('Ratio',p>=-1)]:
 idx=np.where(mask)[0];s=ratio if label=='Ratio' else S;L.append(calc(idx,label,s))
 f=idx[front(U[idx],s[idx])]
 for i in f[np.argsort(-U[f])]:F.append([label,D.FrameworkName[i],src[i],U[i],s[i],x[i,0],x[i,4],x[i,7],R[1,i],R[3,i],R[2,i]])
out('fronts','gate ID source U S PLD ASA AV Kc Kw Qw',F)
both=np.intersect1d(top(U,2405),top(S,2405));B=[]
for tag in ['Stem','Block']:
 g=np.load('audit/'+tag+'.npy');idx=np.unique(g,return_index=True)[1];L.append(calc(np.sort(idx),tag))
 m=np.bincount(g[both],minlength=g.max()+1);n=np.bincount(g);b=[]
 for _ in range(2000):
  ind=rng.integers(len(n),size=len(n));b.append(240435*m[ind].sum()/n[ind].sum())
 B.append([tag,len(n),sum(m>0),m.max(),np.isin(g[te],g[tr]).sum(),*np.quantile(b,[.025,.975])])
out('clusters','type groups common max overlap low high',B)
out('nulls','gate N k common mean fold low high prob',L)
out('humidity','pressure threshold area ratio AW35',[[i,i/40,sum(a&(S>=i/40)),sum(a&(ratio>=i/40)),sum(a&w&(p>=3.5)&(ratio>=i/40))] for i in range(500,3001,500)])
err=abs(S/ratio-1);v=err>.01
print(len(both),np.median(err[v]),err.max(),sum(v[top(S,2405)]),sum(v[both]),sum(S==1),sum(v& D.FrameworkName.str.startswith('DB1-')),sum(D.FrameworkName.str.startswith('DB1-')),sum(a),sum((abs(R[2])!= -R[2])),flush=True)
j=U/(40*R[1]);rows=[]
for name,m in [('low',j<.5),('central',(j>=.5)&(j<=2)),('high',j>2),('flag',v)]:
 rows.append([name,sum(m),sum(~a[m]),*np.median(np.c_[R[0],p,x[:,1],x[:,7],x[:,3]][m],axis=0),*[sum(src[m]==c) for c in sorted(set(src))]])
out('departures','type n zero Qc PLD LCD AV density ARC Anion Mixed QMOF',rows)
from scipy.stats import spearmanr
for k in [10,16,28,34]:print(k,spearmanr(x[:,22]/x[:,34],x[:,k]/x[:,34] if k!=34 else x[:,34]).statistic,flush=True)
z=[]
def best(t,k):return np.argpartition(-t,k)[:k]
for tag,c in [('row',np.arange(len(S))),('stem',np.load('audit/Stem.npy')),('block',np.load('audit/Block.npy')),('water',np.arange(len(S)))]:
 for d in [.05,.1,.2]:
  for b in range(100):
   e=1 if tag=='water' else rng.uniform(1-d,1+d,c.max()+1)[c];q=rng.uniform(1-d,1+d,c.max()+1)[c]
   l=best(U*e,2405);r=best(ratio*e/q,2405);t=np.intersect1d(l,r)
   z.append([tag,d,b,len(t),len(set(t)&set(both))])
out('perturb','type delta draw hits retained',z)
