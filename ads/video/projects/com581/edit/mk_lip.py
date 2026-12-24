"""Lip-sync sources (spanish-ads step 5, "No repeated frames on a speaking shot"). Dr. Brown's own COM494 H3 shots, in this order:
(1) the burned English caption area is replaced by one constant white rectangle per shot (union of the shot's caption boxes, the box
    COM494 drew: gfx.en_label), so nothing changes under the interpolation; the Spanish caption later sits on exactly that rectangle;
(2) probe: the doctor shots carry no repeated frames (1-3 near-repeats per shot), so nothing is decimated;
(3) stretch to the Spanish span and motion-interpolate straight to 25 fps (the rate Kie's lip-sync returns);
(4) Kie volcengine/video-to-video-lip-sync, mouth only; (5) edit/smooth.py: one interpolation to 30 fps.
Hook 1 PIP: his corner (0,1230,480,690) is cropped, x2, lip-synced, and pasted back over the stretched b-roll through a matte.
Hooks 2/3 (new): Kie kling/ai-avatar-pro on a green keyframe of him (gen/keys/K_final.png), as COM494 made its own hook PIPs.
python edit/mk_lip.py -> gen/lip/src_*.mp4, a_*.wav, jobs.json, edit/spans.json"""
import json, sys, subprocess, os, numpy as np, soundfile as sf, cv2
sys.path.insert(0, "edit"); import gfx
REF = "reference/COM494_H3_final.mp4"; SR = 48000; FPS = 30; os.makedirs("gen/lip", exist_ok=True)
MI = "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
P = json.load(open("build/plan.json")); S = json.load(open("reference/states.json"))["states"]
PIP = (0, 1230, 480, 690)
DOCS = {"D1": (338, 413, [7, 8]), "D2": (3721, 3898, [84, 85, 86, 87]), "D3": (5059, 5116, [116, 117]), "D4": (5220, 5284, [120])}
def union(ks):
    r = [gfx.en_label(S[k]["text"]) for k in ks]; return [min(x[0] for x in r) - 3, min(x[1] for x in r) - 3, max(x[2] for x in r) + 3, max(x[3] for x in r) + 3]
def frames(a, b):
    cap = cv2.VideoCapture(REF); cap.set(cv2.CAP_PROP_POS_FRAMES, a); out = []
    for _ in range(a, b): ok, f = cap.read(); out.append(f)
    return out
def write(fr, path, fps=30):
    h, w = fr[0].shape[:2]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
spans = {}; jobs = []; vb, _ = sf.read("build/voice_body.wav", dtype="float32"); vh, _ = sf.read("build/voice_H1.wav", dtype="float32")
for k, (a, b, ks) in DOCS.items():
    seg = next(s for s in P["body"]["segs"] if s["f0"] == a); n = seg["n1"] - seg["n0"]; L = n / FPS; fac = n / (b - a); rect = union(ks)
    fr = frames(a, b)
    for f in fr: cv2.rectangle(f, (rect[0], rect[1]), (rect[2], rect[3]), (255, 255, 255), -1)
    write(fr, f"gen/lip/pre_{k}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"gen/lip/pre_{k}.mp4", "-an", "-vf", f"setpts={fac:.5f}*PTS,{MI}", "-t", f"{L:.3f}", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"gen/lip/src_{k}.mp4"], check=True)
    au = vb[int(seg["n0"] / FPS * SR): int(seg["n1"] / FPS * SR)].copy(); e = int(.03 * SR); au[:e] *= np.linspace(0, 1, e); au[-e:] *= np.linspace(1, 0, e)
    sf.write(f"gen/lip/a_{k}.wav", au, SR); spans[k] = dict(src=(a, b), n=n, factor=round(fac, 3), rect=rect, n0=seg["n0"])
# hook 1 PIP
seg = P["H1"]["segs"][0]; n = seg["n1"]; L = n / FPS; fac = n / 81; x, y, w, h = PIP
fr = [f[y:y + h, x:x + w] for f in frames(0, 81)]; write(fr, "gen/lip/pre_PIP.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "gen/lip/pre_PIP.mp4", "-an", "-vf", f"setpts={fac:.5f}*PTS,{MI},scale={w*2}:{h*2}:flags=lanczos", "-t", f"{L:.3f}", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "gen/lip/src_PIP.mp4"], check=True)
au = vh[:int(L * SR)].copy(); e = int(.03 * SR); au[-e:] *= np.linspace(1, 0, e); sf.write("gen/lip/a_PIP.wav", au, SR); spans["PIP"] = dict(src=(0, 81), n=n, factor=round(fac, 3), crop=PIP)
for k in spans:
    jobs.append({"id": k, "model": "volcengine/video-to-video-lip-sync", "ext": "mp4",
                 "input": {"mode": "lite", "video_url": f"file:gen/lip/src_{k}.mp4", "audio_url": f"file:gen/lip/a_{k}.wav", "align_audio": True, "align_audio_reverse": True}})
# new hooks: avatar on the green keyframe
MAN = "Male podiatrist with salt-and-pepper hair and beard in an open white lab coat over a blue button-up shirt, seated on a stool, "
ACT = {"H2": "speaking straight to camera, direct and conversational, small natural hand gesture", "H3": "speaking straight to camera with a warning tone, shaking his head slightly"}
for h in ("H2", "H3"):
    v, _ = sf.read(f"build/voice_{h}.wav", dtype="float32"); toks = P[h]["tok"]
    end = (next(a for a, b, w, s in toks if s == 2) - 0.04) if h == "H2" else len(v) / SR          # hook 2: he is on screen for the first sentence
    au = v[:int(end * SR)].copy(); e = int(.05 * SR); au[-e:] *= np.linspace(1, 0, e); sf.write(f"gen/lip/a_{h}.wav", au, SR); spans[h] = dict(n=round(end * FPS), avatar=True)
    jobs.append({"id": h, "model": "kling/ai-avatar-pro", "ext": "mp4", "input": {"image_url": "file:gen/keys/K_final.png", "audio_url": f"file:gen/lip/a_{h}.wav",
                 "prompt": MAN + ACT[h] + "; natural blinking and slight head movement; static camera, plain flat green screen background stays perfectly uniform and unchanged."}})
json.dump(spans, open("edit/spans.json", "w"), indent=1); json.dump(jobs, open("gen/lip/jobs.json", "w"), indent=1)
for k, s in spans.items(): print(k, s)
print("lip-sync seconds", round(sum(s["n"] for k, s in spans.items() if not s.get("avatar")) / 30, 1), "avatar seconds", round(sum(s["n"] for k, s in spans.items() if s.get("avatar")) / 30, 1))
