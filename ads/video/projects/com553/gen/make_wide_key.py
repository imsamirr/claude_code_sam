"""Wide office keyframe (K_office): the original wide frame (71.6 s) with the man replaced by the woman of K_woman_a.
Woman = isnet matte of K_woman_a, warped into the wide framing (registration: base->K 1.007,-1.9,-1.2 ; base->wide 0.909,32.7,58.2).
Where the man's matte is not covered by her: the generated background of K_woman_a (warped), feathered. Everything else: the original."""
import cv2, numpy as np, sys, json
KIN=sys.argv[1] if len(sys.argv)>1 else "gen/keys/K_woman_a.jpg"; KOUT=sys.argv[2] if len(sys.argv)>2 else "gen/keys/K_office.jpg"
REG=json.loads(sys.argv[3]) if len(sys.argv)>3 else [1.007,-1.915,-1.249]   # base(720)->K(720): s, tx, ty
from rembg import remove, new_session
from PIL import Image
ses=new_session("isnet-general-use"); W,H=1440,2560
wide=cv2.resize(cv2.imread("gen/keys/src_wide.jpg"),(W,H),interpolation=cv2.INTER_CUBIC)
k=cv2.imread(KIN); sK=k.shape[1]/720.
Kb=np.diag([sK,sK,1])@np.array([[REG[0],0,REG[1]],[0,REG[0],REG[2]],[0,0,1]])
M=(np.diag([2,2,1])@np.array([[0.909,0,32.716],[0,0.909,58.232],[0,0,1]])@np.linalg.inv(Kb))[:2]
warp=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
mt=lambda im: np.array(remove(Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)),session=ses,only_mask=True,post_process_mask=True)).astype(np.float32)/255
woman=cv2.warpAffine(mt(k),M,(W,H)); man=mt(wide)
# the desk and laptop are not people: keep the original below the desk line
desk_y=int(0.885*H)
woman[desk_y:]=0; man[int(0.70*H):,int(0.60*W):]=0   # laptop
cv2.imwrite("work/mask_woman.png",(woman*255).astype(np.uint8)); cv2.imwrite("work/mask_man.png",(man*255).astype(np.uint8))
inrect=cv2.warpAffine(np.ones(k.shape[:2],np.uint8),M,(W,H)); man[desk_y:]=0; man[int(0.70*H):,int(0.60*W):]=0   # laptop
hole=((man>0.5)&(woman<0.5)&(inrect>0)).astype(np.uint8)
hole=cv2.dilate(hole,np.ones((25,25),np.uint8)).astype(np.float32); hole=cv2.GaussianBlur(hole,(41,41),0)
bg=(warp*hole[...,None]+wide*(1-hole[...,None]))
a=cv2.GaussianBlur(woman,(5,5),0)[...,None]
out=(warp*a+bg*(1-a)).clip(0,255).astype(np.uint8)
# his coat outside her warped rect (the screen edges): inpainted from the wall/bookcase around it
edge=((man>0.4)&(inrect==0)&(woman<0.5)).astype(np.uint8); edge[desk_y:]=0; edge=cv2.dilate(edge,np.ones((15,15),np.uint8))
if edge.any(): out=cv2.inpaint(out,edge*255,9,cv2.INPAINT_TELEA)
# left edge: his sleeve sits outside her rect; widen her own sleeve over it (columns 0..150 <- 70..150, rows where he shows)
rows=np.where((man[:desk_y,:60]>0.4).mean(axis=1)>0.3)[0]
if len(rows):
    y0,y1=rows.min(),rows.max(); band=out[y0:y1,70:150]; out[y0:y1,0:150]=cv2.resize(band,(150,y1-y0),interpolation=cv2.INTER_LINEAR)
    for i in range(20):   # feather the top/bottom of the band
        for yy,src in ((y0-20+i,None),):
            pass
    print("left band rows",y0,y1)
print("edge px",int(edge.sum()))
cv2.imwrite(KOUT,out,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite("work/K_office_small.jpg",cv2.resize(out,(540,960)))
print("hole px",int((hole>0.5).sum()))
