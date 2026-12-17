"""Drive thumbnails for every indexed video -> build/thumbs/<id>.jpg (one frame per file; coarse search only)."""
import sys, json, os, requests, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
os.makedirs("build/thumbs", exist_ok=True)
d = [x for x in json.load(open("build/libindex_sub.json")) if x["path"].lower().endswith((".mp4", ".mov", ".m4v"))]
def one(x):
    out = f"build/thumbs/{x['id']}.jpg"
    if os.path.exists(out): return 1
    try:
        H = {"Authorization": f"Bearer {L.tok()}"}
        j = requests.get(f"{L.API}/{x['id']}", headers=H, params={"fields": "thumbnailLink,videoMediaMetadata", "supportsAllDrives": True}, timeout=60).json()
        if "thumbnailLink" not in j: return 0
        r = requests.get(j["thumbnailLink"].split("=s")[0] + "=s320", headers=H, timeout=60)
        if r.status_code != 200: return 0
        open(out, "wb").write(r.content); return 1
    except Exception as e: return 0
with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(one, d))
print(sum(res), "of", len(d))
