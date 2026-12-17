"""Replace a Drive file's content in place (same id and link): python edit/drive_replace.py <file_id> <local_path>"""
import os, sys, time, requests
fid, p = sys.argv[1], sys.argv[2]
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60); r.raise_for_status(); return r.json()["access_token"]
sz = os.path.getsize(p); mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip" if p.endswith(".srt") else "text/csv"
r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{fid}", headers={"Authorization": f"Bearer {token()}", "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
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
m = requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}", headers={"Authorization": f"Bearer {token()}"}, params={"fields": "name,size", "supportsAllDrives": True}).json()
print("replaced", m["name"], m["size"], "local", sz, "OK" if str(sz) == m["size"] else "MISMATCH")
