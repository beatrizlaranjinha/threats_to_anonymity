import csv,matplotlib.pyplot as plt
rows=list(csv.DictReader(open('results/capture_padding_evaluation.csv')))
fig,axes=plt.subplots(3,3,figsize=(7,4.7),sharex=True,sharey='row')
for i,d in enumerate(['docker','shadow','tornet']):
 for j,m in enumerate(['Pearson','Cross-Correlation','DTW']):
  ax=axes[i,j]
  b=[r for r in rows if r['dataset']==d and r['method']==m]
  for st,c,mark in zip(['random','adaptive','constant-rate'],['#ccd5ae','#d4a373','#8c6a52'],['o','^','s']):
   if j<2 and st=='constant-rate':
    ax.text(.95,.83,'Fixed rate: undefined',ha='right',transform=ax.transAxes,fontsize=6.8,color='#8c6a52',bbox=dict(facecolor='#fefae0',edgecolor='none',pad=1.3))
    continue
   a=sorted((float(r['overhead_percent']),100*float(r['top1_accuracy'])) for r in b if r['strategy']==st)
   ax.plot(*zip(*a),color=c,marker=mark,lw=1.35,ms=3.4,mec="#8c6a52",mew=.45,label=st.capitalize())
  ax.axhline(10 if not i else 5,color='#8c6a52',lw=.7,ls='--',label='Chance')
  ax.scatter([0],[100*float(b[0]['top1_accuracy'])],marker='D',color='#383838',s=14,label='Unpadded',zorder=6)
  ax.set_xscale('symlog',linthresh=10)
  ax.set_xticks([0,10,50,200,700],labels=['0','10','50','200','700'])
  ax.tick_params(labelsize=7,length=2)
  ax.spines[['top','right']].set_visible(False)
  ax.set_ylim((-6,108) if i==0 else (-3,47))
  ax.grid(axis='y',alpha=.2)
  if i==0:ax.set_title(m,fontsize=9)
  if j==0:ax.set_ylabel(['Docker','Shadow','tornettools'][i],fontsize=8)
fig.legend(*axes[0,2].get_legend_handles_labels(),loc='lower center',ncol=5,fontsize=7.6,frameon=False)
fig.text(.53,.087,'Extra packets (%)   ·   linear up to 10%, logarithmic above',ha='center',fontsize=8)
fig.text(.014,.54,'Top-1 accuracy (%)',rotation=90,ha='center',va='center',fontsize=8)
fig.subplots_adjust(left=.112,right=.98,bottom=.18,top=.94,hspace=.22,wspace=.12)
fig.savefig('report/figures/captured_padding.pdf')
