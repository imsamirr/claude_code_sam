"""Doctor plan per ad -> <k>/build/plan.json {states: [[t0, t1, state]], segs: [{id, s, e}]} and <k>/build/seg/<id>.wav
States: corner (keyed bottom corner over the b-roll, the whole ad), big (larger corner at a turn), full (full frame over the
clinic plate at a turn). VID1's full spans are the original podiatrist's own on-camera shots (vid1/build/doc_shots.json),
so Sarah stands exactly where the original's doctor stood; VID2 had no presenter, so its turns are chosen on the VO beats.
Lip-sync segments tile the voice end to end (<= 15 s, Kling ai-avatar-pro held 16 s clean on COM514), cut in a speech gap,
preferring the gap nearest a state change so the avatar's pose reset hides behind the size change."""
import json, sys, subprocess, os
k = sys.argv[1]; FPS = 30
W = json.load(open(f"{k}/build/words.json"))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
if k == "vid1":
    full = [(a / FPS, (b + 1) / FPS) for a, b in json.load(open("vid1/build/doc_shots.json"))]
    big = [(164.60, dur)]                                   # CTA "So grab your pair today ..." over the product shots
    voice = "vid1/build/stems/vocals.wav"
else:
    full = [(12.10, 13.62),     # "So you did. But guess what?"  (the teardown turn)
            (19.02, 23.00),     # "Big brands make good shoes, but they're good shoes for a different person."
            (57.06, 60.74),     # "After research, it became apparent that something needed to be done to fix this." (before the reveal)
            (84.60, 88.85),     # "Real support in a sneaker built for you. Now's your chance to switch as well." (value)
            (106.50, dur)]      # "Order yours today." (CTA)
    big = [(0.0, 4.72),         # hook
           (96.45, 101.36)]     # "Plus, right now, they're giving you a 60% discount ..." (price)
    voice = "vid2/build/male_vo.mp3"
ev = sorted([(a, b, "full") for a, b in full] + [(a, b, "big") for a, b in big])
states, t = [], 0.0
for a, b, s in ev:
    if a > t + 1e-3: states.append([round(t, 3), round(a, 3), "corner"])
    states.append([round(a, 3), round(b, 3), s]); t = b
if t < dur - 1e-3: states.append([round(t, 3), round(dur, 3), "corner"])
changes = [s[0] for s in states[1:]]
gaps = [((W[i][1] + W[i + 1][0]) / 2, W[i + 1][0] - W[i][1]) for i in range(len(W) - 1) if W[i + 1][0] - W[i][1] >= 0.12]
segs, s0, n = [], 0.0, 0
END = dur
while END - s0 > 15.0:
    cand = [(g, w) for g, w in gaps if s0 + 6.0 <= g <= s0 + 15.0]
    def score(c):
        g, w = c; dc = min(abs(g - x) for x in changes) if changes else 99
        return (dc > 0.6, -w if dc > 0.6 else dc)
    g = min(cand, key=score)[0]
    segs.append({"id": f"s{n:02d}", "s": round(s0, 3), "e": round(g, 3)}); s0 = g; n += 1
segs.append({"id": f"s{n:02d}", "s": round(s0, 3), "e": round(END, 3)})
os.makedirs(f"{k}/build/seg", exist_ok=True)
for sg in segs:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-ss", f"{sg['s']:.3f}", "-t", f"{sg['e'] - sg['s']:.3f}", "-ac", "1", "-ar", "44100", f"{k}/build/seg/{sg['id']}.wav"], check=True)
json.dump({"states": states, "segs": segs}, open(f"{k}/build/plan.json", "w"), indent=1)
tot = sum(s["e"] - s["s"] for s in segs)
print(k, "states", len(states), "segs", len(segs), f"avatar seconds {tot:.1f} -> ~{tot * 20.2:.0f} credits")
for s in segs: print("  ", s["id"], s["s"], s["e"], round(s["e"] - s["s"], 2))
