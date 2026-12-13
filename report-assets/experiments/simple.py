from rough import *
sfix=s.copy()
xfix=x.copy()-fix*30*np.sqrt(1+s**2)
sfix[176]=.549
def XY(L=1070,scale=600,r=12,aa=0):
 ref=gf(sfix,r)
 Z=-scale*(sfix-ref)+aa*(xfix-gf(xfix,r))
 X=-(xfix+(L+Z-470)*sfix)
 return X,Z
if __name__=='__main__':view([XY(1030,500),XY(1060,900,18),XY(950,700,12,0.42)],[(130,308),(332,564)],'sim',1.)
