"""Upload files into the task's Drive folder; a file with the same name is replaced in place (same link).
    python edit/drive_up.py out/COM505_H1_v1_final.mp4 out/COM505_H1_v1.srt ..."""
import os, sys, time, requests
FID = "1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32"
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"], "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60); r.raise_for_status(); return r.json()["access_token"]
def ls():
    r = requests.get("https://www.googleapis.com/drive/v3/files", headers={"Authorization": f"Bearer {token()}"}, params={"q": f"'{FID}' in parents and trashed=false", "fields": "files(id,name,size,webViewLink)", "supportsAllDrives": True, "includeItemsFromAllDrives": True}, timeout=60); r.raise_for_status(); return r.json()["files"]
have = {f["name"]: f["id"] for f in ls()}
for p in sys.argv[1:]:
    bn = os.path.basename(p); sz = os.path.getsize(p); mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip" if p.endswith(".srt") else "text/csv"
    H = {"Authorization": f"Bearer {token()}", "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)}
    if bn in have: r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{have[bn]}", headers=H, params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60)
    else: r = requests.post("https://www.googleapis.com/upload/drive/v3/files", headers=H, params={"uploadType": "resumable", "supportsAllDrives": True}, json={"name": bn, "parents": [FID]}, timeout=60)
    r.raise_for_status(); loc = r.headers["Location"]; off = 0; CH = 64 << 20
    with open(p, "rb") as fh:
        while off < sz:
            fh.seek(off); b = fh.read(CH); end = off + len(b) - 1
            for a in range(5):
                try:
                    q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=600)
                    if q.status_code in (200, 201, 308): break
                except requests.RequestException: pass
                time.sleep(5 * (a + 1))
            else: raise SystemExit("upload failed " + bn)
            off = end + 1
    print("replaced" if bn in have else "uploaded", bn, flush=True)
for f in sorted(ls(), key=lambda f: f["name"]): print(f["name"], f.get("size"), f.get("webViewLink"))
