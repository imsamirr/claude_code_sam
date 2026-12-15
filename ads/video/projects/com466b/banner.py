# Renders the PF headline banner as a 1080x1920 RGBA overlay, geometry measured from Atria ad m1789141772364566 (720x1280), scaled 1.5x.
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F='fonts/Poppins-700.ttf'  # Poppins Bold (Google Fonts woff2 converted to ttf)
S=3  # supersample: draw in 720-space * S, then resize to 1080
W,H=720*S,1280*S
L1="YOU’RE TREATING PLANTAR"; L2="FASCIITIS ALL WRONG"   # user's words, exactly; no period (the user's text has none)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,252.5*S],fill=(255,0,0,255))
def place(txt,size,left=None,center=None,top=None):
    f=ImageFont.truetype(F,size*S); x0,y0,x1,y1=d.textbbox((0,0),txt,font=f)
    x=(left*S-x0) if left is not None else (center*S-(x0+x1)/2)
    y=top*S-y0
    d.text((x,y),txt,font=f,fill=(255,255,255,255)); return x+x0, x+x1
place(L1,50.5,left=12,top=85)
a,b=place(L2,56.5,center=360,top=144)
d.rectangle([470*S,138*S,(708+1)*S-1,(140+1)*S-1],fill=(255,255,255,255))       # underline under PLANTAR (absolute, as in ref)
d.rectangle([a,201*S,a+263*S-1,(203+1)*S-1],fill=(255,255,255,255))            # underline under FASCIITIS (ref: from line-2 ink start, 263 px)
im.resize((1080,1920),Image.LANCZOS).save('banner_1080.png')
im.resize((720,1280),Image.LANCZOS).save('banner_720.png')
