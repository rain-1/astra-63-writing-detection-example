"""Retrospective comparison of the two candidate o's in the clip."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

slope = np.load('cap.npy')[:,1]
sound = np.load('audio.npy')[:,3]
fig, axes = plt.subplots(2, 1, figsize=(9.6,4.85), dpi=155, sharex=True)
fig.subplots_adjust(top=.73, bottom=.16, left=.16, right=.94, hspace=.19)
fig.patch.set_facecolor('#fffcf6')
fig.text(.048,.897,'Two loops, five seconds apart',size=17,weight='bold',color='#252137')
fig.text(.048,.823,'Both start with a rise in barrel angle. Listen for the second scratch as the angle falls back.',size=10.5,color='#535165')
for ax in axes:
    ax.set_facecolor('#fffcf6')
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',lw=.75,color='#e2dfdc')
    ax.tick_params(length=0,labelsize=9,colors='#535165',pad=6)
    ax.set_xlim(-2,102)
for a,b,color,desc in [(260,271,'#762e79','First line     8.67–9.03 s'),(413,426,'#087d73','Second line     13.77–14.20 s')]:
    i=np.arange(a,b+1)
    angle=np.degrees(np.arctan(slope[i]))
    x=np.linspace(0,100,len(i))
    for ax,y in zip(axes,[angle-angle[0],sound[i]]):
        ax.plot(x,y,'o-',ms=4,lw=2.05,color=color,label=desc)
axes[0].yaxis.set_major_formatter(FuncFormatter(lambda v,_: f'{v:g}°'))
axes[0].set_yticks([0,1,2,3,4])
axes[0].set_ylabel('Change\nin angle',rotation=0,ha='right',va='center',labelpad=9,fontsize=10,color='#252137')
axes[1].set_ylabel('Scratch level\n(relative)',rotation=0,ha='right',va='center',labelpad=9,fontsize=10,color='#252137')
axes[1].set_yticks([0,1,2])
axes[1].set_xticks([0,25,50,75,100],['Start','25%','50%','75%','End'])
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False,fontsize=10,labelcolor='linecolor',borderaxespad=.85)
fig.savefig('two-loops.png')
