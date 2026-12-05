import json, re, csv
ads=json.load(open("ads.json")); st=json.load(open("state.json"))
allc=[json.loads(l) for l in open("comments.jsonl")]
byid={c["id"]:c for c in allc}
NAME=r"[A-ZÁÉÍÓÚÑ][\w'’.\-áéíóúñ]+"
def is_tag_only(t):
    return bool(re.fullmatch(rf"(?:@?{NAME}[\s,]*){{1,4}}[!.❤️😍👍🙏\s]*", t.strip()))
def strip_lead_name(t, reply):
    if not reply: return t
    m=re.match(rf"^(?:{NAME}\s+){{1,3}}(?={NAME}?\s*[a-z'’,!?]|[a-z'’,!?])", t)  # leading name(s) then lowercase text
    return t[m.end():].lstrip(" ,") if m else t
out=[]; k=0
for c in allc:
    if c["author_is_named"]: continue
    t=(c["text"] or "").strip()
    if not t or is_tag_only(t): continue
    k+=1
    p=byid.get(c["parent_id"]) if c["parent_id"] else None
    ptxt="" if not p else ("[PAGE REPLY]" if p["author_is_named"] else strip_lead_name((p["text"] or "").strip(), bool(p["parent_id"])))
    ad=ads[c["first_ad"]]; th=st["threads"][c["thread"]]
    out.append({"cid":f"C{k:04d}","ad_name":ad["ad_name"],"ad_spend":round(ad["spend"]),"ads_sharing_post":len(th["ads"]),"surface":c["surface"],
      "date":(c["created_at"] or "")[:10],"likes":c["like_count"] or 0,"reply_count":c["reply_count"] or 0,"is_reply":bool(c["parent_id"]),
      "parent_text":ptxt[:300],"text":strip_lead_name(t,bool(c["parent_id"]))})
with open("comments_clean.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out),"clean comments; chars",sum(len(r["text"]) for r in out))
# chunks for coders
n=4; size=-(-len(out)//n)
for i in range(n):
    with open(f"chunk{i+1}.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["cid","ad_name","surface","is_reply","parent_text","text"],extrasaction="ignore"); w.writeheader(); w.writerows(out[i*size:(i+1)*size])
import random; random.seed(3)
for r in random.sample([r for r in out if r["is_reply"]],8): print(repr(r["text"][:90]))
