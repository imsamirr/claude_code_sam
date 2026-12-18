"""Output time -> SOURCE time through the timeline's stretched spans; base picture render (no overlays).
python edit/warp.py H1 -> build/H1/base.mp4 (720x1280, 30 fps, picture only; H2 hook span left black)"""
import json, sys, cv2, numpy as np, subprocess
FPS=30
def load(H): return json.load(open(f"build/{H}/timeline.json"))
def src_t(tl,T):
    for s in tl["segments"]:
        if s["kind"]=="src" and s["T0"]<=T<s["T1"]: return s["a"]+(T-s["T0"])/s["f"]
        if s["kind"]=="h2hook" and s["T0"]<=T<s["T1"]: return None
    return tl["segments"][-1]["b"]-1/FPS
def out_t(tl,t):
    for s in tl["segments"]:
        if s["kind"]=="src" and s["a"]<=t<=s["b"]: return s["T0"]+(t-s["a"])*s["f"]
def frame_map(tl):
    n=int(round(tl["dur"]*FPS)); return [ (None if (x:=src_t(tl,(i+0.5)/FPS)) is None else min(int(x*FPS),4092)) for i in range(n)]
if __name__=="__main__":
    H=sys.argv[1]; tl=load(H); fm=frame_map(tl)
    cap=cv2.VideoCapture("reference/SOURCE.mp4"); cur=-1; fr=None
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","720x1280","-r","30","-i","-","-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p",f"build/{H}/base.mp4"],stdin=subprocess.PIPE)
    blank=np.zeros((1280,720,3),np.uint8)
    for k in fm:
        if k is None: p.stdin.write(blank.tobytes()); continue
        while cur<k:
            ok,f=cap.read()
            if not ok: break
            fr=f; cur+=1
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); print(H,len(fm),"frames")
