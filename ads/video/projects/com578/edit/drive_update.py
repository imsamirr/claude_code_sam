"""Replace the content of files already in the COM578 Drive folder, keeping their ids (review rows and Notion links stay valid).
python edit/drive_update.py out/COM578-ES-A.mp4 ...   (matches by file name in the folder)"""
import sys, os, requests
def _token():   # same refresh flow as scripts/drive_deliver.py (that script runs on import)
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status(); return r.json()["access_token"]
FOLDER = "1i5VYpumGiYZaMFEUzx2lINbA_rUL4lYd"; tok = _token(); H = {"Authorization": f"Bearer {tok}"}
files = {f["name"]: f for f in requests.get("https://www.googleapis.com/drive/v3/files", headers=H, params={"q": f"'{FOLDER}' in parents and trashed=false", "fields": "files(id,name,size)", "supportsAllDrives": True, "includeItemsFromAllDrives": True}, timeout=60).json()["files"]}
for p in sys.argv[1:]:
    f = files[os.path.basename(p)]; size = os.path.getsize(p)
    r = requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{f['id']}", headers={**H, "X-Upload-Content-Length": str(size)}, params={"uploadType": "resumable", "supportsAllDrives": True}, json={}, timeout=60)
    r.raise_for_status(); up = r.headers["Location"]
    with open(p, "rb") as fh: r2 = requests.put(up, data=fh, headers={"Content-Length": str(size)}, timeout=1800)
    r2.raise_for_status()
    got = requests.get(f"https://www.googleapis.com/drive/v3/files/{f['id']}", headers=H, params={"fields": "size", "supportsAllDrives": True}, timeout=60).json()
    print(os.path.basename(p), f["id"], "local", size, "drive", got.get("size"), "OK" if int(got.get("size", 0)) == size else "MISMATCH", flush=True)
