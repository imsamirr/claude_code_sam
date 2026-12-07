"""Pull single files from a library folder by name regex: python pull_named.py misc "Others" "<regex>" """
import sys, re
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "scripts"))
import library_pull as L
root, sub, rx = sys.argv[1:4]
fid = L.resolve(root, sub); seen = {}
for f in L.ls(fid):
    if f["mimeType"].endswith("folder") or not re.search(rx, f["name"], re.I): continue
    n = f["name"].replace("/", "_"); seen[n] = seen.get(n, 0) + 1
    if seen[n] > 1:
        st, _, ext = n.rpartition("."); n = f"{st}__{seen[n]}.{ext}" if st else f"{n}__{seen[n]}"
    if "." not in n[-5:]: n += ".mov"
    print(L.download(f["id"], L.BASE / root / sub / n, f.get("size")), n, flush=True)
