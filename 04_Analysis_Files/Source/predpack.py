from common import *
from benchmark import labels
import zipfile
assign=np.full(len(D),-1)
for j,(a,b) in enumerate(folds[:5]):assign[b]=j
t=D.iloc[:,:2].copy();t['fold']=assign;t['row0']=np.arange(len(t));t.to_csv('predictions/IDs.csv',index=False)
np.savez('predictions/splits.npz',train=tr,development=te,**{'fold'+str(j):b for j,(a,b) in enumerate(folds[:5])})
with zipfile.ZipFile('sorbaMOF_Predictions.zip','w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
 for n in os.listdir('predictions'):z.write('predictions/'+n,n)
 z.writestr('README.txt','''sorbaMOF v1.0 prediction arrays
S. Bonakala et al., Zenodo, doi: 10.5281/zenodo.20848031, CC BY 4.0. Secondary prediction and split data.
Each .npz named after a response stores arrays in CSV input order. Load with numpy.load. IDs.csv gives the zero-based input row, framework identifier, source and fold. A fold of -1 denotes development. splits.npz stores exact zero-based row positions in scoring order.
Qc and Qw are signed heats (kJ/mol). Kc and Kw are log10 Henry constants (mol/kg/Pa). S is log10 selectivity and U is log10 CO2 uptake (mmol/g at 40 Pa). truth is the response on this scale. m00 to m22 are single-precision predictions on all rows. Training entries are out-of-fold. Development entries are final estimates. development holds row indices for the final partition and large_development is the compact 192348-row model on these indices only. Metrics used original estimator precision, so exact ties after compression may differ. For exact reproducibility use the code package to refit.
'''+'\n'.join('m%02d  '%j+l for j,l in enumerate(labels)))
