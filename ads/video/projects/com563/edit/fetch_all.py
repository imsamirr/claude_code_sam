"""Fetch every source COM483 H2 + body used, into the places engine4 resolves (com563/ for tiktok/ and gen/, sciatica_v1/ for assets/).
python edit/fetch_all.py   (resumable; writes build/fetch.log)"""
import csv, json, os, subprocess, sys, requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
P = Path(__file__).resolve().parents[1]; SCI = P.parent / "sciatica_v1"
sys.path.insert(0, str(P.parents[1] / "scripts")); import library_pull as L
KH = {"Authorization": "Bearer " + os.environ["KIE_AI"]}
rows = list(csv.DictReader(open(P / "reference" / "COM483_H2_asset_sources.csv")))
files = {}
for r in rows: files.setdefault(r["file"], r)
# music bed + all doctor renders (green-screen hook takes are needed for H1-H3 Spanish)
_folder = {}
def drive_dir(parts):
    key = "/".join(parts)
    if key in _folder: return _folder[key]
    root = {"lib": "lib", "misc": "misc", "new": "new"}[parts[0]]; fid = L.ROOTS[root]; i = 1
    while i < len(parts):
        kids = [f for f in L.ls(fid) if f["mimeType"].endswith("folder")]
        m = None
        for j in range(len(parts), i, -1):               # folder names can contain "/" ("Youtube/Tiktok Content")
            nm = "/".join(parts[i:j]).strip()
            m = next((f for f in kids if f["name"].strip() == nm), None)
            if m: i = j; break
        if not m: raise SystemExit(f"no folder {parts[i]} in {key}")
        fid = m["id"]
    _folder[key] = fid; return fid
def kie_url(task):
    d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": task}, headers=KH, timeout=60).json()["data"]
    return json.loads(d["resultJson"])["resultUrls"][0]
def get_url(u, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(u, stream=True, timeout=600) as r:
        r.raise_for_status(); open(dst, "wb").write(r.content)
def one(f):
    r = files.get(f, {})
    try:
        if f.startswith("assets/"):
            dst = SCI / f
            if dst.exists(): return "skip " + f
            parts = f.split("/")[1:]; d = drive_dir(parts[:-1])
            m = next((x for x in L.ls(d) if x["name"].strip() == parts[-1].strip()), None)
            if not m: return "MISSING " + f
            return L.download(m["id"], dst, m.get("size")) + " " + f
        dst = P / f
        if dst.exists(): return "skip " + f
        if f.startswith("tiktok/"):
            dst.parent.mkdir(parents=True, exist_ok=True)
            out = subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "mp4/best", "-o", str(dst), r["url"]], capture_output=True, text=True)
            return ("ok " if dst.exists() else "FAIL " + out.stderr[-200:] + " ") + f
        if f.startswith("gen/doc/"):
            t = json.load(open(P / "gen/doc/tasks.json"))[Path(f).stem]["task"]; get_url(kie_url(t), dst); return "ok " + f
        if f.startswith("gen/scenes/"):
            log = json.load(open(P / "gen/scenes/_kie_log.json")); e = log[Path(f).stem[2:]] if Path(f).stem[2:] in log else log[Path(f).stem]
            u = (e.get("urls") or [None])[0] if isinstance(e.get("urls"), list) else e.get("url")
            get_url(u or kie_url(e["task"]), dst); return "ok " + f
        return "?? " + f
    except Exception as e:
        return f"FAIL {f} {e}"
if __name__ == "__main__":
    want = list(files) + [f"gen/doc/{k}.mp4" for k in ("D_H1", "D_H3")]
    with ThreadPoolExecutor(6) as ex:
        for s in ex.map(one, want): print(s, flush=True)
