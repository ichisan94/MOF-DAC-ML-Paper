import pandas as pd
z=pd.read_csv('results/development_candidates.csv')
def dual(s):
 return set(z.nlargest(481,'U'+s).ID)&set(z.nlargest(481,'S'+s).ID)
a,b=dual(''),dual('_pred')
j=set(z.nsmallest(len(b),'joint_pred_rank').ID)
r=set(z.nsmallest(100,'joint_pred_rank').ID)
out=[]
for name,x in [('Dual',b),('Joint',j),('Shared',b&j),('Dual only',b-j),('Joint only',j-b),('Joint100',r),('Union',j|b)]:
 out.append([name,len(x),len(x&a),len(a)])
d=pd.DataFrame(out,columns=['rule','checks','hits','target'])
print(d)
d.to_csv('extension/equal.csv',index=False)
