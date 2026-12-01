"""Flash-frame / stray-cut check on a rendered cut (review note on COM458: "leftover frames flash between clips").
Finds every picture change in the render and compares it with the planned cut times from the asset sheet:
  - a change that is NOT at a planned cut = a cut inside a shot (creator jump cut or leftover frames of the next scene)
  - two changes less than 0.5 s apart = a flash
    python edit/cutcheck.py out/COM459_H1_final.mp4 out/COM459_H1_asset_sources.csv"""
import csv, subprocess, sys
import numpy as np
def changes(path, w=96, h=170, fps=30):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", path, "-vf", f"fps={fps},scale={w}:{h},crop={w}:{int(h*0.55)}:0:{int(h*0.08)}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    hh = int(h * 0.55); F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w, 3).astype(np.float32); n = len(F)   # caption band and top text left out
    d = np.abs(np.diff(F.mean(3), axis=0)).mean((1, 2))
    H = np.array([np.concatenate([np.histogram(f[..., c], 16, (0, 256))[0] for c in range(3)]) for f in F]).astype(np.float32)
    hd = np.array([1 - np.corrcoef(H[i], H[i + 1])[0, 1] for i in range(n - 1)])
    sc = d / (np.median(d) + 1e-3) + 40 * np.nan_to_num(hd)
    return [(i + 1) / fps for i in range(1, n - 2) if sc[i] > 7 and sc[i] == sc[max(0, i - 3):i + 4].max()], n / fps
if __name__ == "__main__":
    video, sheet = sys.argv[1:3]
    rows = list(csv.DictReader(open(sheet))); plan = [float(r["start_s"]) for r in rows]
    ch, dur = changes(video)
    stray = [t for t in ch if min(abs(t - p) for p in plan) > 0.2]
    near = lambda t: min(plan, key=lambda p: abs(t - p))
    flash = [(a, b) for a, b in zip(ch, ch[1:]) if b - a < 0.5 and not (abs(a - near(a)) <= 0.2 and abs(b - near(a)) <= 0.2)]   # the two ends of one dissolve are one cut
    unseen = [p for p in plan[1:] if min(abs(t - p) for t in ch) > 0.25]
    d = np.diff(plan + [dur])
    print(f"{video}: {len(plan)} planned shots, {len(ch)} picture changes; shot length min {d.min():.2f} median {np.median(d):.2f} s; under 1.5 s: {(d < 1.5).sum()}")
    def lab(t):
        r = max((r for r in rows if float(r["start_s"]) <= t + 0.05), key=lambda r: float(r["start_s"])); return f"{t:6.2f}s in shot {r['#']} ({r['section']} '{r['vo_cue']}' {r['file'].split('/')[-1][:38]}, +{t - float(r['start_s']):.2f}s)"
    print("STRAY changes inside a shot:", len(stray)); [print("  ", lab(t)) for t in stray]
    print("FLASHES (two changes < 0.5 s apart):", len(flash)); [print("  ", f"{a:.2f} -> {b:.2f}") for a, b in flash]
    print("planned cuts with no visible change (same-looking shots):", len(unseen), [round(p, 2) for p in unseen])
