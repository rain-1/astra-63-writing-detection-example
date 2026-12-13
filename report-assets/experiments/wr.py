from prof import *
vs=np.load('peaks.npy')
exec(open('widths.py').read().split('if __name__')[0])
fi=np.zeros((len(t),2,3))
for i,v in enumerate(vs,120):
 fi[i]=fit(v,i)
for i in [*range(512,537),*range(544,570)]:
 print(i,*['%.2f'%v for v in fi[i,1]],int(s[i]*1e3),int(x[i]),'#'*int(e[3,i]*5))
