"""Lip-sync sources (spanish-ads step 5): her own COM55 takes (captions already painted out: build/ref_clean.mp4, edit/smooth.py clean),
stretched to the Spanish span. Revision 2: COM55's repeated frames are dropped first (decimate), then the take is stretched and
motion-interpolated straight to 25 fps, the rate Kie's lip-sync returns, so no frame is ever repeated (v1-v1.3: frame repeat). With
the doctor-only Spanish audio (silence while the man names the brand). Hooks B/C: the opener's pointing take (0-2.5 s) ping-ponged,
face crop upscaled 2x. Writes gen/lip/src_*.mp4, gen/lip/a_*.wav, gen/lip/jobs.json, edit/spans.json.   python edit/mk_lip.py"""
import json, subprocess, numpy as np, soundfile as sf, os
REF = "build/ref_clean.mp4"; SR = 48000; FPS = 25
MI = "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"; os.makedirs("gen/lip", exist_ok=True)
GAP, TAIL, LEAD = 0.12, 0.28, 0.0
WIN = {"S": (2.80, 7.90), "H": (7.93, 13.54), "N": (13.57, 18.84), "B": (18.87, 24.40), "V": (24.43, 29.90), "O": (29.93, 36.20)}
HOOK_CROP = (0, 900, 600, 600)   # x, y, w, h of her head/shoulders in the opener (bottom left)
def dur(k): return sf.info(f"vo/{k}.wav").duration
def load(k): y, _ = sf.read(f"vo/{k}.wav"); return y
spans, jobs, secs = {}, [], 0
def src_clip(out, a, b, L, crop=None, pingpong=False):
    vf = []
    if pingpong:                                                       # full frame at 25 fps (the 1:1 background for the paste), cropped copy for the model
        tmp = out + ".fw.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", REF, "-an", "-vf", "decimate=cycle=5," + MI, "-c:v", "libx264", "-crf", "10", tmp], check=True)
        n = int(np.ceil(L / (b - a))) + 1
        parts = []
        for i in range(n):
            p = out + f".p{i}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + (["-vf", "reverse"] if i % 2 else []) + ["-c:v", "libx264", "-crf", "10", p], check=True); parts.append(p)
        open(out + ".txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
        bg = out.replace("src_", "bg_"); x, y, w, h = crop
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-t", f"{L:.3f}", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", bg], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bg, "-vf", f"crop={w}:{h}:{x}:{y},scale={w*2}:{h*2}:flags=lanczos", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", out], check=True)
        return 1.0
    f = max(1.0, L / (b - a))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", REF, "-an", "-vf", ",".join(["decimate=cycle=5", f"setpts={f:.4f}*PTS", MI]),
                    "-t", f"{L:.3f}", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", out], check=True)
    return f
for r, (a, b) in WIN.items():
    m, d = dur("m" + r), dur(r); L = m + GAP + d + TAIL
    au = np.concatenate([np.zeros(int((m + GAP) * SR)), load(r), np.zeros(int(TAIL * SR))])
    sf.write(f"gen/lip/a_{r}.wav", au, SR)
    f = src_clip(f"gen/lip/src_{r}.mp4", a, b, L)
    spans[r] = dict(src=(a, b), L=round(L, 3), factor=round(f, 3), male=round(m, 3), doc_at=round(m + GAP, 3))
# reveal: Comfortwear 10/10 + "Tiene todo lo que..." on her (COM55 36.23-43.50)
c1, p7a = dur("C1"), dur("P7a"); L = c1 + 0.25 + p7a + TAIL
sf.write("gen/lip/a_CW.wav", np.concatenate([load("C1"), np.zeros(int(0.25 * SR)), load("P7a"), np.zeros(int(TAIL * SR))]), SR)
spans["CW"] = dict(src=(36.23, 43.50), L=round(L, 3), factor=round(src_clip("gen/lip/src_CW.mp4", 36.23, 43.50, L), 3), p7a_at=round(c1 + 0.25, 3))
for h in ("HB", "HC"):
    L = dur(h) + 0.10
    sf.write(f"gen/lip/a_{h}.wav", np.concatenate([load(h), np.zeros(int(0.10 * SR))]), SR)
    src_clip(f"gen/lip/src_{h}.mp4", 0.0, 2.50, L, crop=HOOK_CROP, pingpong=True); spans[h] = dict(src=(0, 2.5), L=round(L, 3), crop=HOOK_CROP, pingpong=True)
for k, s in spans.items():
    jobs.append({"id": k, "model": "volcengine/video-to-video-lip-sync", "ext": "mp4",
                 "input": {"mode": "lite", "video_url": f"file:gen/lip/src_{k}.mp4", "audio_url": f"file:gen/lip/a_{k}.wav", "align_audio": True, "align_audio_reverse": True}})
    secs += int(np.ceil(s["L"]))
json.dump(spans, open("edit/spans.json", "w"), indent=1); json.dump(jobs, open("gen/lip/jobs.json", "w"), indent=1)
for k, s in spans.items(): print(k, s)
print(len(jobs), "jobs", secs, "s")
