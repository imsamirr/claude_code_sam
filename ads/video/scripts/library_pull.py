"""ComfortWear Drive footage library, on demand (fresh cloud sessions do not have the ~9 GB local copy).
Uses the Drive API with the GDRIVE_CLIENT_ID / GDRIVE_CLIENT_SECRET / GDRIVE_REFRESH_TOKEN environment variables.

    python ads/video/scripts/library_pull.py tree lib [subpath]          # list folders/files (+ sizes) to choose from
    python ads/video/scripts/library_pull.py pull lib "02_Wide Toe Box"  # download that folder (recursive) if missing
    python ads/video/scripts/library_pull.py pull misc "Dr. Jesse BROLL"
    python ads/video/scripts/library_pull.py find "plus size"            # name search across all roots

Roots (Drive folder ids) -> local dirs (the engine resolves "assets/..." against ads/video/projects/sciatica_v1/):
    assets  the user's assets folder (holds CATEGORIZED LIBRARY, Video Assets, Archive) 1MjBFDPAugU5t9b8e3QmJaFHUk1Yn1NFv
    video   Assets/Video Assets (past ads and raw creator footage) 10cfYFzkY4SDtyz35zBooCRPDpNr4etF-
    lib   CATEGORIZED LIBRARY  1a29naOd7PGboL68BM7m2xvaOH31vB1zu -> sciatica_v1/assets/lib/
    misc  New Content/MISC B-ROLL 1-sQ7w8iXbbFBGFZUtb90Q-YwoumYaRdM -> sciatica_v1/assets/misc/
    new   New Content (creators 2024-2026, YouTube/TikTok pulls) 12_b2FLRfBKPWOUyCXS3mTa62sJ1qUGFy -> sciatica_v1/assets/new/
"""
import os, sys, json, time
from pathlib import Path
import requests
ROOTS = {"assets": "1MjBFDPAugU5t9b8e3QmJaFHUk1Yn1NFv", "video": "10cfYFzkY4SDtyz35zBooCRPDpNr4etF-", "lib": "1a29naOd7PGboL68BM7m2xvaOH31vB1zu", "misc": "1-sQ7w8iXbbFBGFZUtb90Q-YwoumYaRdM", "new": "12_b2FLRfBKPWOUyCXS3mTa62sJ1qUGFy"}
BASE = Path(__file__).resolve().parents[1] / "projects" / "sciatica_v1" / "assets"
API = "https://www.googleapis.com/drive/v3/files"
_tok = None
def tok():
    global _tok
    if not _tok:
        r = requests.post("https://oauth2.googleapis.com/token", data={"client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
                          "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
        r.raise_for_status(); _tok = r.json()["access_token"]
    return _tok
def ls(fid):
    out, pt = [], None
    while True:
        r = requests.get(API, headers={"Authorization": f"Bearer {tok()}"}, params={"q": f"'{fid}' in parents and trashed=false", "pageSize": 1000, "pageToken": pt,
                         "fields": "nextPageToken,files(id,name,mimeType,size)", "supportsAllDrives": True, "includeItemsFromAllDrives": True}, timeout=60)
        r.raise_for_status(); j = r.json(); out += j["files"]; pt = j.get("nextPageToken")
        if not pt: return out
def walk(fid, rel=""):
    for f in ls(fid):
        p = f"{rel}/{f['name']}" if rel else f["name"]
        if f["mimeType"].endswith("folder"): yield from walk(f["id"], p)
        else: yield p, f
def resolve(root, sub):
    fid = ROOTS.get(root, root)
    for part in [x for x in (sub or "").split("/") if x]:
        m = [f for f in ls(fid) if f["name"].strip() == part.strip()]
        if not m: raise SystemExit(f"not found: {part}")
        fid = m[0]["id"]
    return fid
def download(fid, dst, size):
    if dst.exists() and (not size or dst.stat().st_size == int(size)): return "skip"
    dst.parent.mkdir(parents=True, exist_ok=True); tmp = dst.with_suffix(dst.suffix + ".part")
    for a in range(4):
        try:
            with requests.get(f"{API}/{fid}", headers={"Authorization": f"Bearer {tok()}"}, params={"alt": "media", "supportsAllDrives": True}, stream=True, timeout=600) as r:
                r.raise_for_status()
                with open(tmp, "wb") as fh:
                    for ch in r.iter_content(1 << 20): fh.write(ch)
            tmp.rename(dst); return "ok"
        except Exception as e:
            time.sleep(3 * (a + 1)); err = e
    return f"FAIL {err}"
if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    if cmd == "tree":
        root, sub = args[0], (args[1] if len(args) > 1 else "")
        for p, f in walk(resolve(root, sub)): print(f"{int(f.get('size', 0)) / 1e6:8.1f} MB  {p}")
    elif cmd == "pull":
        root, sub = args[0], args[1]
        dst = BASE / root / sub
        for p, f in walk(resolve(root, sub)):
            if not f["name"].lower().endswith((".mp4", ".mov", ".m4v", ".gif", ".mp3", ".wav", ".png", ".jpg", ".jpeg")): continue
            print(download(f["id"], dst / p, f.get("size")), p, flush=True)
    elif cmd == "find":
        q = args[0].lower()
        for root in ROOTS:
            for p, f in walk(ROOTS[root]):
                if q in p.lower(): print(f"{root}: {p}  ({int(f.get('size', 0)) / 1e6:.1f} MB)")
