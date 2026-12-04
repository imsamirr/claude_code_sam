"""COM480 "checks before delivery" (animation_kie.md, study 2026-12-02): python edit/checks480.py H1 -> build/checks_H1.json + build/qa/product_sheet.jpg"""
import json, subprocess, sys, statistics as st
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl480v2 as D
h = sys.argv[1] if len(sys.argv) > 1 else "H1"; fin = E.P / "out" / f"COM480_{h}_final.mp4"
audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in D.shots(h)], words, total)
d = [s["n"] / E.FPS for s in shots]; body = d[:-1]
R = {"shots": len(shots), "length_s": round(total, 1), "median_s": round(st.median(body), 2), "p10": round(float(np.percentile(body, 10)), 2), "p90": round(float(np.percentile(body, 90)), 2),
     "under_1s_pct": round(100 * sum(x < 1 for x in body) / len(body), 1), "over_4s_pct": round(100 * sum(x > 4 for x in body) / len(body), 1),
     "cuts_in_first_5s": [round(s["t0"], 2) for s in shots[1:] if s["t0"] < 5], "first_sound_s": words["L01"][0]["s"]}
# camera split (per shot): locked-off = no engine zoom and a locked-off clip; push-in = engine push or a push-in clip; track = following camera
cam = {"static": 0, "push": 0, "track": 0}
for s in shots:
    z = s["fx"].get("zoom", (1, 1)); c = D.CAMS[s["_clip"]]; k = D.KIND[s["_clip"]]
    cam["track" if (c == "T" and k != "still") else "push" if (z[0] != z[1] or (c == "P" and k != "still")) else "static"] += 1
R["camera_pct"] = {k: round(100 * v / len(shots), 1) for k, v in cam.items()}
# caption across the cut: the same caption card is on screen on both sides of the cut
E.set_cuts(h); ch = E.caption_chunks(words, E.secs_for(h)); cuts = [s["t0"] for s in shots[1:]]
across = [any(c["s"] + 0.05 < t < c["e"] - 0.05 for c in ch) for t in cuts]
R["caption_across_cut"] = f"{sum(across)}/{len(cuts)}"; sample = across[::max(1, len(across) // 10)][:10]; R["caption_across_cut_10_strips"] = f"{sum(sample)}/10"
# dissolve test on the rendered master: frames around each cut; a mixed frame is one that sits between the outgoing and incoming picture
if fin.exists():
    w, hh = 96, 170
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w).astype(np.float32); clean = flash = mixed = 0
    for s in shots[1:]:
        f = s["f0"]
        if f + 6 >= len(F): continue
        if s["fx"].get("flash"): flash += 1; continue
        a, b = F[f - 3], F[f + 5]; n = 0
        for k in (f - 1, f, f + 1):
            x = F[k]; da, db = np.abs(x - a).mean(), np.abs(x - b).mean(); dab = np.abs(a - b).mean() + 1e-3
            if da > 0.25 * dab and db > 0.25 * dab and abs(np.abs(x - (a + b) / 2).mean()) < 0.3 * dab: n += 1
        if n >= 1: mixed += 1
        else: clean += 1
    R["cuts"] = {"clean": clean, "white_flash_on_time_jumps": flash, "mixed": mixed, "clean_pct_of_all": round(100 * clean / (clean + flash + mixed), 1), "clean_pct_excluding_flashes": round(100 * clean / max(1, clean + mixed), 1)}
    # loudness per 10 s
    a = audio; seg = [float(np.sqrt(np.mean(a[i:i + 480000] ** 2))) for i in range(0, len(a) - 480000, 480000)]; R["rms_per_10s_min_max"] = [round(min(seg), 3), round(max(seg), 3)]
    # product contact sheet: every shot that shows our shoe close, beside the product photo
    from PIL import Image
    prod = [s for s in shots if s["_clip"] in ("c_steps", "s_hand", "s_slip", "f_arch", "f_heel", "f_toes", "f_tread", "f_wet", "w1_crack", "r_feet", "cta_tap", "cta_toes", "cta_gift", "c_arrive", "s_stand")]
    seen, ims = set(), [Image.open(E.P / "../../../brands/comfortwear/reference/shoe_purple.png").convert("RGB").resize((270, 270))]
    for s in prod:
        if s["_clip"] in seen: continue
        seen.add(s["_clip"]); t = s["t0"] + min(1.0, s["n"] / E.FPS / 2)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(fin), "-frames:v", "1", "-vf", "scale=270:480", "/tmp/_p.png"]); ims.append(Image.open("/tmp/_p.png").convert("RGB"))
    S = Image.new("RGB", (270 * 8, 480 * 2), "white")
    for k, im in enumerate(ims): S.paste(im, ((k % 8) * 270, (k // 8) * 480))
    S.save(E.P / "build" / "qa" / "product_sheet.jpg", quality=90); R["product_shots_on_sheet"] = len(ims) - 1
json.dump(R, open(E.P / "build" / f"checks_{h}.json", "w"), indent=1); print(json.dumps(R, indent=1))
