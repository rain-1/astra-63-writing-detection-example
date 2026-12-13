from rough import *
X,Y=get(870)
def show(l,h,X=X,Y=Y):
 a=(ti/30*100).round()
 print("frame time    x   y    dx  dy    ang   xcap  ycap  d    audio  0  1   2   3  4")
 for i in range(l,h+1):
  print(f'{i:3} {i/30:6.2f} {round(X[i]):4} {round(Y[i]):5} {X[i]-X[i-1]:4.0f} {Y[i]-Y[i-1]:4.0f} {np.rad2deg(np.arctan(s[i])):5.1f} {xc[i]:5.0f} {yc[i]:4.0f} {t[i]:5.1f}    ',*(f'{j:4.1f}' for j in e[:,i]),'|'+'#'*int(min(50,e[3,i]*10)))
if __name__=='__main__':
 import sys
 show(int(sys.argv[1]),int(sys.argv[2]))
