from benchmark import *
from rank import top,pct
from scipy.stats import spearmanr
from sklearn.metrics import r2_score
from pathlib import Path
def out(data,columns,name):
 t=pd.DataFrame(data,columns=columns.split());t.to_csv(f'results/{name}.csv',index=False);return t
def errors(a,p):
 e=a-p;return [r2_score(a,p),np.mean(e**2)**.5,np.mean(abs(e))]
def evaluate(a,p,i):
 assert np.isfinite(p).all()
 k=int(np.ceil(len(a)/100));ta=top(sign[i]*a,k);tp=top(sign[i]*p,k)
 ha=[len(np.intersect1d(ta[:n],tp[:n])) for n in [10,100,k]]
 return [*errors(a,p),spearmanr(a,p).statistic,*ha,np.mean(abs(a[ta]-p[ta])),np.mean(sign[i]*(a[ta]-a[tp])),np.mean(sign[i]*(a[ta]-p[ta]))]
def pred(i,j,f=5):return np.load(f'scan/{keys[i]}_{j:02}_{f}.npy')
def native(i,z):return 10.**z if i in logs else z
def compact(i):return np.load(f'scan/{keys[i]}_compact.npy')
def joint(u,s):return (pct(u)*pct(s))**.5
def joint_eval(up,sp):
 u,s=y[5,te],y[4,te];a=joint(u,s);p=joint(up,sp);T=top(a,481);B=top(p,481)
 pairs=set(top(u,481))&set(top(s,481));p2=set(top(up,481))&set(top(sp,481))
 return [len(set(T[:100])&set(B[:100])),len(set(T)&set(B)),len(pairs),len(p2),len(pairs&p2),len(pairs&set(B[:100])),np.median(10**u[B[:100]]),np.median(10**s[B[:100]]),np.median(10**u[T[:100]]),np.median(10**s[T[:100]])]
def final():
 metrics=[];jj=[];routes=[];fit=np.random.RandomState(42).permutation(tr)
 for j,label in enumerate(labels+(['Large LGBM'] if os.path.exists('scan/Kw_compact.npy') else [])):
  f=lambda i:pred(i,j) if j<23 else compact(i)
  for i,key in enumerate(keys):
   p=f(i);a=y[i,te];n=1500 if j==6 else 4000
   train=errors(y[i,fit[:n]],np.load(f'scan/{key}_{j:02}_5_train.npy')) if j<23 else [np.nan]*3
   metrics.append([key,label,*train,*evaluate(a,p,i),*errors(R[i,te],native(i,p))])
  jj.append([label,*joint_eval(f(5),f(4))])
  for i,r in [(4,f(1)-f(3)),(5,f(1)+np.log10(40))]:routes.append([keys[i],label,*evaluate(y[i,te],r,i)])
 out(metrics,'key model fitR2 fitRMSE fitMAE '+fields+' rawR2 rawRMSE rawMAE','development')
 out(jj,'model joint100 joint481 trueBoth predBoth bothHits bothIn100 Umed Smed trueUmed trueSmed','joint')
 out(routes,'key model '+fields,'routes')
def cvtask(i):
 data=[];parts=[];key=keys[i]
 archive={}
 for j,label in enumerate(labels):
  p=np.zeros(len(D))
  for f,(a,b) in enumerate(folds):
   p[b]=pred(i,j,f)
   if f<5:parts.append([key,label,f,*errors(y[i,b],p[b])])
  data.append([key,label,*evaluate(y[i,tr],p[tr],i)])
  archive['m%02d'%j]=p.astype(np.float32)
 archive['development']=te;archive['truth']=y[i];archive['large_development']=compact(i)
 np.savez(f'predictions/{key}.npz',**archive)
 return data,parts
fields='R2 RMSE MAE rho hit10 hit100 hit1 tailMAE regret bias'
if __name__=='__main__':
 if 'resume' not in sys.argv:final()
 os.makedirs('predictions',exist_ok=True)
 if 'quick' in sys.argv:quit()
 with Pool(3) as pool:res=pool.map(cvtask,range(6))
 cv=out(sum([a for a,b in res],[]),'key model '+fields,'cv')
 out(sum([b for a,b in res],[]),'key model fold R2 RMSE MAE','folds')
 dev=pd.read_csv('results/development.csv');sel=[];allp={}
 for i,k in enumerate(keys):
  a=cv[cv.key==k];d=dev[dev.key==k]
  for rule,c in [('error',a.R2.idxmax()),('recall',a.hit1.idxmax()),('hundred',a.hit100.idxmax())]:
   lab=a.loc[c,'model'];r=d[d.model==lab].iloc[0];sel.append([k,rule,lab,r.R2,r.hit100,r.hit1]);allp[i,rule]=pred(i,labels.index(lab))
 out(sel,'key rule model R2 hit100 hit1','selection')
 out([[r,*joint_eval(allp[5,r],allp[4,r])] for r in ['error','recall','hundred']],'rule joint100 joint481 trueBoth predBoth bothHits bothIn100 Umed Smed trueUmed trueSmed','selected_joint')
