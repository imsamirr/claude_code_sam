"""Tile extracted frames into a contact sheet with timestamps.
Usage: ffmpeg -i ad.mp4 -vf fps=1/4,scale=240:-1 frames/%04d.jpg; python3 -I frame_sheet.py frames 4 sheet.jpg
"""
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
d,step,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
fs=sorted(glob.glob(os.path.join(d,'*.jpg')))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
w,h=Image.open(fs[0]).size;cols=8;rows=(len(fs)+cols-1)//cols
s=Image.new('RGB',(cols*w,rows*h),'white')
for i,p in enumerate(fs):
    im=Image.open(p);dr=ImageDraw.Draw(im);t=i*step
    dr.rectangle([0,0,60,20],fill='black');dr.text((3,1),f"{int(t//60)}:{int(t%60):02d}",fill='yellow',font=f)
    s.paste(im,((i%cols)*w,(i//cols)*h))
s.save(out,quality=75)
