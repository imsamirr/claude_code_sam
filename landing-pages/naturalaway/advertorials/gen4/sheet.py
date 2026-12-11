import sys,glob
from PIL import Image,ImageDraw
TC='/tmp/claude-0/s/686210926097/scratchpad/tcimg/'
M={'hero-a':'cc2-001-stuffy-mornings.jpg','hero-b':'cc-njt-bw-row-hero-image-url.jpg','cause-a':'tc-ab-proof-mattress-cross-section.jpg','cause-b':'cc2-prob-closeup.jpg','failed':'cc2-prob-failed.jpg','mech':'tc-ab-proof-main-lure-mechanism.jpg','ugc1':'cc2-social-1-woman-box.jpg','ugc2':'tc-speed-20260906-cc2-social-4-unboxing-bed.jpg','ugc3':'cc2-social-3-grandma-cards.jpg','ugc4':'cc2-social-5-mom-kid.jpg','ugc5':'cc2-social-2-man-kitchen.jpg','ugc6':'tc-speed-20260906-cc2-social-7.jpg','t1':'cc2-social-10.jpg','t2':'cc2-social-8.jpg','t3':'cc2-social-9.jpg','t4':'cc2-social-16.jpg','t5':'cc2-social-13.jpg','t6':'cc2-social-12.jpg','r1':'tc-ab-proof-reason-lure-variation.jpg','r2':'tc-ab-proof-realistic-phone-proof.jpg','r3':'tc-ab-proof-insecticide-air.jpg','r4':'tc-ab-proof-clear-air-kid.jpg','r5':'cc2-reason-5-10sec.jpg','r6':'tc-speed-20260906-cc2-reason-6-3months.jpg','split1':'trueclean-breathing-split-without-card-20260715.jpg','split2':'trueclean-breathing-split-with-capturecards-20260715.jpg','founder':'trueclean-founder-capturecards-proof-woman-patio-review-matched-boxes-20260716.jpg','install':'tc-ab-proof-install-dimensional.jpg','guar':'tc-ab-proof-guarantee-gold-badge.jpg'}
names=sys.argv[2].split(',')
o=Image.new('RGB',(1680,((len(names)+1)//2)*420),'white');d=ImageDraw.Draw(o)
for i,n in enumerate(names):
    f=glob.glob(f'out/{n}.*')
    if not f: continue
    A=Image.open(TC+M[n]).convert('RGB');A.thumbnail((400,400));B=Image.open(f[0]).convert('RGB');B.thumbnail((400,400))
    x,y=(i%2)*840,(i//2)*420;o.paste(A,(x,y+16));o.paste(B,(x+410,y+16));d.text((x+410,y+2),n,fill='red')
o.save(sys.argv[1],quality=82)
