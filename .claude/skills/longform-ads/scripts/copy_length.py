#!/usr/bin/env python3
"""Measure a long-form primary text against the length and texture norms in the longform-ads skill
(references/playbook.md §9, "2026-12-20 length study").

Use it to grade StefanBrain's copy (never to rewrite it): if a number is out of range, send the
concept back to StefanBrain with the number and the target.

  python ads/copy_length.py output/longform/LF41_*.md            # copy files (reads the "## PRIMARY TEXT" section)
  python ads/copy_length.py output/longform/stefanbrain/x.json   # StefanBrain output (every concept's primary_text)
  python ads/copy_length.py --brand-name "Comfort Wear" file.md  # also report where the brand is first named
  python ads/copy_length.py --cell short file.md                 # check against a cell: short | main | long

Prints: characters, words, paragraphs, median words per paragraph, share of short paragraphs (12 words
or fewer), words per sentence, grade level (Flesch-Kincaid), reading minutes, brand position (% of
length) and story/pitch characters either side of it, then flags anything outside the target ranges.
"""
import argparse
import json
import re
import statistics as st
import sys
from pathlib import Path

# Targets from the 2026-12-20 length study (251 live long-copy image ads, 14+ days; 64 at 120+ days).
CELLS = {  # characters
    "short": (4000, 7000),    # short cut that runs beside the main cut
    "main": (8000, 12000),    # the default cell (the 8-12k band had the best 60+/120+ day survival after <3k)
    "long": (15000, 20000),   # long cut, only for a lay or witness story with real material
}
TEXTURE = {
    "words_per_paragraph": (8, 22),   # medians 14-16 overall; footwear long runners ~22
    "short_paragraph_share": (0.30, 0.60),
    "words_per_sentence": (7, 12),    # medians 8.8-9.9
    "grade": (2.5, 6.5),              # medians 4.2-4.9
    "brand_pos": (0.50, 0.72),        # medians 57-65%; exceptions: anti-brand hooks (0%) and drama-led stories (35-45%)
}


def syllables(word):
    w = word.lower()
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1:
        n -= 1
    return max(1, n)


def measure(text, brand=None):
    paras = [p.strip() for p in re.split(r"\n+", text) if p.strip()]
    words = re.findall(r"[A-Za-z']+", text)
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if re.search(r"[A-Za-z]", s)]
    wpp = [len(re.findall(r"[A-Za-z']+", p)) for p in paras] or [0]
    nw = max(1, len(words))
    m = {
        "chars": len(text),
        "words": len(words),
        "paragraphs": len(paras),
        "words_per_paragraph": st.median(wpp),
        "short_paragraph_share": sum(1 for x in wpp if x <= 12) / max(1, len(wpp)),
        "words_per_sentence": len(words) / max(1, len(sents)),
        "grade": 0.39 * nw / max(1, len(sents)) + 11.8 * sum(syllables(w) for w in words) / nw - 15.59,
        "reading_min": len(words) / 230,
        "ps_lines": len(re.findall(r"(?m)^\s*P\.?\s?(?:P\.?\s?)*S\b", text)),
    }
    if brand:
        i = text.lower().find(brand.lower())
        if i >= 0:
            m["brand_pos"] = i / max(1, len(text))
            m["story_chars"] = i
            m["pitch_chars"] = len(text) - i
    return m


def primary_texts(path):
    p = Path(path)
    raw = p.read_text(encoding="utf-8")
    if p.suffix == ".json":
        d = json.loads(raw)
        concepts = d.get("concepts", d) if isinstance(d, dict) else d
        if isinstance(concepts, dict):
            concepts = [dict(v, id=k) if isinstance(v, dict) else {"id": k, "primary_text": v} for k, v in concepts.items()]
        for c in concepts:
            if isinstance(c, dict) and c.get("primary_text"):
                yield f"{p.name}:{c.get('id') or c.get('concept_id') or '?'}", c["primary_text"]
        return
    m = re.search(r"(?ims)^##\s*PRIMARY TEXT.*?\n(.*?)(?=^##\s|\Z)", raw)
    yield p.name, (m.group(1) if m else raw).strip().strip("`").strip()


def check(m, cell):
    flags = []
    lo, hi = CELLS[cell] if cell else (min(v[0] for v in CELLS.values()), max(v[1] for v in CELLS.values()))
    if not lo <= m["chars"] <= hi:
        flags.append(f"length {m['chars']:,} outside {cell or 'any cell'} {lo:,}-{hi:,}")
    for k, (a, b) in TEXTURE.items():
        if k in m and not a <= m[k] <= b:
            flags.append(f"{k} {m[k]:.2f} outside {a}-{b}")
    return flags


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--brand-name", help="product/brand name as written in the copy, to measure the brand position")
    ap.add_argument("--cell", choices=sorted(CELLS), help="target length cell")
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        for name, text in primary_texts(f):
            m = measure(text, a.brand_name)
            bp = f" brand@{m['brand_pos']*100:.0f}% (story {m['story_chars']:,} / pitch {m['pitch_chars']:,})" if "brand_pos" in m else ""
            print(f"{name}: {m['chars']:,} chars, {m['words']:,} words, {m['paragraphs']} paras, "
                  f"{m['words_per_paragraph']:.0f} w/para, {m['short_paragraph_share']*100:.0f}% short paras, "
                  f"{m['words_per_sentence']:.1f} w/sent, grade {m['grade']:.1f}, {m['reading_min']:.0f} min read, "
                  f"P.S. {m['ps_lines']}{bp}")
            for fl in check(m, a.cell):
                bad += 1
                print(f"   ! {fl}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
