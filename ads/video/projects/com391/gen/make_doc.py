"""Doctor avatar re-voiced in Spanish: Kie kling/ai-avatar-pro from a caption-free still of the original shot + the Spanish VO take.
    python gen/make_doc.py submit | poll"""
import json, os, subprocess, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../scripts")); import kie
JOBS = {"D_H1": ("doc_b", "H1", "Male podiatrist in a white lab coat, seated in his clinic, speaking to camera with friendly urgency, small natural hand gesture; natural blinking; static camera, clinic background unchanged."),
        "D_B03": ("doc_b", "B03", "Male podiatrist in a white lab coat, seated in his clinic, explaining to camera in a confident, friendly way with small natural hand gestures; natural blinking; static camera, clinic background unchanged."),
        "D_B23": ("doc_c", "B23", "Male podiatrist in a white lab coat, seated in his clinic, holding two black and purple shoes still in his hands and speaking to camera with a warm confident smile; the shoes stay in his hands and keep their shape; natural blinking; static camera, clinic background unchanged.")}
F = "gen/doc_tasks.json"; T = json.load(open(F)) if os.path.exists(F) else {}
if sys.argv[1] == "submit":
    for name, (img, take, prompt) in JOBS.items():
        if name in T and "--force" not in sys.argv: continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/vo/{take}_t.wav", "-af", "apad=pad_dur=0.25", "-ar", "44100", f"gen/{name}.wav"], check=True)
        tid = kie.create("kling/ai-avatar-pro", {"image_url": kie.upload(f"gen/{img}.png", "comfortwear/com391"), "audio_url": kie.upload(f"gen/{name}.wav", "comfortwear/com391"), "prompt": prompt})
        T[name] = {"task": tid}; json.dump(T, open(F, "w"), indent=1); print("submitted", name, tid, flush=True)
else:
    t0 = time.time()
    while time.time() - t0 < 2400:
        left = 0
        for name, e in T.items():
            if os.path.exists(f"gen/{name}.mp4"): continue
            st, res = kie.status(e["task"])
            if st == "success":
                e.update(url=res[0][0], credits=res[1]); open(f"gen/{name}.mp4", "wb").write(requests.get(res[0][0], timeout=300).content); print("done", name, res[1], flush=True)
            elif st == "fail": e["err"] = str(res); print("FAIL", name, res, flush=True)
            else: left += 1
            json.dump(T, open(F, "w"), indent=1)
        if not left: break
        time.sleep(15)
