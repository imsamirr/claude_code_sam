"""Revana helper for COM508 (Revana is reached through its MCP connector only, so this script prepares batch items and records results; the calls are made in the session).
  python edit/rev.py kf  <id,id,...>        -> prints the JSON items for generate_video_batch (keyframes: nano-banana-2, 2K, 9:16)
  python edit/rev.py vid <id,id,...>        -> prints items for video clips (first_frame = the keyframe's Revana link)
  python edit/rev.py add <key> <gen_id> <download_url> <usd>   -> records a result in gen/_revana.json and downloads it to gen/<key>.(jpg|mp4)
Spend per job is kept in gen/_revana.json (usd); re-rolls are appended to gen/_revana_log.json."""
import json, subprocess, sys, time
from pathlib import Path
P = Path(__file__).resolve().parent.parent; G = P / "gen"; DB = G / "_revana.json"; LOG = G / "_revana_log.json"
db = json.load(open(DB)) if DB.exists() else {}
def url(k):
    k = k.lstrip("@")
    if k not in db: raise SystemExit(f"no Revana link for {k}")
    return db[k]["url"]
def items(kind, ids):
    jobs = {j["id"]: j for j in json.load(open(G / ("jobs_kf.json" if kind == "kf" else "jobs_vid.json")))}
    out = []
    for i in ids:
        j = jobs[i]
        if kind == "kf":
            out.append({"model": "nano-banana-2", "resolution": "2K", "aspect_ratio": "9:16", "prompt": j["prompt"], "reference_images": [url(r) for r in j["refs"]]} if j["refs"] else
                       {"model": "nano-banana-2", "resolution": "2K", "aspect_ratio": "9:16", "prompt": j["prompt"]})
        else:
            it = {"model": j["model"], "resolution": "720p", "aspect_ratio": "9:16", "duration": j["dur"], "prompt": j["prompt"], "first_frame": url(j["first"])}
            if j.get("last"): it["end_frame"] = url(j["last"])
            if j["model"] == "kling-3.0": it["audio"] = False
            out.append(it)
    return out
if __name__ == "__main__":
    a = sys.argv[1]
    if a in ("kf", "vid"):
        print(json.dumps(items(a, sys.argv[2].split(","))))
    elif a == "add":
        k, gid, u, usd = sys.argv[2:6]
        if k in db: json.dump(json.load(open(LOG)) + [db[k]] if LOG.exists() else [db[k]], open(LOG, "w"), indent=1)
        db[k] = {"id": gid, "url": u, "usd": float(usd), "t": time.strftime("%Y-%m-%dT%H:%M:%S")}; json.dump(db, open(DB, "w"), indent=1)
        ext = "mp4" if k.startswith("V_") else "jpg"
        subprocess.run(["curl", "-sL", "-o", str(G / f"{k}.{ext}"), u], check=True)
        if ext == "jpg": subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", str(G / f"{k}.jpg"), str(G / f"{k}.png")])
        print(k, "ok", (G / f"{k}.{ext}").stat().st_size)
    elif a == "spend":
        print(round(sum(v["usd"] for v in db.values()) + sum(v["usd"] for v in (json.load(open(LOG)) if LOG.exists() else [])), 2))
