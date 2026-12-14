"""Per PiP group: search the woman's extra scale k (about her face) and shift dx,dy (output px) that cover the man's PiP silhouette.
Man masks from isnet on a crop around his projected base silhouette, 3 frames per shot. -> edit/pip_fit.json"""
import sys; sys.path.insert(0,"edit")
from comp_lib import *
from rembg import remove, new_session
from PIL import Image
PP=json.load(open("edit/pip_place.json")); ses=new_session("isnet-general-use"); bm=cv2.imread("work/base_man_mask.png",0)
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(1072,1920),0.6)
GROUPS={"g82":(1105,1253),"g51":(1253,1651),"g74":(1685,2058),"g80":(2095,2306)}
def man_mask(orig,s,tx,ty):
    reg=cv2.warpAffine(bm,np.float32([[s,0,tx],[0,s,ty]]),(720,1280)); ys,xs=np.where(reg>0)
    x0,y0,x1=max(0,xs.min()-40),max(0,ys.min()-40),min(720,xs.max()+40)
    mm=np.array(remove(Image.fromarray(cv2.cvtColor(orig[y0:,x0:x1],cv2.COLOR_BGR2RGB)),session=ses,only_mask=True,post_process_mask=True))
    man=np.zeros((1280,720),np.uint8); man[y0:,x0:x1]=mm; man=(man>128)&(cv2.dilate(reg,np.ones((31,31),np.uint8))>0)
    return cv2.resize(man.astype(np.uint8),(OW,OH))>0
out={}
for g,(ga,gb) in GROUPS.items():
    shots=[p for p in PP if ga<=p[0]<gb]; samples=[]
    for p in shots:
        for f in [p[0]+4,(p[0]+p[1])//2,p[1]-4]:
            t=f/FPS; s,tx,ty=p[2:5]; clip=[n for n,v in SEG.items() if n.startswith("P") and v[0]<=t<v[1]][0]
            orig=read_frame("src/original.mp4",t,720,1280); cf=read_frame(f"gen/avatar/{clip}.mp4",t-SEG[clip][2],1072,1920)
            _,al=key_green(cf); _,fc=d.detect(cf); fx,fy,fw,fh=fc[0][:4]
            A=clip_to_out(clip,s,tx,ty); cc=A@np.array([fx+fw/2,fy+fh/2,1])
            samples.append((man_mask(orig,s,tx,ty),al,A,cc))
    best=None
    for k in np.arange(1.0,1.25,0.02):
        for dx in range(-10,41,6):
            for dy in range(-90,1,6):
                tot=0
                for man,al,A,cc in samples:
                    S=np.array([[k,0,cc[0]*(1-k)+dx],[0,k,cc[1]*(1-k)+dy],[0,0,1]]); A2=(S@np.vstack([A,[0,0,1]]))[:2]
                    sm=cv2.resize(man.astype(np.uint8),(270,480))>0
                    A3=A2.copy(); A3[:,:]*=0.25
                    alw=cv2.warpAffine(al,A3,(270,480)); tot+=int((sm&(alw<0.5)).sum())
                score=tot/len(samples)+40*(k-1)*100
                if best is None or score<best[0]: best=(score,round(float(k),2),dx,dy,tot/len(samples))
    out[g]=best[1:4]; print(g,len(samples),"k,dx,dy",best[1:4],"residual px@270w",round(best[4]),flush=True)
json.dump(out,open("edit/pip_fit.json","w"))
