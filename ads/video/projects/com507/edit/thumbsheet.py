"""Drive thumbnails for index entries whose path matches a regex -> labelled sheets build/ts_<name>_N.jpg
    python edit/thumbsheet.py <name> "<regex>" """
import sys, json, os, re, requests, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
import library_pull as L
from PIL import Image, ImageDraw, ImageFont
name, rx = sys.argv[1], re.compile(sys.argv[2], re.I)
os.makedirs("build/thumbs", exist_ok=True)
d = [x for x in json.load(open("build/libindex.json")) if x["path"].lower().endswith((".mp4", ".mov", ".m4v")) and rx.search(x["root"] + "/" + x["path"])]
def one(x):
    out = f"build/thumbs/{x['id']}.jpg"
    if os.path.exists(out): return 1
    try:
        H = {"Authorization": f"Bearer {L.tok()}"}
        j = requests.get(f"{L.API}/{x['id']}", headers=H, params={"fields": "thumbnailLink,videoMediaMetadata", "supportsAllDrives": True}, timeout=60).json()
        x["dur"] = int(j.get("videoMediaMetadata", {}).get("durationMillis", 0)) / 1000
        if "thumbnailLink" not in j: return 0
        r = requests.get(j["thumbnailLink"].split("=s")[0] + "=s320", headers=H, timeout=60)
        if r.status_code != 200: return 0
        open(out, "wb").write(r.content); return 1
    except Exception as e: return 0
with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(one, d))
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
CW, CH, COLS, ROWS = 170, 250, 10, 5
legend = []
for p in range(0, len(d), COLS * ROWS):
    sh = Image.new("RGB", (CW * COLS, CH * ROWS), (20, 20, 20)); dr = ImageDraw.Draw(sh)
    for k, x in enumerate(d[p:p + COLS * ROWS]):
        cx, cy = (k % COLS) * CW, (k // COLS) * CH; n = p + k
        try:
            im = Image.open(f"build/thumbs/{x['id']}.jpg").convert("RGB"); im.thumbnail((CW - 4, CH - 34)); sh.paste(im, (cx + 2, cy + 2))
        except Exception: pass
        nm = os.path.splitext(x["path"].split("/")[-1])[0]
        dr.text((cx + 2, cy + CH - 32), f"{n} {nm[:22]}", font=f, fill=(255, 255, 0)); dr.text((cx + 2, cy + CH - 18), nm[22:46], font=f, fill=(255, 255, 255))
        legend.append(f"{n}\t{x['root']}/{x['path']}\t{x['size'] >> 20}MB\t{x['id']}")
    sh.save(f"build/ts_{name}_{p // (COLS * ROWS)}.jpg", quality=80)
open(f"build/ts_{name}.tsv", "w").write("\n".join(legend)); print(sum(res), "of", len(d))
