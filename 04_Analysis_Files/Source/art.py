from plots import *
from matplotlib.patches import FancyBboxPatch
f=plt.figure(figsize=(12,5.5));f.patch.set_facecolor('#f6f8f7')
f.text(.035,.89,'CO₂ uptake and water selectivity share an enriched upper tail',fontsize=18,color=blue,weight='bold')
f.text(.035,.818,'240,435 metal–organic frameworks     /     298 K     /     40 Pa CO₂     /     single-component simulations',fontsize=12,color=teal)
a=f.add_axes([.085,.16,.32,.55]);a.hexbin(y[5],y[4],mincnt=1,bins='log',cmap='viridis',gridsize=80);a.set(xlabel='log₁₀ uptake (mmol g⁻¹)',ylabel='log₁₀ CO₂/H₂O selectivity')
a.axhline(np.log10(15.80248),c=red,ls=':');a.axvline(np.log10(.0346),c=red,ls=':');a.set_title('Weak global association   ρ = 0.036',fontsize=11)
for z,(n,desc,color) in enumerate([('368','shared top 1% frameworks',blue),('140','expected after matching source,\npore aperture and density',teal),('8','frameworks on the uptake–\nselectivity Pareto frontier',red)]):
 y0=.625-z*.206
 f.text(.47,y0,n,color=color,weight='bold',fontsize=28,va='center')
 f.text(.585,y0,desc,fontsize=13,va='center',color=blue)
f.text(.47,.065,'Humidity and transport require separate tests.',fontsize=11,color=red,weight='bold')
save(f,'graphical')
f=plt.figure(figsize=(11,5.25))
for i,(num,lab,body) in enumerate([('01','Check the source','240,435 identifiers\nSix responses • 575 descriptors\nRecalculate Henry ratios'),('02','Build input sets','10 geometric descriptors\n5 radial channels × 6 bands\n575-column sensitivity fit'),('03','Separate identifiers','192,348 training structures\n48,087 development structures\nSame assignments for all tasks'),('04','Compare regressors','23 procedures × 6 responses\nFive folds and final refits\nError and shortlist recovery'),('05','Test transfer','Withhold each collection\nVary training size and inputs\nPermute descriptor groups'),('06','Select candidates','Rank the simulated responses\nTest constraints and weights\nCheck 500 perturbations')]):
 row=i//3;col=i%3;l=.015+col*.33;b=.51-row*.48;f.add_artist(FancyBboxPatch((l,b),.305,.418,transform=f.transFigure,boxstyle='round,pad=.006',edgecolor='#bbced1',facecolor='#f3f8f8'))
 f.text(l+.017,b+.334,num,weight='bold',color=red,fontsize=12);f.text(l+.017,b+.253,lab,weight='bold',color=blue,fontsize=13);f.text(l+.017,b+.045,body,color=blue,fontsize=10.8,linespacing=1.55)
save(f,'workflow')
