"""Download Drive files by id with the drive_deliver OAuth: python edit/gd.py <file_id> <out> [<file_id> <out> ...]"""
import sys, requests
sys.path.insert(0, __file__.rsplit("/projects/", 1)[0] + "/scripts")
import drive_folder as d
a = sys.argv[1:]
for fid, out in zip(a[::2], a[1::2]):
    H = {"Authorization": f"Bearer {d.token()}"}
    with requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}", headers=H, params={"alt": "media", "supportsAllDrives": True}, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(out, "wb") as f:
            for c in r.iter_content(8 << 20): f.write(c)
    print("got", out, flush=True)
