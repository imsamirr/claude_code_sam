import os,requests,time,json,sys
s=requests.Session(); s.headers["X-API-Key"]=os.environ["ATRIA_API_KEY"]
OUT=sys.argv[1]
def get(params):
    for a in range(8):
        try: r=s.get("https://api.tryatria.com/open/v1/ad-library/search",params=params,timeout=180)
        except Exception as e: print("net",e,flush=True); time.sleep(3*2**a); continue
        if r.status_code in (429,500,502,503,504): time.sleep(3*2**min(a,5)); continue
        b=r.json()
        if "data" not in b: print("ERR",r.status_code,str(b)[:200],flush=True); time.sleep(3*2**min(a,5)); continue
        return b["data"]
    raise RuntimeError("failed")
ADV={"Sculpiflex (Try Sculpiflex)":"m106421158852533","Sculpiflex (Dr. Christy Matis page)":"m103469342790992","Sculpiflex (Christy Matis page 2)":"m1139074375959441","Sculpiflex (Body Stories with Anna)":"m125790300614469",
"Revomadic":"m102119471878321","Redu Sculpt":"m106803205695061","Nordic Sculpt (NordicSculpt Co.)":"m463589016842871","Nordic Sculpt (NordicSculpt)":"m186009024597987",
"DermaQ (Aubrey Hayes page)":"m105077735387084","INIA":"m351191614737435","Lifepro":"m1827269397536091","Nomend":"m498072966723030",
"Capriccio (FIRMLY)":"m315303275005886","SheVitality":"m475810848941464","Ascily":"m265655206622791"}
calls=0; seen=set()
with open(OUT,"w") as f:
  for label,a in ADV.items():
    for mf in ["image","video"]:
        cur=None; n=0
        while True:
            p={"brand_id":a,"min_days_running":15,"media_format":mf,"page_size":50,"order":"most_active"}
            if cur: p["cursor"]=cur
            d=get(p); calls+=1
            for it in d["items"]:
                if it["id"] in seen: continue
                seen.add(it["id"]); it["_competitor"]=label; f.write(json.dumps(it)+"\n"); n+=1
            cur=d.get("cursor")
            if not cur or not d["items"]: break
        print(f"{label} {mf}: {n} (calls so far {calls})",flush=True)
print("DONE",len(seen),"calls",calls)
