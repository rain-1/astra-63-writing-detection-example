import numpy as np, matplotlib.pyplot as plt
rows=np.load("cap.npy")
x,s,n,t,sc,xc,yc,x0,s0,ix=rows.T
e=np.load("audio.npy").T
f,ax=plt.subplots(6,1,figsize=(22,11),sharex=True,layout='constrained')
for a,b in zip(ax,[x-x0,s,t,sc,xc,yc]):
 a.plot(b,'.-',ms=3)
 a.grid()
 a.set_xlim(90,573)
 a.set_xticks(np.arange(90,574,10))
for a in (ax[1],ax[3],ax[5]):
 a.twinx().plot((e[3]**.6),color='tab:orange',alpha=.8)
ax[0].set_ylim(-45,45)
ax[1].set_ylim(.25,.8)
ax[2].set_ylim(-450,-90)
ax[4].set_ylim(-160,620)
ax[5].set_ylim(0,390)
plt.savefig('plot.png')
