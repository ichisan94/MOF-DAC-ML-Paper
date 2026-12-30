import pandas as pd,numpy as np
t=pd.read_csv('results/inventory.csv')
out=[]
for u in [.10,.25,.50,1.]:
 for name,d in [('All',t),('Area',t[t.ASA>0])]:
  out.append([name,u,*[sum((d.U>=u)&(d.S>=v)) for v in (10,25,50,100,150)]])
pd.DataFrame(out,columns=['Group','U','10','25','50','100','150']).to_csv('supplement/counts.csv',index=False)
a=t.iloc[:3].copy();a['mass']=.04401*a.U;a['check']=a.AVF/a.density;a['sum']=a.AV+a.NAV;a['apparent']=a.mass/a.AV
a.to_csv('supplement/volume.csv',index=False);print(a[['ID','AV','NAV','check','sum','mass','apparent']])
