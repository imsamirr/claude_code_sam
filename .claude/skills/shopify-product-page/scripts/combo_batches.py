#!/usr/bin/env python3
"""Build Admin GraphQL batches that price every colour combination of every bundle with draftOrderCalculate.

Usage:
  python3 combo_batches.py config.json OUTDIR

config.json:
  {
    "variants": {"White": "gid://shopify/ProductVariant/1", "Black": "gid://shopify/ProductVariant/2"},
    "bundles": [{"cameras": 1, "expect": "99.0"}, {"cameras": 3, "expect": "198.0"}, {"cameras": 5, "expect": "297.0"}]
  }

Writes OUTDIR/b<k>.graphql (the mutation) and OUTDIR/b<k>.vars.json (its variables) for each batch, plus
OUTDIR/expected.json mapping every alias (c0, c1, ...) to its colours and expected subtotal. Send each batch
with graphql_mutation (query = the .graphql text, variables = the .vars.json object) and compare every
subtotalPriceSet amount with expected.json. Save a response as OUTDIR/r<k>.json and run
  python3 combo_batches.py --check OUTDIR
to compare saved responses automatically.

Batches respect Shopify's limits: a document under 16,000 characters and at most 95 calculations
(each draftOrderCalculate costs 10 points of the 1,000-point query limit).
"""
import itertools, json, os, re, sys

MAX_CHARS, MAX_CALCS = 16000, 95


def build(cfg_path, out):
    cfg = json.load(open(cfg_path))
    names = list(cfg["variants"])
    keys = {n: f"v{i}" for i, n in enumerate(names)}
    combos = []
    for b in cfg["bundles"]:
        for c in itertools.combinations_with_replacement(names, b["cameras"]):
            combos.append((c, str(b["expect"])))
    os.makedirs(out, exist_ok=True)
    head = "fragment F on DraftOrderCalculatePayload{calculatedDraftOrder{subtotalPriceSet{shopMoney{amount}}}userErrors{message}}\n"

    def entry(i, c):
        cnt = {}
        for n in c:
            cnt[n] = cnt.get(n, 0) + 1
        li = ",".join(f"{{variantId:${keys[n]},quantity:{q}}}" for n, q in cnt.items())
        return f"c{i}:draftOrderCalculate(input:{{acceptAutomaticDiscounts:true,lineItems:[{li}]}}){{...F}}"

    batches, cur, size = [], [], len(head) + 300
    for i, (c, _) in enumerate(combos):
        e = entry(i, c)
        if cur and (size + len(e) > MAX_CHARS or len(cur) >= MAX_CALCS):
            batches.append(cur)
            cur, size = [], len(head) + 300
        cur.append((i, c, e))
        size += len(e)
    if cur:
        batches.append(cur)
    expected = {}
    for k, b in enumerate(batches):
        used = sorted({n for _, c, _ in b for n in c}, key=names.index)
        q = head + "mutation(" + ",".join(f"${keys[n]}:ID!" for n in used) + "){" + "".join(e for _, _, e in b) + "}"
        open(os.path.join(out, f"b{k}.graphql"), "w").write(q)
        json.dump({keys[n]: cfg["variants"][n] for n in used}, open(os.path.join(out, f"b{k}.vars.json"), "w"))
        for i, c, _ in b:
            expected[f"c{i}"] = {"colours": list(c), "expect": combos[i][1]}
        print(f"b{k}: c{b[0][0]}..c{b[-1][0]} ({len(b)} calculations, {len(q)} chars)")
    json.dump(expected, open(os.path.join(out, "expected.json"), "w"), indent=0)
    print(f"{len(combos)} combinations in {len(batches)} batches -> {out}")


def check(out):
    expected = json.load(open(os.path.join(out, "expected.json")))
    seen, bad = set(), []
    for f in sorted(os.listdir(out)):
        if not re.match(r"r\d+\.json$", f):
            continue
        data = json.load(open(os.path.join(out, f)))
        data = data.get("data", data)
        for alias, v in data.items():
            seen.add(alias)
            amt = (((v or {}).get("calculatedDraftOrder") or {}).get("subtotalPriceSet") or {}).get("shopMoney", {}).get("amount")
            want = expected.get(alias, {}).get("expect")
            if amt is None or float(amt) != float(want):
                bad.append(f"{alias} {expected.get(alias, {}).get('colours')}: got {amt}, want {want}")
    missing = sorted(set(expected) - seen, key=lambda a: int(a[1:]))
    print(f"checked {len(seen)} of {len(expected)}; {len(bad)} wrong; {len(missing)} not yet sent")
    for b in bad:
        print("WRONG", b)
    if missing:
        print("not sent:", missing[0], "...", missing[-1])


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        check(sys.argv[2])
    elif len(sys.argv) == 3:
        build(sys.argv[1], sys.argv[2])
    else:
        sys.exit(__doc__)
