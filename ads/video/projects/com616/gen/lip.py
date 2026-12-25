"""Doctor lip-sync on Kie kling/ai-avatar-standard (720p, ~10.2 credits/s measured) from the green keyframe gen/doc/D1_key_1080.jpg.
    python gen/lip.py plan            -> build/lip/plan.json + build/lip/<seg>.wav   (hooks: one segment each; body cut in its longest pauses, <= MAXSEG s)
    python gen/lip.py quote           -> seconds and expected credits
    python gen/lip.py run [ids...]    -> submits one job at a time, polls, downloads build/lip/<seg>.mp4 (resumable; tasks.json has task ids + creditsConsumed)"""
import json, os, sys, time, subprocess, requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts")); import kie
D = "build/lip"; os.makedirs(D, exist_ok=True); V = "edit/vo3"; MAXSEG = 13.5; RATE = 10.2
PROMPT = ("A male podiatrist in a white lab coat, alone in the frame, talks warmly and naturally to the camera in English, like he is explaining to a patient; "
          "natural blinking, small natural head nods, relaxed shoulders, mouth clearly forming every word; the flat green screen background stays plain, even green and unchanged; "
          "static camera, no zoom, no captions, no subtitles, no on-screen text.")
ONLY = set(os.environ.get("ONLY", "").split(",")) - {""}
def plan():
    segs = []
    for take in [t for t in ("H1", "H2", "H3", "bodyA", "bodyB") if os.path.exists(f"{V}/{t}_final.json") and (not ONLY or t in ONLY)]:
        j = json.load(open(f"{V}/{take}_final.json")); ws = [w for s in j["sections"].values() for w in s]; dur = j["dur"]
        gaps = [(ws[i + 1]["s"] - ws[i]["e"], (ws[i]["e"] + ws[i + 1]["s"]) / 2) for i in range(len(ws) - 1)]
        cuts = [0.0, dur]
        while True:
            cuts.sort(); long = [(b - a, a, b) for a, b in zip(cuts, cuts[1:]) if b - a > MAXSEG]
            if not long: break
            _, a, b = max(long)
            cand = [(g, t) for g, t in gaps if a + 4 < t < b - 4 and g > 0.25]
            if not cand: cand = [(g, t) for g, t in gaps if a + 3 < t < b - 3]
            mid = (a + b) / 2; g, t = max(cand, key=lambda c: c[0] - 0.04 * abs(c[1] - mid)); cuts.append(round(t, 3))
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            n = f"{take}_{k:02d}"; segs.append({"id": n, "take": take, "s": a, "e": b})
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f"{V}/{take}_final.wav", "-ar", "44100", "-ac", "1", f"{D}/{n}.wav"], check=True)
    json.dump({"segs": segs}, open(f"{D}/plan.json", "w"), indent=1)
    tot = sum(s["e"] - s["s"] for s in segs); print(len(segs), "segments", round(tot, 1), "s, expected credits", round(tot * RATE))
    for s in segs: print(s["id"], round(s["s"], 2), round(s["e"], 2), round(s["e"] - s["s"], 2))
def run(only):
    segs = json.load(open(f"{D}/plan.json"))["segs"]; TF = f"{D}/tasks.json"; tasks = json.load(open(TF)) if os.path.exists(TF) else {}
    def save(): json.dump(tasks, open(TF + ".tmp", "w"), indent=1); os.replace(TF + ".tmp", TF)
    img = tasks.get("_img") or kie.upload("gen/doc/D1_key_1080.jpg", "comfortwear/com616"); tasks["_img"] = img; save()
    for s in segs:
        n = s["id"]
        if (only and n not in only) or os.path.exists(f"{D}/{n}.mp4") or (n in tasks and "fail" not in tasks[n] and not only): continue
        for a in range(6):
            r = requests.post(f"{kie.API}/jobs/createTask", headers=kie.H, json={"model": "kling/ai-avatar-standard", "input": {"image_url": img, "audio_url": kie.upload(f"{D}/{n}.wav", "comfortwear/com616"), "prompt": PROMPT}}, timeout=60).json()
            print("submit", n, r.get("code"), r.get("msg"), flush=True)
            if r.get("code") == 200: tasks[n] = {"task": r["data"]["taskId"], "dur": round(s["e"] - s["s"], 2)}; save(); break
            time.sleep(20)
        time.sleep(3)
    left = {n for n in tasks if not n.startswith("_") and not os.path.exists(f"{D}/{n}.mp4") and "fail" not in tasks[n]}; t0 = time.time()
    while left and time.time() - t0 < 7000:
        for n in sorted(left):
            try: st, res = kie.status(tasks[n]["task"])
            except Exception as e: print("poll err", e, flush=True); continue
            if st == "success":
                open(f"{D}/{n}.mp4", "wb").write(requests.get(res[0][0], timeout=600).content); tasks[n].update(url=res[0][0], credits=res[1]); left.discard(n); print("done", n, res[1], flush=True)
            elif st == "fail": tasks[n]["fail"] = str(res); left.discard(n); print("FAIL", n, res, flush=True)
        save(); time.sleep(20) if left else None
    print("credits", round(sum(t.get("credits") or 0 for n, t in tasks.items() if not n.startswith("_")), 1), "left", sorted(left), "failed", [n for n, t in tasks.items() if not n.startswith("_") and "fail" in t], flush=True)
if sys.argv[1] == "plan": plan()
elif sys.argv[1] == "run": run(set(sys.argv[2:]))
