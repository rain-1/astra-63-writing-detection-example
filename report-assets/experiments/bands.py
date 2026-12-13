"""New figure for the report, showing the five saved audio measurements."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
sig=np.load('audio.npy')
f,axes=plt.subplots(5,1,figsize=(11,5.75),dpi=150,sharex=True)
f.subplots_adjust(left=.16,right=.967,top=.795,bottom=.115,hspace=.17)
col='#282334'; muted='#625e6b'; bg='#fffcf6'
f.set_facecolor(bg)
f.text(.04,.91,'Which frequencies follow the pen?',color=col,size=18,weight='bold')
f.text(.04,.854,'Each row uses its own scale. The shaded interval includes the return across the page.',color=muted,size=11.3)
t=np.arange(len(sig))/30
for i,(ax,lab) in enumerate(zip(axes,['0–500 Hz','0.5–2.5 kHz','2.5–5 kHz','5–9.5 kHz','9.5–15.5 kHz'])):
    high=i==3
    c='#046e68' if high else '#736082'
    ax.set_facecolor(bg)
    ax.set_ylim(0,1.05)
    ax.set_xlim(3,19.5)
    ax.axvspan(10.2,11.1,color='#eae4da',alpha=.85)
    y=sig[:,i]**.6
    y=y/y[(t>3)&(t<19.5)].max()
    ax.fill_between(t,0,y,color=c,alpha=.32 if high else .16)
    ax.plot(t,y,c=c,lw=1.75 if high else 1.15)
    ax.set_yticks([])
    ax.set_xticks(range(3,20))
    ax.tick_params(axis='x',length=0,pad=9,labelsize=9,colors=muted)
    ax.grid(axis='x',color='#d5cfd5',alpha=.65,lw=.5)
    ax.spines[:].set_visible(False)
    ax.text(-.02,.43,lab,ha='right',va='center',color=c,fontsize=11,transform=ax.transAxes,weight='bold' if high else 'normal')
f.text(.57,.025,'Seconds into the recording',ha='center',color=muted,fontsize=10.5)
plt.savefig('bands.png')
