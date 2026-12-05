"""Replace the content of files already in a Drive folder of "ComfortWear - Full Video" (new revision, same file id and link; nothing is deleted).
    python edit/drive_replace.py "<folder name>" file1 [file2 ...]      (a file not in the folder yet is reported, not uploaded: use scripts/drive_deliver.py for that)"""
import os, sys, time, requests
PARENT = os.environ.get("CW_FULL_VIDEO_FOLDER", "1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL")
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60); r.raise_for_status(); return r.json()["access_token"]
def ls(folder):
    r = requests.get("https://www.googleapis.com/drive/v3/files", headers={"Authorization": f"Bearer {token()}"}, params={"q": f"'{folder}' in parents and trashed=false",
                     "fields": "files(id,name,mimeType,size)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60); r.raise_for_status(); return r.json()["files"]
force = "--force" in sys.argv; name, files = sys.argv[1], [a for a in sys.argv[2:] if a != "--force"]
fid = [f for f in ls(PARENT) if f["name"] == name and f["mimeType"].endswith("folder")][0]["id"]; have = {f["name"]: f for f in ls(fid)}
for p in files:
    bn = os.path.basename(p); sz = os.path.getsize(p)
    if bn not in have: print("NOT IN FOLDER", bn); continue
    if have[bn].get("size") == str(sz) and not force: print("same size, skipped", bn); continue
    mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip"
    r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{have[bn]['id']}", headers={"Authorization": f"Bearer {token()}", "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                       params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60); r.raise_for_status()
    loc = r.headers["Location"]; off = 0; CH = 64 << 20
    with open(p, "rb") as fh:
        while off < sz:
            fh.seek(off); b = fh.read(CH); end = off + len(b) - 1; q = None
            for a in range(5):
                try:
                    q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=600)
                    if q.status_code in (200, 201, 308): break
                except requests.RequestException: pass
                time.sleep(5 * (a + 1))
            else: raise SystemExit(f"upload failed {bn} at {off}")
            off = sz if q.status_code in (200, 201) else (int(q.headers["Range"].split("-")[1]) + 1 if q.headers.get("Range") else 0)
    print("replaced", bn, f"{sz / 1e6:.0f} MB", flush=True)
print({f["name"]: f.get("size") for f in ls(fid)})
