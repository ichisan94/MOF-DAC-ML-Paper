from common import *
from pathlib import Path
Path('predictions').mkdir(exist_ok=True)
for i,k in enumerate(keys):
 d={'truth':y[i],'development':te,'large_development':np.load(f'scan/{k}_compact.npy')}
 for j in range(23):
  v=np.empty(len(D),np.float32)
  for f,(_,b) in enumerate(folds):v[b]=np.load(f'scan/{k}_{j:02}_{f}.npy')
  d[f'm{j:02}']=v
 np.savez('predictions/'+k+'.npz',**d)
