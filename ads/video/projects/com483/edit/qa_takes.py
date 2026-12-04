"""Before rendering: check that every shot of every hook sits inside one continuous stretch of its source (no creator jump cut,
no black frame), using the fine 30 fps detector.   python edit/qa_takes.py"""
import engine4 as E, edl4, finecuts
seen = {}; bad = 0
for h in ("H1", "H2", "H3"):
    audio, words, off, total = E.timeline_audio(h)
    for s in E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total):
        fx = s.get("fx", {}); key = (s["sb"], s["n"])
        if key in seen or s["src"].startswith("gen/") or "Animation" in s["src"] or "sole new final" in s["src"] or "stepping final" in s["src"] or "7601578512855715094" in s["src"]: continue     # animations pulse; they are not jump cuts
        seen[key] = 1; sp = fx.get("speed", 1.0); used = s["n"] / 30 * sp; src = E.resolve(s["src"])
        a = s["ss"]; b = a + used
        st, bl = finecuts.stretches(src, max(0, a - 1.0), b + 1.0)
        ok = any(x - 0.02 <= a and b <= y + 0.02 for x, y in st) and not any(a <= t <= b for t in bl)
        if not ok: bad += 1; print(f'{h} {s["sb"]} {str(s["w"])[:20]:20s} {s["src"].split("/")[-1][:30]:30s} uses {a:.2f}-{b:.2f}  stretches {st} black {bl}')
print("shots outside one continuous stretch:", bad)
