"""List or download files in a Drive folder. python gdl.py <folder_id> [outdir]"""
import os, sys, requests
def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                      "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status(); return r.json()["access_token"]
tok = token(); H = {"Authorization": f"Bearer {tok}"}
r = requests.get("https://www.googleapis.com/drive/v3/files", headers=H, params={"q": f"'{sys.argv[1]}' in parents and trashed=false",
    "fields": "files(id,name,mimeType,size,webViewLink)", "supportsAllDrives": True, "includeItemsFromAllDrives": True, "pageSize": 1000}, timeout=60)
r.raise_for_status()
for f in r.json()["files"]:
    print(f["id"], f.get("size"), f["name"], f.get("webViewLink"))
    if len(sys.argv) > 2 and f["name"].startswith("ORIGINAL_"):
        dst = os.path.join(sys.argv[2], f["name"])
        if os.path.exists(dst) and str(os.path.getsize(dst)) == f.get("size"): continue
        with requests.get(f"https://www.googleapis.com/drive/v3/files/{f['id']}", headers=H, params={"alt": "media", "supportsAllDrives": True}, stream=True, timeout=600) as d:
            d.raise_for_status()
            with open(dst, "wb") as o:
                for c in d.iter_content(1 << 20): o.write(c)
        print("  downloaded", os.path.getsize(dst))
