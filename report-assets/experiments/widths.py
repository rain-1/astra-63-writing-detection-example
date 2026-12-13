from prof import *
# estimate peak of supporting stripe on left/right. compute normal width vs height curve
def stripes(v):
 p=v.astype('float32')
 y=np.arange(len(p))
 a=np.arange(-79,80)
 g=p[:,:,1]*.8+p[:,:,0]*.15+p[:,:,2]*.05
 blur=c.GaussianBlur(g,(5,9),1,1.5)
 l=np.maximum(blur[:,0:-16],blur[:,16:])
 peak=blur[:,8:-8]-l
 out=[]
 for lo,hi in [(-40,-14),(-5,5),(14,40)]:
  kk=peak[:,lo+71:hi+71].argmax(1)+lo+79
  d=a[None,:]-a[kk,None]
  lf=blur[y,kk-7];rf=blur[y,kk+7]
  w=np.maximum(0,(g-(lf[:,None]+rf[:,None])*.5))*(np.abs(d)<6)
  mid=(w@a)/(w.sum(1)+1e-6)
  signal=peak[y,kk-8]
  out.append((mid,signal))
 return np.array(out)
def fit(v,i):
 z,sz=v[1]
 u=np.arange(len(z))-380-t[i]
 ok=(u>16)&(u<440)&(sz>20)
 out=[]
 for j in [0,2]:
  f,sf=v[j]
  sc=(ok&(sf>12)&(np.abs(f-z)>15))
  off=abs(f-z)
  d=off[sc]
  ls=np.array([0,0,0])
  if len(d)>10:
   med=np.median(d)
   keep=sc&(np.abs(off-med)<4)
   for tol in [2,1.4,1]:
    if keep.sum()<5:break
    p=np.polyfit(u[keep]-200,off[keep],1)
    ls=np.array([p[1],p[0]*400,keep.sum()])
    keep=sc&(np.abs(off-np.polyval(p,u-200))<tol)
  out.append(ls)
 return np.array(out)
if __name__=='__main__':
 vs=np.stack([stripes(v) for v in st])
 np.save('peaks.npy',vs)
 fitv=np.zeros((len(t),2,3))
 for i,v in enumerate(vs,120):fitv[i]=fit(v,i)
 np.save('widths.npy',fitv)
 f,axes=plt.subplots(5,1,figsize=(22,9),sharex=True,layout='constrained')
 for j,p in enumerate(["tab:red","tab:blue"]):
  for a,b in zip(axes,fitv[:,j].T):a.scatter(ti,b,s=4,c=p)
 axes[0].set_ylim(12,35);axes[1].set_ylim(-4,4);axes[2].set_ylim(1,440)
 axes[3].plot(-get(850)[1])
 axes[3].set_ylim(958,1180)
 axes[4].plot(s);axes[4].set_ylim(.3,.8)
 for a in axes:
  a.set_xlim(120,570)
  a.grid(alpha=.5)
  a.set_xticks(np.arange(120,571,10))
 plt.savefig('widths.png')
