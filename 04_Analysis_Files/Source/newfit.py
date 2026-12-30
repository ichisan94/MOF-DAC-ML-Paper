from scale import *
from benchmark import model
def fit(task):
 i,j=task
 if j=='MLP':
  from sklearn.neural_network import MLPRegressor
  from sklearn.preprocessing import StandardScaler
  from sklearn.pipeline import make_pipeline
  from sklearn.compose import TransformedTargetRegressor
  m=TransformedTargetRegressor(regressor=make_pipeline(StandardScaler(),MLPRegressor(hidden_layer_sizes=(128,64),batch_size=512,max_iter=80,early_stopping=True,n_iter_no_change=6,random_state=42)),transformer=StandardScaler())
 else:m=model(j,x[tr],y[i,tr])
 m.fit(x[tr],y[i,tr]);p=m.predict(x[te]);np.save('audit/'+str(j)+'_'+keys[i],p)
 print(i,j,met(i,y[i,te],p),flush=True)
if __name__=='__main__':
 with Pool(2) as pool:pool.map(fit,[(i,j) for j in [21,17,18,'MLP'] for i in [4,5,1,3,0,2]],chunksize=1)
