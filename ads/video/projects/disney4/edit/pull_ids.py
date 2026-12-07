"""Download chosen library files by index entry into lib/<root>/<path>.  python edit/pull_ids.py '<regex on root/path>' [max_mb]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
from pathlib import Path
rx = re.compile(sys.argv[1], re.I); mx = float(sys.argv[2]) if len(sys.argv) > 2 else 400
for x in json.load(open("build/libindex.json")):
    p = x["root"] + "/" + x["path"]
    if not rx.search(p) or not p.lower().endswith((".mp4", ".mov", ".m4v")) or x["size"] > mx * 2**20: continue
    print(L.download(x["id"], Path("lib") / p.replace("\n", " "), x["size"]), p, flush=True)
