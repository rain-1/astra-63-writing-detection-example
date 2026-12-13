from prof import *
vs=np.load('peaks.npy')
idx=[131,134,140,146,151,155,168,186,194,200,207,211,226,236,263,269,282,295,335,355,385,415,450,515]
for i in idx:
 p=st[i-120].astype(float)[:,:,1]
 print(i)
 for off in [80,250,365]:
  k=round(t[i])+380+off
  y=p[k-25:k+25].mean(0)
  print(''.join(' .:;xX#%@'[v] for v in ((y[19:140].clip(30,190)-30)/20).astype(int)))
