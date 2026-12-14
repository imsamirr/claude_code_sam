"""Changed captions (only the offer lines, StefanBrain: stefanbrain/copy_changes.md), drawn at output size (1080x1920):
  frames 2667-2757  'Plus we give you 45' -> '... 30': the '45' glyphs are replaced by the original's own '30' glyphs
                    (cut from 'panic at 30', frame 2770, same font and size)
  frames 2758-2819  line 2 'panic at 30' -> "won't take them worn": new white box (original's height, padding, corner radius)
                    and text in TikTok Sans 600 stretched 7% wide (matches the original's width) sized to the original's digit height (53 px), same baseline."""
import cv2, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
FONT="/home/user/claude_code_sam/ads/video/fonts/TikTokSans-600.ttf"
def _fr(n):
    b=subprocess.run(["ffmpeg","-v","error","-i","src/original.mp4","-vf",f"select=eq(n\\,{n})","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return cv2.resize(np.frombuffer(b,np.uint8).reshape(1280,720,3),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
_G=None
def _glyph():
    global _G
    if _G is None:
        b=_fr(2770); _G=b[1310:1386,640:746].copy()          # '30' (ink x 648-739, rows 1321-1374) with white margin
    return _G
def _size_for_cap(h=53):
    for s in range(40,100):
        f=ImageFont.truetype(FONT,s); bb=f.getbbox("3")
        if bb[3]-bb[1]>=h: return s
_LINE=None
def _line():
    global _LINE
    if _LINE is None:
        f=ImageFont.truetype(FONT,_size_for_cap()); txt="won't take them worn"
        x0,y0,x1,y1=f.getbbox(txt); tw=x1-x0; SX=405/379; padx=24          # TikTok Sans 600 is 7% narrower than the original's face: stretch x
        tmp=Image.new("RGBA",(tw+4,140),(0,0,0,0)); asc=f.getbbox("3")[3]
        ImageDraw.Draw(tmp).text((2-x0,100-asc),txt,font=f,fill=(17,17,17,255))
        tmp=tmp.resize((int((tw+4)*SX),140),Image.LANCZOS)
        W=tmp.size[0]+2*padx; Hh=1407-1300
        img=Image.new("RGBA",(W,Hh),(0,0,0,0)); d=ImageDraw.Draw(img)
        d.rounded_rectangle([0,0,W-1,Hh-1],radius=12,fill=(255,255,255,255))
        base=1374-1300
        img.alpha_composite(tmp,(padx,base-100))
        _LINE=np.array(img)
    return _LINE
def patch(f,out,O):
    if 2667<=f<2758:
        g=_glyph(); out[1310:1390,800:905]=255                              # clear '45' (ink x 808-899)
        y=1310+5; x=808-8; h,w=g.shape[:2]; out[y:y+h,x:x+w]=g
    elif 2758<=f<2820:
        L=_line(); h,w=L.shape[:2]; x=540-w//2; y=1300
        a=L[...,3:4].astype(np.float32)/255; rgb=L[...,2::-1].astype(np.float32)
        out[y:y+h,x:x+w]=(rgb*a+out[y:y+h,x:x+w]*(1-a)).astype(np.uint8)
    return out
