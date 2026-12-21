"""Word timings of a voice stem: python words.py <k>  -> <k>/build/words.json [[start, end, word], ...] (faster-whisper small.en)"""
import sys, json, librosa
from faster_whisper import WhisperModel
k = sys.argv[1]
y, _ = librosa.load(f"{k}/build/stems/vocals.wav", sr=16000)
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(y, beam_size=5, word_timestamps=True)
W = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]
json.dump(W, open(f"{k}/build/words.json", "w")); print(k, len(W))
