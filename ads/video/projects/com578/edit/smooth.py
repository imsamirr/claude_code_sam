"""Revision 2 (Mica, 2026-12-22: "the podiatrist looks glitchy", "glitchy at the chest zone again. Can we fix when this happens at any
time of the ad?"). Cause, measured: COM55's doctor footage is 24 fps with every 5th frame repeated, v1-v1.3 stretched it to the Spanish
by repeating more frames, and Kie's 25 fps lip-sync was brought to 30 by repeating again (335 of 1,266 doctor frames were repeats).
    python edit/smooth.py clean     -> build/ref_clean.mp4   COM55 0-43.7 s, burned English captions painted out on the doctor frames
                                       (before any interpolation, so no caption ghosts at caption changes)
    python edit/smooth.py conv K..  -> gen/lip/<K>_30.mp4    25 fps lip-sync -> 30 fps by motion interpolation (never frame repeat)
    python edit/smooth.py opener    -> build/open_30.mp4     COM55 frames 0-83 de-juddered (opener A and the whip)
    python edit/smooth.py hook HB.. -> build/hook_<K>_30.mp4 lip-synced face pasted on its own 25 fps background 1:1, then -> 30 fps
The stretched lip-sync sources themselves are made in edit/mk_lip.py (decimate -> stretch -> motion-interpolate to 25 fps)."""
import sys, os, json, subprocess, numpy as np, cv2
W, H = 1080, 1920
MI = "minterpolate=fps={}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def frames(p, vf=None, w=W, h=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p] + (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
def enc(path, fps, w=W, h=H, crf=10):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "medium", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
cmd = sys.argv[1]
if cmd == "clean":
    sys.path.insert(0, "edit"); import build as B
    e = enc("build/ref_clean.mp4", 30)
    for k in range(1311):
        fr = B.REFF[k]
        e.stdin.write((B.clean_caption_band(fr.copy()) if k >= 84 else fr).tobytes())
    e.stdin.close(); e.wait(); print("ref_clean 1311 frames")
elif cmd == "conv":
    for k in sys.argv[2:]:
        run("-i", f"gen/lip/{k}.mp4", "-an", "-vf", MI.format(30) + ",unsharp=3:3:0.35", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", f"gen/lip/{k}_30.mp4"); print(k, "-> 30 fps")
elif cmd == "opener":
    run("-i", "build/ref_clean.mp4", "-frames:v", "90", "-an", "-vf", "decimate=cycle=5," + MI.format(30), "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "build/open_30.mp4"); print("open_30")
elif cmd == "hook":
    SP = json.load(open("edit/spans.json"))
    for k in sys.argv[2:]:
        x, y, w, h = SP[k]["crop"]; bg = frames(f"gen/lip/bg_{k}.mp4"); lf = frames(f"gen/lip/{k}.mp4", f"scale={w}:{h}:flags=area", w, h)
        print(k, "bg frames", len(bg), "lip frames", len(lf))
        m = cv2.GaussianBlur(np.pad(np.ones((h - 40, w - 40), np.float32), 20), (0, 0), 8)[..., None]; m[:, :20] = 1; m[-20:] = 1   # the crop touches the frame's left and bottom edges
        e = enc(f"build/hook_{k}_25.mp4", 25)
        for i in range(len(bg)):
            fr = bg[i].copy(); s = lf[min(i, len(lf) - 1)].astype(np.float32)
            fr[y:y + h, x:x + w] = (fr[y:y + h, x:x + w] * (1 - m) + s * m).astype(np.uint8); e.stdin.write(fr.tobytes())
        e.stdin.close(); e.wait()
        run("-i", f"build/hook_{k}_25.mp4", "-vf", MI.format(30), "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", f"build/hook_{k}_30.mp4")
