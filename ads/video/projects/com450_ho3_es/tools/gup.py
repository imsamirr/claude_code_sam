"""Upload files into one Drive folder (resumable); a file with the same name is replaced in place (same file id).
    python gup.py <folder_id> <files...>"""
import os, sys, time, requests
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status(); return r.json()["access_token"]
fid = sys.argv[1]; H = {"Authorization": f"Bearer {token()}"}
have = {f["name"]: f["id"] for f in requests.get("https://www.googleapis.com/drive/v3/files", headers=H, params={"q": f"'{fid}' in parents and trashed=false",
        "fields": "files(id,name)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60).json()["files"]}
for p in sys.argv[2:]:
    bn = os.path.basename(p); sz = os.path.getsize(p); mt = "video/mp4" if p.endswith(".mp4") else "application/x-subrip"
    if bn in have:
        r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{have[bn]}", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                           params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60)
    else:
        r = requests.post("https://www.googleapis.com/upload/drive/v3/files", headers={**H, "X-Upload-Content-Type": mt, "X-Upload-Content-Length": str(sz)},
                          params={"uploadType": "resumable", "supportsAllDrives": True}, json={"name": bn, "parents": [fid]}, timeout=60)
    r.raise_for_status(); loc = r.headers["Location"]; off = 0; CH = 32 << 20
    with open(p, "rb") as fh:
        while off < sz:
            fh.seek(off); b = fh.read(CH); end = off + len(b) - 1
            for a in range(6):
                try:
                    q = requests.put(loc, headers={"Content-Range": f"bytes {off}-{end}/{sz}"}, data=b, timeout=600)
                    if q.status_code in (200, 201, 308): break
                except requests.RequestException: pass
                time.sleep(5 * (a + 1))
            else: raise SystemExit(f"upload failed {bn} at {off}")
            off = end + 1
    j = q.json() if q.status_code in (200, 201) else {}
    print(bn, sz, "https://drive.google.com/file/d/%s/view" % j.get("id", have.get(bn)), flush=True)
