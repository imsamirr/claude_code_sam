"""After the Kie jobs (spanish-ads step 5, order 4-5): python edit/smooth.py conv D1 D2 D3 D4 -> gen/lip/<K>_30.mp4 (25 fps lip-sync
-> 30 fps by motion interpolation, never frame repeat) · python edit/smooth.py pip -> build/pip_30.mp4 + build/pip_matte.npy (hook 1:
the lip-synced corner at 30 fps and a person matte per frame, isnet, so only Dr. Brown is pasted over the stretched b-roll)
· python edit/smooth.py av H2 H3 -> gen/av/<H>_30.mp4 (the avatar clips at 30 fps)"""
import sys, subprocess, numpy as np
MI = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
c = sys.argv[1]
if c == "conv":
    for k in sys.argv[2:]: run("-i", f"gen/lip/{k}.mp4", "-an", "-vf", MI + ",scale=1080:1920:flags=lanczos,unsharp=3:3:0.35", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"gen/lip/{k}_30.mp4"); print(k, "-> 30 fps")
elif c == "av":
    for k in sys.argv[2:]:
        fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=avg_frame_rate,width,height", "-of", "csv=p=0", f"gen/av/{k}.mp4"], capture_output=True, text=True).stdout.strip(); print(k, fps)
        run("-i", f"gen/av/{k}.mp4", "-an", "-vf", (MI if not fps.endswith("30/1") else "null"), "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"gen/av/{k}_30.mp4")
elif c == "pip":
    from rembg import remove, new_session
    from PIL import Image
    import cv2
    run("-i", "gen/lip/PIP.mp4", "-an", "-vf", MI + ",scale=480:690:flags=area", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "build/pip_30.mp4")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "build/pip_30.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 690, 480, 3); s = new_session("isnet-general-use"); out = []
    for f in fr:
        a = np.asarray(remove(Image.fromarray(f).resize((960, 1380), Image.LANCZOS), session=s, only_mask=True).resize((480, 690), Image.LANCZOS)).astype(np.float32) / 255
        a = cv2.GaussianBlur((a > 0.5).astype(np.float32), (0, 0), 2.0); out.append(a)
    m = np.stack(out); m = (m + np.roll(m, 1, 0) + np.roll(m, -1, 0)) / 3 if len(m) > 2 else m      # steady the edge over time
    np.save("build/pip_matte.npy", m.astype(np.float32)); print("pip", len(fr), "frames")
