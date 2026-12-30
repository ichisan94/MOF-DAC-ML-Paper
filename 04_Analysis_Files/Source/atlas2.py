from plots import *
with PdfPages('audit/Expanded_parity.pdf') as pdf:
 for j,label in [('21','CatBoost'),('17','XGBoost'),('18','DART'),('MLP','Multilayer perceptron'),('c','LightGBM')]:
  f,a=fig(2,3,11,7)
  for i,k in enumerate(keys):
   path='audit/'+j+'_'+k+'.npy' if j!='c' else 'scan/'+k+'_compact.npy'
   parity(a[i],i,np.load(path))
   a[i].set_xlabel('Reference');a[i].set_ylabel('Prediction')
  f.suptitle(label+'   /   192,348 training records   /   48,087 development records',fontsize=15,color=blue)
  pdf.savefig(f,dpi=200);plt.close(f)
