"""Dr. Brown (the COM320 avatar) lip-synced to the COM494 voiceover: Kie kling/ai-avatar-pro, one job at a time with retries (COM483 lesson).
Keyframes: gen/keys/K_green.jpg (chroma green, for the hook cut-out), K_doc.jpg (clinic), K_shoe.jpg (holding the pair), all made from frames of the original.
    python gen/make_doc.py [names...]   -> gen/doc/<name>.wav/.mp4, gen/doc/tasks.json, gen/doc/lines.json (take + time span of each clip)"""
import json, os, re, subprocess, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../scripts")); import kie
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
MAN = "Male podiatrist with salt-and-pepper hair and beard in an open white lab coat over a blue button-up shirt, seated on a stool, "
LINES = {  # name: (take, section, first word index, last word (text), keyframe, acting)
 "D_H1a": ("H1", "H1", 0, "this.", "K_green", "speaking straight to camera with warm, friendly urgency, small natural hand gesture"),
 "D_H2a": ("H2", "H2", 0, "feet.", "K_green", "speaking straight to camera, direct and conversational, small natural hand gesture"),
 "D_H3a": ("H3", "H3", 0, "shoes.", "K_green", "speaking straight to camera with a warning tone, shaking his head slightly"),
 "D_H1t": ("H1", "H1", "So", "pack.", "K_doc", "explaining to camera in a confident, friendly way with small natural hand gestures"),
 "D_H2t": ("H2", "H2", "We", "fireworks.", "K_doc", "explaining to camera in a confident, friendly way with small natural hand gestures"),
 "D_H3t": ("H3", "H3", "We", "survive.", "K_doc", "explaining to camera in a confident, friendly way with small natural hand gestures"),
 "D_P6": ("bodyB", "P6", 0, "competition.", "K_shoe", "holding the two black and purple shoes still in his hands and speaking to camera with a warm confident smile; the shoes stay in his hands and keep their shape"),
 "D_P8": ("bodyB", "P8", 0, "pair.", "K_shoe", "holding the two black and purple shoes still in his hands and speaking to camera, upbeat and friendly; the shoes stay in his hands and keep their shape"),
}
T = json.load(open("build/vo_t.json")); TF = "gen/doc/tasks.json"; tasks = json.load(open(TF)) if os.path.exists(TF) else {}
LF = "gen/doc/lines.json"; lines = json.load(open(LF)) if os.path.exists(LF) else {}
imgs = {}
for name, (take, sec, first, last, key, act) in LINES.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    if os.path.exists(f"gen/doc/{name}.mp4"): continue
    ws = T[take]["sections"][sec]; i = first if isinstance(first, int) else next(k for k, w in enumerate(ws) if w["w"] == first)
    e = next(k for k in range(i, len(ws)) if ws[k]["w"] == last)
    s0 = max(0, ws[i]["s"] - 0.12); s1 = min(T[take]["dur"], ws[e]["e"] + 0.30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", f"build/vo/{take}_t.wav", "-af", f"afade=t=in:d=0.03,afade=t=out:st={s1 - s0 - 0.08:.3f}:d=0.08", "-ar", "44100", f"gen/doc/{name}.wav"], check=True)
    lines[name] = {"take": take, "sec": sec, "i": i, "e": e, "s0": round(s0, 3), "s1": round(s1, 3), "key": key}; json.dump(lines, open(LF, "w"), indent=1)
    if key not in imgs: imgs[key] = kie.upload(f"gen/keys/{key}.jpg", "comfortwear/com494")
    bg = "plain flat green screen background stays perfectly uniform and unchanged" if key == "K_green" else "clinic background unchanged"
    prompt = MAN + f"{act}; natural blinking and slight head movement; static camera, {bg}."
    for attempt in range(4):
        tid = kie.create("kling/ai-avatar-pro", {"image_url": imgs[key], "audio_url": kie.upload(f"gen/doc/{name}.wav", "comfortwear/com494"), "prompt": prompt})
        tasks[name] = {"task": tid, "key": key, "prompt": prompt, "attempt": attempt}; json.dump(tasks, open(TF, "w"), indent=1); print("submitted", name, f"{s1 - s0:.2f}s", tid, flush=True)
        t0 = time.time(); st = None
        while time.time() - t0 < 1500:
            time.sleep(12); st, res = kie.status(tid)
            if st in ("success", "fail"): break
        if st == "success":
            open(f"gen/doc/{name}.mp4", "wb").write(requests.get(res[0][0], timeout=600).content); tasks[name].update(url=res[0][0], credits=res[1]); json.dump(tasks, open(TF, "w"), indent=1); print("done", name, res[1], flush=True); break
        print("FAIL", name, st, res, flush=True); tasks[name]["err"] = str(res); time.sleep(20)
print("credits", sum(t.get("credits") or 0 for t in tasks.values()))
