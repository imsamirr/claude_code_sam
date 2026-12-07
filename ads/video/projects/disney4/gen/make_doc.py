"""The source's podiatrist as an AI avatar, lip-synced to the source's own voice track (Kie kling/ai-avatar-pro, one job at a time with retries).
Keyframes from a clean still of her (gen/keys.json): K_green (flat chroma green, for the hook cut-out and the split under the animation), K_doc (her office, full screen).
    python gen/make_doc.py [names...] -> gen/doc/<name>.wav/.mp4, gen/doc/tasks.json.  Spans are on the NEW timeline (edit/timeline.py)."""
import json, os, subprocess, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../scripts")); import kie
WOMAN = "Woman podiatrist with shoulder-length brown hair in an open white lab coat over a navy scrub top, "
LINES = {  # name: (out t0, out t1, keyframe, acting)
 "D_hook": (0.00, 16.25, "K_green", "speaking straight to camera, direct and conversational with warm urgency, slight head movement"),
 "D_a":    (16.25, 22.97, "K_doc", "speaking straight to camera, firm and confident, shaking her head slightly at first"),
 "D_b":    (22.90, 24.75, "K_green", "explaining to camera in a calm, confident way"),
 "D_c":    (27.30, 36.15, "K_green", "explaining to camera in a calm, confident way with slight head movement"),
 "D_d":    (64.90, 71.45, "K_doc", "speaking straight to camera, encouraging and upbeat"),
 "D_e":    (113.15, 114.80, "K_doc", "speaking straight to camera, upbeat and friendly"),
 "D_f":    (117.10, 124.25, "K_doc", "speaking straight to camera, empathetic at first, then reassuring with a warm smile"),
}
os.makedirs("gen/doc", exist_ok=True)
TF = "gen/doc/tasks.json"; tasks = json.load(open(TF)) if os.path.exists(TF) else {}
imgs = {}
AUD = {}
for h in ("H1", "H2", "H3"):                       # new hooks (edit/hooks.json): the cut-out avatar speaks the new opening line
    if os.path.exists(f"build/hooks/{h}.json"):
        LINES[f"D_hook_{h}"] = (0.0, json.load(open(f"build/hooks/{h}.json"))["dur"] + 0.25, "K_green", "speaking straight to camera, direct and conversational with warm urgency, slight head movement"); AUD[f"D_hook_{h}"] = f"build/audio_{h}.wav"
for name, (s0, s1, key, act) in LINES.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    if os.path.exists(f"gen/doc/{name}.mp4"): continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", AUD.get(name, "build/audio.wav"), "-af", f"afade=t=in:d=0.03,afade=t=out:st={s1 - s0 - 0.06:.3f}:d=0.06", "-ar", "44100", f"gen/doc/{name}.wav"], check=True)
    if key not in imgs: imgs[key] = kie.upload(f"gen/keys/{key}.jpg", "comfortwear/disney4")
    bg = "plain flat green screen background stays perfectly uniform and unchanged" if key == "K_green" else "office background unchanged"
    prompt = WOMAN + f"{act}; natural blinking; hands stay out of frame; static camera, {bg}."
    for attempt in range(4):
        tid = kie.create("kling/ai-avatar-pro", {"image_url": imgs[key], "audio_url": kie.upload(f"gen/doc/{name}.wav", "comfortwear/disney4"), "prompt": prompt})
        tasks[name] = {"task": tid, "key": key, "prompt": prompt, "attempt": attempt, "s0": s0, "s1": s1}; json.dump(tasks, open(TF, "w"), indent=1); print("submitted", name, f"{s1 - s0:.2f}s", tid, flush=True)
        t0 = time.time(); st = None
        while time.time() - t0 < 1800:
            time.sleep(12); st, res = kie.status(tid)
            if st in ("success", "fail"): break
        if st == "success":
            open(f"gen/doc/{name}.mp4", "wb").write(requests.get(res[0][0], timeout=600).content); tasks[name].update(url=res[0][0], credits=res[1]); json.dump(tasks, open(TF, "w"), indent=1); print("done", name, res[1], flush=True); break
        print("FAIL", name, st, res, flush=True); tasks[name]["err"] = str(res); time.sleep(20)
print("credits", sum(t.get("credits") or 0 for t in tasks.values()))
