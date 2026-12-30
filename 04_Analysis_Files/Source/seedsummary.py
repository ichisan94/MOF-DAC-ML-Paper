from rank import *
def score(u,s):return top(pct(u)*pct(s),481)
ref=score(y[5,te],y[4,te]);o=[]
for j in [42,43,44]:
 u,s=[np.load(('audit/MLP_' if j==42 else 'supplement/'+str(j)+'_')+k+'.npy') for k in ('U','S')]
 pred=score(u,s)
 o.append([j,*[len(set(ref[:k])&set(pred[:k])) for k in [100,481]]])
pd.DataFrame(o,columns='seed j100 j481'.split()).to_csv('supplement/seeds.csv',index=False)
