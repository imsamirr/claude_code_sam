"""Assemble a presenter video (4:5, 720x900) from Veo talking clips + B-roll + graphics, with burned-in captions.
Reference copy of landing-pages/solasculpt/video-presenter/build.py; see references/media-and-video.md.
Inputs (run from the page folder):
  video-presenter/script.json  [{n, kind PRESENTER|B-ROLL, label, line}]  (StefanBrain's numbered script)
  video-presenter/words.json   {n: [[word, start, end], ...]}  (faster-whisper word timings of each presenter clip)
  videos/presenter/pNN.mp4     one 9:16 Veo clip per line, speaking that line (audio is always taken from these)
  videos/presenter/bNN.mp4, video-presenter/gfx/gNN.png   B-roll clips / graphics, mapped per line in BR
Edit BR, the lower-third (Name/Role/Note) and the output name for each new page.
Also keep tmp/raw.mp4: it is the same video without any text (users ask for it)."""
import json, subprocess, os
D = 'videos/presenter'; T = 'video-presenter/tmp'; os.makedirs(T, exist_ok=True)
rows = json.load(open('video-presenter/script.json')); W = json.load(open('video-presenter/words.json'))
BR = {'02':'b02','04':'b04','06':'b06','08':'b08','10':'b10','11':'b11','12':'thigh','13':'b13','14':'g14','17':'g17','19':'b19','20':'b20','22':'g22'}
def run(*a): subprocess.run(['ffmpeg','-v','error','-y',*a], check=True)
segs = []; t0 = 0; ass = []
def ts(s): h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
for r in rows:
    n = r['n']; w = W[n]; dur = round(min(w[-1][2] + 0.3, 7.9), 2); p = f'{D}/p{n}.mp4'; o = f'{T}/s{n}.mp4'
    crop = 'crop=720:900:0:175,'
    if n not in BR:
        run('-i', p, '-t', str(dur), '-vf', crop + 'fps=30,setsar=1', '-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2', o)
    else:
        b = BR[n]
        if b.startswith('g'):
            src = ['-loop','1','-t',str(dur),'-i',f'video-presenter/gfx/{b}.png']
            vf = f"scale=720:1280,crop=720:900:0:190,zoompan=z='1+0.04*on/{int(dur*30)}':d=1:s=720x900:fps=30,setsar=1"
        elif b == 'thigh':
            src = ['-i','videos/web/solasculpt-v-thigh.mp4']; vf = f"scale=-2:900,crop=720:900,setpts=PTS*{max(1,dur/7.9):.3f},fps=30,setsar=1"
        else:
            src = ['-i',f'{D}/{b}.mp4']; vf = f"crop=720:900:0:190,setpts=PTS*{max(1,dur/5.9):.3f},fps=30,setsar=1"
        run(*src, '-i', p, '-map','0:v','-map','1:a','-t',str(dur),'-vf',vf,'-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2', o)
        lab = r['label']
        if not b.startswith('g'): ass.append(f"Dialogue: 1,{ts(t0+0.1)},{ts(t0+dur-0.05)},Label,,0,0,0,,{lab}")
    import re as _re
    fix = lambda t: _re.sub(r'\bSola ?[Ss]culpt?\b|\bSolasculp\b', 'SolaSculpt', t.replace(' -', '-'))
    # captions: 3-4 word chunks
    i = 0
    while i < len(w):
        ch = w[i:i+4]
        if len(ch) == 4 and len(' '.join(x[0] for x in ch)) > 24: ch = w[i:i+3]
        st = t0 + ch[0][1]; en = t0 + (w[i+len(ch)][1] if i+len(ch) < len(w) else min(ch[-1][2]+0.25, dur))
        ass.append(f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{fix(' '.join(x[0] for x in ch))}")
        i += len(ch)
    segs.append(o); t0 += dur
open(f'{T}/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
run('-f','concat','-safe','0','-i',f'{T}/list.txt','-c','copy',f'{T}/raw.mp4')
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 900
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,3.2,1,2,40,40,150,1
Style: Label,Inter ExtraBold,30,&H00170229,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,1,0,3,9,0,7,40,40,600,1
Style: Name,Inter,36,&H00170229,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,8,0,7,40,40,0,1
Style: Role,Inter,28,&H00FFFFFF,&H00FFFFFF,&H002F1C7C,&H002F1C7C,-1,0,0,0,100,100,0,0,3,8,0,7,40,40,0,1
Style: Note,Inter,18,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,1.5,0,7,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:00:05.50,Name,,0,0,0,,{\\pos(40,560)}Elena
Dialogue: 1,0:00:00.20,0:00:05.50,Role,,0,0,0,,{\\pos(40,615)}SolaSculpt Team
Dialogue: 1,0:00:00.20,0:00:05.50,Note,,0,0,0,,{\\pos(42,664)}AI-generated presenter
"""
open(f'{T}/subs.ass','w').write(head + '\n'.join(ass) + '\n')
out = 'videos/web/solasculpt-presenter.mp4'
run('-i',f'{T}/raw.mp4','-vf',f'ass={T}/subs.ass','-c:v','libx264','-crf','22','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k',out)
print('total', round(t0,1), 's')
