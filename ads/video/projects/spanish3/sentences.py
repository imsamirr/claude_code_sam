"""Split each word-timed transcript into sentences -> <k>/build/sentences.json [{id, en, s, e, n_words}]"""
import json, sys, re
for k in sys.argv[1:]:
    w = json.load(open(f"{k}/build/words.json")); out = []; cur = []
    for x in w:
        cur.append(x)
        if re.search(r"[.?!]$", x["w"]) and not re.fullmatch(r"(Dr|Mr|Mrs)\.", x["w"]):
            out.append(cur); cur = []
    if cur: out.append(cur)
    S = [{"id": f"{k[:3].upper()}{i+1:02d}", "en": " ".join(x["w"] for x in c), "s": c[0]["s"], "e": c[-1]["e"], "n": len(c)} for i, c in enumerate(out)]
    json.dump(S, open(f"{k}/build/sentences.json", "w"), indent=0)
    for s in S: print(f'{s["id"]} [{s["s"]:.2f}-{s["e"]:.2f}] {s["en"]}')
