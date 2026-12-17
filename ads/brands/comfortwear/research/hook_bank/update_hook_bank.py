"""Merge newly collected competitor hooks into the running hook bank.

Usage:
  python3 -I update_hook_bank.py <new_rows.json> [YYYY-MM-DD]

- Master file: hook_bank.json, next to this script. It's the file the "Competitor hook bank" artifact shows.
- new_rows.json: a list of rows collected from StefanBrain Swipes, each with these fields:
  - brand, hook, hook_type, running_days, same_creative_ads, duration_seconds;
  - views (or null), rank_in_brand (or null), url, swipes_ad_id, fit.

How a row is merged:
- A row whose swipes_ad_id is already in the bank refreshes it:
  - running_days, same_creative_ads and views;
  - last_seen;
  - the "live" status.
- A new row gets first_seen = today. A row whose brand and opening line match an existing hook counts as the same hook, not a new one.
- Rows not seen today keep their old numbers; live_check says when they were last confirmed.

Score is a public-signal proxy, not spend or ROAS:
  running_days + 15 * min(same_creative_ads, 20), plus 30 if views >= 500,000.
"""
import json, os, re, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, "hook_bank.json")
FIELDS = ["brand", "hook", "hook_type", "running_days", "same_creative_ads", "duration_seconds",
          "views", "rank_in_brand", "url", "swipes_ad_id", "fit"]
FITS = {"Nurse", "Plus-size/Disney", "60+/Travel", "Plantar fasciitis", "Bunions", "Neuropathy",
        "Flat feet", "Swelling", "General"}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower()).strip()


def score(r):
    s = (r.get("running_days") or 0) + 15 * min(r.get("same_creative_ads") or 0, 20)
    if (r.get("views") or 0) >= 500_000:
        s += 30
    return s


def main():
    new = json.load(open(sys.argv[1]))
    today = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
    bank = json.load(open(BANK)) if os.path.exists(BANK) else []
    by_id = {r["swipes_ad_id"]: r for r in bank}
    by_text = {(norm(r["brand"]), norm(r["hook"])): r for r in bank}
    added = refreshed = skipped = 0
    for n in new:
        if not n.get("hook") or not n.get("swipes_ad_id"):
            skipped += 1
            continue
        if not str(n.get("url", "")).startswith("https://"):
            n["url"] = ""
        if n.get("fit") not in FITS:
            n["fit"] = "General"
        row = {k: n.get(k) for k in FIELDS}
        old = by_id.get(row["swipes_ad_id"]) or by_text.get((norm(row["brand"]), norm(row["hook"])))
        if old:
            for k in ("running_days", "same_creative_ads", "views", "rank_in_brand"):
                if row.get(k) is not None:
                    old[k] = row[k]
            old["last_seen"] = today
            old["live_check"] = today
            refreshed += 1
        else:
            row["first_seen"] = today
            row["last_seen"] = today
            row["live_check"] = today
            bank.append(row)
            by_id[row["swipes_ad_id"]] = row
            by_text[(norm(row["brand"]), norm(row["hook"]))] = row
            added += 1
    for r in bank:
        r["score"] = score(r)
    bank.sort(key=lambda r: -r["score"])
    for i, r in enumerate(bank, 1):
        r["rank"] = i
    json.dump(bank, open(BANK, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"date": today, "added": added, "refreshed": refreshed, "skipped": skipped,
                      "total": len(bank), "brands": len({r["brand"] for r in bank})}))


if __name__ == "__main__":
    main()
