"""Upload approved full creatives to Drive: one subfolder per concept inside "ComfortWear - Full Video"
(1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL), resumable uploads, skips files already there with the same size, prints the folder link.
    python ads/video/scripts/drive_deliver.py "COM458 - Hokas and On Cloud are the worst shoes for NYC" out/COM458_H1_final.mp4 ... out/COM458_H1.srt
Env: GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN. Folder name = "<CODE> - <concept from the Notion task title>"."""
import os, sys, time, requests
# Another brand: BRAND_FULL_VIDEO_FOLDER=<its Drive parent folder id> (ads/brands/<brand>/video/brand.md, section 8). Unset = ComfortWear, as before.
PARENT = os.environ.get("BRAND_FULL_VIDEO_FOLDER") or os.environ.get("CW_FULL_VIDEO_FOLDER", "1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL")
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status(); return r.json()["access_token"]
def ls(folder, tok):
    r = requests.get("https://www.googleapis.com/drive/v3/files", headers={"Authorization": f"Bearer {tok}"}, params={"q": f"'{folder}' in parents and trashed=false",
                     "fields": "files(id,name,mimeType,size)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60)
    r.raise_for_status(); return r.json()["files"]
name, files = sys.argv[1], sys.argv[2:]
tok = token(); H = {"Authorization": f"Bearer {tok}"}
ex = [f for f in ls(PARENT, tok) if f["name"] == name and f["mimeType"].endswith("folder")]
if ex: fid = ex[0]["id"]
else:
    r = requests.post("https://www.googleapis.com/drive/v3/files", headers=H, params={"supportsAllDrives": True, "fields": "id"},
                      json={"name": name, "mimeType": "application/vnd.google-apps.folder", "parents": [PARENT]}, timeout=60); r.raise_for_status(); fid = r.json()["id"]
have = {f["name"]: f.get("size") for f in ls(fid, tok)}
for p in files:
    bn = os.path.basename(p); sz = os.path.getsize(p)
    if have.get(bn) == str(sz): print("skip", bn, flush=True); continue
    mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip" if p.endswith(".srt") else "application/octet-stream"
    H = {"Authorization": f"Bearer {token()}"}
    r = requests.post("https://www.googleapis.com/upload/drive/v3/files", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                      params={"uploadType": "resumable", "supportsAllDrives": True}, json={"name": bn, "parents": [fid]}, timeout=60); r.raise_for_status()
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
    print("uploaded", bn, f"{sz / 1e6:.0f} MB", flush=True)
r = requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}", headers={"Authorization": f"Bearer {token()}"}, params={"fields": "webViewLink", "supportsAllDrives": True})
print("FOLDER", r.json()["webViewLink"])
