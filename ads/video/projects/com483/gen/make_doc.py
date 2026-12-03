"""AI podiatrist (same avatar as the original COM387 ad) lip-synced to our VO with Kie kling/ai-avatar-pro.
    python make_doc.py [names...]   -> doc/<name>.wav, doc/tasks.json, doc/doctor_lines.json; then python make_doc.py --poll"""
import json, os, re, subprocess, sys, time, requests
E = "../edit/vo3"; K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
LINES = {  # name: (take, section, first words, last word, keyframe, acting)
 "D_H1": ("H1", "H1", "If you're packing", "two.", "K_green", "speaking with urgent authority straight to camera, a firm stop gesture with his raised hand on the word stop"),
 "D_H2": ("H2", "H2", "If you're a", "two.", "K_green", "speaking with urgent authority straight to camera, a firm stop gesture with his raised hand on the word stop"),
 "D_H3": ("H3", "H3", "If you're a", "two.", "K_green", "speaking with urgent authority straight to camera, a firm stop gesture with his raised hand on the word stop"),
 "D_P1": ("bodyA", "P1", "When you take", "walking.", "K_doc", "explaining seriously, small open-hand gesture"),
 "D_P3": ("bodyA", "P3", "First up, On", "$150.", "K_doc", "introducing the first item, matter-of-fact, small hand gesture"),
 "D_P4": ("bodyA", "P4", "Next, we tested", "$165.", "K_doc", "matter-of-fact, slight nod"),
 "D_P5": ("bodyA", "P5", "Then we tested", "$80.", "K_doc", "matter-of-fact, slight raised eyebrows"),
 "D_P6": ("bodyB", "P6", "Then we tested", "day.", "K_shoe", "warm and confident, smiling, holding the shoe steady in both hands and glancing down at it once"),
 "D_P9": ("bodyC", "P9", "Right now, ComfortWear's", "shipping.", "K_shoe", "upbeat and friendly, holding the shoe steady in both hands"),
 "D_P10": ("bodyC", "P10", "Tap the link", "discount.", "K_shoe", "friendly call to action, holding the shoe steady in both hands, nodding once"),
}
def up(path):
    return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")},
                         data={"uploadPath": "comfortwear/com483", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
TF = "doc/tasks.json"; tasks = json.load(open(TF)) if os.path.exists(TF) else {}
if "--poll" in sys.argv:
    left = {n for n, t in tasks.items() if not os.path.exists(f"doc/{n}.mp4")}
    while left:
        for n in sorted(left):
            d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tasks[n]["task"]}, headers=H, timeout=60).json().get("data") or {}
            if d.get("state") == "success":
                u = json.loads(d["resultJson"])["resultUrls"][0]; open(f"doc/{n}.mp4", "wb").write(requests.get(u, timeout=600).content)
                tasks[n].update(url=u, credits=d.get("creditsConsumed")); left.discard(n); print("done", n, d.get("creditsConsumed"), flush=True)
            elif d.get("state") == "fail": tasks[n]["fail"] = d.get("failMsg"); left.discard(n); print("FAIL", n, d.get("failMsg"), flush=True)
        json.dump(tasks, open(TF, "w"), indent=1); time.sleep(10) if left else None
    print("credits", sum(t.get("credits") or 0 for t in tasks.values())); sys.exit()
imgs = {}; out = json.load(open("doc/doctor_lines.json")) if os.path.exists("doc/doctor_lines.json") else {}
for name, (take, sec, first, last, key, act) in LINES.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    ws = json.load(open(f"{E}/{take}_final.json"))["sections"][sec]; toks = [norm(t) for t in first.split()]
    i = next(k for k in range(len(ws)) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks)
    e = next(k for k in range(i, len(ws)) if ws[k]["w"] == last)
    s0, s1 = max(0, ws[i]["s"] - 0.10), ws[e]["e"] + 0.30
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", f"{E}/{take}_final.wav", "-af", "afade=t=out:st=%.3f:d=0.1" % (s1 - s0 - 0.1), "-ar", "44100", f"doc/{name}.wav"], check=True)
    if key not in imgs: imgs[key] = up(f"keys/{key}.png")
    bg = "plain flat green screen background stays perfectly uniform and unchanged" if key == "K_green" else "clinic background unchanged"
    prompt = f"Male podiatrist in a blue scrub cap and light-blue clinic jacket talking to camera, {act}; natural blinking and head movement; static camera, {bg}."
    t = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": "kling/ai-avatar-pro", "input": {"image_url": imgs[key], "audio_url": up(f"doc/{name}.wav"), "prompt": prompt}}, timeout=60).json()
    print(name, f"{s1 - s0:.2f}s", t.get("code"), t.get("msg"), flush=True)
    tasks[name] = {"task": t["data"]["taskId"], "key": key, "prompt": prompt}; json.dump(tasks, open(TF, "w"), indent=1)
    out[name] = {"take": take, "sec": sec, "word": i, "last": e, "s0": round(s0, 3), "s1": round(s1, 3)}
json.dump(out, open("doc/doctor_lines.json", "w"), indent=1)
