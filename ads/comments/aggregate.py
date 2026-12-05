import json, csv, collections, re
clean={r["cid"]:r for r in csv.DictReader(open("comments_clean.csv"))}
coded={}
for i in range(1,5):
    for l in open(f"coded{i}.jsonl"):
        l=l.strip()
        if l: d=json.loads(l); coded[d["cid"]]=d
missing=[c for c in clean if c not in coded]; print("coded",len(coded),"of",len(clean),"missing",len(missing))
rows=[]
for cid,r in clean.items():
    d=coded.get(cid,{}); rows.append({**r,**{k:(json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v) for k,v in d.items() if k!="cid"}})
fields=list(clean[next(iter(clean))].keys())+["lang","stage","persona","conditions","pain_phrase","objection","competitor","desire","insight","quote_worthy"]
with open("comments_coded.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(rows)
C=collections.Counter
def norm(s): return re.sub(r"\s+"," ",(s or "").strip().lower())
stage=C(coded[c].get("stage") for c in coded)
lang=C(coded[c].get("lang") for c in coded)
persona=C(norm(coded[c].get("persona")) for c in coded if norm(coded[c].get("persona")))
cond=C(norm(x) for c in coded for x in coded[c].get("conditions") or [])
obj=C(norm(coded[c].get("objection")) for c in coded if norm(coded[c].get("objection")))
comp=C(); compst=collections.defaultdict(C)
for c in coded:
    for x in coded[c].get("competitor") or []:
        b=norm(x.get("brand")).replace("sketchers","skechers").replace("hokas","hoka"); comp[b]+=1; compst[b][x.get("stance")]+=1
out={"n":len(coded),"stage":stage.most_common(),"lang":lang.most_common(),"persona":persona.most_common(60),"conditions":cond.most_common(40),
     "objections":obj.most_common(80),"competitors":[(b,n,dict(compst[b])) for b,n in comp.most_common(30)]}
# per-ad profile
per=collections.defaultdict(lambda:{"n":0,"stage":C(),"persona":C(),"objection":C(),"likes":0})
for cid,d in coded.items():
    a=clean[cid]["ad_name"]; p=per[a]; p["n"]+=1; p["stage"][d.get("stage")]+=1; p["likes"]+=int(clean[cid]["likes"] or 0)
    if norm(d.get("persona")): p["persona"][norm(d["persona"])]+=1
    if norm(d.get("objection")): p["objection"][norm(d["objection"])]+=1
out["per_ad"]=sorted([{"ad":a,"spend":int(next(r["ad_spend"] for r in clean.values() if r["ad_name"]==a)),"n":p["n"],"likes":p["likes"],
    "stage":p["stage"].most_common(4),"persona":p["persona"].most_common(4),"objection":p["objection"].most_common(5)} for a,p in per.items()],key=lambda x:-x["spend"])
# quote bank by persona/objection
qb=collections.defaultdict(list)
for cid,d in coded.items():
    if d.get("quote_worthy"):
        key=norm(d.get("persona")) or ("objection: "+norm(d.get("objection")) if norm(d.get("objection")) else d.get("stage"))
        qb[key].append({"cid":cid,"likes":int(clean[cid]["likes"] or 0),"ad":clean[cid]["ad_name"][:50],"text":clean[cid]["text"][:400],"insight":d.get("insight")})
out["quotes"]={k:sorted(v,key=lambda x:-x["likes"]) for k,v in sorted(qb.items(),key=lambda kv:-len(kv[1]))}
json.dump(out,open("digest.json","w"),ensure_ascii=False,indent=1)
print(json.dumps({k:out[k] for k in ("n","stage","lang")},ensure_ascii=False))
print("personas",out["persona"][:40]); print("conditions",out["conditions"][:25]); print("objections",out["objections"][:50]); print("competitors",out["competitors"][:15])
print("quote buckets",[(k,len(v)) for k,v in list(out["quotes"].items())[:30]])
