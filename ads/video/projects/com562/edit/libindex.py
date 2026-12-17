"""One walk of the Drive library (names, ids, sizes only) -> build/libindex.json.  python edit/libindex.py"""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
import library_pull as L
out = []
for root in ("new", "lib", "misc", "video"):
    try:
        for p, f in L.walk(L.ROOTS[root]):
            out.append({"root": root, "path": p, "id": f["id"], "size": int(f.get("size") or 0), "mime": f["mimeType"]})
            if len(out) % 500 == 0:
                json.dump(out, open("build/libindex.json", "w")); print(len(out), flush=True)
    except Exception as e: print("ERR", root, e, flush=True)
json.dump(out, open("build/libindex.json", "w")); print("done", len(out), flush=True)
