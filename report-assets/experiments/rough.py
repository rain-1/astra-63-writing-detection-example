import numpy as np, matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d as gf,median_filter
x,s,n,t,sc,xc,yc,x0,s0,ix=np.load("cap.npy").T
e=np.load("audio.npy").T
ti=np.arange(len(s))
fix=((ti>=244)&(ti<=258))|((ti>=274)&(ti<=277))|((ti>=304)&(ti<=316))|((ti>=471)&(ti<=479))|((ti>=495)&(ti<=507))|(ti>=514)
for i in (176,469):t[i]=(t[i-1]+t[i+1])/2
def get(L=780):
 ang=np.arctan(s)
 X=x+(t+L)*np.sin(ang)+np.where(fix,-30,0)/np.cos(ang)
 Y=470+(t+L)*np.cos(ang)
 return -X,-Y
def view(trajs,region=[(124,308),(329,563)],v='rough',ratio=1.45):
 f,axes=plt.subplots(len(trajs)*len(region),1,figsize=(18,len(trajs)*len(region)*2.9),layout="constrained",squeeze=False)
 for k,(X,Y) in enumerate(trajs):
  for j,(l,h) in enumerate(region):
   ax=axes[len(region)*k+j,0]
   for i in range(l,h):
    c1='teal' if e[3][i]<.38 else 'k'
    ax.plot(X[i:i+2],Y[i:i+2],color=c1,alpha=.35 if c1=='teal' else .85,linewidth=2 if c1=='k' else 1)
    ax.scatter(X[i],Y[i],s=7,c='tab:red',zorder=10)
    if i%5==0:ax.text(X[i],Y[i]-2,str(i),fontsize=7,color='tab:blue')
   ax.set_aspect(ratio)
   ax.grid(alpha=.2)
 plt.savefig(v+'.png')
if __name__=='__main__':view([get(800),get(650),get(950)])
