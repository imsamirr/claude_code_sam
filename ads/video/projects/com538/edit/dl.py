"""python edit/dl.py <drive_id> <out>  : download one Drive file (resumable-ish)."""
import sys, os, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
fid, out = sys.argv[1], sys.argv[2]
if os.path.exists(out) and os.path.getsize(out) > 0: print("have", out); sys.exit()
r = requests.get(f"{L.API}/{fid}", params={"alt": "media", "supportsAllDrives": True}, headers={"Authorization": f"Bearer {L.tok()}"}, stream=True, timeout=600)
r.raise_for_status()
with open(out + ".part", "wb") as f:
    for c in r.iter_content(1 << 20): f.write(c)
os.rename(out + ".part", out); print("ok", out, os.path.getsize(out))
