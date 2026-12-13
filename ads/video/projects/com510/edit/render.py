"""Render a COM510 hook from edit/timeline_<H>.json -> out/COM510_<H>_final.mp4 (1080x1920, 30 fps) + .srt
python edit/render.py H1 [--draft]   (--draft: 540x960 fast preview)"""
import json, os, subprocess, sys

H = sys.argv[1]; DRAFT = "--draft" in sys.argv
W_, H_ = (540, 960) if DRAFT else (1080, 1920)
TL = json.load(open(f"edit/timeline_{H}.json"))
FONTS = os.path.abspath("../../fonts")
B = f"build/{H}"; os.makedirs(B, exist_ok=True); os.makedirs("out", exist_ok=True)
# per-source push-in for keyframes that came out wider than planned: (zoom, centre x, centre y)
CROP = {"talk_D_DOOR": (1.4, 0.46, 0.56), "talk_D_MED": (1.2, 0.5, 0.52), "talk_H1_S_OTS": (1.08, 0.55, 0.5),
        "talk_S_OTS": (1.08, 0.55, 0.5), "talk_M_OTS": (1.08, 0.45, 0.5), "sil_W_3": (1.1, 0.45, 0.5)}
GRADE = "eq=contrast=1.04:saturation=0.94:gamma=0.98,colorbalance=bs=0.02:bh=-0.01"

def run(a): subprocess.run(a, check=True)

# 1. picture: one normalised segment per shot, then concat
segs = [f"{B}/s{n:03d}.mp4" for n in range(len(TL["shots"]))]
def seg(n):
    s = TL["shots"][n]; out = segs[n]; d = s["t1"] - s["t0"]
    z, cx, cy = CROP.get(s["src"], (1.0, 0.5, 0.5))
    vf = (f"scale=720:1280:flags=lanczos,crop=iw/{z}:ih/{z}:(iw-iw/{z})*{cx}:(ih-ih/{z})*{cy},"
          f"scale={W_}:{H_}:flags=lanczos,setsar=1,fps=30,{GRADE}" + ("" if DRAFT else ",unsharp=5:5:0.5,noise=alls=3:allf=t"))
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, s['sin']):.3f}", "-i", f"gen/clips/{s['src']}.mp4", "-t", f"{d:.3f}",
         "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast" if DRAFT else "medium", "-crf", "26" if DRAFT else "17",
         "-pix_fmt", "yuv420p", "-threads", "2", out])
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) // 2)) as ex: list(ex.map(seg, range(len(segs))))
open(f"{B}/list.txt", "w").write("".join(f"file '{os.path.basename(x)}'\n" for x in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/list.txt", "-c", "copy", f"{B}/pic.mp4"])

# 2. captions + badges (ASS)
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); return f"{h}:{m:02d}:{t % 60:05.2f}"
sc = W_ / 1080
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W_}", f"PlayResY: {H_}", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       f"Style: Cap,Inter,{int(50*sc)},&H00FFFFFF,&H00FFFFFF,&H00101010,&H64000000,-1,0,0,0,100,100,0,0,1,{3.2*sc:.1f},{1.2*sc:.1f},2,{int(80*sc)},{int(80*sc)},{int(360*sc)},1",
       f"Style: Badge,Inter,{int(46*sc)},&H00FFFFFF,&H00FFFFFF,&H50141414,&H50141414,-1,0,0,0,100,100,1,0,3,{14*sc:.1f},0,8,{int(90*sc)},{int(90*sc)},{int(330*sc)},1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for c in TL["captions"]: ass.append(f"Dialogue: 0,{ts(c['t0'])},{ts(c['t1'])},Cap,,0,0,0,,{c['text']}")
for b in TL["badges"]: ass.append(f"Dialogue: 1,{ts(b['t0'])},{ts(b['t1'])},Badge,,0,0,0,,{b['text'].replace(' | ', '\\N')}")
open(f"{B}/subs.ass", "w").write("\n".join(ass) + "\n")
with open(f"out/COM510_{H}.srt", "w") as f:
    def st(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}"
    for n, c in enumerate(TL["captions"], 1): f.write(f"{n}\n{st(c['t0'])} --> {st(c['t1'])}\n{c['text']}\n\n")

# 3. sound: dialogue at its times + room tone + a far monitor beep every ~7 s
dur = TL["dur"]; ins = []; fl = []
for k, d in enumerate(TL["dialogue"]):
    ins += ["-i", d["src"]]
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=mono,atrim=0:{d['dur'] + 0.25:.3f},adelay={int(d['t'] * 1000)}:all=1[d{k}]")
n = len(TL["dialogue"])
fl.append("".join(f"[d{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={dur + 3:.2f},loudnorm=I=-16:TP=-1.5:LRA=9,atrim=0:{dur:.3f}[dia]")
fl.append(f"anoisesrc=c=brown:a=0.02:d={dur:.2f}:r=48000,lowpass=f=900,highpass=f=60,volume=0.5[rt]")
fl.append(f"sine=f=880:d={dur:.2f}:r=48000,volume='if(lt(mod(t,7.3),0.09),0.012,0)':eval=frame[bp]")
fl.append("[dia][rt][bp]amix=inputs=3:normalize=0,atrim=0:%.3f[a]" % dur)
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fl), "-map", "[a]", "-ac", "2", "-ar", "48000", f"{B}/mix.wav"])

# 4. mux
final = f"out/COM510_{H}_{'draft' if DRAFT else 'final'}.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/pic.mp4", "-i", f"{B}/mix.wav", "-vf", f"ass={B}/subs.ass:fontsdir={FONTS}",
     "-c:v", "libx264", "-preset", "veryfast" if DRAFT else "slow", "-crf", "24" if DRAFT else "18", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])
print(final, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "csv=p=0", final], capture_output=True, text=True).stdout.strip())
