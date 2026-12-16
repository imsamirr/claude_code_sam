#!/usr/bin/env python3
"""Daily ad research for the "Daily ad research" board (Comfort Wear).

Pulls the top NEW static ads in two niches from the Atria ad library and writes one day file the board
page reads: ads/brands/comfortwear/daily_board/site/days/<date>.json (+ days/index.json).

Criteria (every day, objective, no hand-picking):
  - image ads, active, launched in the last LAUNCH_DAYS days, running at least MIN_DAYS days
  - found with niche keywords only: FOOTWEAR_Q and WELLNESS_Q (never our own angle words)
  - off-niche words dropped (brand.json program.wellness.exclude), our own brand dropped
  - not shown on an earlier day (days/*.json ids)
  - max PER_BRAND per brand, ranked by 7-day impression growth (places climbed), then impression share
  - TOP_N per niche kept
Each ad gets a small embedded JPEG thumbnail (remote images are blocked on artifact pages).

The angle match, "why it works" and StefanBrain copy are filled in afterwards by the routine:
  python ads/daily_inspo.py pull            # writes the day file with research fields only
  python ads/daily_inspo.py merge FILE      # merges [{id, format, why, angle, hook, opener}] into today's file
"""
import base64, datetime as dt, io, json, os, re, sys, time
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from atria_pull import Atria  # noqa: E402

ROOT = Path(__file__).resolve().parent / "brands" / "comfortwear"
SITE = ROOT / "daily_board" / "site"
DAYS = SITE / "days"
LAUNCH_DAYS, MIN_DAYS, PER_BRAND, TOP_N = 21, 4, 2, 12
FOOTWEAR_Q = ["shoes", "sneakers", "walking shoes", "orthopedic shoes", "nurse shoes", "boots", "sandals", "slippers"]
WELLNESS_Q = ["foot pain", "plantar fasciitis", "knee pain", "back pain relief", "compression socks", "joint pain",
              "neuropathy relief", "arthritis relief", "posture corrector", "grounding", "insoles", "red light therapy"]
FOOT_WORDS = ("shoe", "sneaker", "boot", "sandal", "slipper", "footwear", "loafer", "clog", "mule")
HEALTH_RE = re.compile(r"pain|relie|foot|feet|heel|toe|knee|joint|back|hip|sleep|posture|ground|circulat|swell|neuropath|arthrit|balance|plantar|bunion|arch|sore|ache|stiff|doctor|podiatr|standing|walk|energy|heart|gut|bloat|inflam", re.I)
BEAUTY = ("devotional", "scripture", "child's", "serum", "spf", "lip ", "makeup", "razor", "mascara", "skincare", "foundation", "lipstick", "perfume")
NON_EN = re.compile(r"\b(und|der|die|das|mit|für|nicht|les|des|pour|avec|una|para|con|los|las|per|della|het|een|och)\b", re.I)
OWN = ("comfort wear", "comfortwear", "comfortorthowear", "wearortho")


def today():
    return dt.date.today().isoformat()


def thumb(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    im = Image.open(io.BytesIO(r.content)).convert("RGB")
    im.thumbnail((480, 720))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=72, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(), im.size


def seen_ids():
    ids = set()
    for f in DAYS.glob("20*.json"):
        if f.stem == today():
            continue
        ids |= {a["id"] for a in json.loads(f.read_text())["ads"]}
    return ids


def pull():
    api = Atria(os.environ.get("ATRIA_API_KEY"))
    exclude = [w.lower() for w in json.loads((ROOT / "brand.json").read_text())["wellness"]["exclude"]]
    since = (dt.date.today() - dt.timedelta(days=LAUNCH_DAYS)).isoformat()
    old, found, calls, errors = seen_ids(), {}, 0, []
    for niche, queries in (("Footwear", FOOTWEAR_Q), ("Health & wellness", WELLNESS_Q)):
        for q in queries:
            try:
                items = api.get("ad-library/search", {"query": q, "display_format": "image", "launched_after": since,
                                                      "status": "active", "order": "most_impressions",
                                                      "language": "en", "target_countries": "US",
                                                      "page_size": 50})["items"]
            except Exception as e:  # keep going; the board says which queries failed
                errors.append(f"{q}: {e}")
                continue
            calls += 1
            for it in items:
                found.setdefault(it["id"], {**it, "niche": niche, "query": q})
            time.sleep(0.6)
    pools = {"Footwear": [], "Health & wellness": []}
    for it in found.values():
        brand = it.get("brand_name") or ""
        text = f"{brand} {it.get('title') or ''} {it.get('body') or ''}".lower()
        if it["id"] in old or (it.get("days_running") or 0) < MIN_DAYS or any(w in text for w in OWN):
            continue
        if any(w in text for w in exclude) or any(w in text for w in BEAUTY) or len(NON_EN.findall(text)) >= 3:
            continue
        img = (it.get("images") or [{}])[0].get("url")
        if not img:
            continue
        niche = it["niche"]
        foot = any(w in text for w in FOOT_WORDS) and "boots pharmacy" not in text and "at boots" not in text
        if niche == "Health & wellness" and foot:
            niche = "Footwear"
        if (niche == "Footwear" and not foot) or (niche == "Health & wellness" and not HEALTH_RE.search(text)):
            continue
        rank = it.get("impression_rank") or {}
        delta = rank.get("rank_delta_7d")
        pct = (rank.get("latest_rank") or {}).get("percentile")
        pools[niche].append({"id": it["id"], "niche": niche, "query": it["query"], "brand": brand,
                             "days": it.get("days_running"), "launched": (it.get("start_date") or "")[:10],
                             "growth": -delta if delta is not None else None, "pct": pct,
                             "title": " ".join((it.get("title") or "").split()),
                             "body": " ".join((it.get("body") or "").split())[:500],
                             "img_url": img, "link": it.get("link_url")})
    ads = []
    for niche, rows in pools.items():
        rows.sort(key=lambda r: (-(r["growth"] if r["growth"] is not None else -1e9),
                                 r["pct"] if r["pct"] is not None else 9))
        per, kept, dupes = {}, 0, set()
        for r in rows:
            key = (r["brand"], r["title"].lower())
            if kept >= TOP_N or per.get(r["brand"], 0) >= PER_BRAND or key in dupes:
                continue
            dupes.add(key)
            try:
                r["img"], (r["w"], r["h"]) = thumb(r.pop("img_url"))
            except Exception as e:
                errors.append(f"image {r['id']}: {e}")
                continue
            per[r["brand"]] = per.get(r["brand"], 0) + 1
            kept += 1
            r["rank"] = kept
            ads.append(r)
    DAYS.mkdir(parents=True, exist_ok=True)
    day = {"date": today(), "criteria": f"Image ads, active, launched since {since}, running {MIN_DAYS}+ days, "
           f"max {PER_BRAND} per brand, ranked by 7-day impression growth; top {TOP_N} per niche; new to this board.",
           "queries": {"Footwear": FOOTWEAR_Q, "Health & wellness": WELLNESS_Q}, "atria_calls": calls,
           "errors": errors, "ads": ads}
    (DAYS / f"{today()}.json").write_text(json.dumps(day, ensure_ascii=False))
    write_index()
    print(f"{len(found)} ads found, {len(ads)} kept ({calls} Atria calls, {len(errors)} errors) -> days/{today()}.json")
    for a in ads:
        print(f"  {a['id']}  {a['niche'][:4]}  {a['brand'][:28]:28}  {a['days']}d  growth {a['growth']}  | {a['title'][:70]} | {a['body'][:160]}")


def write_index():
    days = sorted((f.stem for f in DAYS.glob("20*.json")), reverse=True)
    (DAYS / "index.json").write_text(json.dumps({"days": days}))


def merge(path):
    f = DAYS / f"{today()}.json"
    day = json.loads(f.read_text())
    add = {x["id"]: x for x in json.loads(Path(path).read_text())}
    for a in day["ads"]:
        for k in ("format", "why", "angle", "hook", "opener"):
            if a["id"] in add and add[a["id"]].get(k):
                a[k] = add[a["id"]][k]
    day["copy_by"] = "StefanBrain"
    f.write_text(json.dumps(day, ensure_ascii=False))
    print(f"merged {sum(a['id'] in add for a in day['ads'])}/{len(day['ads'])}")


if __name__ == "__main__":
    {"pull": lambda: pull(), "merge": lambda: merge(sys.argv[2]), "index": write_index}[sys.argv[1]]()
