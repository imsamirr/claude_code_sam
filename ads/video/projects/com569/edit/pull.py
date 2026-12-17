"""python edit/pull.py <names.txt> : download library files (exact path tail match in build/libindex.json) into lib/ (flat, '/'->'__')."""
import json, os, sys, subprocess, concurrent.futures as cf
idx = json.load(open("build/libindex.json")); os.makedirs("lib", exist_ok=True)
names = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
def one(n):
    hits = [f for f in idx if f["path"].endswith(n) and not f["mime"].endswith("folder")]
    if not hits: return f"NOT FOUND {n}"
    f = hits[0]; out = "lib/" + n.split("/")[-1].replace(" ", "_")
    r = subprocess.run(["python", "edit/dl.py", f["id"], out], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()[-120:]
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(one, names): print(r, flush=True)
