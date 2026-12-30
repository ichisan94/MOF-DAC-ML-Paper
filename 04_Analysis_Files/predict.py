"""Score trusted sorbaMOF models using named CSV columns in native descriptor units."""
from pathlib import Path
import argparse,os
for var in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import joblib,numpy as np,pandas as pd
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('model',help='Relative to the fitted directory, e.g. Large40/U/MLP.joblib')
p.add_argument('input_csv',type=Path)
p.add_argument('output_csv',type=Path)
p.add_argument('--models',type=Path,required=True,help='Trusted fitted directory created by fit_all.sh')
args=p.parse_args()
base=args.models.resolve()
path=(base/args.model).resolve()
if not path.is_relative_to(base.resolve()) or path.suffix!='.joblib' or not path.is_file():p.error('Select a model in the selected directory.')
if args.output_csv.exists():p.error('Choose a new output path.')
group,k,_=path.relative_to(base.resolve()).parts
full=group in ('Full575','Fraction_575')
cols=(root/'06_Data'/('cols' if full else 'names')).read_text().splitlines()
if group=='Scale_geom':cols=cols[:10]
if group=='Scale_unweighted':cols=cols[:10]+cols[34:]
if group=='Scale_RDF':cols=cols[10:]
frame=pd.read_csv(args.input_csv,float_precision='round_trip')
if not len(frame):p.error('Empty input')
missing=[c for c in cols if c not in frame]
if missing:p.error('Missing descriptors: '+', '.join(missing[:12]))
X=frame[cols].to_numpy(dtype=np.float32 if full else np.float64)
if not np.isfinite(X).all():p.error('Invalid descriptor value.')
# Joblib deserialization requires a trusted archive.
m=joblib.load(path)
v=np.concatenate([np.asarray(m.predict(X[i:i+1024])).reshape(-1) for i in range(0,len(X),1024)])
out=frame[['FrameworkName']].copy() if 'FrameworkName' in frame else pd.DataFrame({'row':np.arange(len(frame))})
if k in ['S','U','Kc','Kw']:
 out['log10_'+k]=v
 with np.errstate(over='raise'):v=10.**v
if not np.isfinite(v).all():raise ArithmeticError('Nonfinite prediction')
out[k]=v
out.to_csv(args.output_csv,index=False)
print('Predicted',k,'for',len(frame),'records.')
