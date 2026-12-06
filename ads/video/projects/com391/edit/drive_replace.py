"""Replace the content of same-named files in an existing Drive folder (keeps each file's link), upload the ones that are new.
    python edit/drive_replace.py "<folder name under ComfortWear - Full Video>" file1 file2 ..."""
import os, sys, time, requests
PARENT = os.environ.get("CW_FULL_VIDEO_FOLDER", "1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL")
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"], "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60); r.raise_for_status(); return r.json()["access_token"]
def ls(folder, H):
    r = requests.get("https://www.googleapis.com/drive/v3/files", headers=H, params={"q": f"'{folder}' in parents and trashed=false", "fields": "files(id,name,mimeType,size)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60); r.raise_for_status(); return r.json()["files"]
H = {"Authorization": f"Bearer {token()}"}; fold = [f for f in ls(PARENT, H) if f["name"] == sys.argv[1] and f["mimeType"].endswith("folder")]
if not fold: sys.exit("no such folder")
fid = fold[0]["id"]; have = {f["name"]: f for f in ls(fid, H)}
for p in sys.argv[2:]:
    bn = os.path.basename(p); sz = os.path.getsize(p); mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip"; H = {"Authorization": f"Bearer {token()}"}
    if bn in have: r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{have[bn]['id']}", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)}, params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60)
    else: r = requests.post("https://www.googleapis.com/upload/drive/v3/files", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)}, params={"uploadType": "resumable", "supportsAllDrives": True}, json={"name": bn, "parents": [fid]}, timeout=60)
    r.raise_for_status(); loc = r.headers["Location"]; off = 0; CH = 64 << 20
    with open(p, "rb") as fh:
        while off < sz:
            fh.seek(off); b = fh.read(CH); end = off + len(b) - 1
            for a in range(5):
                try:
                    q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=900)
                    if q.status_code in (200, 201, 308): break
                except requests.RequestException: pass
                time.sleep(5 * (a + 1))
            else: sys.exit(f"upload failed {bn} at {off}")
            off = end + 1
    print("replaced" if bn in have else "uploaded", bn, sz, flush=True)
print("FOLDER", f"https://drive.google.com/drive/folders/{fid}")
for f in sorted(ls(fid, {"Authorization": f"Bearer {token()}"}), key=lambda f: f["name"]): print(f["name"], f.get("size"))
