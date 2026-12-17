"""Pick the ElevenLabs voice closest to the source ad's narrator: speaker embeddings (wespeaker ResNet34 ONNX) + median pitch.
    python edit/voice_match.py -> build/voice/<name>.mp3, printed ranking"""
import os, subprocess, sys, json, numpy as np, requests, onnxruntime as ort, kaldi_native_fbank as knf
from huggingface_hub import hf_hub_download
VOICES = {"Sarah": "EXAVITQu4vr4xnSDxMaL", "Matilda": "XrExE9yKIg1WjnnlVkGX", "Rachel": "21m00Tcm4TlvDq8ikWAM", "Alice": "Xb7hH8MSUJpSbSDYk0k2", "Charlotte": "XB0fDUnXU5powFXDhCwa",
          "Jessica": "cgSgspJ2msm6clMCkdW9", "Laura": "FGY2WhTYpPnrIDTdsKH5", "Lily": "pFZP5JQG7iQjIQuC4Bku", "Aria": "9BWtsMINqrJLrRacOk9x", "Elli": "MF3mGyEYCl7XYWbV9V6O", "Dorothy": "ThT5KcBeYPX3keUQqHPh", "Grace": "oWAxZDx7w5VEj9dCyTzz", "Emily": "LcfcDJNUP1GQjkzn1xUU", "Freya": "jsCqWAovK2LkecY7zXl4", "Nicole": "piTKgcLEGmPE4e6mEKli", "Domi": "AZnzlk1XvdvUeBnXmlld", "Serena": "pMsXgVXv3BLzUgSXRplE", "River": "SAz9YHcvj6GT2YYXdXww", "Glinda": "z9fAnlkpzviPz146aGWa"}
TEXT = "Day one, most feet survive, but you feel them ache after the day's over. Day two, the foam in those sneakers is flat, and your feet start to swell, so the shoes that fit at breakfast feel like they shrank two sizes."
sess = ort.InferenceSession(hf_hub_download("Wespeaker/wespeaker-voxceleb-resnet34-LM", "voxceleb_resnet34_LM.onnx"))
def pcm(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "quiet"] + (["-ss", str(ss), "-t", str(t)] if ss is not None else []) + ["-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32)
def emb(a):
    o = knf.FbankOptions(); o.frame_opts.dither = 0; o.frame_opts.samp_freq = 16000; o.mel_opts.num_bins = 80; f = knf.OnlineFbank(o); f.accept_waveform(16000, a.tolist()); f.input_finished()
    x = np.array([f.get_frame(i) for i in range(f.num_frames_ready)], np.float32); x -= x.mean(0)
    e = sess.run(None, {sess.get_inputs()[0].name: x[None]})[0][0]; return e / np.linalg.norm(e)
def f0(a):
    out = []
    for i in range(0, len(a) - 640, 320):
        w = a[i:i + 640] * np.hanning(640)
        if np.sqrt((w ** 2).mean()) < 300: continue
        c = np.correlate(w, w, "full")[639:]; lo, hi = 16000 // 400, 16000 // 80; k = lo + int(c[lo:hi].argmax())
        if c[k] > 0.45 * c[0]: out.append(16000 / k)
    return float(np.median(out)) if out else 0
ref_segs = [(0.5, 11.0), (40.0, 18.0), (88.0, 15.0)]
refs = [pcm("build/demucs/htdemucs/src/vocals.wav", s, t) for s, t in ref_segs]; R = [emb(r) for r in refs]; print("source: self-similarity", round(float(R[0] @ R[1]), 3), round(float(R[1] @ R[2]), 3), "median pitch", round(f0(np.concatenate(refs))))
res = []
for name, vid in VOICES.items():
    mp3 = f"build/voice/{name}.mp3"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]}, json={"text": TEXT, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
        if r.status_code != 200: print(name, r.status_code, r.text[:120]); continue
        open(mp3, "wb").write(r.content)
    a = pcm(mp3); e = emb(a); res.append((round(float(np.mean([e @ r for r in R])), 3), name, round(f0(a)), round(len(a) / 16000, 1)))
for r in sorted(res, reverse=True): print(r)
