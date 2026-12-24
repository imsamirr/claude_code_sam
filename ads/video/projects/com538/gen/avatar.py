"""kling/ai-avatar-pro, one job at a time (parallel jobs fail), resumable.  python gen/avatar.py seg1 seg2 ...   (run from the project dir)"""
import json, os, sys, time, requests
sys.path.insert(0, "../../scripts"); sys.path.insert(0, "edit")
import kie, edl538 as E
LOG = "gen/doc/_log.json"; log = json.load(open(LOG)) if os.path.exists(LOG) else {}
def save():
    cur = json.load(open(LOG)) if os.path.exists(LOG) else {}
    cur.update({k: v for k, v in log.items() if k in MINE}); json.dump(cur, open(LOG + ".tmp%d" % os.getpid(), "w"), indent=1); os.replace(LOG + ".tmp%d" % os.getpid(), LOG)
MINE = set()
WHO = {"K_doc": "A male podiatrist in a white doctor's coat and studio headphones sits alone at a podcast table and speaks into the microphone to someone off camera to the right",
       "K_shoe2": "A male podiatrist in a white doctor's coat and studio headphones sits alone at a podcast table, holding a sneaker in both hands, and speaks to someone off camera to the right",
       "K_host": "A woman podcast host in a mustard cardigan and studio headphones sits alone at a podcast table and speaks into the microphone to someone off camera to the left"}
up = {}
for seg in sys.argv[1:]:
    out = f"gen/doc/{seg}.mp4"
    if os.path.exists(out): continue
    lock = f"gen/doc/{seg}.lock"
    if os.path.exists(lock) and open(lock).read() != str(os.getpid()): continue
    open(lock, "w").write(str(os.getpid())); log = json.load(open(LOG)) if os.path.exists(LOG) else {}
    MINE.add(seg); d = E.DOC[seg]; key = d["key"]
    if key not in up: up[key] = kie.upload(f"gen/keys2/{key}_1080.jpg", "comfortwear/com538")
    prompt = f"{WHO[key]}, {d['act']}; natural blinking, natural head movement, lips clearly forming the words; static locked-off camera, the studio background, the microphone and the lighting stay unchanged; nobody else ever enters the frame; no captions, no subtitles, no on-screen text."
    for attempt in range(4):
        e = log.get(seg, {})
        if not e.get("task"):
            try: t = kie.create("kling/ai-avatar-pro", {"image_url": up[key], "audio_url": kie.upload(f"gen/doc/{seg}.wav", "comfortwear/com538"), "prompt": prompt})
            except Exception as ex: print("create failed", seg, ex, flush=True); time.sleep(30); continue
            log[seg] = e = {"task": t, "key": key, "prompt": prompt}; save(); print("submitted", seg, t, flush=True)
        while True:
            time.sleep(12); st, r = kie.status(e["task"])
            if st in ("success", "fail"): break
        if st == "success":
            urls, cr = r; open(out, "wb").write(requests.get(urls[0], timeout=600).content); e.update(url=urls[0], credits=cr); save(); print("done", seg, cr, flush=True); break
        print("FAIL", seg, r, flush=True); log[seg] = {"fails": e.get("fails", 0) + 1, "last_fail": str(r)}; save(); time.sleep(20)
print("credits so far", sum((v.get("credits") or 0) for v in log.values() if isinstance(v, dict)))
