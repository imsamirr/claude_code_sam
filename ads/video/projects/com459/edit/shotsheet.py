"""QA for a rendered cut: writes the planned shot table (build/plan_<H>.csv) and labelled contact sheets, one mid-shot frame per shot
(build/qa/<tag>_<n>.jpg), so every shot can be checked against the words it covers.
    python edit/shotsheet.py H1 out/COM459_H1_preview.mp4 [tag]"""
import csv, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import engine4 as E, edl4
h, video = sys.argv[1], sys.argv[2]; tag = sys.argv[3] if len(sys.argv) > 3 else "v2_" + h
audio, words, off, total = E.timeline_audio(h)
shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
allw = [(w["s"], w["w"]) for sec in [h] + E.BODY_SECS for w in words[sec]]
rows = []
for i, s in enumerate(shots):
    t1 = shots[i + 1]["t0"] if i + 1 < len(shots) else total
    rows.append({"#": i + 1, "start_s": f"{s['t0']:.2f}", "dur_s": f"{t1 - s['t0']:.2f}", "section": s["sec"], "vo_cue": s.get("w"), "file": s["src"], "in_s": s.get("ss", 0),
                 "vo": " ".join(w for st, w in allw if s["t0"] - 0.05 <= st < t1 - 0.05)})
(E.P / "build").mkdir(exist_ok=True)
with open(E.P / "build" / f"plan_{h}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14); tw, th, cols, per = 216, 384, 9, 27
(E.P / "build" / "qa").mkdir(exist_ok=True)
for k in range(0, len(rows), per):
    sheet = Image.new("RGB", (cols * tw, 3 * (th + 50)), "white"); d = ImageDraw.Draw(sheet)
    for j, r in enumerate(rows[k:k + per]):
        t = float(r["start_s"]) + float(r["dur_s"]) * 0.5
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        x, y = (j % cols) * tw, (j // cols) * (th + 50); sheet.paste(Image.frombytes("RGB", (tw, th), raw), (x, y + 50))
        d.text((x + 3, y + 1), f"{r['#']} {float(r['start_s']):.0f}s {r['dur_s']}", font=f, fill="black")
        d.text((x + 3, y + 16), r["vo"][:26], font=f, fill=(170, 0, 0)); d.text((x + 3, y + 32), r["vo"][26:52], font=f, fill=(170, 0, 0))
    sheet.save(E.P / "build" / "qa" / f"{tag}_{k // per}.jpg", quality=80)
d = sorted(float(r["dur_s"]) for r in rows)
print(h, len(rows), "shots", f"total {total:.1f}s", "min", d[0], "median", d[len(d) // 2], "under 1.5 s:", sum(x < 1.5 for x in d), "over 4 s:", [(r["#"], r["dur_s"]) for r in rows if float(r["dur_s"]) > 4])
