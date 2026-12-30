from pathlib import Path
import duckdb,hashlib
assert duckdb.__version__=='1.4.3', 'Install duckdb==1.4.3'
out=Path('sorbaMOF_descriptor_data_v1.0.csv')
tmp=Path('sorbaMOF.partial.csv')
if out.exists() or tmp.exists():raise FileExistsError('Use a fresh directory')
print(duckdb.connect().execute(Path('convert.sql').read_text()).fetchall())
with tmp.open('rb') as h:code=hashlib.file_digest(h,'md5').hexdigest()
print(tmp.stat().st_size,code)
if code!='f18672fb67e3fec95575e9ff62e52baf' or tmp.stat().st_size!=1567022878:
 raise ValueError('Export differs from the analysis input. Check source version and CSV formatting before proceeding.')
tmp.rename(out)
