"""Build a standalone working directory without modifying distributed results."""
from pathlib import Path
import argparse,shutil,os
here=Path(__file__).resolve().parent
root=here.parent
parser=argparse.ArgumentParser()
parser.add_argument("mode",choices=["replay","refit","rebuild"])
parser.add_argument("destination",type=Path)
args=parser.parse_args()
work=args.destination.resolve()
if work.exists():parser.error("Select a new destination.")
if args.mode!='replay' and not (root/'06_Data/X.npy').is_file():
 parser.error('Extract sorbaMOF_Full_Descriptors.zip into the package root first.')
shutil.copytree(here/'Source',work)
for sub in ('scan','audit','results','predictions','figures','extension','supplement','nature'):(work/sub).mkdir(exist_ok=True)
def transfer(f,d):
 d.parent.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(f,d)
for f in ['targets.csv','cols','X.npy','names','compact.npy']:
 if args.mode=='replay' and f=='X.npy':continue
 if args.mode=='rebuild' and f in ('compact.npy','names'):continue
 transfer(root/'06_Data'/f,work/f)
if args.mode!='rebuild':
 for folder in ['03_Benchmark','07_Sensitivity']:
  source=root/folder/'Predictions'
  for p in source.glob('*/*'):
   if p.is_file():transfer(p,work/p.relative_to(source))
if args.mode!='rebuild':
 for sub in ['results','audit','supplement','extension']:
  for f in root.glob('0*/'+sub+'/*.csv'):transfer(f,work/sub/f.name)
 for f in (root/'06_Data/Groups').glob('*.npy'):transfer(f,work/'audit'/f.name)
print('Prepared',work)
print('Run the selected commands in this new directory as explained in START_HERE.txt.')
