"""Pull every comment for selected ads. Resumable.
usage: python3 pull.py selection.json [max_credits]
selection.json: list of platform_ad_ids (priority order)."""
import json, sys, os, time
from atria import get
import atria
ads=json.load(open("ads.json"))
sel=json.load(open(sys.argv[1])); MAXC=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
st=json.load(open("state.json")) if os.path.exists("state.json") else {"done":{}, "seen":{}, "threads":{}, "retry":[]}
# done: "adid|surface" -> thread_id or "empty"/"error:..."
# seen: comment_id -> thread_id ; threads: thread_id -> {"ads":[...], "surface":..., "n":..}
out=open("comments.jsonl","a"); log=open("pull_log.txt","a")
def save(): json.dump(st,open("state.json.tmp","w")); os.replace("state.json.tmp","state.json")
def fetch(ad, surface, cursor=None):
    p={"include_comments":"true","comment_surface":surface,"comments_limit":100,"metrics":"spend"}
    if cursor: p["comments_cursor"]=cursor
    return get(f"ad-accounts/{ads[ad]['account_id']}/ads/{ad}", p)["comments"]
start=atria.CALLS
for i,ad in enumerate(sel):
    for surface in ("facebook","instagram"):
        key=f"{ad}|{surface}"
        if key in st["done"] and not st["done"][key].startswith("error"): continue
        if atria.CALLS-start>=MAXC: save(); print("budget reached",atria.CALLS-start,file=log,flush=True); sys.exit(0)
        try: c=fetch(ad,surface)
        except Exception as e: st["done"][key]="error:"+str(e)[:80]; continue
        if c.get("availability")!="ok":
            st["done"][key]="error:"+str(c.get("availability")); continue
        cm=c["comments"]
        if not cm: st["done"][key]="empty"; continue
        sig=lambda x:(x.get("created_at") or "")+"|"+(x.get("text") or "")[:80]
        hit=next((st["seen"][sig(x)] for x in cm if sig(x) in st["seen"] and len(cm)>=1), None)
        if hit:
            st["threads"][hit]["ads"].append(ad); st["done"][key]=hit; continue
        tid=f"{surface[:2]}_{ad}"
        st["threads"][tid]={"ads":[ad],"surface":surface,"total_count":c.get("total_count"),"n":0,"partial":c.get("partial")}
        while True:
            for x in cm:
                if sig(x) in st["seen"]: continue
                st["seen"][sig(x)]=tid
                a=x.get("author") or {}
                out.write(json.dumps({"thread":tid,"surface":surface,"first_ad":ad,"id":x["id"],"parent_id":x.get("parent_id"),
                    "created_at":x.get("created_at"),"like_count":x.get("like_count"),"reply_count":x.get("reply_count"),
                    "author_is_named":bool(a.get("name")),"author_name":a.get("name"),"text":x.get("text")})+"\n")
                st["threads"][tid]["n"]+=1
            cur=c.get("next_cursor")
            if not cur: break
            try: c=fetch(ad,surface,cur); cm=c["comments"]
            except Exception as e: st["threads"][tid]["incomplete"]=str(e)[:80]; break
        out.flush(); st["done"][key]=tid
        print(i,key,"thread",tid,"n",st["threads"][tid]["n"],"of",st["threads"][tid]["total_count"],"calls",atria.CALLS-start,file=log,flush=True)
    if i%10==0: save()
save(); print("finished selection, calls",atria.CALLS-start,file=log,flush=True)
