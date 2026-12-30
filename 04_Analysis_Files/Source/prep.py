import pandas as pd,numpy as np,glob
for i,d in enumerate(pd.read_csv('sorbaMOF_descriptor_data_v1.0.csv',chunksize=10000)):
 if not i:
  X=np.lib.format.open_memmap('X.npy','w+',dtype='float32',shape=(240435,575));open('cols','w').write('\n'.join(d.columns[9:]))
 X[d.index]=d.iloc[:,9:];d.iloc[:,:9].to_csv('targets.csv',index=False,header=i==0,mode='a' if i else 'w')
print(np.isfinite(X).all())
