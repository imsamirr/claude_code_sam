"""Replace a file in the COM572 "(in review)" Drive folder in place (same file id and link), or upload it if missing.
    python edit/drive_replace.py out/COM572_H1_final.mp4 [...]"""
import os, sys, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../scripts")); import drive_folder as d
NAME = "COM572 - STOP packing Brooks, New Balance, On Clouds for Disney (in review)"
H = {"Authorization": f"Bearer {d.token()}"}; f = d.find(NAME, H); have = {x["name"]: x for x in d.ls(f["id"], H)}
for p in sys.argv[1:]:
    bn = os.path.basename(p); sz = os.path.getsize(p); mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip"
    H = {"Authorization": f"Bearer {d.token()}"}
    if bn in have:
        r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{have[bn]['id']}", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                           params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60)
    else:
        r = requests.post("https://www.googleapis.com/upload/drive/v3/files", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                          params={"uploadType": "resumable", "supportsAllDrives": True}, json={"name": bn, "parents": [f["id"]]}, timeout=60)
    r.raise_for_status(); loc = r.headers["Location"]; off = 0; CH = 64 << 20
    with open(p, "rb") as fh:
        while off < sz:
            fh.seek(off); b = fh.read(CH); end = off + len(b) - 1
            q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=600)
            if q.status_code not in (200, 201, 308): raise SystemExit(f"upload failed {bn} {q.status_code}")
            off = end + 1
    print("replaced" if bn in have else "uploaded", bn, sz, flush=True)
