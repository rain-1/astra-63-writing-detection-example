from rough import *
import cv2 as c
st=np.load("st.npy",mmap_mode='r')
def meanprof(a,b):
 p=st[:,:,a:b].mean(2)
 # purple ink has brighter response in green
 m=p[:,:,1]*0.7+p[:,:,0]*.15+p[:,:,2]*.15
 return m
ps=[meanprof(u-7,u+7) for u in [35,63,94]]
def display(ps,name,scale=1,cap=True):
 a=np.arange(0,500) if cap else np.arange(-300,340)
 stack=[]
 for v in ps:
  z=v[np.arange(len(v))[:,None],np.clip(np.rint(a+380+(t[120:571,None] if cap else 0)),0,719).astype(int)]
  z2=(gf(z,1.5,axis=1)-gf(z,10,axis=1))
  z2=z2/(gf(abs(z2),10,axis=1)+2)
  stack.append(np.uint8(np.clip(120+80*z2.T,0,255)))
 im=c.resize(np.vstack(stack),None,fx=scale,fy=1)
 c.imwrite(name+'.png',im)
if __name__=='__main__':
 display(ps,'pr',3)
 display(ps,'pr2',3,False)
