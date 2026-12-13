from base import *
def approx(im):
 b,g,r=c.split(im[140::3,::3,:].astype(np.float32))
 mask=(b>g*1.09+6)&(r>g*1.25)&(b>r*.51)&(b>35)
 y,x=np.nonzero(mask)
 x,y=x*3,y*3+140
 slopes=np.arange(.18,.98,.03)
 hists=np.stack([np.bincount(((x-(y-470)*s+540)/8).astype(int),minlength=220) for s in slopes])
 s,offset=np.unravel_index(c.blur(hists.astype('float32'),(6,1)).argmax(),hists.shape)
 x0=offset*8-540;s=slopes[s]
 for d in [60,42]:
  m=np.abs(x-x0-(y-470)*s)<d
  s,x0=np.polyfit(y[m]-470,x[m],1)
 return x0,s
def rotate(im,x,s,ys=np.arange(-380,310),xs=np.arange(-70,71),y0=470):
 a=1/np.sqrt(1+s*s)
 return c.remap(im,(x+(s*ys[:,None]+xs)*a).astype('float32'),(y0+(ys[:,None]-s*xs)*a).astype('float32'),c.INTER_LINEAR)
def stripe(im,x,s):
 for i in range(2):
  ys=np.arange(-300,281,2)
  xs=np.arange(-60,61)
  v=rotate(im,x,s,ys=ys,xs=xs)
  b,g,r=c.split(v.astype('float32'))
  dark=(g+b*.2)*.83
  stripe=c.GaussianBlur(dark,(5,9),1.3)
  score=stripe[:,12:-12]-np.maximum(stripe[:,:-24],stripe[:,24:])
  ok=(b-g>2)&(r-g>18)
  sub=ok[:,12:-12]|ok[:,:-24]|ok[:,24:]
  score*=sub
  score*=np.exp(-.5*(xs[None,12:-12]/(21 if i==0 else 12))**2)
  h=np.argmax(score,axis=1)
  j=np.arange(len(ys))
  w=score[j,h]
  a,b1,d=score[j,np.maximum(h-1,0)],score[j,h],score[j,np.minimum(h+1,score.shape[1]-1)]
  xx=(h+12-60)+.5*(d-a)/np.maximum(2*b1-a-d,1e-6)
  slopes=np.arange(-.15,.15,.005)
  hist=np.stack([np.bincount(np.rint((xx-ys*ds+100)/2).astype(int),weights=w.clip(0),minlength=105) for ds in slopes])
  ind,t=np.unravel_index(c.blur(hist.astype('float32'),(3,1)).argmax(),hist.shape)
  delta=slopes[ind];o=t*2-100
  for tol in [6,4,2.5]:
   keep=(abs(xx-o-ys*delta)<tol)&(w>20)
   delta,o=np.polyfit(ys[keep],xx[keep],1,w=w[keep]**.4)
  s2=(s+delta)/(1-s*delta)
  x+=o*(1+s*s2)/np.sqrt(1+s*s)
  s=s2
 return x,s,keep.sum()
if __name__=='__main__':
 samples=[]
 rows=np.zeros((len(ims),5))
 for i in range(75,576):
  im=ims[i]
  x0,s0=approx(im)
  try:x,s,n=stripe(im,x0,s0)
  except:continue
  if i in [90,107,130,144,159,168,192,215,230,244,256,271,285,310,327,355,366,385,409,430,450,470,486,496,507,520,535,555,563,568]:
   samples.append(rotate(im,x,s,xs=np.arange(-56,56)))
  rows[i]=[x0,s0,x,s,n]
  if n<90:print(i,rows[i].round(3))
 c.imwrite('stripes.png',np.vstack([np.hstack(samples[j:j+10]) for j in range(0,len(samples),10)]))
 np.save('str.npy',rows)
