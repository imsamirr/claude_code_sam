"""Download index entries matching a regex into ../sciatica_v1/assets/<root>/<path>.  python edit/pull_rx.py "<regex>" [--dry]"""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
import concurrent.futures as cf
rx = re.compile(sys.argv[1], re.I); dry = "--dry" in sys.argv
d = [x for x in json.load(open("build/libindex.json")) if x["path"].lower().endswith((".mp4", ".mov", ".m4v")) and rx.search(x["root"] + "/" + x["path"])]
seen, u = set(), []
for x in d:
    if (x["path"].split("/")[-1], x["size"]) in seen: continue
    seen.add((x["path"].split("/")[-1], x["size"])); u.append(x)
print(len(u), "files", sum(x["size"] for x in u) >> 20, "MB")
if dry: sys.exit()
def one(x):
    dst = L.BASE / x["root"] / x["path"].replace(":", "_")
    return L.download(x["id"], dst, x["size"])
with cf.ThreadPoolExecutor(6) as ex: r = list(ex.map(one, u))
print({k: r.count(k) for k in set(map(str, r))})
