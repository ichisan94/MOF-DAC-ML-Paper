from scale import *
from benchmark import model
def fit(task):
 i,seed=task;j='MLP'
 if j=='MLP':
  from sklearn.neural_network import MLPRegressor
  from sklearn.preprocessing import StandardScaler
  from sklearn.pipeline import make_pipeline
  from sklearn.compose import TransformedTargetRegressor
  m=TransformedTargetRegressor(regressor=make_pipeline(StandardScaler(),MLPRegressor(hidden_layer_sizes=(128,64),batch_size=512,max_iter=80,early_stopping=True,n_iter_no_change=6,random_state=seed)),transformer=StandardScaler())
 else:m=model(j,x[tr],y[i,tr])
 m.fit(x[tr],y[i,tr]);p=m.predict(x[te]);np.save('supplement/'+str(seed)+'_'+keys[i],p)
 print(i,j,met(i,y[i,te],p),flush=True)
if __name__=='__main__':
 with Pool(2) as pool:pool.map(fit,[(i,j) for j in [43,44] for i in [4,5]],chunksize=1)
