from rough import *
vv=np.load("widths.npy")
def calc(i):
 u=xc[i]-540;v=yc[i]+230;
 h=vv[i,1,1]/(vv[i,1,0]+1e-8)/400
 h=h/(1-200*h)
 a=np.arctan(s[i])
 A=np.sin(a);B=np.cos(a)
 norm=np.sqrt((A-h*u)**2+(B-h*v)**2+(h*1400)**2)
 H=222;L=150
 length=(v-.09*u+450)/(H/L*norm-(B-.09*A))
 X=-(u+A*length);Y=-(v+B*length)
 return np.stack([h, norm,length,X,Y])
if __name__=='__main__':
 for i in [*range(218,244),*range(259,273),*range(280,304),*range(401,470)]:
  k,nm,l,xx,yy=calc(i)
  print(i,'%5.2f  %6.3f  %4.2f %6.3f  %5.0f   %4.0f %4.0f   '%(vv[i,1,0],vv[i,1,1],k*1e4,nm,l,xx,yy),'#'*int(e[3,i]*10))
