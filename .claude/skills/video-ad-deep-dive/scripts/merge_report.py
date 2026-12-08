#!/usr/bin/env python3
"""Merge report parts written by helper agents into one report JSON.

Usage: python3 -I merge_report.py <out.json> <head.json> <part.json>...

head.json holds the top-level fields (brand, week_ending, period, kpis, summary, flags, footer...) and an
optional "section_order" list of section nums, e.g. [9, 1, 2, 3, 4, 5, 10, 6, 8, 7].
Each part.json is {"sections": [...], "flags": [...]?}. Flags are appended to head's flags. A missing
or unreadable part becomes a flag, so one failed helper doesn't sink the whole report.
"""
import json
import sys


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    out, head_path, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
    with open(head_path, encoding="utf-8") as f:
        head = json.load(f)
    head.setdefault("flags", [])
    sections = []
    for p in parts:
        try:
            with open(p, encoding="utf-8") as f:
                part = json.load(f)
        except (OSError, ValueError) as e:
            head["flags"].append(f"Report part {p.rsplit('/', 1)[-1]} is missing or invalid ({e.__class__.__name__}); its sections are not in this page.")
            continue
        sections.extend(part.get("sections", []))
        head["flags"].extend(part.get("flags", []))
    order = head.pop("section_order", None)
    if order:
        rank = {n: i for i, n in enumerate(order)}
        sections.sort(key=lambda s: rank.get(s.get("num"), len(order)))
    head["sections"] = sections
    with open(out, "w", encoding="utf-8") as f:
        json.dump(head, f, ensure_ascii=False, indent=1)
    print(f"wrote {out}: {len(sections)} sections from {len(parts)} parts, {len(head['flags'])} flags")


if __name__ == "__main__":
    main()
