"""End card (frames 2926-3125): the original's animated card with the offer text changed (StefanBrain, stefanbrain/copy_changes.md):
  'DISCOUNTS' -> 'THE HOLIDAY SALE' (Bebas Neue, navy), '40%' -> '60%' (the '4' redrawn), seal '45 DAYS' -> '30 DAYS',
  plus a new 'HSA/FSA / ELIGIBLE' badge bottom-left (the shield's blue, pops in with the shield).
Each patch is built once on the settled frame (3045) at 1080 and pasted per frame at the scale/position its element is tracked at
(the headline group, the banner and the seal fly in with their own pop; all are still from ~98.9 s)."""
import cv2, numpy as np, json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
FD="/home/user/claude_code_sam/ads/video/fonts/"
def _txt(img,xy,t,font,fill): ImageDraw.Draw(img).text(xy,t,font=font,fill=fill)
def _fit(path,txt,h,ref="0"):
    for s in range(10,300):
        f=ImageFont.truetype(path,s); bb=f.getbbox(ref)
        if bb[3]-bb[1]>=h: return f
def build(S):
    """S: settled frame at 1080. Returns {name: (patch BGRA, anchor_elem, offset of patch centre from elem centre at scale 1)}"""
    P={}
    # 1) headline line 2 (ink x 334-745, y 497-587): text only (transparent); the old letters are inpainted per frame in patch()
    x0,y0,x1,y1=200,479,880,598
    navy=tuple(int(v) for v in np.median(S[404:477,229:850][((S[404:477,229:850,0].astype(int)>S[404:477,229:850,2].astype(int)+40))],axis=0))
    f=_fit(FD+"BebasNeue-400.ttf","THE HOLIDAY SALE",587-497,"H"); t="THE HOLIDAY SALE"; bb=f.getbbox(t)
    while bb[2]-bb[0]>850-229: f=ImageFont.truetype(FD+"BebasNeue-400.ttf",f.size-1); bb=f.getbbox(t)
    im=Image.new("RGBA",(x1-x0,y1-y0),(0,0,0,0)); cx=(229+850)/2-x0; hb=f.getbbox("H")
    ImageDraw.Draw(im).text((cx-(bb[0]+bb[2])/2,(587+497)/2-y0-(hb[1]+hb[3])/2),t,font=f,fill=navy[::-1]+(255,),stroke_width=2,stroke_fill=navy[::-1]+(255,))
    p=np.array(im); P["head2"]=(np.dstack([p[...,2::-1],p[...,3]]),"line1",((x0+x1)/2-539.5,(y0+y1)/2-440.5))
    # 2) banner '4' -> '6' (ink x 204-245, rows 636-688, next to '0' 248-288)
    x0,y0,x1,y1=196,630,247,694; reg=S[y0:y1,x0:x1].copy(); bg=tuple(int(v) for v in np.median(S[628:634,200:300].reshape(-1,3),axis=0))
    reg[:]=bg; im=Image.fromarray(cv2.cvtColor(reg,cv2.COLOR_BGR2RGB)); f=_fit(FD+"Montserrat-900.ttf","6",688-636,"6"); bb=f.getbbox("6")
    sx=(245-204)/(bb[2]-bb[0])
    gl=Image.new("L",(bb[2]+4,bb[3]+4),0); ImageDraw.Draw(gl).text((2,2),"6",font=f,fill=255); gl=gl.crop((bb[0]+2,bb[1]+2,bb[2]+2,bb[3]+2)); gl=gl.resize((245-204,688-636+1),Image.LANCZOS)
    im.paste((255,255,255),(204-x0,636-y0),gl)
    p=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR); P["ban4"]=(np.dstack([p,np.full(p.shape[:2],255,np.uint8)]),"banner",((x0+x1)/2-543.5,(y0+y1)/2-663))
    # 3) seal '45' -> '30' (white italic, ink x 201-267)
    x0,y0,x1,y1=196,872,276,924; reg=S[y0:y1,x0:x1].copy(); wt=(reg.min(axis=2)>150).astype(np.uint8)*255   # band rows only (stars/ring excluded)
    ty0,ty1=881,916                                                         # cap height of 'DAYS' in the band
    clean=cv2.inpaint(reg,cv2.dilate(wt,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA)
    f=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf",100); bb=f.getbbox("30")
    gl=Image.new("L",(bb[2]+8,bb[3]+8),0); ImageDraw.Draw(gl).text((4,4),"30",font=f,fill=255); gl=gl.crop((bb[0]+4,bb[1]+4,bb[2]+4,bb[3]+4)).resize((268-201,ty1-ty0+1),Image.LANCZOS)
    im=Image.fromarray(cv2.cvtColor(clean,cv2.COLOR_BGR2RGB)); im.paste((255,255,255),(201-x0,ty0-y0),gl)
    p=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR); P["seal45"]=(np.dstack([p,np.full(p.shape[:2],255,np.uint8)]),"seal",((x0+x1)/2-311.5,(y0+y1)/2-892.5))
    # 4) HSA/FSA badge (new): the shield's blue, 'HSA/FSA' / 'ELIGIBLE' in Bebas, rounded outline; centre (315,1515)
    blue=(36,90,176); W,H=300,200; im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([6,6,W-7,H-7],radius=26,outline=blue+(255,),width=7,fill=(255,255,255,235))
    f1=ImageFont.truetype(FD+"BebasNeue-400.ttf",92); f2=ImageFont.truetype(FD+"BebasNeue-400.ttf",58)
    for t,f,y in (("HSA/FSA",f1,22),("ELIGIBLE",f2,112)):
        bb=f.getbbox(t); d.text(((W-(bb[2]-bb[0]))/2-bb[0],y-bb[1]),t,font=f,fill=(29,42,107,255),stroke_width=1,stroke_fill=(29,42,107,255))
    p=np.array(im); P["hsa"]=(np.dstack([p[...,2::-1],p[...,3]]),"line1",(315-539.5,1515-440.5))
    return P
# element templates (720 coords, settled frame 3045) and their centres at 1080
ELEM={"line1":(150,268,570,325),"banner":(115,408,610,476),"seal":(120,510,295,680)}
def _present(im,e,s,cx,cy):
    """share of the element's own colours inside its footprint (720 coords): navy for the banner, gold/dark for the seal, navy ink for line1"""
    x0,y0,x1,y1=ELEM[e]; w,h=(x1-x0)*s,(y1-y0)*s; X0,Y0=int(max(0,cx-w/2)),int(max(0,cy-h/2)); reg=im[Y0:int(cy+h/2),X0:int(cx+w/2)].astype(int)
    if reg.size==0: return 0
    b,g,r=reg[...,0],reg[...,1],reg[...,2]
    if e=="banner": m=(b>r+45)&(b>60)&(r<60)
    elif e=="seal": m=((r>140)&(g>100)&(b<120)&(r-b>60))|(reg.max(axis=2)<90)
    else: m=(b>r+40)&(r<90)
    return float(m.mean())
NEED={"banner":0.55,"seal":0.45,"line1":0.12}
START={"line1":2943,"banner":2946,"seal":2960}
def track(frames):
    """per frame: {elem: (err, s, cx1080, cy1080)}; templates from the settled frame, search near the settled centre."""
    S=frames[3045-2926]; out=[]
    T={e:cv2.cvtColor(S[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY).astype(np.float32) for e,(x0,y0,x1,y1) in ELEM.items()}
    CEN={e:((x0+x1)/2,(y0+y1)/2) for e,(x0,y0,x1,y1) in ELEM.items()}
    for im in frames:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); res={}
        for e,(x0,y0,x1,y1) in ELEM.items():
            best=(9,1,0,0)
            for sc in np.arange(0.1 if e!="line1" else 0.5,1.26,0.02):
                t=cv2.resize(T[e],None,fx=sc,fy=sc)
                if t.shape[0]<4 or t.shape[1]<4: continue
                if e=="line1":
                    r=cv2.matchTemplate(g,t,cv2.TM_SQDIFF_NORMED); mn,_,loc,_=cv2.minMaxLoc(r); cx,cy=loc[0]+t.shape[1]/2,loc[1]+t.shape[0]/2
                else:   # pops in place: centre within 8 px of the settled centre
                    cx0,cy0=CEN[e]; X0,Y0=int(cx0-t.shape[1]/2-8),int(cy0-t.shape[0]/2-8)
                    win=g[max(0,Y0):Y0+t.shape[0]+16,max(0,X0):X0+t.shape[1]+16]
                    if win.shape[0]<t.shape[0] or win.shape[1]<t.shape[1]: continue
                    r=cv2.matchTemplate(win,t,cv2.TM_SQDIFF_NORMED); mn,_,loc,_=cv2.minMaxLoc(r); cx,cy=max(0,X0)+loc[0]+t.shape[1]/2,max(0,Y0)+loc[1]+t.shape[0]/2
                if mn<best[0]: best=(mn,sc,cx,cy)
            mn,sc,cx,cy=best; res[e]=(mn,sc,cx*1.5,cy*1.5,_present(im,e,sc,cx,cy))
        out.append(res)
    return out
_P=None; _TR=None
def setup():
    global _P,_TR
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{2926/30:.4f}","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); fr=[]
    while True:
        b=p.stdout.read(720*1280*3)
        if len(b)<720*1280*3: break
        fr.append(np.frombuffer(b,np.uint8).reshape(1280,720,3))
    S=cv2.resize(fr[3045-2926],(1080,1920),interpolation=cv2.INTER_LANCZOS4); _P=build(S)
    if os.path.exists("edit/endcard_track.json"): _TR=json.load(open("edit/endcard_track.json"))
    else: _TR=[{e:list(map(float,v)) for e,v in r.items()} for r in track(fr)]; json.dump(_TR,open("edit/endcard_track.json","w"))
HSA_POP=[0.3,0.6,0.9,1.08,1.12,1.06,1.0]; HSA_F0=2967
def paste(out,patch,s,cx,cy):
    p=cv2.resize(patch,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); h,w=p.shape[:2]
    x,y=int(round(cx-w/2)),int(round(cy-h/2)); X0,Y0,X1,Y1=max(0,x),max(0,y),min(1080,x+w),min(1920,y+h)
    if X1<=X0 or Y1<=Y0: return
    pp=p[Y0-y:Y1-y,X0-x:X1-x]; a=pp[...,3:4].astype(np.float32)/255
    out[Y0:Y1,X0:X1]=(pp[...,:3]*a+out[Y0:Y1,X0:X1]*(1-a)).astype(np.uint8)
def patch(f,out):
    if f<2926: return out
    if _P is None: setup()
    i=min(f-2926,len(_TR)-1); tr=_TR[i]
    for name,(pt,el,(ox,oy)) in _P.items():
        err,s,cx,cy,pr=tr[el]
        if name=="hsa":
            if f<HSA_F0: continue
            k=HSA_POP[min(f-HSA_F0,len(HSA_POP)-1)]; paste(out,pt,s*k,cx+s*ox,cy+s*oy); continue
        if f<START[el]: continue
        if name=="head2":   # clear the old line-2 letters (and their blur) in this frame, then draw the new text
            h,w=pt.shape[:2]; W2,H2=int(w*s),int(h*s); X,Y=int(cx+s*ox-W2/2),int(cy+s*oy-H2/2); X0,Y0,X1,Y1=max(0,X),max(0,Y),min(1080,X+W2),min(1920,Y+H2)
            reg=out[Y0:Y1,X0:X1]; b_,g_,r_=[reg[...,i].astype(int) for i in range(3)]
            ink=(((b_>r_+18)&(r_<170))).astype(np.uint8)*255
            if ink.any(): out[Y0:Y1,X0:X1]=cv2.inpaint(reg,cv2.dilate(ink,np.ones((7,7),np.uint8)),7,cv2.INPAINT_TELEA)          # first frame of each element's pop, measured on the original (edit/endcard_track.json)
        paste(out,pt,s,cx+s*ox,cy+s*oy)
    return out
