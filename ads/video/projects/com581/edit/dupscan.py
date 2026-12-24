"""repeated-frame count: frames whose face/upper-body region is (near) identical to the previous one. python dupscan.py clip a b"""
import sys, subprocess, numpy as np
p, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",p,"-vf","crop=700:700:190:250,scale=350:350,format=gray","-f","rawvideo","-"],capture_output=True).stdout
f = np.frombuffer(raw,np.uint8).reshape(-1,350,350).astype(np.float32)
d = np.abs(np.diff(f,axis=0)).mean((1,2)); med=np.median(d)
dup = d < max(0.15, 0.25*med)
print(p.split('/')[-1], f"{a}-{b}s frames {len(f)} median diff {med:.2f} repeated {int(dup.sum())} ({100*dup.mean():.1f}%)", "jumps", [(i+1, round(float(x),1)) for i,x in enumerate(d) if x>4*med and x>8][:12])
