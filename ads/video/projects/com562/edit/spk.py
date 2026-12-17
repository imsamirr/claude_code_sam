"""Speaker similarity (WeSpeaker ResNet34 onnx, approx. kaldi fbank). python edit/spk.py <ref.wav> s:e,s:e <files...>"""
import sys, numpy as np, librosa, onnxruntime as ort, subprocess, warnings; warnings.filterwarnings("ignore")
S = ort.InferenceSession("/tmp/claude-0/s/817208251711/scratchpad/models/voxceleb_resnet34_LM.onnx")
def load(p, s=0, e=None):
    a = np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    return a[int(s*16000): int(e*16000) if e else None]
def emb(y):
    m = librosa.feature.melspectrogram(y=y*32768, sr=16000, n_fft=512, win_length=400, hop_length=160, n_mels=80, power=2.0, center=False)
    f = np.log(np.maximum(m, 1e-10)).T; f -= f.mean(0)
    e = S.run(None, {"feats": f[None].astype(np.float32)})[0][0]; return e / np.linalg.norm(e)
ref = sys.argv[1]; segs = [tuple(map(float, x.split(":"))) for x in sys.argv[2].split(",")]
R = [emb(load(ref, s, e)) for s, e in segs]; c = np.mean(R, 0); c /= np.linalg.norm(c)
print("real-vs-real:", " ".join(f"{float(R[i]@R[j]):.2f}" for i in range(len(R)) for j in range(i+1, len(R))))
for p in sys.argv[3:]: print(f"{p.split('/')[-1]:16s} sim {float(emb(load(p))@c):.3f}")
