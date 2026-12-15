"""K_green: the woman of K_office on flat chroma green (isnet matte), for the PiP lip-sync clips."""
import cv2, numpy as np, sys
KIN=sys.argv[1] if len(sys.argv)>1 else "gen/keys/K_office.jpg"; KOUT=sys.argv[2] if len(sys.argv)>2 else "gen/keys/K_green.jpg"
from rembg import remove, new_session
from PIL import Image
k=cv2.imread(KIN); ses=new_session("isnet-general-use")
a=np.array(remove(Image.fromarray(cv2.cvtColor(k,cv2.COLOR_BGR2RGB)),session=ses,only_mask=True,post_process_mask=True)).astype(np.float32)/255
n,lab,st,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8)); keep=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.float32)
a*=cv2.dilate(keep,np.ones((9,9),np.uint8)); H_,W_=a.shape; a[int(0.885*H_):]=0; a[int(0.865*H_):,:int(0.28*W_)]=0; a[int(0.865*H_):,int(0.72*W_):]=0; lap=(cv2.cvtColor(k,cv2.COLOR_BGR2HSV)[...,2]<215); lap[:int(0.68*H_)]=False; lap[:,:int(0.86*W_)]=False; a[lap]=0   # desk, laptop
g=np.zeros_like(k); g[:]=(0,177,64)
out=(k*a[...,None]+g*(1-a[...,None])).astype(np.uint8)
cv2.imwrite(KOUT,out,[cv2.IMWRITE_JPEG_QUALITY,95]); cv2.imwrite("work/K_green_small.jpg",cv2.resize(out,(360,640)))
