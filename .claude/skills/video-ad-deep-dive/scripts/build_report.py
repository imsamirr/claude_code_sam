#!/usr/bin/env python3
"""Build the weekly deep-dive report page from a JSON data file.

Usage: python3 -I build_report.py <report-template.html> <data.json> <out.html>

Checks the data shape (see references/report-data-schema.md), escapes it for safe embedding,
and writes a single self-contained HTML file ready for the Artifact tool.
"""
import json
import sys

BLOCK_TYPES = {"text", "bullets", "table", "bars", "bars_group", "cards"}


def check(data):
    errs = []
    for key in ("brand", "period", "sections"):
        if not data.get(key):
            errs.append(f"missing top-level '{key}'")
    for i, s in enumerate(data.get("sections", [])):
        if not s.get("title"):
            errs.append(f"sections[{i}] has no title")
        for j, b in enumerate(s.get("blocks", [])):
            t = b.get("type", "text")
            where = f"sections[{i}] '{s.get('title')}' blocks[{j}]"
            if t not in BLOCK_TYPES:
                errs.append(f"{where}: unknown type '{t}'")
            if t == "table":
                n = len(b.get("columns", []))
                for k, r in enumerate(b.get("rows", [])):
                    if len(r) != n:
                        errs.append(f"{where}: row {k} has {len(r)} cells, expected {n}")
            if t == "bars":
                for it in b.get("items", []):
                    if not isinstance(it.get("value"), (int, float)):
                        errs.append(f"{where}: bar '{it.get('label')}' value must be a number")
    return errs


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    tpl_path, data_path, out_path = sys.argv[1:]
    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    errs = check(data)
    if errs:
        sys.exit("Report data problems:\n- " + "\n- ".join(errs))
    with open(tpl_path, encoding="utf-8") as f:
        tpl = f.read()
    payload = json.dumps(data, ensure_ascii=False)
    # Keep the JSON inert inside <script>: no closing tags or HTML comment openers.
    payload = payload.replace("</", "<\\/").replace("<!--", "\\u003c!--")
    title = data.get("page_title") or f"{data['brand']} Deep Dive {data.get('week_ending', '')}".strip()
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    html = tpl.replace("__TITLE__", title, 1).replace("__REPORT_DATA__", payload, 1)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {out_path} ({len(html):,} bytes, {len(data['sections'])} sections)")


if __name__ == "__main__":
    main()
