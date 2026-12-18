"""Restore COM483's sources into this project (same relative paths): python edit/pull483.py
gen/ from Kie URLs, tiktok/ with yt-dlp, assets/ from the Drive library index (build/libindex.json)."""
import csv, json, os, re, subprocess, sys, requests
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "../../scripts"); import drive_folder as d
rows = [r for h in ("H1", "H2", "H3") for r in csv.DictReader(open(f"../com483/delivery/COM483_{h}_asset_sources.csv"))]
files = {r["file"]: r for r in rows}
idx = json.load(open("build/libindex.json")); byp = {(x["root"], x["path"]): x for x in idx}
url = {}
for k, v in json.load(open("../com483/gen/scenes/_kie_log.json")).items():
    if isinstance(v, dict) and v.get("url"): url[f"gen/scenes/{k}.mp4"] = v["url"]
for k, v in json.load(open("../com483/gen/doc/tasks.json")).items(): url[f"gen/doc/{k}.mp4"] = v["url"]
tok = {"t": d.token()}
def get(f):
    if os.path.exists(f) and os.path.getsize(f) > 0: return f, "have"
    os.makedirs(os.path.dirname(f), exist_ok=True)
    if f.startswith("gen/"):
        u = url.get(f) or url.get(f.replace("gen/scenes/V_", "gen/scenes/"))
        if not u: return f, "NO URL"
        open(f, "wb").write(requests.get(u, timeout=300).content); return f, "ok"
    if f.startswith("tiktok/"):
        r = subprocess.run(["yt-dlp", "-q", "--no-warnings", "-o", f, files[f]["url"]], capture_output=True, text=True)
        return f, "ok" if os.path.exists(f) else "FAIL " + r.stderr[-120:]
    m = re.match(r"assets/(new|lib|misc)/(.*)", f)
    x = byp.get((m.group(1), m.group(2))) if m else None
    if not x: return f, "NOT IN INDEX"
    H = {"Authorization": f"Bearer {tok['t']}"}
    with requests.get(f"https://www.googleapis.com/drive/v3/files/{x['id']}", headers=H, params={"alt": "media", "supportsAllDrives": True}, stream=True, timeout=600) as r:
        if r.status_code == 401: tok["t"] = d.token(); return get(f)
        r.raise_for_status()
        with open(f, "wb") as o:
            for c in r.iter_content(8 << 20): o.write(c)
    return f, "ok"
want = [f for f in files if not f.startswith(("gen/doc/D_H",))]
if len(sys.argv) > 1: want = [f for f in want if any(a in f for a in sys.argv[1:])]
with ThreadPoolExecutor(4) as ex:
    for f, st in ex.map(get, want): print(st, f, flush=True)
print("DONE", len(want))
