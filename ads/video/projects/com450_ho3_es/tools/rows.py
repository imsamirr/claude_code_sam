"""spanish-ads step 2 record -> <k>/edit/rows.md: one row per English sentence: span, English, StefanBrain first draft, line used,
Spanish take length, speed-up and start shift on the timeline."""
import json, sys
k = sys.argv[1]
S = json.load(open(f"{k}/build/sentences_en.json" if k == "vid2" else f"{k}/build/sentences.json"))
E = json.load(open(f"{k}/build/es.json")); TL = {r["id"]: r for r in json.load(open(f"{k}/build/timeline.json"))}
L = [f"# {k.upper()} rows (English → Spanish)\n", "Spanish by StefanBrain (chat_86668e183b584f1e99fc870d7e206575). First draft shown where a line was tightened to fit its slot or merged.\n",
     "| id | English span | English | StefanBrain first draft | Spanish used | take s | speed | start vs English |", "|---|---|---|---|---|---|---|---|"]
for s in S:
    i = s["id"]; used = E["lines"].get(i, "(merged into the line before)"); d1 = E.get("draft1", {}).get(i, "")
    t = TL.get(i)
    L.append(f"| {i} | {s['s']:.2f}-{s['e']:.2f} | {s['en']} | {d1} | {used} | {t['dur'] if t else ''} | {t['tempo'] if t else ''} | {('%+.2f' % t['late']) if t else ''} |")
open(f"{k}/edit/rows.md", "w").write("\n".join(L) + "\n"); print(k, len(S), "rows")
