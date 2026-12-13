from simple import *
letters=[[(131,139),(148,152)],[(164,177)],[(190,214)],[(224,243)],[(259,272)],[(282,305)]], [[(332,349),(353,367)],[(383,400)],[(413,426)],[(437,469)],[(482,499)],[(511,524),(532,536)],[(548,572)]]
def showstroke(letters,func,name='strokes',relative=True,ann=True):
 f,axes=plt.subplots(len(func),2,figsize=(17,2.7*len(func)),layout="constrained")
 for a,(line,method) in zip(axes.ravel(),((l,m) for m in func for l in letters)):
  xbase=0
  for j,letter in enumerate(line):
   strokes=[]
   for p,(l,h) in enumerate(letter):
    k=np.arange(l,h+1)
    xs,ys=method(k)
    strokes.append((k,xs,ys))
   xx=np.concatenate([x[1] for x in strokes]);yy=np.concatenate([x[2] for x in strokes])
   if relative:dx=xbase-xx.min()
   else:dx=0
   for k,xs,ys in strokes:
    xpos=xs+dx
    a.plot(xpos,ys,color='k',lw=2.2)
    a.scatter(xpos[0],ys[0],s=12,color='red',zorder=9)
    if ann:
     for ii,xi,yi in zip(k,xpos,ys):
      if ii%3==0:a.text(xi,yi,str(ii),fontsize=7,color='tab:blue')
   xbase=xx.max()+dx+25
  a.set_aspect(1);a.grid(alpha=.15)
 plt.savefig(name+'.png')
def stf(L=1000,b=730,c=0,d=0,alpha=0):
 def fn(k):
  r=sfix[k]
  g=xfix[k]
  yc0=(470+t[k]/np.sqrt(1+r**2))
  z=-b*(r-r.mean())+c*(g-g.mean())+d*(yc0-yc0.mean()) 
  X=-(g+(L+z-470)*r)+alpha*z
  return X,z
 return fn
if __name__=='__main__':showstroke(letters,[stf(970,620),stf(1090,860),stf(1070,730,.2,-.3),stf(1100,840,0,0,.28)])
