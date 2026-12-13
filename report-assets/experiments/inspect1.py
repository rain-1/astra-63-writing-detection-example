from base import *
for i in [98,130,210,275,363,470,500,526,560]:
 im=ims[i]
 b,g,r=c.split(im.astype(np.float32))
 mask=(b>g*1.1+8)&(r>g*1.25)&(b>r*.59)&(b>37)
 y,x=np.nonzero(mask)
 print(i,np.percentile(x,[0,5,50,95,100]),np.percentile(y,[0,5,50,95,100]))
 if i==130:
  print(im[500,480:680:4]);c.imwrite('orig.png',im)
 c.imwrite(f'm{i}.jpg',c.resize(np.where(mask[:,:,None],(255,255,255),im*.4).astype(np.uint8),None,fx=.45,fy=.45))
