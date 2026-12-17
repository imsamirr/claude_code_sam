"""Scene-cut check inside every shot's source window (house rule: one continuous take per shot).  python edit/cutcheck.py H1"""
import sys, json, subprocess, re
sys.path.insert(0, "edit"); import build as B
hook = sys.argv[1]
audio, words, total, takepos = B.timeline(hook); shots = B.shots_for(hook, words, total)
for s in shots:
    if s["src"].startswith(("DOC:", "ANIM:", "END", "STICK")) or "colorways" in s["src"]: continue
    d = s["n"] / B.FPS; spd = B.eff_spd(s); ss = s["ss"] + 2 / 30; dur = d * spd
    out = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", s["src"], "-vf", "scale=320:-2,select='gt(scene,0.35)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    cuts = [round(float(x), 2) for x in re.findall(r"pts_time:([0-9.]+)", out)]
    if cuts: print(f"CUT {s['anchor']:32s} {s['src'][-40:]:40s} ss {ss:.2f} dur {dur:.2f} cuts at +{cuts}")
print("checked", hook)
