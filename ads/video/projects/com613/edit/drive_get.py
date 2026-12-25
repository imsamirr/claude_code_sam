"""Download Drive files by id: python edit/drive_get.py <id>=<out path> ..."""
import sys, requests
sys.path.insert(0, "/home/user/claude_code_sam/ads/video/scripts")
from drive_folder import token
H = {"Authorization": f"Bearer {token()}"}
for a in sys.argv[1:]:
    fid, out = a.split("=", 1)
    with requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}", headers=H, params={"alt": "media", "supportsAllDrives": True}, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(out, "wb") as f:
            for c in r.iter_content(1 << 22): f.write(c)
    print("ok", out, flush=True)
