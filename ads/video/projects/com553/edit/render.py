"""COM553 renderer: the original ad with only the presenter replaced (output 1080x1920, 30 fps, picture only).
    python edit/render.py <first_frame> <last_frame_excl> <out.mp4>
Layers per frame (see README.md):
  full-frame office shots: woman office clip (Kling) warped to the original's framing (edit/framing.json, zooms per frame)
                           + shoe cut-outs at the original's tracked scale/position (edit/shoe_track.json, screen space)
  PiP shots:               original frame (b-roll) + man covered by the keyed woman (edit/pip_place.json, edit/pip_fit.json);
                           pockets she does not cover: inpainted from the b-roll around his silhouette + grain
  b-roll without PiP, end card: the original, upscaled (end-card text patched in edit/endcard.py)
  on top (v2, user note 2026-12-14 "quality needs to match the original"): every caption and the ORDER NOW pill/arrow REDRAWN crisp at 1080
  in the original's style and timing (edit/cap_track.json; never copied from the 720p source); old caption boxes that stick out past
  the new ones are inpainted; shoes are 1080p layers ~1.45x the source's size (edit/shoes_hd.py), popping in as the original's do"""
import sys, os; sys.path.insert(0,"edit")
from comp_lib import *
os.environ.setdefault("OMP_NUM_THREADS","1")
from rembg import remove, new_session
from PIL import Image
import endcard
from caps import cap_mask
from PIL import ImageDraw, ImageFont
F0,F1,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
FR=json.load(open("edit/framing.json")); SHOE=json.load(open("edit/shoe_track.json")); BB=json.load(open("work/shoes/bbox.json"))
PP=json.load(open("edit/pip_place.json")); FIT=json.load(open("edit/pip_fit.json")) if os.path.exists("edit/pip_fit.json") else {}
CAP=json.load(open("edit/capbox2.json"))
FF=[(0,1207),(2138,2171),(2280,2355),(2428,2464),(2667,2926)]
HD={}
for n in BB:
    c=cv2.imread(f"work/shoes/hd_{n}.png",cv2.IMREAD_UNCHANGED); ys,xs=np.where(c[...,3]>128)
    HD[n]=(c,((xs.min()+xs.max())/2,(ys.min()+ys.max())/2))
CAPS={int(k):v for k,v in json.load(open("edit/cap_track.json")).items()}
FD="/home/user/claude_code_sam/ads/video/fonts/"; FONT=ImageFont.truetype(FD+"Montserrat-600.ttf",70); FONT_CTA=ImageFont.truetype(FD+"Montserrat-900.ttf",48); RED=(226,18,36)
BM=cv2.imread("work/base_man_mask.png",0)
so=None
def ses():
    global so
    if so is None:
        import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1
        so=new_session("isnet-general-use",sess_opts=o)
    return so
readers={}
def clip_frame(name,t):
    if name not in readers: readers[name]=Reader(f"gen/avatar/{name}.mp4",1072,1920)
    return readers[name].get(max(0,round((t-SEG[name][2])*FPS)))
def seg_for(t,kind):
    c=[n for n,v in SEG.items() if n[0]==kind and v[0]-0.02<=t<v[1]+0.02]
    return min(c,key=lambda n:abs((SEG[n][0]+SEG[n][1])/2-t))
def caption_mask(f,orig):
    a=f-f%3; best=None; bm=None
    for k in (a,a+3):
        if str(k) not in CAP: continue
        m=np.zeros((H,W),np.uint8)
        for L,T,R,B,x0,y0,x1,y1 in CAP[str(k)]:
            T=y0-min(max(y0-T,2),12); B=y1+min(max(B-y1,2),12); L=min(L,x0-2); R=max(R,x1+2)
            box=orig[T:B,L:R].min(axis=2)
            if box.size==0 or ((box>=240)|(box<150)).mean()<0.85: continue
            cv2.rectangle(m,(L,T),(R-1,B-1),1,-1)
        if not m.any(): continue
        g=orig.min(axis=2)[m>0]; sc=(g>=240).mean()+(g<150).mean()
        if best is None or sc>best: best,bm=sc,m
    if bm is None: return None
    return cv2.dilate(cv2.resize(bm,(OW,OH),interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8))>0
def button_mask(f,orig):
    """ORDER NOW pill and the arrow circle (91.93 s on): white blobs that hold red, holes filled."""
    if not (2758<=f<2926): return None
    reg=orig[900:1090,200:520].astype(int); b,g,r=reg[...,0],reg[...,1],reg[...,2]
    white=(reg.min(axis=2)>=238).astype(np.uint8); red=((r>150)&(g<100)&(b<110))
    m=np.zeros(white.shape,np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(white|red.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)))
    for k in range(1,n):
        comp=lab==k
        if (comp&red).sum()>15 and st[k,cv2.CC_STAT_AREA]>150: m|=comp.astype(np.uint8)
    if not m.any(): return None
    ff=m*255; h,w=m.shape; mm=np.zeros((h+2,w+2),np.uint8); f2=ff.copy(); cv2.floodFill(f2,mm,(0,0),255); m=(ff|cv2.bitwise_not(f2))>0
    full=np.zeros((H,W),np.uint8); full[900:1090,200:520]=m
    return cv2.dilate(cv2.resize(full,(OW,OH),interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8))>0
def shoe_layer(f):
    """1080p shoe layer (edit/shoes_hd.py), scaled by the original's pop-in scale s about its own centre."""
    n,s_,cx,cy,_=SHOE[str(f)]
    if s_<=0.03: return None,None
    c,(ox,oy)=HD[n]
    if abs(s_-1)<0.01: return c[...,:3],c[...,3].astype(np.float32)/255
    M=np.float32([[s_,0,ox*(1-s_)],[0,s_,oy*(1-s_)]])
    return cv2.warpAffine(c[...,:3],M,(OW,OH),flags=cv2.INTER_AREA),cv2.warpAffine(c[...,3].astype(np.float32)/255,M,(OW,OH))
def draw_captions(img,lines,line_h=107,pad=20,rad=14):
    """the original's caption style redrawn crisp at 1080: a white rounded box per line, black Montserrat SemiBold, centred where the
    original's line was (lines: [text, cx, top] in 720 coords). Returns the image and the mask of the new boxes."""
    im=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im); mk=Image.new("L",(OW,OH),0); dm=ImageDraw.Draw(mk)
    for t,cx,top in lines:
        w=d.textlength(t,font=FONT); x=cx*1.5; y=top*1.5
        for dd,fill in ((d,(255,255,255)),(dm,255)): dd.rounded_rectangle((x-w/2-pad,y,x+w/2+pad,y+line_h),rad,fill=fill)
    for t,cx,top in lines: d.text((cx*1.5,top*1.5+0.755*line_h),t,font=FONT,fill=(0,0,0),anchor="ms")
    return im,d,np.array(mk)>0
CTA_LAST={}
def draw_cta(d,orig,f):
    """ORDER NOW pill (pulses) and arrow circle (bobs), redrawn at the original's measured box in this frame (91.93 s on)."""
    if not (2758<=f<2926): return
    m=cap_mask(orig,red_only=True); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    for x,y,w,h,a in st[1:]: CTA_LAST["pill" if w>120 else "dot"]=(f,(x+2,y+2,w-4,h-4))
    for kind,(g,(x,y,w,h)) in list(CTA_LAST.items()):
        if f-g>15: continue
        X0,Y0,X1,Y1=x*1.5,y*1.5,(x+w)*1.5,(y+h)*1.5
        if kind=="pill": d.rounded_rectangle((X0,Y0,X1,Y1),(Y1-Y0)/2,fill=(255,255,255)); d.text(((X0+X1)/2,(Y0+Y1)/2+2),"ORDER NOW",font=FONT_CTA,fill=RED,anchor="mm")
        else: d.ellipse((X0,Y0,X1,Y1),fill=(255,255,255)); d.text(((X0+X1)/2,(Y0+Y1)/2+2),"V",font=FONT_CTA,fill=RED,anchor="mm")
def man_mask(orig,s,tx,ty):
    reg=cv2.warpAffine(BM,np.float32([[s,0,tx],[0,s,ty]]),(W,H)); ys,xs=np.where(reg>128)
    x0,y0,x1=max(0,xs.min()-40),max(0,ys.min()-40),min(W,xs.max()+40)
    mm=np.array(remove(Image.fromarray(cv2.cvtColor(orig[y0:,x0:x1],cv2.COLOR_BGR2RGB)),session=ses(),only_mask=True,post_process_mask=True))
    man=np.zeros((H,W),np.uint8); man[y0:,x0:x1]=mm
    man=((man>128)&(cv2.dilate(reg,np.ones((31,31),np.uint8))>0)).astype(np.uint8)
    return cv2.resize(man,(OW,OH),interpolation=cv2.INTER_LINEAR)>0
fdet=None; face_cache={}
def pip_woman(f,t,p):
    global fdet
    s,tx,ty=p[2:5]; name=seg_for(t,"P"); cf=clip_frame(name,t)
    fg,al=key_green(cf)
    A=clip_to_out(name,s,tx,ty)
    side="L" if tx<200 else "R"; k,dx,dy=FIT.get(side,[1.0,0,0])
    if k!=1 or dx or dy:
        if fdet is None: fdet=cv2.FaceDetectorYN.create("work/yunet.onnx","",(1072,1920),0.6)
        if name not in face_cache: _,fc=fdet.detect(cf); fx,fy,fw,fh=fc[0][:4]; face_cache[name]=(fx+fw/2,fy+fh/2)
        cc=A@np.array([*face_cache[name],1]); S=np.array([[k,0,cc[0]*(1-k)+dx],[0,k,cc[1]*(1-k)+dy],[0,0,1]]); A=(S@np.vstack([A,[0,0,1]]))[:2]
    return cv2.warpAffine(fg,A,(OW,OH),flags=cv2.INTER_LINEAR),cv2.warpAffine(al,A,(OW,OH),flags=cv2.INTER_LINEAR)
def render(f,orig):
    t=f/FPS; O=cv2.resize(orig,(OW,OH),interpolation=cv2.INTER_LANCZOS4)
    if f>=2926: return endcard.patch(f,O)
    pp=[q for q in PP if q[0]<=f<q[1]]; from_orig=False
    if any(a<=f<b for a,b in FF):
        name=seg_for(t,"F"); s,tx,ty=FR[str(f)][:3]
        out=cv2.warpAffine(clip_frame(name,t),clip_to_out(name,s,tx,ty),(OW,OH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if f<1207:
            rgb,a=shoe_layer(f)
            if rgb is not None: out=(rgb*a[...,None]+out*(1-a[...,None])).astype(np.uint8)
    elif pp:
        p=pp[0]; fg,al=pip_woman(f,t,p); from_orig=True
        man=man_mask(orig,*p[2:5]); man=cv2.dilate(man.astype(np.uint8),np.ones((5,5),np.uint8))>0
        res=man&~(al>0.5); base=O.copy()
        if res.any():
            ys,xs=np.where(man); y0,y1,x0,x1=max(0,ys.min()-24),OH,max(0,xs.min()-24),min(OW,xs.max()+25)
            crop=O[y0:y1,x0:x1]; mk=man[y0:y1,x0:x1].astype(np.uint8)*255
            small=cv2.inpaint(cv2.resize(crop,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA),cv2.resize(mk,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA)
            fill=cv2.GaussianBlur(cv2.resize(small,(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC),(5,5),0).astype(np.float32)
            fill+=np.random.default_rng(f).normal(0,2.5,fill.shape).astype(np.float32)
            r=cv2.GaussianBlur(res[y0:y1,x0:x1].astype(np.float32),(5,5),0)[...,None]
            base[y0:y1,x0:x1]=(fill.clip(0,255)*r+crop*(1-r)).astype(np.uint8)
        out=(fg*al[...,None]+base*(1-al[...,None])).astype(np.uint8)
    else:
        out=O.copy(); from_orig=True
    lines=CAPS.get(f,[])
    im,d,newm=draw_captions(out,lines)
    draw_cta(d,orig,f)
    out=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    if from_orig:   # the source's own caption boxes are burned into the b-roll: clear any part that sticks out past the new boxes
        old=cv2.resize(cap_mask(orig),(OW,OH),interpolation=cv2.INTER_NEAREST)>0
        if 2758<=f<2926: old&=~(cv2.resize(cap_mask(orig,red_only=True),(OW,OH),interpolation=cv2.INTER_NEAREST)>0)
        res=cv2.dilate((old&~newm).astype(np.uint8),np.ones((7,7),np.uint8))
        if res.any():
            ys,xs=np.where(res); y0,y1,x0,x1=max(0,ys.min()-20),min(OH,ys.max()+21),max(0,xs.min()-20),min(OW,xs.max()+21)
            out[y0:y1,x0:x1]=cv2.inpaint(out[y0:y1,x0:x1],res[y0:y1,x0:x1]*255,5,cv2.INPAINT_TELEA)
            # the new boxes stay on top
            im,d,_=draw_captions(out,lines); draw_cta(d,orig,f); out=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    return out

src=Reader("src/original.mp4",W,H)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r","30","-i","-",
                      "-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
for f in range(F0,F1):
    enc.stdin.write(render(f,src.get(f)).tobytes())
    if f%50==0: print(OUT,f,flush=True)
enc.stdin.close(); enc.wait(); print("done",OUT)
