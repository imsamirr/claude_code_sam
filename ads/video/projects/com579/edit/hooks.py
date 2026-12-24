"""Hook clips (spanish-ads step 5). The presenter's own take is never regenerated: each presenter piece is stretched to the Spanish and
motion-interpolated to 25 fps (the rate the lip-sync returns), split at the background cuts so nothing blends across a cut; her face
crop goes to Kie volcengine lip-sync (mouth only) and is pasted back on its own frame 1:1; one interpolation to 30 fps.
python edit/hooks.py src H1 H2 H3   -> gen/lip/<V>_full25.mp4, src_<V>.mp4 (crop x3), a_<V>.wav, jobs.json
python edit/hooks.py paste H1 ...   -> build/hook_<V>.mp4 (720x1280, 30 fps, English still burned in; render.py covers it)"""
import sys, os, json, subprocess, numpy as np, cv2, soundfile as sf
REF = "reference/COM472_H1_atria.mp4"; W, H = 720, 1280; CUTS = [65, 104, 135]; CROP = (420, 600, 300, 300); UP = 3; SR = 48000
MI = "minterpolate=fps={}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"
os.makedirs("gen/lip", exist_ok=True)
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def frames(p, vf=None, w=W, h=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p] + (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
def enc(path, fps, w=W, h=H, crf=8):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "medium", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
def write(path, fr, fps, w=W, h=H):
    e = enc(path, fps, w, h)
    for f in fr: e.stdin.write(np.ascontiguousarray(f).tobytes())
    e.stdin.close(); e.wait()
def sub(a, b, n, fps, tag):
    """source frames a..b-1 -> n seconds at fps (motion-interpolated unless it is a plain 30 fps copy)"""
    out = f"build/tmp_{tag}.mp4"; L = (b - a) / 30; f = n / L; nf = int(round(n * fps))
    sel = f"select='between(n,{a},{b - 1})',setpts=N/30/TB"
    if fps == 30 and abs(f - 1) < 0.03: run("-i", REF, "-an", "-vf", sel, "-r", "30", "-c:v", "libx264", "-crf", "8", out)
    else: run("-i", REF, "-an", "-vf", f"{sel},setpts={f:.5f}*PTS,{MI.format(fps)}", "-c:v", "libx264", "-crf", "8", out)
    fr = frames(out)
    if len(fr) >= nf: return fr[:nf]
    return np.concatenate([fr, np.repeat(fr[-1:], nf - len(fr), 0)])
def split(p):
    """a piece split at the background cuts, each part with its share of the output time"""
    edges = [p["a"]] + [c for c in CUTS if p["a"] < c < p["b"]] + [p["b"]]; out = []
    for x, y in zip(edges[:-1], edges[1:]): out.append((x, y, p["n"] * (y - x) / (p["b"] - p["a"])))
    return out
cmd, vs = sys.argv[1], sys.argv[2:]
if cmd == "src":
    jobs = []
    for v in vs:
        pl = json.load(open(f"build/plan_{v}.json")); lip = [p for p in pl["hook"] if p.get("lip")]; parts = []; meta = []
        for i, p in enumerate(lip):
            for j, (x, y, n) in enumerate(split(p)):
                fr = sub(x, y, n, 25, f"{v}_{i}_{j}"); meta.append((x, y, n, len(fr))); parts.append(fr)
        full = np.concatenate(parts); t0, t1 = lip[0]["t0"], lip[-1]["t1"]
        # audio: the hook's voice between t0 and t1
        au = np.zeros(int((t1 - t0 + 0.2) * SR))
        for k, t in pl["voice"]:
            if t >= pl["hook_len"] - 0.01: continue
            y, _ = sf.read(f"build/vo/{k}.wav"); s = int((t - t0) * SR)
            if s < 0: y = y[-s:]; s = 0
            y = y[:max(0, len(au) - s)]; au[s:s + len(y)] += y
        au = au[:int(len(full) / 25 * SR)]
        if len(full) < 75:   # a clip under 3 s: play it forward and back for the model, use the forward part only
            full_m = np.concatenate([full, full[::-1], full])[:max(75, len(full))]; au_m = np.concatenate([au, np.zeros(int(len(full_m) / 25 * SR) - len(au))])
        else: full_m, au_m = full, au
        write(f"gen/lip/{v}_full25.mp4", full, 25); x, y, w, h = CROP
        crop = [cv2.resize(f[y:y + h, x:x + w], (w * UP, h * UP), interpolation=cv2.INTER_LANCZOS4) for f in full_m]
        write(f"gen/lip/src_{v}.mp4", crop, 25, w * UP, h * UP); sf.write(f"gen/lip/a_{v}.wav", au_m, SR)
        json.dump(dict(meta=meta, n=len(full), t0=t0, t1=t1), open(f"gen/lip/{v}_meta.json", "w"))
        jobs.append({"id": v, "model": "volcengine/video-to-video-lip-sync", "ext": "mp4", "input": {"mode": "lite", "video_url": f"file:gen/lip/src_{v}.mp4", "audio_url": f"file:gen/lip/a_{v}.wav", "align_audio": True, "align_audio_reverse": True}})
        print(v, "lip frames", len(full), "sent", len(full_m), round(len(full_m) / 25, 2), "s", meta)
    json.dump(jobs, open("gen/lip/jobs.json", "w"), indent=1)
elif cmd == "paste":
    for v in vs:
        pl = json.load(open(f"build/plan_{v}.json")); meta = json.load(open(f"gen/lip/{v}_meta.json")); x, y, w, h = CROP
        bg = frames(f"gen/lip/{v}_full25.mp4"); lf = frames(f"gen/lip/{v}.mp4", f"scale={w}:{h}:flags=area", w, h)
        print(v, "bg", len(bg), "lip", len(lf))
        m = cv2.GaussianBlur(np.pad(np.ones((h - 50, w - 50), np.float32), 25), (0, 0), 9)[..., None]; m[:, -25:] = m[:, -26:-25]   # the crop touches the frame's right edge
        out25 = []
        for i in range(len(bg)):
            fr = bg[i].copy(); s = lf[min(i, len(lf) - 1)].astype(np.float32); fr[y:y + h, x:x + w] = (fr[y:y + h, x:x + w] * (1 - m) + s * m).astype(np.uint8); out25.append(fr)
        write(f"build/hook_{v}_25.mp4", out25, 25)
        # 25 -> 30 per part (never across a cut), then the pieces without a mouth
        lip30 = []; k = 0
        for (a, b, n, nf) in meta["meta"]:
            write("build/tmp_part25.mp4", out25[k:k + nf], 25); k += nf
            run("-i", "build/tmp_part25.mp4", "-vf", MI.format(30), "-c:v", "libx264", "-crf", "8", "build/tmp_part30.mp4"); fr = frames("build/tmp_part30.mp4"); want = int(round(n * 30))
            fr = fr[:want] if len(fr) >= want else np.concatenate([fr, np.repeat(fr[-1:], want - len(fr), 0)]); lip30.append(fr)
        lip30 = np.concatenate(lip30); allf = []; used = False
        for i, p in enumerate(pl["hook"]):
            if p.get("lip"):
                if not used: allf.append(lip30); used = True
            else: allf.append(sub(p["a"], p["b"], p["n"], 30, f"{v}_n{i}"))
        allf = np.concatenate(allf); want = int(round(pl["hook_len"] * 30))
        allf = allf[:want] if len(allf) >= want else np.concatenate([allf, np.repeat(allf[-1:], want - len(allf), 0)])
        write(f"build/hook_{v}.mp4", allf, 30); print(v, "hook frames", len(allf), "want", want)
