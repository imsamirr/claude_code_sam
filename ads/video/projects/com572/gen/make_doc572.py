"""COM572 v2 doctor: Kie kling/ai-avatar-pro (30 fps, COM483's method) from COM483's keyframes (frame 0 of its own kling clips),
lip-synced to the COM572 takes. User note 2026-12-21: "The AI avatar doctor looks really fake, not smooth" (v1 used volcengine lite, 25 fps).
    python gen/make_doc572.py          -> submits missing spans, polls, writes gen/doc2/<name>.mp4 + gen/doc2/tasks.json"""
import json, os, subprocess, sys, time, requests
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
sys.path.insert(0, "../../scripts"); import kie
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}
STOP = "speaking with urgent authority straight to camera, a firm stop gesture with his raised hand on the word stop"
SPANS = {  # name: (take, last word or None = whole take, keyframe, acting)
 "N_H1": ("H1", None, "K_green", STOP), "N_H2": ("H2", None, "K_green", "speaking with urgent authority straight to camera, counting off the shoes with small hand gestures"),
 "N_H3": ("H3", None, "K_green", "speaking with urgent authority straight to camera, a firm stop gesture with his raised hand when he says podiatrist"),
 "N_P4": ("P4", "$140.", "K_doc", "matter-of-fact, slight nod"), "N_P5": ("P5", "$120.", "K_doc", "matter-of-fact, slight raised eyebrows"),
 "N_P9": ("P9", "shipping.", "K_shoe", "upbeat and friendly, holding the shoe steady in both hands"),
 "N_P10": ("P10x", None, "K_shoe", "friendly call to action, holding the shoe steady in both hands, nodding once"),
}
TF = "gen/doc2/tasks.json"; tasks = json.load(open(TF)) if os.path.exists(TF) else {}
keys = {}
for name, (take, last, key, act) in SPANS.items():
    if name in tasks and not tasks[name].get("fail"): continue
    j = json.load(open(f"build/takes/{take}.json")); ws = j["sections"][take]
    end = j["dur"] if last is None else next(w["e"] for w in ws if w["w"] == last) + 0.15
    wav = f"gen/doc2/{name}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/takes/{take}.wav", "-t", f"{end + 0.25:.3f}", "-af", f"afade=t=out:st={end + 0.1:.3f}:d=0.15", "-ar", "44100", wav], check=True)
    if key not in keys: keys[key] = kie.upload(f"gen/keys/{key}.png", "comfortwear/com572")
    bg = "plain flat green screen background stays perfectly uniform and unchanged" if key == "K_green" else "clinic background unchanged"
    prompt = f"Male podiatrist in a blue scrub cap and light-blue clinic jacket talking to camera, {act}; natural blinking and head movement; static camera, {bg}."
    tid = kie.create("kling/ai-avatar-pro", {"image_url": keys[key], "audio_url": kie.upload(wav, "comfortwear/com572"), "prompt": prompt})
    tasks[name] = {"task": tid, "key": key, "dur": round(end + 0.25, 2), "prompt": prompt}; json.dump(tasks, open(TF, "w"), indent=1)
    print("submitted", name, f"{end + 0.25:.2f}s", flush=True); time.sleep(3)
left = {n for n, t in tasks.items() if not os.path.exists(f"gen/doc2/{n}.mp4") and not t.get("fail")}
while left:
    for n in sorted(left):
        st, r = kie.status(tasks[n]["task"])
        if st == "success":
            open(f"gen/doc2/{n}.mp4", "wb").write(requests.get(r[0][0], timeout=600).content); tasks[n].update(url=r[0][0], credits=r[1]); left.discard(n); print("done", n, r[1], flush=True)
        elif st == "fail": tasks[n]["fail"] = str(r); left.discard(n); print("FAIL", n, r, flush=True)
    json.dump(tasks, open(TF, "w"), indent=1)
    if left: time.sleep(15)
print("credits", sum(t.get("credits") or 0 for t in tasks.values()))
