"""Spanish lip-sync of the podiatrist's on-camera shots (spanish-ads step 5): Kie volcengine/video-to-video-lip-sync (lite),
video + audio in, same video out with only the mouth changed. One job per doctor shot (vid1/build/doc_shots.json), cut frame-exact
from the original; audio = the final Spanish voice (vid1/build/vo_only.wav) over the same frames. Shots under 2.5 s are padded with
their own frames played backwards (ping-pong) and the result is cut back to the shot.
    python lip.py prep | run | paste"""
import json, os, sys, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import kie
D = "vid1/build/lip"; SH = json.load(open("vid1/build/doc_shots.json")); FPS = 30; MIN = 2.5
def run(*a): subprocess.run(a, check=True)
if sys.argv[1] == "prep":
    secs = 0
    for a, b in SH:
        n = b - a + 1; t0 = a / FPS; d = n / FPS; pad = max(0.0, MIN - d)
        sid = f"D{a:05d}"
        run("ffmpeg", "-v", "error", "-y", "-i", "vid1/reference/ORIGINAL_EN.mp4", "-vf", f"select='between(n\\,{a}\\,{b})',setpts=N/{FPS}/TB" + (f",split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0,trim=duration={d + pad:.3f}" if pad else ""),
            "-an", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", str(FPS), f"{D}/{sid}_src.mp4")
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.4f}", "-t", f"{d:.4f}", "-i", "vid1/build/vo_only.wav", "-af", f"apad=whole_dur={d + pad:.3f}", "-ar", "48000", "-ac", "1", f"{D}/{sid}_es.wav")
        secs += d + pad; print(sid, f"{t0:.2f}+{d:.2f}s pad {pad:.2f}")
    print("billed seconds about", round(secs, 1))
elif sys.argv[1] == "run":
    log = json.load(open(f"{D}/_log.json")) if os.path.exists(f"{D}/_log.json") else {}
    print("balance before", kie.balance())
    for a, b in SH:
        sid = f"D{a:05d}"
        if os.path.exists(f"{D}/{sid}_lip.mp4") or (sid in log and log[sid].get("state") not in ("fail",)): continue
        v = kie.upload(f"{D}/{sid}_src.mp4", "comfortwear/decwk2es"); au = kie.upload(f"{D}/{sid}_es.wav", "comfortwear/decwk2es")
        tid = kie.create("volcengine/video-to-video-lip-sync", {"mode": "lite", "video_url": v, "audio_url": au, "align_audio": True, "align_audio_reverse": True})
        log[sid] = {"task": tid, "state": "submitted"}; json.dump(log, open(f"{D}/_log.json", "w"), indent=1); print("submitted", sid, tid, flush=True)
    t0 = time.time()
    while time.time() - t0 < 3000:
        todo = [s for s, e in log.items() if e["state"] not in ("success", "fail")]
        if not todo: break
        for s in todo:
            st, r = kie.status(log[s]["task"])
            if st == "success":
                url = r[0][0]; log[s].update(state="success", credits=r[1], url=url)
                run("curl", "-sSL", "-o", f"{D}/{s}_lip.mp4", url); print("done", s, r[1], flush=True)
            elif st == "fail": log[s].update(state="fail", msg=str(r)); print("FAIL", s, r, flush=True)
        json.dump(log, open(f"{D}/_log.json", "w"), indent=1); time.sleep(20)
    print("balance after", kie.balance(), "credits", sum(float(e.get("credits") or 0) for e in log.values()))
if sys.argv[1] == "conv":
    # Kie returns 25 fps; the picture is 30 fps: motion-compensated retime to 30 fps, cut to the shot's frame count
    for a, b in SH:
        sid = f"D{a:05d}"; src = f"{D}/{sid}_lip.mp4"; dst = f"{D}/{sid}_lip30.mp4"
        if not os.path.exists(src) or os.path.exists(dst): continue
        run("ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=6,trim=end_frame={b - a + 1}",
            "-an", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", dst)
        print("conv", sid, subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", dst], capture_output=True, text=True).stdout.strip(), "frames, shot", b - a + 1)
if sys.argv[1] == "seq":
    # one job at a time (Kie answered "server busy" to 9 parallel jobs 36 times); each failure waits and resubmits
    log = json.load(open(f"{D}/_log.json")) if os.path.exists(f"{D}/_log.json") else {}
    for a, b in SH:
        sid = f"D{a:05d}"
        for attempt in range(40):
            if os.path.exists(f"{D}/{sid}_lip.mp4"): break
            v = kie.upload(f"{D}/{sid}_src.mp4", "comfortwear/decwk2es"); au = kie.upload(f"{D}/{sid}_es.wav", "comfortwear/decwk2es")
            mode = "basic" if attempt % 2 else "lite"; inp = {"mode": mode, "video_url": v, "audio_url": au}
            if mode == "lite": inp.update(align_audio=True, align_audio_reverse=True)
            tid = kie.create("volcengine/video-to-video-lip-sync", inp)
            log[sid] = {"task": tid, "state": "submitted"}; print("submitted", sid, tid, mode, "attempt", attempt + 1, flush=True)
            while True:
                time.sleep(15); st, r = kie.status(tid)
                if st == "success":
                    log[sid].update(state="success", mode=mode, credits=r[1], url=r[0][0]); run("curl", "-sSL", "-o", f"{D}/{sid}_lip.mp4", r[0][0]); print("done", sid, r[1], flush=True); break
                if st == "fail": log[sid].update(state="fail", msg=str(r)); print("FAIL", sid, r, flush=True); time.sleep(45); break
            json.dump(log, open(f"{D}/_log.json", "w"), indent=1)
    print("credits", sum(float(e.get("credits") or 0) for e in log.values() if e.get("state") == "success"))
