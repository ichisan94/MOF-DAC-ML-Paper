from scale import *
from rank import top,front
import glob
def hits(u,v):return len(set(top(u,481))&set(top(v,481)))
out=[]
for n,label in [('21','CatBoost'),('17','XGBoost'),('18','DART'),('MLP','MLP'),('c','LightGBM')]:
 P={}
 for i,k in enumerate(keys):
  f='audit/'+n+'_'+k+'.npy' if n!='c' else 'scan/'+k+'_compact.npy'
  if os.path.exists(f):P[i]=np.load(f)
 for i,p in P.items():
  out.append([label,keys[i],*met(i,y[i,te],p),hits(y[i,te],P[1]-P[3]) if i==4 and 1 in P and 3 in P else (hits(y[i,te],P[1]) if i==5 and 1 in P else '')])
pd.DataFrame(out,columns='model target R2 MAE RMSE rho k hits indirect'.split()).to_csv('audit/large.csv',index=False)
rows=[]
for seed in range(51,56):
 z=[np.load(f'audit/r{seed}_{i}.npy') for i in [1,3,4,5]]
 for i,v,h in [(4,z[2],z[0]-z[1]),(5,z[3],z[0])]:
  rows.append([seed,keys[i],hits(y[i,te],v),hits(y[i,te],h)])
pd.DataFrame(rows,columns='seed target direct indirect'.split()).to_csv('audit/paths.csv',index=False)
d=pd.read_csv('results/development.csv');r=pd.read_csv('results/routes.csv');v=d[d.key=='S'].merge(r[r.key=='S'],on='model');print((v.hit1_y-v.hit1_x).apply(np.sign).value_counts())
j=R[1]/R[3];a=set(top(R[5],2405))
print('difference',len((a&set(top(R[4],2405)))^(a&set(top(j,2405)))),len(set(front(R[5],R[4]))^set(front(R[5],j))))
import io
raw=pd.read_csv(io.BytesIO(b''.join(b','.join(line.split(b',',9)[:9])+b'\n' for line in open('sorbaMOF_descriptor_data_v1.0.csv','rb'))),dtype=str) if os.path.isfile('sorbaMOF_descriptor_data_v1.0.csv') else pd.read_csv('targets.csv',dtype=str)
assert (raw.iloc[:,0]==D.FrameworkName).all()
e=abs(R[4]/j-1)>.01
def bounds(t):
 from decimal import Decimal
 v=Decimal(t);dx=Decimal(5)*Decimal(10)**(v.as_tuple().exponent-1)
 return float(v-dx),float(v+dx)
a,b,c=[np.array([bounds(t) for t in raw.iloc[e,i]]) for i in [4,6,7]]
flag=(a[:,0]/b[:,1]>c[:,1])|(a[:,1]/b[:,0]<c[:,0]);print('round',sum(flag))
pd.DataFrame({'ID':raw.FrameworkName[e],'outsideIntervals':flag,'ratio':j[e],'S':R[4,e]}).to_csv('audit/rounding.csv',index=False)
