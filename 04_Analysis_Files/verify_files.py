from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
entries=(root/'04_Analysis_Files/SHA256SUMS.txt').read_text().splitlines()
bad=[]
for line in entries:
 digest,fn=line.split('  ',1)
 path=root/fn
 if not path.is_file():bad.append(fn);continue
 with path.open('rb') as f:
  if hashlib.file_digest(f,'sha256').hexdigest()!=digest:bad.append(fn)
print('Files checked',len(entries),'Failures',len(bad))
if bad:raise SystemExit('\n'.join(bad))
