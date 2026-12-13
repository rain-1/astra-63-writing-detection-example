from rough import *
from fit1 import *
strips=[]
for i in range(120,571):
 vs=rotate(ims[i],x[i],s[i],np.arange(-380,340),np.arange(-79,80) - fix[i]*30)
 strips.append(vs)
st=np.stack(strips)
np.save("st.npy",st)
t1=np.hstack([st[i] for i in [10,16,30,48,80,118,146,195,267,346,429]])
c.imwrite("strip.png",t1)
def showst(st):
 a=np.stack([st[:,:,k:k+16,1].mean(2) for k in [57,88,119]])
 b=a.transpose(0,2,1).reshape(-1,len(st))
 return b
a=showst(st)
a=np.uint8(np.clip((a-32)*4+50,0,255))
c.imwrite("strprof.png",c.resize(a,None,fx=3,fy=1))
