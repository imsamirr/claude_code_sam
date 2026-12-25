"""Skechers logo boxes are read off this sheet only: each Skechers shot at output framing, one tile every STEP s, 100 px grid in output coordinates, current boxes drawn.
    python edit/logo_grid.py <hook> [step=0.5] [scale=0.5]  -> build/logo_grid_<n>.jpg per shot"""
import sys, json, subprocess, numpy as np, cv2
sys.path.insert(0, "edit"); import build616 as B
hook = sys.argv[1]; step = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5; sc = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
audio, words, total = B.timeline(hook); shots = B.shots_for(hook, words, total); k = 0
for s in shots:
    if s["sec"] != "P3" or "INSOLES" in s["src"] or "7529058" in s["src"]: continue
    f = B.render_shot(s, False); n = s["n"]; tiles = []
    fr = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 1920, 1080, 3)
    for t in np.arange(0, n / 30, step):
        im = fr[min(len(fr) - 1, int(t * 30))].copy()
        for tr in s["o"].get("blurk", []):
            ks = [q for q in tr if len(q) == 5]; lt = min(t, ks[-1][0]); j = max(0, min(len(ks) - 2, next((i for i in range(len(ks) - 1) if ks[i + 1][0] >= lt), len(ks) - 2)))
            k0, k1 = ks[j], ks[min(j + 1, len(ks) - 1)]; u = 0 if k1[0] == k0[0] else min(1, max(0, (lt - k0[0]) / (k1[0] - k0[0]))); cx, cy, bw, bh = [k0[i] + (k1[i] - k0[i]) * u for i in range(1, 5)]
            cv2.rectangle(im, (int(cx - bw / 2), int(cy - bh / 2)), (int(cx + bw / 2), int(cy + bh / 2)), (0, 0, 255), 4)
        for g in range(0, 1920, 100):
            cv2.line(im, (0, g), (1080, g), (0, 255, 255), 1); cv2.putText(im, str(g), (4, g + 24), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        for g in range(0, 1080, 100):
            cv2.line(im, (g, 0), (g, 1920), (0, 255, 255), 1); cv2.putText(im, str(g), (g + 4, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        cv2.putText(im, f"t={t:.1f}", (700, 500), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 0, 255), 4)
        tiles.append(cv2.resize(im[400:1400], None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA))
    cv2.imwrite(f"build/logo_grid_{k}.jpg", np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(k, s["anchor"], round(n / 30, 2), "s", len(tiles), "tiles"); k += 1
