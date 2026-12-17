"""Download index entries (build/libindex.json) whose path matches a regex: python edit/dl_index.py <root> <regex> <outdir>"""
import sys, re, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root, rx, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
sel = [x for x in json.load(open("build/libindex.json")) if x["root"] == root and re.search(rx, x["path"], re.I) and re.search(r"\.(mp4|mov|m4v)$", x["path"], re.I)]
def get(x):
    n = x["path"].split("/")[-1]
    return L.download(x["id"], out / n, x["size"]), n
with ThreadPoolExecutor(4) as ex:
    for st, n in ex.map(get, sel): print(st, n, flush=True)
print("DONE", len(sel))
