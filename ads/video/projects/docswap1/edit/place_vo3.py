"""Place the v3 sentences: each starts at its original time, or up to 0.15 s earlier if the previous sentence ended early;
ends >= 0.10 s before the next sentence's original start; tempo <= 1.12 if still needed. -> edit/vo3/vo3_track.wav + placement in vo3.json"""
import json, subprocess, numpy as np
SR = 44100; S = json.load(open("edit/vo3/script.json")); J = json.load(open("edit/vo3/vo3.json"))
dur = lambda p: float(subprocess.run(["ffprobe","-v","quiet","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
load = lambda p: np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
track = np.zeros(int(92.3 * SR), np.float32); prev_end = 0.0; push = 0.0
for i, (s, e, t) in enumerate(S):
    j = J[str(i)]; src = f"edit/vo3/s{i:02d}_{j['speed']}.wav"; d = dur(src)
    nxt = S[i + 1][0] if i + 1 < len(S) else 86.0
    s0 = max(s, prev_end + 0.12) if i else 0.0                 # a pushed sentence starts after the previous one
    need = d - (nxt - 0.10 - s0)
    start = max(prev_end + 0.12 if i else 0.0, s0 - min(max(need, 0), 0.15)) if need > 0 else s0
    room = nxt - 0.10 - start
    tempo = min(1.12, max(1.0, d / room))
    if tempo > 1.0: subprocess.run(["ffmpeg","-v","quiet","-y","-i",src,"-af",f"atempo={tempo:.4f}",f"edit/vo3/s{i:02d}.wav"],check=True)
    else: subprocess.run(["cp", src, f"edit/vo3/s{i:02d}.wav"])
    a = load(f"edit/vo3/s{i:02d}.wav"); a0 = int(start * SR); track[a0:a0 + len(a)] += a[:len(track) - a0]
    end = start + len(a) / SR; over = end - (nxt - 0.05)
    j.update(start=round(start, 3), end=round(end, 3), tempo=round(tempo, 3))
    flag = f"  runs {over:.2f}s into the next slot (next sentence pushed)" if over > 0 else ""
    if tempo > 1.0 or abs(start - s) > 0.005 or flag: print(i, t[:34], "start", round(start, 2), "(orig", s, ") tempo", round(tempo, 3), flag)
    prev_end = end
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s16le","edit/vo3/vo3_track.wav"], input=track.tobytes(), check=True)
json.dump(J, open("edit/vo3/vo3.json", "w"), ensure_ascii=False, indent=1)
