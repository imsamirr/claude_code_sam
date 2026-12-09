"""median pitch (Hz) and 5-95 % range (semitones) of a voice: python pitch.py file [seconds]"""
import subprocess, sys, numpy as np, librosa
def f0(path, t=40):
    pcm = subprocess.run(["ffmpeg","-v","quiet","-t",str(t),"-i",path,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    f,v,_ = librosa.pyin(a, fmin=70, fmax=450, sr=16000, frame_length=1024)
    f = f[v & ~np.isnan(f)]
    return round(float(np.median(f))), round(float(12*np.log2(np.percentile(f,95)/np.percentile(f,5))),1)
if __name__ == "__main__":
    for p in sys.argv[1:]: print(p, f0(p))
