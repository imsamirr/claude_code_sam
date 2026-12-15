"""v3 voice fix (user 2026-12-15: "when the doctor is naming the shoe brands, her tone of voice changes"):
the original male recording jumps up in pitch on each brand call-out, and speech-to-speech carried that into her voice (280-360 Hz vs ~200).
Here the source's pitch is brought down inside the brand phrases only (Praat PSOLA: same timing), toward his normal level, with 0.12 s ramps.
-> edit/vo3/src_flat.wav (male source, flattened)"""
import parselmouth, numpy as np
from parselmouth.praat import call
SPANS = [(0.00, 1.56), (6.16, 8.20), (12.84, 15.22), (19.28, 21.78), (28.24, 29.76)]   # Los Hoka / Crocs Classics / Skechers Go Walk / Nike Air Max / Brooks + scores
BODY = 135.0; K = 0.5; RAMP = 0.12          # target median (Hz) and contour compression inside the spans
snd = parselmouth.Sound("edit/vo/orig_vocals_mono.wav")
man = call(snd, "To Manipulation", 0.01, 60, 400)
tier = call(man, "Extract pitch tier")
n = call(tier, "Get number of points")
pts = [(call(tier, "Get time from index", i), call(tier, "Get value at index", i)) for i in range(1, n + 1)]
med = {s: np.median([f for t, f in pts if s[0] <= t <= s[1]]) for s in SPANS}
def target(t, f):
    for s in SPANS:
        if s[0] - RAMP <= t <= s[1] + RAMP:
            w = min(1, (t - (s[0] - RAMP)) / RAMP, ((s[1] + RAMP) - t) / RAMP)
            g = BODY * (f / med[s]) ** K
            return f * (1 - w) + g * w
    return f
call(tier, "Remove points between", 0, snd.duration)
for t, f in pts: call(tier, "Add point", t, target(t, f))
call([man, tier], "Replace pitch tier")
out = call(man, "Get resynthesis (overlap-add)")
out.save("edit/vo3/src_flat.wav", "WAV")
for s in SPANS: print(s, "orig median", round(med[s], 1))
