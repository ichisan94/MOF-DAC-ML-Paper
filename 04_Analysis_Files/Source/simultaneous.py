from rank import *
g=pd.Series(pd.factorize(D.source_db)[0]*10000+pd.qcut(x[:,0],20,labels=False)*100+pd.qcut(x[:,3],10,labels=False))
ct=g.groupby(g).transform('size')
Y=pd.DataFrame(y.T)
lst=[];wts=[];ns=[]
for j in range(10,34):
 b=x[:,34+(j-10)%6];v=pd.Series(np.divide(x[:,j],b,out=np.full(len(x),np.nan),where=b>0));ct=v.groupby(g).transform("count");r=v.groupby(g).rank(pct=True)
 l=(ct>=40)&(r<=.25);h=(ct>=40)&(r>.75)
 a=Y[l].groupby(g).mean();b=Y[h].groupby(g).mean()
 idx=g.groupby(g).size().loc[lambda z:z>=40].index
 w=pd.concat([g[l].value_counts(),g[h].value_counts()],axis=1).min(axis=1,skipna=False).reindex(idx).fillna(0)
 lst.append((b-a).reindex(idx).fillna(0).values);wts.append(w.values);ns.append([sum(l&w.reindex(g.values).fillna(0).gt(0).values),sum(h&w.reindex(g.values).fillna(0).gt(0).values)])
rng=np.random.default_rng(311);q=np.array(lst);w=np.array(wts);k=w.shape[1]
z=rng.multinomial(k,[1/k]*k,2000);z=np.vstack([np.ones(k),z])
u=(z@(q*w[:,:,None]).transpose(1,0,2).reshape(k,-1)).reshape(len(z),24,6)/(z@w.T)[:,:,None]
se=u[1:].std(0);crit=np.quantile(np.max(abs((u[1:]-u[0])/se),axis=(1,2)),.95)
pd.DataFrame([[names[j+10],keys[i],*ns[j],u[0,j,i],se[j,i],crit,u[0,j,i]-crit*se[j,i],u[0,j,i]+crit*se[j,i]] for j in range(24) for i in range(6)],columns='feature key lowerN upperN estimate sd critical low high'.split()).to_csv('audit/simultaneous.csv',index=False)
