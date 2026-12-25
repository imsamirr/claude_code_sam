"""Shared by qa_master.py: which OCR texts are ours (captions, hook supers, ranking boxes, end rows), a brand word printed on a product, place signage, or stray."""
import re, os, sys, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import edl616 as EDL
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
ours = set()
for sec, txt in EDL.CAPS.items():
    t = txt
    for pat, rep in EDL.CAPTION_FIX: t = re.sub(pat, rep, t, flags=re.I)
    for g in t.split("|"): ours.add(norm(g))
for k in ("H1", "H2", "H3"):
    for hit in EDL.TEXT[k]:
        ours.add(norm(" ".join(hit)))
        for l in hit: ours.add(norm(l))
for v in list(EDL.TEXT["rank"].values()) + EDL.TEXT["end_rows"]: ours.add(norm(v))
OC = str.maketrans("0o1il5s", "oooiiss")
OURS = [o.translate(OC) for o in ours]; ALLT = "".join(sorted(ours)).translate(OC)
def mine(t):
    n = norm(t).translate(OC)
    if len(n) < 2 or n in ALLT: return True
    for o in OURS:
        if n in o or o in n: return True
        mb = difflib.SequenceMatcher(None, n, o, autojunk=False).get_matching_blocks()
        if sum(b.size for b in mb) >= 0.8 * len(n) and len(n) >= 5: return True
    return False
BRAND = ("hoka", "hoki", "nike", "airmax", "skechers", "comfort", "wear", "bondi", "clifton", "swiftwick")
PRINT = ("archfit", "arehfi")                                           # words printed on a rival shoe itself
ENV = ("agripp", "magr", "marr", "nickmc", "toot", "police", "taxi", "pontmax", "honorem", "principis", "anmd", "marche", "optique", "audition", "rchegt")            # place signage and inscriptions in real travel footage (Pantheon "M.AGRIPPA", street signs)
def kind(t):
    n = norm(t)
    if any(b in n for b in BRAND + PRINT) or n in ("air", "max"): return "brand"
    if any(e in n for e in ENV): return "place"
    return "STRAY"
