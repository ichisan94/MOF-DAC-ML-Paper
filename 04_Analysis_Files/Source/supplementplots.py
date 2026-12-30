from plots import *
f,a=fig(2,3,10,6)
for i,k in enumerate(keys):
 ax=a[i];v=read('contrast');v=v[v.key==k]
 for j,ch in enumerate(['Pol','EN','Mass','VdW']):
  t=v[v.feature.str.startswith(ch+'_')];ax.plot(range(6),t.difference,'o-',label=ch,c=[teal,blue,gold,red][j],ms=4)
 ax.axhline(0,color='gray',lw=.6);ax.set_xticks(range(6),[2,3,4,5,7,10]);panel(ax,i,short[i]);ax.set_xlabel('Band start (Å)')
a[1].legend(frameon=False,ncol=2,fontsize=8);f.supylabel('Upper minus lower quartile mean',fontsize=10);save(f,'contrasts')
for i,k in enumerate(keys):
 imp=read('imp'+str(i)).iloc[:40].nlargest(5,'loss');f,a=fig(2,3,10,5.6)
 for j,c in enumerate(imp.feature):
  v=x[:,list(names).index(c)];ax=a[j];lo,hi=np.quantile(v,[0,.995])
  ax.hexbin(v,y[i],gridsize=46,extent=(lo,hi,min(y[i]),max(y[i])),mincnt=1,bins='log',cmap='viridis')
  q=pd.DataFrame({'v':v,'y':y[i]}).groupby(pd.qcut(v,15,duplicates='drop'),observed=True).median()
  ax.plot(q.v,q.y,color=red,lw=1.5,marker='.',ms=5);ax.set_xlim(lo,hi);panel(ax,j,c);ax.xaxis.set_major_locator(MaxNLocator(4))
 ax=a[-1];ax.barh(imp.feature[::-1],imp.loss[::-1],color=teal);panel(ax,5,'Permutation loss');ax.set_xlabel('Decrease in R²');f.supylabel(titles[i],fontsize=11);save(f,'drivers_'+k)
