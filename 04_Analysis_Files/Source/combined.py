from rank import *
out=[]
def joint(u,s):
 a,b=top(u,len(u)),top(s,len(s))
 return top(pct(u)*pct(s),len(u)),set(a[:481])&set(b[:481])
r,q=joint(y[5,te],y[4,te])
for n,label in [('21','CatBoost'),('17','XGBoost'),('18','DART'),('MLP','MLP'),('c','LightGBM')]:
 u,s=[np.load('audit/'+n+'_'+k+'.npy' if n!='c' else 'scan/'+k+'_compact.npy') for k in ['U','S']]
 # compute percentile scores in double precision
 v,p=joint(u.astype(float),s.astype(float))
 out.append([label,*[len(set(r[:k])&set(v[:k])) for k in [100,481]],len(p),len(q&p),len(q&set(v[:100])),len(q),np.median(R[5,te[v[:100]]]),np.median(R[4,te[v[:100]]])])
d=pd.DataFrame(out,columns='model hit100 hit481 nominated verified within100 actual medianU medianS'.split());print(d.to_string(index=False));d.to_csv('audit/combined.csv',index=False)
