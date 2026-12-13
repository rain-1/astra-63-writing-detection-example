from strokes import *
for ln in letters:
 for let in ln:
  for l,h in let:
   for i in range(l-2,h+2):
    dx=-(xfix[i]+(1070-470)*sfix[i])
    print('%3d %5.0f %5.0f %4.0f %4.0f %4.0f %4.0f  '%(i,dx,-(xfix[i]+(940-470)*sfix[i]),sfix[i]*1000,xc[i],yc[i],t[i]),'#'*int(e[3,i]*8))
   print()
