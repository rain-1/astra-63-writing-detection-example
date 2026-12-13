from fit1 import *
from scipy.ndimage import gaussian_filter1d as gf
rows=np.load('str.npy')
result=np.zeros((len(rows),10))
img=[]
for i in range(85,573):
 x0,s0,x,s,n=rows[i]
 v=rotate(ims[i],x,s,np.arange(-430,310),np.arange(-42,43))
 b,g,r=c.split(v.astype('float32'))
 # cap base transition black to red
 line=r[:,31:54].mean(1)*.45+b[:,31:54].mean(1)*.4+g[:,31:54].mean(1)*.15
 score=gf(line,2,order=1)[:330]
 score*=np.clip((65-gf(line,4)[np.arange(len(score))-12])/28,0,1)*np.clip((gf(r[:,31:54].mean(1)-g[:,31:54].mean(1),4)[np.arange(len(score))+15]-20)/28,0,1)
 score[:35]=0
 ix=score.argmax()
 d=np.arange(max(1,ix-5),min(330,ix+6))
 k=(d @ score[d].clip(0))/(score[d].clip(0).sum()+1e-8)
 t=k-430
 a=1/np.sqrt(1+s*s)
 xc=x+s*a*t
 yc=470+a*t
 result[i]=[x,s,n,t,score[ix],xc,yc,x0,s0,ix]
 img.append(v[:,39:46].mean(1))
np.save('cap.npy',result)
c.imwrite('time.png',c.resize(np.array(img,np.uint8).transpose(1,0,2),None,fx=3,fy=1))
from scipy.io.wavfile import read
fs,sig=read('a.wav')
sig=sig.astype(float)
from scipy.signal import stft
f,t,S=stft(sig,fs,nperseg=768,noverlap=672)
amp=np.abs(S)
e=np.stack([np.mean(amp[(f>lo)&(f<hi)]**1.4,0)**(1/1.4) for lo,hi in [(0,500),(500,2500),(2500,5000),(5000,9500),(9500,15500)]],axis=1)
e=gf(e,4,axis=0)
e=np.stack([np.interp(np.arange(len(rows))/30+0.015,t,ee) for ee in e.T],axis=1)
np.save('audio.npy',e)
