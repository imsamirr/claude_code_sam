"""COM510 edit decision list. Builds the timeline for one hook: dialogue placement, picture shots, captions, badges.
python edit/edl.py H1  -> edit/timeline_H1.json   (render with edit/render.py H1)"""
import json, sys

HOOK = sys.argv[1] if len(sys.argv) > 1 else "H1"
L = {l["id"]: l for l in json.load(open("edit/lines.json"))}
PLAN = json.load(open("gen/setup_plan.json"))
OFF = {x["id"]: (s, x["start"]) for s, p in PLAN.items() for x in p["lines"]}
OFF["H1"] = ("H1_S_OTS", 0.0)   # route-test clip, its own audio is the H1 take
BODY = [f"{i:02d}" for i in range(1, 50)]
ORDER = [HOOK] + BODY

# silence after each line (s). Tight back-and-forth, longer at the beats.
GAP = {i: 0.22 for i in ORDER}
GAP.update({HOOK: 0.3, "13": 0.35, "14": 0.5, "15": 0.3, "22": 0.3, "24": 0.35, "25": 0.75, "26": 0.55, "27": 0.3,
            "28": 0.4, "29": 0.45, "32": 0.35, "34": 0.3, "36": 0.3, "37": 0.3, "40": 0.35, "42": 0.45, "44": 0.4, "47": 0.4, "48": 0.3})
LEAD = 0.12  # picture cuts to the speaker this long before she speaks

# cutaways: line -> [(t from line start, duration, source clip, source in-point)]
CUT = {
    "H2": [(3.4, 1.6, "sil_M_MCU", 1.6)],
    "H3": [(3.1, 1.6, "sil_M_MCU", 1.6)],
    "03": [(0.0, 1.45, "sil_W_EST", 0.6), (3.6, 1.5, "sil_S_MCU", 0.3)],
    "04": [(2.05, 1.7, "sil_I_FEET", 0.4)],
    "08": [(2.4, 1.8, "sil_I_SARAHSHOES", 0.5)],
    "10": [(-0.3, 1.0, "sil_I_BINDER", 1.2)],
    "11": [(2.5, 1.4, "sil_L_MCU", 0.4)],
    "16": [(2.4, 1.6, "sil_M_MCU", 0.5)],
    "17": [(0.0, 1.0, "sil_W_3", 0.05)],
    "21": [(3.1, 1.5, "sil_D_CU", 0.4)],
    "22": [(1.3, 2.3, "sil_I_LOCKER", 0.6), (5.2, 1.3, "sil_S_CU", 0.5)],
    "30": [(1.6, 1.5, "sil_S_MCU", 2.6), (6.2, 1.8, "sil_I_SARAHSHOES", 2.2)],
    "31": [(1.5, 2.5, "sil_I_FOAM", 0.6), (6.6, 1.5, "sil_D_CU", 2.6)],
    "32": [(0.9, 2.6, "sil_I_SHOESIDE", 0.5), (5.0, 2.0, "sil_M_FULL", 0.8), (8.6, 2.0, "sil_I_FEET", 1.9)],
    "34": [(2.5, 1.1, "sil_W_3", 1.6), (3.6, 0.85, "sil_W_3", 2.97)],
    "36": [(1.7, 1.4, "sil_L_MCU", 2.6)],
    "40": [(3.4, 1.5, "sil_S_CU", 2.8), (7.2, 1.6, "sil_D_CU", 3.3)],
    "41": [(4.4, 1.8, "sil_I_SARAHSHOES", 1.2), (7.4, 1.4, "sil_M_MCU", 2.8)],
    "42": [(3.6, 1.4, "sil_S_MCU", 1.4)],
    "48": [(3.3, 1.5, "sil_S_CU", 1.4), (7.6, 2.2, "sil_I_SHOESIDE", 2.4), (11.6, 1.6, "sil_D_CU", 1.0), (14.6, 1.8, "sil_M_FULL", 2.8)],
    "49": [(3.6, 1.6, "sil_DL_2", 0.8)],
}
# StefanBrain's on-screen badges (edit/script.md). (line, from t, to t relative to the line start; None = line end + gap)
BADGE_HOOK = {"H1": "3RD 12 IN A ROW", "H2": "THREE BACK-TO-BACK 12s?", "H3": "REFUSING SHIFT HANDOFF"}[HOOK]
# v2 (user note 2026-12-15 on COM510-H1-v1 @0:00.5): no hook badge on the opening, all hooks
BADGES = [("26", 0.0, 2.6, "BUILT FOR STANDING, NOT RUNNING"),
          ("37", 0.0, 2.8, "BUILT FOR 12-HOUR SHIFTS"), ("48", 11.0, 20.0, "60% OFF HOLIDAY SALE | 30-DAY GUARANTEE")]
TAIL = ("sil_I_WALK", 0.6, 4.4)  # Maya walks off after Denise's last line

W = json.load(open("edit/words.json"))
t, starts = 0.0, {}
for i in ORDER:
    starts[i] = round(t, 3); t += L[i]["vo_dur"] + GAP[i]
end_dialogue = t

shots = []
for k, i in enumerate(ORDER):
    s0 = max(0.0, starts[i] - (LEAD if k else 0.0))
    s1 = starts[ORDER[k + 1]] - LEAD if k + 1 < len(ORDER) else end_dialogue
    src, off = OFF[i]
    base = [(s0, s1, "talk_" + src if not src.startswith("H1") else "talk_H1_S_OTS", off + (s0 - starts[i]))]
    for (rt, d, c, cin) in CUT.get(i, []):
        a, b = starts[i] + rt, starts[i] + rt + d
        new = []
        for (x0, x1, cl, xin) in base:
            if b <= x0 or a >= x1: new.append((x0, x1, cl, xin)); continue
            if a > x0: new.append((x0, a, cl, xin))
            new.append((max(a, x0), min(b, x1), c, cin + max(0, x0 - a)))
            if b < x1: new.append((b, x1, cl, xin + (b - x0)))
        base = new
    shots += base
shots.append((end_dialogue, end_dialogue + TAIL[2], TAIL[0], TAIL[1]))
shots = [dict(t0=round(a, 3), t1=round(b, 3), src=c, sin=round(x, 3)) for a, b, c, x in shots if b - a > 0.04]
# v2 (user note 2026-12-15 @0:08.1, "transition a bit glitchy" = a 0.12 s flash of the speaker before a cutaway):
# a shot shorter than MIN_SHOT is absorbed by the next shot (which starts earlier in its own source)
MIN_SHOT = 0.35
k = 0
while k < len(shots) - 1:
    a, b = shots[k], shots[k + 1]
    if a["t1"] - a["t0"] < MIN_SHOT:
        back = b["t0"] - a["t0"]; b["sin"] = round(max(0.0, b["sin"] - back), 3); b["t0"] = a["t0"]; shots.pop(k); continue
    k += 1

caps = []
for i in ORDER:
    ws = W[i]; chunk = []
    def flush():
        if chunk: caps.append(dict(t0=round(starts[i] + chunk[0]["s"], 3), t1=round(starts[i] + chunk[-1]["e"] + 0.12, 3), text=" ".join(x["w"] for x in chunk)))
    for x in ws:
        chunk.append(x)
        if len(chunk) >= 3 or x["w"][-1] in ".,?!" or len(" ".join(c["w"] for c in chunk)) > 16: flush(); chunk = []
    flush()
for a, b in zip(caps, caps[1:]):            # no overlap, no flicker gaps under 0.25 s
    if b["t0"] - a["t1"] < 0.25: a["t1"] = b["t0"]
badges = []
for (i, a, b, txt) in BADGES:
    e = starts[i] + (b if b is not None else L[i]["vo_dur"] + GAP[i])
    badges.append(dict(t0=round(starts[i] + a, 3), t1=round(min(e, starts[i] + L[i]["vo_dur"] + 2.5), 3), text=txt))
dialogue = [dict(id=i, t=starts[i], src=("gen/clips/talk_H1_S_OTS.mp4" if i == "H1" else f"gen/vo/{i}.wav"), dur=L[i]["vo_dur"]) for i in ORDER]
tl = dict(hook=HOOK, dur=round(end_dialogue + TAIL[2], 3), shots=shots, captions=caps, badges=badges, dialogue=dialogue, starts=starts)
json.dump(tl, open(f"edit/timeline_{HOOK}.json", "w"), indent=0)
d = [s["t1"] - s["t0"] for s in shots]
import statistics
print(HOOK, "dur %.1f" % tl["dur"], "shots", len(shots), "median %.2f" % statistics.median(d), "max %.1f" % max(d),
      "product first at %.1f%% (line 26 %.1f%%)" % (100 * starts["04"] / tl["dur"], 100 * starts["26"] / tl["dur"]))
