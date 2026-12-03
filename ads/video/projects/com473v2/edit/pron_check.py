"""Pronunciation check for sung words (rule 11): two whisper passes + a phoneme recogniser on the word's own audio.
    python edit/pron_check.py podiatr song/body_1.mp3 song/body3a_0.mp3 ..."""
import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
key, files = sys.argv[1].lower(), sys.argv[2:]
def audio(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)
ms = {n: WhisperModel(n, compute_type="int8") for n in ("small.en", "base.en")}
try:
    import torch
    from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor, Wav2Vec2CTCTokenizer
    name = "facebook/wav2vec2-lv-60-espeak-cv-ft"
    fe = Wav2Vec2FeatureExtractor.from_pretrained(name); tok_vocab = json.load(open(__import__("huggingface_hub").hf_hub_download(name, "vocab.json")))
    inv = {v: k for k, v in tok_vocab.items()}; model = Wav2Vec2ForCTC.from_pretrained(name).eval()
    def phon(a):
        with torch.no_grad(): ids = model(fe(a, sampling_rate=16000, return_tensors="pt").input_values).logits.argmax(-1)[0].tolist()
        out = []; prev = None
        for i in ids:
            if i != prev and inv[i] not in ("<pad>", "<s>", "</s>", "<unk>", "|"): out.append(inv[i])
            prev = i
        return " ".join(out)
except Exception as e:
    print("phoneme model unavailable:", e); phon = None
for f in files:
    a = audio(f); print("==", f, f"{len(a) / 16000:.1f} s")
    spots = []
    for n, m in ms.items():
        segs, _ = m.transcribe(a, word_timestamps=True, vad_filter=False, initial_prompt="ComfortWear, podiatrists recommend, plantar fascia, HSA or FSA eligible.")
        W = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
        hits = [(round(s, 2), round(e, 2), w) for s, e, w in W if key in w.lower() or "diatr" in w.lower() or "dietr" in w.lower() or "dye" in w.lower()]
        print("  ", n, "words:", len(W), "hits:", hits)
        if n == "small.en": spots = hits; json.dump([(round(s, 2), round(e, 2), w) for s, e, w in W], open(f.replace(".mp3", "_words.json"), "w"))
    if phon:
        for s, e, w in spots: print("   phonemes", w, "->", phon(a[int(max(0, s - 0.15) * 16000):int((e + 0.25) * 16000)]))
