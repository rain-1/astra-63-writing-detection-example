from prof import *
def align(i,w=55,offset=0):
 v=st[i-120].astype('float32')
 idx=round(t[i])+380
 return v[idx:idx+430,79-w+offset:79+w+offset]
def enhance(v):
 v0=v[:,:]
 v1=gf(v0,1,axis=0)
 d=v1-gf(v0,10,axis=0)
 return np.uint8((127+d*9).clip(0,255))
idx=[129,133,138,145,149,156,166,190,193,203,222,230,265,292,342,350,398,434,462,490,506,529,545,560]
a=np.vstack([np.hstack([enhance(align(i)) for i in idx[k:k+12]]) for k in [0,12]])
c.imwrite("en.png",a)
