import cv2 as c, numpy as np
c.setNumThreads(2)
ims=np.load('frames.npy',mmap_mode='r')
