import cv2 as c, numpy as np
c.setNumThreads(2)
cap=c.VideoCapture('in.mp4')
print(cap.get(c.CAP_PROP_FRAME_WIDTH),cap.get(c.CAP_PROP_FRAME_HEIGHT))
out=np.lib.format.open_memmap('frames.npy', mode='w+', dtype=np.uint8,shape=(604,730,1080,3))
for i in range(len(out)):
 ok,im=cap.read()
 out[i]=im[1190:]
