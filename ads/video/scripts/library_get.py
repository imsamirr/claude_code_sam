"""Pull single files from the Drive library (library_pull.py pulls whole folders).
    python ads/video/scripts/library_get.py "assets/lib/02_Wide Toe Box/OSCS_Wide Toe Box 01.mov" "assets/misc/Seniors/x.mov" ...
    python ads/video/scripts/library_get.py --folder <drive folder id> <local dir>      # every file in a Drive folder"""
import sys
from pathlib import Path
import library_pull as L
def get(rel):
    parts = rel.split("/"); assert parts[0] == "assets" and parts[1] in L.ROOTS, rel
    fid = L.ROOTS[parts[1]]
    for i, part in enumerate(parts[2:]):
        m = [f for f in L.ls(fid) if f["name"].strip() == part.strip()]
        if not m: return f"NOT FOUND {part}"
        f = m[0]; fid = f["id"]
    return L.download(fid, L.BASE.parent / rel, f.get("size"))
if __name__ == "__main__":
    if sys.argv[1] == "--folder":
        for f in L.ls(sys.argv[2]): print(L.download(f["id"], Path(sys.argv[3]) / f["name"], f.get("size")), f["name"], f.get("size"), flush=True)
    else:
        for rel in sys.argv[1:]: print(get(rel), rel, flush=True)
