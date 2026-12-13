from base import *
import scipy.signal as ss
import scipy.ndimage as nd
im=c.imread("f07.png")
gray=c.cvtColor(im,c.COLOR_BGR2GRAY).astype(float)
h=nd.gaussian_filter(gray,[.8,6])-nd.gaussian_filter(gray,[4,8])
c.imwrite("page.png",np.uint8(np.clip(160+30*h,0,255)))
for x0 in np.arange(200,960,100):
 v=h[:,x0]
 print(x0,ss.find_peaks(-v,distance=19,prominence=.6)[0])
