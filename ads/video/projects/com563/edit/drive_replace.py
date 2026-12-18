"""Trash files with these names in the COM563 "(in review)" Drive folder (they were uploaded by drive_deliver.py), so a new
version can take their place.   python edit/drive_replace.py COM563-ES-H1.mp4 ..."""
import sys, requests
sys.path.insert(0, "/home/user/claude_code_sam/ads/video/scripts"); import library_pull as L
FOLDER = "1sr-HXa8S1GhPwgKadgXeRdFoRevR2bm2"
for f in L.ls(FOLDER):
    if f["name"] in sys.argv[1:]:
        r = requests.patch(f"https://www.googleapis.com/drive/v3/files/{f['id']}", headers={"Authorization": f"Bearer {L.tok()}"},
                           params={"supportsAllDrives": True}, json={"trashed": True}, timeout=60)
        print(f["name"], r.status_code)
