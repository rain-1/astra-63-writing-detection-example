from base import *
c.imwrite('last.jpg',np.vstack([np.hstack([ims[i,0:730:2,0:700:2] for i in range(j,j+5)]) for j in [545,550,555,560,565,570]]))
