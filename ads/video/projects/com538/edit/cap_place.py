"""Caption placement (user 2026-12-21: "Make sure the captions are not hiding the main scenes of the b-roll").
For every shot of a hook's plan: render the framed shot (cached), take 3 frames, and score three caption bands
(top y 520, standard 1360, low 1560; each 860 x 200 px, inside the 4:5 safe area) by what they would cover:
faces (OpenCV YuNet, x4), the shot's subject = high-detail and high-motion regions (gradient energy + frame difference).
The band with the least cover wins; the standard band keeps a 15 % bonus so captions do not jump without reason.
EDL cap / cap_y options override. Writes build/cap_auto.json {anchor|src: y} and build/cap_check_<H>.jpg (every shot with
its caption band drawn) for the visual check.   python edit/cap_place.py H1 [H2 H3]"""
import json, subprocess, sys, numpy as np, cv2
from pathlib import Path
sys.argv, hooks = sys.argv[:1] + ["plan", "H1"], sys.argv[1:] or ["H1"]
import importlib.util; spec = importlib.util.spec_from_file_location("B", str(Path(__file__).parent / "build.py")); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
P = B.P; FACE = cv2.FaceDetectorYN.create("/tmp/claude-0/s/704965301448/scratchpad/models/yunet.onnx", "", (540, 960), 0.6)   # YuNet (OpenCV 5 has no Haar)
BANDS = {1360: (1260, 1460), 1460: (1360, 1560), 1560: (1460, 1640)}   # low bands only (house_style.md: captions stay low; reframe the shot)
def frames(p, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select='not(mod(n\\,{max(1, n // 4)}))',scale=540:960", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)[:4]
auto = json.load(open(P / "build" / "cap_auto.json")) if (P / "build" / "cap_auto.json").exists() else {}
for hook in hooks:
    audio, words, total, takepos = B.timeline(hook); shots = B.shots_for(hook, words, total); tiles = []
    for s in shots:
        if s["src"] in ("END", "STICK"): continue
        f = B.render_shot(s, takepos); fr = frames(f, s["n"]).astype(np.float32); g = fr.mean(3)
        detail = np.zeros((960, 540), np.float32)
        for im in g: detail += np.hypot(cv2.Sobel(im, cv2.CV_32F, 1, 0), cv2.Sobel(im, cv2.CV_32F, 0, 1))
        if len(g) > 1: detail += 2.0 * np.abs(np.diff(g, axis=0)).sum(0)
        detail = cv2.GaussianBlur(detail, (0, 0), 12); detail /= detail.mean() + 1e-6
        faces = np.zeros((960, 540), np.float32)
        for im in fr.astype(np.uint8):
            for d in (FACE.detect(im)[1] if FACE.detect(im)[1] is not None else []):
                x, y, w, h = [max(0, int(v)) for v in d[:4]]; faces[y:y + int(h * 1.3), x:x + w] = 4.0
        score = {}
        for y, (a, b) in BANDS.items():
            reg = slice(a // 2, b // 2), slice(40, 500); score[y] = float((detail[reg] + faces[reg]).mean()) * (0.9 if y == 1460 else 1.0)
        y = min(score, key=score.get); key = s["anchor"] + "|" + s["src"]; auto[key] = y
        o = s["o"]; yy = o.get("cap_y", y)
        t = cv2.resize(fr[len(fr) // 2].astype(np.uint8), (180, 320)); a, b = yy - 100, yy + 100
        cv2.rectangle(t, (13, a // 6), (167, b // 6), (0, 255, 255), 2); cv2.putText(t, f"{s['t']:.1f} {yy}", (3, 12), 0, 0.4, (0, 255, 255), 1); tiles.append(t)
        print(f"{s['t']:6.1f} {Path(s['src']).name[:38]:38s} -> {yy}  " + " ".join(f"{k}:{v:.2f}" for k, v in score.items()), flush=True)
    rows = [np.hstack(tiles[i:i + 10] + [np.zeros_like(tiles[0])] * (10 - len(tiles[i:i + 10]))) for i in range(0, len(tiles), 10)]
    cv2.imwrite(str(P / "build" / f"cap_check_{hook}.jpg"), np.vstack(rows))
json.dump(auto, open(P / "build" / "cap_auto.json", "w"), indent=0)
