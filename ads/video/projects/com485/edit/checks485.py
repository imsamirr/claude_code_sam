"""COM485 checks on the finished cut (cartoon-ads/references/checks.md): python edit/checks485.py H1 -> build/checks_H1.json + sheets in build/qa/
Measured here: still images (1), freezes (2), first-frame continuity sheet (4), repeats (6), product sheet (7), pace / cuts / caption-across-cut / clean cuts (13).
Looked at by eye from the sheets this writes: glitches at 3 fps (3), continuity (4), line to picture (5), captions over the subject (9)."""
import json, subprocess, sys, statistics as st
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl485 as D
h = sys.argv[1] if len(sys.argv) > 1 else "H1"; fin = E.P / "out" / f"COM485_{h}_final.mp4"; QA = E.P / "build" / "qa"
audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in D.shots(h)], words, total)
d = [s["n"] / E.FPS for s in shots]; body = d[:-1]
R = {"hook": h, "shots": len(shots), "length_s": round(total, 1), "median_s": round(st.median(body), 2), "p10": round(float(np.percentile(body, 10)), 2), "p90": round(float(np.percentile(body, 90)), 2),
     "under_1s_pct": round(100 * sum(x < 1 for x in body) / len(body), 1), "over_4s_pct": round(100 * sum(x > 4 for x in body) / len(body), 1),
     "cuts_in_first_5s": [round(s["t0"], 2) for s in shots[1:] if s["t0"] < 5], "first_word_s": words[h][0]["s"]}
E.set_cuts(h); ch = E.caption_chunks(words, E.secs_for(h)); cuts = [s["t0"] for s in shots[1:]]
across = [any(c["s"] + 0.05 < t < c["e"] - 0.05 for c in ch) for t in cuts]; R["caption_across_cut"] = f"{sum(across)}/{len(cuts)}"
R["caption_words_max"] = max(len(c["text"].split()) for c in ch); R["caption_words_median"] = st.median(len(c["text"].split()) for c in ch)
use = {}
for s in shots: use.setdefault(s["_clip"], []).append((s["sec"], round(s.get("ss", 0), 1)))
R["clips_used_twice"] = {k: v for k, v in use.items() if len(v) > 1}
w, hh = 96, 170
raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w).astype(np.float32); top = slice(0, int(hh * 0.62))       # compare above the caption band
stills, freezes, clean, flash, mixed = [], [], 0, 0, 0
for s in shots:
    a, b = s["f0"] + 2, min(len(F) - 1, s["f0"] + s["n"] - 2)
    if b <= a: continue
    md = float(np.abs(F[a][top] - F[b][top]).mean()); step = [float(np.abs(F[k][top] - F[k - 1][top]).mean()) for k in range(a + 1, b + 1)]
    if md < 1.2: stills.append((s["i"] + 1, round(s["t0"], 1), s["_clip"], round(s["n"] / E.FPS, 2), round(md, 2)))
    run = best = 0
    for x in step:
        run = run + 1 if x < 0.02 else 0; best = max(best, run)
    if best > 4: freezes.append((s["i"] + 1, round(s["t0"], 1), s["_clip"], best))
for s in shots[1:]:
    f = s["f0"]
    if f + 6 >= len(F): continue
    if s["fx"].get("flash"): flash += 1; continue
    a, b = F[f - 3], F[f + 5]; n = 0
    for k in (f - 1, f, f + 1):
        x = F[k]; da, db = np.abs(x - a).mean(), np.abs(x - b).mean(); dab = np.abs(a - b).mean() + 1e-3
        if da > 0.25 * dab and db > 0.25 * dab and abs(np.abs(x - (a + b) / 2).mean()) < 0.3 * dab: n += 1
    mixed += n >= 1; clean += n == 0
R["still_shots"] = stills; R["freezes_over_4_frames"] = freezes
R["cuts"] = {"clean": clean, "white_flash_time_jump": flash, "mixed": mixed, "clean_pct": round(100 * clean / max(1, clean + flash + mixed), 1)}
seg = [float(np.sqrt(np.mean(audio[i:i + 480000] ** 2))) for i in range(0, len(audio) - 480000, 480000)]; R["vo_rms_per_10s_min_max"] = [round(min(seg), 3), round(max(seg), 3)]
# sheets: first frame of every shot in order (continuity + line to picture + captions), 3 fps glitch sheets, product sheet
def grab(t, size=(216, 384)):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(fin), "-frames:v", "1", "-vf", f"scale={size[0]}:{size[1]}", "/tmp/_c485.png"]); return Image.open("/tmp/_c485.png").convert("RGB")
for n in range(0, len(shots), 40):
    S = Image.new("RGB", (216 * 10, 384 * 4), "white")
    for k, s in enumerate(shots[n:n + 40]): S.paste(grab(s["t0"] + min(0.5, s["n"] / E.FPS / 2)), ((k % 10) * 216, (k // 10) * 384))
    S.save(QA / f"shots_{h}_{n // 40}.jpg", quality=86)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fin), "-vf", "fps=3,scale=144:256,tile=15x6", "-q:v", "5", str(QA / f"glitch3fps_{h}_%02d.jpg")])
PROD = ["h1_master", "h1_tag", "h1_shoe", "r5_unbox", "r5_new", "r5_price", "m_pod", "m_spread", "n_knit", "n_swell", "n_hall", "n_sole", "n_wet", "n_grip", "v_feet", "v_point", "e_guar", "e_tap", "e_card", "h3_boxes"]
ims = [Image.open(E.P / "../../../brands/comfortwear/reference/shoe_black_purple.png").convert("RGB").resize((270, 270)), Image.open(E.P / "../../../brands/comfortwear/reference/shoe_grey_pink.png").convert("RGB").resize((270, 270))]; seen = set()
for s in shots:
    if s["_clip"] in PROD and s["_clip"] not in seen: seen.add(s["_clip"]); ims.append(grab(s["t0"] + min(1.0, s["n"] / E.FPS / 2), (270, 480)))
S = Image.new("RGB", (270 * 8, 480 * 3), "white")
for k, im in enumerate(ims): S.paste(im, ((k % 8) * 270, (k // 8) * 480))
S.save(QA / f"product_{h}.jpg", quality=90); R["product_shots_on_sheet"] = len(ims) - 2
R["our_shoe_subject_seconds"] = round(sum(s["n"] / E.FPS for s in shots if s["_clip"] in set(PROD) - {"h1_master", "n_hall", "n_wet", "e_tap", "m_pod", "v_point", "h3_boxes"}), 1)
json.dump(R, open(E.P / "build" / f"checks_{h}.json", "w"), indent=1); print(json.dumps(R, indent=1))
