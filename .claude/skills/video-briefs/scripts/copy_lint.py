#!/usr/bin/env python3
"""Flag StefanBrain's own copy rules (2026-12-19 update) plus Samir's in a draft.

Usage:
  python3 -I copy_lint.py <file.md|->            # script/brief
  python3 -I copy_lint.py --hooks <file.md|->    # hook batch: one spoken hook per line

Hook-batch mode reads every line that is a quoted sentence (or every non-empty line if none are
quoted) as one hook. It only flags; a person decides. Copy fixes go back to StefanBrain.
"""
import re
import sys

AI_WORDS = [
    "game-changer", "game changer", "elevate", "delve", "obsessed", "run, don't walk", "run don't walk",
    "let's dive in", "the reality is", "here's the honest math", "quietly ", "unlock", "revolutionary",
    "seamless", "effortless", "a testament to", "in today's world", "say goodbye to", "say hello to",
]
TEMPLATE_OPENERS = [
    r"^so i just found out", r"^okay,? so i had no idea", r"^as an? [a-z ]+, ", r"^as a podiatrist",
    r"^the one thing i would never", r"^did you know",
    r"^stop scrolling", r"^nobody talks about",
]
UNCONTRACTED = [
    "you are", "do not", "does not", "did not", "is not", "are not", "was not", "were not", "it is",
    "that is", "i am", "i have been", "we are", "they are", "cannot", "can not", "will not", "would not",
    "should not", "could not", "have not", "has not", "there is", "what is", "here is", "let us",
]
TRIAD = re.compile(r"\bNot [^.!?]{1,40}[.!?]\s+Not [^.!?]{1,40}[.!?]", re.I)


def read(path):
    return sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()


def line_hits(text):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        if "\u2014" in line:
            out.append((n, "em dash"))
        if ";" in line and not line.lstrip().startswith("|---"):
            out.append((n, "semicolon"))
        if "..." in line or "\u2026" in line:
            out.append((n, "ellipsis"))
        if re.search(r"\[[^\]]*\]", line) and not re.search(r"\]\(https?://", line):
            out.append((n, "square brackets (Samir: none in copy)"))
        for w in AI_WORDS:
            if w in low:
                out.append((n, f"ad-speak/AI word: {w.strip()}"))
        for w in UNCONTRACTED:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                out.append((n, f"no contraction: '{w}'"))
        if TRIAD.search(line):
            out.append((n, "triad pattern (Not X. Not Y.)"))
        if re.search(r"45[- ]day", low):
            out.append((n, "45-day guarantee (must be 30)"))
        if "full money-back" in low:
            out.append((n, "guarantee wording: exactly '30-day money-back guarantee'"))
    return out


def hooks_from(text):
    quoted = re.findall(r"[\"\u201c]([^\"\u201d]{8,300})[\"\u201d]", text)
    if quoted:
        return [q.strip() for q in quoted]
    return [l.strip(" -*>\t") for l in text.splitlines() if l.strip()]


def hook_checks(hooks):
    out = []
    n = len(hooks)
    if not n:
        return ["no hooks found"]
    short = sum(1 for h in hooks if len(h.split()) <= 8)
    if short * 3 < n:
        out.append(f"only {short}/{n} hooks are 8 words or fewer (need at least a third)")
    i_my = [h for h in hooks if re.match(r"^(i|i'm|i've|my)\b", h.lower())]
    if len(i_my) * 4 > n:
        out.append(f"{len(i_my)}/{n} hooks start with I/My (max 1 in 4 unless the reference does)")
    starts = {}
    for h in hooks:
        key = " ".join(h.lower().split()[:3])
        starts.setdefault(key, []).append(h)
        for p in TEMPLATE_OPENERS:
            if re.search(p, h.lower()):
                out.append(f"possible template opener (StefanBrain bans these): {h[:70]}")
                break
    for key, hs in starts.items():
        if len(hs) > 1:
            out.append(f"{len(hs)} hooks open the same way ('{key}…')")
    return out


def main():
    args = sys.argv[1:]
    hooks_mode = "--hooks" in args
    args = [a for a in args if a != "--hooks"]
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    text = read(args[0])
    hits = line_hits(text)
    for n, msg in hits:
        print(f"line {n}: {msg}")
    extra = hook_checks(hooks_from(text)) if hooks_mode else []
    for msg in extra:
        print(f"hooks: {msg}")
    print(f"{len(hits) + len(extra)} flags")


if __name__ == "__main__":
    main()
