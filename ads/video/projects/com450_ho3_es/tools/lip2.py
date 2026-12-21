"""COM450 Spanish lip-sync (spanish-ads step 5): Kie volcengine/video-to-video-lip-sync, mouth only, one job per podiatrist shot
(ho3/build/lip_jobs.json). Full-frame shots go in as they are (1080x1920). Circle-inset segments ("crop": cx, cy, r at 1080) go in as a
square crop around the circle, outside of the circle filled with flat grey (so b-roll cuts in the corners don't disturb the model),
upscaled 2x; the result is scaled back and pasted inside the circle only. Shots under 2.5 s are padded ping-pong.
    python lip2.py prep | seq | conv"""
import json, os, sys, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import kie
D = "ho3/build/lip"; os.makedirs(D, exist_ok=True); FPS = 30; MIN = 2.5
J = json.load(open("ho3/build/lip_jobs.json"))
def run(*a): subprocess.run(a, check=True)
def vf_for(j, pad, d):
    a, b = j["f0"], j["f1"]
    v = f"select='between(n\\,{a}\\,{b})',setpts=N/{FPS}/TB"
    if j["crop"]:
        cx, cy, r = j["crop"]; s = 2 * r + 16; x0, y0 = cx - s // 2, cy - s // 2
        v += (f",crop={s}:{s}:{x0}:{y0},geq=lum='if(lte(hypot(X-W/2,Y-H/2),{r - 4}),lum(X,Y),128)':cb='if(lte(hypot(X-W/2,Y-H/2),{r - 4}),cb(X,Y),128)'"
              f":cr='if(lte(hypot(X-W/2,Y-H/2),{r - 4}),cr(X,Y),128)',scale={2 * s}:{2 * s}:flags=lanczos")
    if pad: v += f",split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0,trim=duration={d + pad:.3f}"
    return v
if sys.argv[1] == "prep":
    for j in J:
        n = j["f1"] - j["f0"] + 1; d = n / FPS; pad = max(0.0, MIN - d); t0 = j["f0"] / FPS
        run("ffmpeg", "-v", "error", "-y", "-i", "ho3/reference/ORIGINAL_EN.mp4", "-vf", vf_for(j, pad, d), "-an", "-c:v", "libx264", "-crf", "14",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS), f"{D}/{j['id']}_src.mp4")
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.4f}", "-t", f"{d:.4f}", "-i", "ho3/build/vo_only.wav", "-af", f"apad=whole_dur={d + pad:.3f}", "-ar", "48000", "-ac", "1", f"{D}/{j['id']}_es.wav")
        print(j["id"], f"{t0:.2f}+{d:.2f}s pad {pad:.2f}", "crop" if j["crop"] else "", flush=True)
elif sys.argv[1] == "seq":
    lf = f"{D}/_log.json"; log = json.load(open(lf)) if os.path.exists(lf) else {}
    print("balance before", kie.balance(), flush=True)
    for j in J:
        sid = j["id"]
        for attempt in range(40):
            if os.path.exists(f"{D}/{sid}_lip.mp4"): break
            v = kie.upload(f"{D}/{sid}_src.mp4", "comfortwear/com450es"); au = kie.upload(f"{D}/{sid}_es.wav", "comfortwear/com450es")
            mode = "lite" if attempt % 2 else "basic"; inp = {"mode": mode, "video_url": v, "audio_url": au}
            if mode == "lite": inp.update(align_audio=True, align_audio_reverse=True)
            tid = kie.create("volcengine/video-to-video-lip-sync", inp)
            log[sid] = {"task": tid, "state": "submitted", "mode": mode}; print("submitted", sid, mode, tid, "attempt", attempt + 1, flush=True)
            while True:
                time.sleep(15); st, r = kie.status(tid)
                if st == "success":
                    log[sid].update(state="success", credits=r[1]); run("curl", "-sSL", "-o", f"{D}/{sid}_lip.mp4", r[0][0]); print("done", sid, r[1], flush=True); break
                if st == "fail": log[sid].update(state="fail", msg=str(r)); print("FAIL", sid, r, flush=True); time.sleep(45); break
            json.dump(log, open(lf, "w"), indent=1)
    print("credits", sum(float(e.get("credits") or 0) for e in log.values() if e.get("state") == "success"), "balance after", kie.balance())
elif sys.argv[1] == "conv":
    # 25 fps from Kie -> 30 fps (motion-compensated), hold the last frame, cut to the shot; crops scaled back to their 1080 size
    for j in J:
        src, dst = f"{D}/{j['id']}_lip.mp4", f"{D}/{j['id']}_lip30.mp4"
        if not os.path.exists(src) or os.path.exists(dst): continue
        vf = f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=6"
        if j["crop"]: s = 2 * j["crop"][2] + 16; vf += f",scale={s}:{s}:flags=lanczos"
        else: vf += ",scale=1080:1920:flags=lanczos"
        run("ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-an", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", dst)
        print("conv", j["id"], flush=True)
