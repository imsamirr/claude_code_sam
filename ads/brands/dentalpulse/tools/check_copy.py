"""Rule check for StefanBrain long-form / scroll-script JSON (flags only; never edits copy).
    python ads/brands/dentalpulse/tools/check_copy.py <stefanbrain json> [...]
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BANNED = [r"evergreen", r"\[", r"sells? out", r"while supplies", r"\bends (on|this|soon|sunday|tonight)", r"deadline", r"countdown",
          r"shipp(ing|ed|s)\b", r"\bdeliver(y|ed) in", r"whiten", r"brand[- ]new again", r"like new", r"\bprevent", r"protects? against",
          r"\bcures?\b", r"\btreats?\b(?! (for|him|her|me|us))", r"\bsilent", r"warranty", r"zima|sonic dental|opro|gurunanda|novapod|ploise",
          r"keep doing it", r"\b3[- ]minute|three[- ]minute", r"sleep apnea|cpap", r"doctors? urge", r"every single user",
          r"\b\d[\d,]* (customers|reviews|dentists)", r"peels?|lifts? (the )?stains?", r"limited time", r"today only", r"last chance", r"hurry"]
def used_names():
    b = (ROOT / "output/longform/stefanbrain/briefs/_facts_2026-12-24.md").read_text()
    seg = b[b.find("**Names and towns already used"):b.find("**Earlier hook types")]
    first = seg[:seg.find("Doctor/dentist surnames")] + seg[seg.find("Also used 2026-12-03:"):seg.find("; towns Scranton")]
    return {n.strip(" .") for n in re.split(r"[,:]", first) if re.fullmatch(r"[A-Z][a-z]+", n.strip(" ."))}
def main():
    used = used_names() - {"Names", "Also"}
    allc = []
    for f in sys.argv[1:]:
        d = json.loads(Path(f).read_text())
        for c in d["concepts"]:
            t = c["primary_text"]; full = " ".join([t, c["headline"], " ".join(c["alternate_hooks"]), c.get("scroll_script") or ""])
            flags = []
            for pat in BANNED:
                for m in re.finditer(pat, full, re.I):
                    s = full[max(0, m.start() - 50):m.end() + 50].replace("\n", " ")
                    flags.append(f"  [{pat}] …{s}…")
            names = sorted({w for w in re.findall(r"\b[A-Z][a-z]+\b", full) if w in used})
            words = len(t.split()); paras = [p for p in t.split("\n\n") if p.strip()]
            longp = [len(p.split()) for p in paras if len(p.split()) > 35]
            print(f"== {c['id']} · {len(t)} chars · {words} words · {len(paras)} paras · headline: {c['headline']!r}")
            if c["id"].startswith("DV"):
                if not 620 <= words <= 720: print(f"  WORDS {words} outside 620–720")
                if longp: print(f"  paragraphs over 35 words: {longp}")
                if re.search(r"ninety-nine ninety-five|forty percent|ninety-nine point nine", t, re.I): print("  price/discount spelled out (should be numerals)")
                for must in ["$99.95", "40% off", "120 days", "99.9%", "Tap below"]:
                    if must not in t: print(f"  missing {must!r}")
            else:
                for must in ["$99.95", "40%", "120", "travel bag", "dental case"]:
                    if must not in t: print(f"  missing {must!r}")
            if len(c["alternate_hooks"]) < 3: print("  fewer than 3 alternate hooks")
            if names: print("  USED NAMES:", names)
            for x in flags: print(x)
            allc.append((c["id"], set(re.findall(r"\b[A-Z][a-z]{2,}\b", t))))
if __name__ == "__main__":
    main()
