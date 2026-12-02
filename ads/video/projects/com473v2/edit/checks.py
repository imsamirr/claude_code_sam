"""Checks before delivery (animation_kie.md, "Hook scene and transitions"): cut type, caption across cut, camera split, shot lengths.   python edit/checks.py H1"""
import os, sys, statistics
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]); sys.path.insert(0, "edit")
import build as B
for h in sys.argv[1:]:
    tl = B.timeline(h); sh = B.shots(h, tl); caps = B.caption_groups(tl, sh)
    cuts = [s[0] for s in sh[1:]]; d = [s[1] - s[0] for s in sh]
    across = sum(any(a < c - 0.12 and b > c + 0.12 for a, b, _ in caps) for c in cuts)
    hook = [s for s in sh if s[0] < 5.0]
    still = sum(1 for s in sh if s[2][0] == "s"); card = sum(1 for s in sh if s[2][0] == "card"); clip = len(sh) - still - card
    sub = sum(1 for s in sh if s[2][0] == "v" and s[3].get("z"))
    print(f"{h}: {len(sh)} shots, {tl['total']:.1f} s | first cut {cuts[0]:.2f} s, set-ups in first 5 s: {len(hook)} | hard cuts {len(cuts)}/{len(cuts)} (no dissolves in the renderer)")
    print(f"   caption runs across the cut: {across}/{len(cuts)} ({100 * across / len(cuts):.0f}%)")
    print(f"   camera: {clip} locked-off clips ({sub} of them punched in), {still} stills with a slow push-in, {card} step cards -> push-in share {100 * still / (len(sh) - card):.0f}%")
    q = sorted(d); print(f"   shot length: median {statistics.median(d):.2f} s, p10 {q[len(q) // 10]:.2f}, p90 {q[9 * len(q) // 10]:.2f}, under 1 s {100 * sum(x < 1 for x in d) / len(d):.0f}%, over 4 s {100 * sum(x > 4 for x in d) / len(d):.0f}%, longest {max(d):.1f} s")
