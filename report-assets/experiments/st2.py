from strokes import *
letters[0][0]=[(131,138),(148,152)]
letters[0][1]=[(164,177)]
letters[0][2]=[(191,213)]
letters[0][3]=[(225,242)]
letters[0][4]=[(260,271)]
letters[0][5]=[(282,305)]
letters[1][0]=[(333,366)]
letters[1][1]=[(384,399)]
letters[1][4]=[(482,499)]
letters[1][5]=[(511,523),(532,536)]
def alfn(L=1050,b=1150,c=.15,d=1.6):
 def fn(k):
  r=sfix[k]
  g=xfix[k]
  yc0=(470+t[k]/np.sqrt(1+r**2)+fix[k]*14)
  yc0[k==176]=355
  yc0[k==469]=277
  yc0=np.where((k>522)&(k<540),266,yc0)
  if k[0]>=548:yc0=(r-r.mean())*140
  z=-b*(r-r.mean())+c*(g-g.mean())+d*(yc0-yc0.mean()) 
  X=-(g+(L+z-470)*r)
  return X,z
 return fn
if __name__=='__main__':showstroke(letters,[alfn(1080,1050,0,2),alfn(1090,1500,.2,3),alfn(1150,1200,.4,1.4),alfn(1100,1350,-.25,2)],'st2',True,False)
