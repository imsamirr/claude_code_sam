"""python edit/pull_lib.py "<root> <path>" ...  -> stock/lib/<path with / as __>"""
import json, sys, os
from pathlib import Path
sys.path.insert(0, "../../scripts"); import library_pull as L
d = json.load(open("build/libindex.json"))
for w in sys.argv[1:]:
    r, p = w.split(" ", 1); m = [x for x in d if x["root"] == r and x["path"] == p]
    if not m: print("NF", w); continue
    out = Path("stock/lib/" + p.replace("/", "__")); print(L.download(m[0]["id"], out, m[0]["size"]), out, flush=True)
