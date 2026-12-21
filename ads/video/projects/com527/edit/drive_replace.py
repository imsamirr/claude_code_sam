"""Replace a Drive file's content in place (same id and link; Drive keeps the old version as a revision).
    python edit/drive_replace.py <file_id> <local_path>"""
import os, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
fid, p = sys.argv[1], sys.argv[2]; sz = os.path.getsize(p)
mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip"
H = {"Authorization": f"Bearer {L.tok()}"}
r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{fid}", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                   params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60); r.raise_for_status()
loc = r.headers["Location"]; off = 0; CH = 64 << 20
with open(p, "rb") as fh:
    while off < sz:
        fh.seek(off); b = fh.read(CH); end = off + len(b) - 1
        for a in range(5):
            try:
                q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=600)
                if q.status_code in (200, 201, 308): break
            except requests.RequestException: pass
            time.sleep(5 * (a + 1))
        else: raise SystemExit("upload failed")
        off = sz if q.status_code in (200, 201) else (int(q.headers["Range"].split("-")[1]) + 1 if q.headers.get("Range") else 0)
m = requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}", headers={"Authorization": f"Bearer {L.tok()}"}, params={"fields": "name,size", "supportsAllDrives": True}).json()
print("replaced", m["name"], m["size"], "local", sz, "OK" if str(sz) == m["size"] else "SIZE MISMATCH")
