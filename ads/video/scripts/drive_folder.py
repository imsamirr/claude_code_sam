"""Drive helpers for the approve flow (same auth and parent folder as drive_deliver.py).
    python ads/video/scripts/drive_folder.py links  "<folder name>"                 -> folder link + one link per file
    python ads/video/scripts/drive_folder.py rename "<old folder name>" "<new>"     -> renames the folder (its link stays the same)
Masters go up at In Review into "<CODE> - <concept> (in review)" with drive_deliver.py; when every hook is approved the
folder is renamed to "<CODE> - <concept>", so approval needs no re-render and no second upload."""
import os, sys, requests
# Another brand: BRAND_FULL_VIDEO_FOLDER=<its Drive parent folder id> (ads/brands/<brand>/video/brand.md, section 8). Unset = ComfortWear, as before.
PARENT = os.environ.get("BRAND_FULL_VIDEO_FOLDER") or os.environ.get("CW_FULL_VIDEO_FOLDER", "1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL")
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status(); return r.json()["access_token"]
def ls(folder, H):
    r = requests.get("https://www.googleapis.com/drive/v3/files", headers=H, params={"q": f"'{folder}' in parents and trashed=false",
                     "fields": "files(id,name,mimeType,size,webViewLink)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60)
    r.raise_for_status(); return r.json()["files"]
def find(name, H):
    ex = [f for f in ls(PARENT, H) if f["name"] == name and f["mimeType"].endswith("folder")]
    if not ex: sys.exit(f"no folder named {name!r}")
    return ex[0]
if __name__ == "__main__":
    cmd, name = sys.argv[1], sys.argv[2]; H = {"Authorization": f"Bearer {token()}"}; f = find(name, H)
    if cmd == "rename":
        r = requests.patch(f"https://www.googleapis.com/drive/v3/files/{f['id']}", headers=H, params={"supportsAllDrives": True}, json={"name": sys.argv[3]}, timeout=60); r.raise_for_status()
        print("RENAMED", name, "->", sys.argv[3])
    print("FOLDER", f"https://drive.google.com/drive/folders/{f['id']}")
    for x in sorted(ls(f["id"], H), key=lambda x: x["name"]): print(x["name"], x.get("size"), x.get("webViewLink"))
