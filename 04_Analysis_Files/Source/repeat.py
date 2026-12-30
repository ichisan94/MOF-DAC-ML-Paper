from scale import *
from benchmark import model,labels
out=[]
for seed in range(51,56):
 a=np.random.RandomState(seed).permutation(tr)[:4000]
 for j in [21,18,19,14,17]:
  for i in [4,5]:
   m=model(j,x[a],y[i,a]);m.fit(x[a],y[i,a]);p=m.predict(x[te]);out.append([labels[j],keys[i],seed,*met(i,y[i,te],p)])
   pd.DataFrame(out,columns='model target seed R2 MAE RMSE rho k hits'.split()).to_csv('audit/repeat.csv',index=False)
 print(seed,flush=True)
