"""First-frame / last-frame clips (Kling 3.0 pro, 5 s, silent): python edit/tools/chain.py [ids] -> gen2/V_<id>.mp4 from gen2/jobs_chain.json
Each clip starts on one keyframe and ends on the next, so the foot scenes play as one camera move."""
import json, sys, time, requests
from pathlib import Path
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P.parents[1] / "scripts"))
import kie
G = P / "gen2"; jobs = [j for j in json.load(open(G / "jobs_chain.json")) if (not sys.argv[1:] or j["id"] in sys.argv[1:]) and not (G / f"{j['id']}.mp4").exists()]
logf = G / "_chain_log.json"; log = json.load(open(logf)) if logf.exists() else {}
for j in jobs:
    a, b = kie.upload(str(G / f"{j['first']}.png"), "comfortwear/com485"), kie.upload(str(G / f"{j['last']}.png"), "comfortwear/com485")
    tid = kie.create("kling-3.0/video", {"prompt": j["prompt"], "image_urls": [a, b], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False})
    log[j["id"]] = {"task": tid, "prompt": j["prompt"]}; json.dump(log, open(logf, "w"), indent=1); print("submitted", j["id"], tid, flush=True)
pend = list(jobs); t0 = time.time()
while pend and time.time() - t0 < 2400:
    time.sleep(10)
    for j in list(pend):
        st, res = kie.status(log[j["id"]]["task"])
        if st == "success":
            (G / f"{j['id']}.mp4").write_bytes(requests.get(res[0][0], timeout=300).content); log[j["id"]].update(credits=res[1], url=res[0][0]); pend.remove(j); print("done", j["id"], res[1], flush=True)
        elif st == "fail": log[j["id"]]["err"] = str(res); pend.remove(j); print("FAIL", j["id"], res, flush=True)
    json.dump(log, open(logf, "w"), indent=1)
print("pending", [j["id"] for j in pend])
