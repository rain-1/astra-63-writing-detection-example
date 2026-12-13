from st2 import *
# correct pin points for switch of stripe base, angle
yycap=470+t/np.sqrt(1+sfix*sfix)+fix*14
yycap[176]=(yycap[175]+yycap[177])/2
yycap[469]=(yycap[468]+yycap[470])/2
yycap[522:540]=np.interp(np.arange(522,540),[522,530,532,535,539],[277,284,290,277,273])
def transform(k,b=1320,c=.15,d=2,L=1080):
 r=sfix[k]
 g=xfix[k]
 cap=yycap[k]
 z=-b*(r-r.mean())+c*(g-g.mean())+d*(cap-cap.mean()) 
 X=-(g+(L+z-470)*r)
 return X,z
letters[0][0]=[(131,138),(148,151)]
letters[0][1]=[(164,176)]
letters[0][3]=[(225,240)]
letters[0][5]=[(282,304)]
letters[1][0]=[(333,366)]
letters[1][3]=[(437,467)]
letters[1][4]=[(483,498)]
letters[1][5]=[(511,523),(532,536)]
def tune(a=1,b=1,c=.12):
 def f(k):
  h=k[0]
  u=np.clip((xfix[k].mean()-140)/440,0,1)
  L=(1150 if h<310 else 1060) + .1*(xfix[k].mean()-370)
  B=(1360-u*310)*a
  D=(2.4-u*1.7)*b
  if h>510:D=0;B=1020
  return transform(k,B,c,D,L)
 return f
if __name__=='__main__':showstroke(letters,[tune(),tune(1,.7,0),tune(.95,.8,.4),tune(1.12,1.2,.34)],'tune',True,False)
