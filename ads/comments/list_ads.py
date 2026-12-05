import json, datetime as dt, os
from atria import get
import atria
accs={"WearOrtho":"a829d015648d481fb70eb471556cdb77","WearOrtho V2":"762c1ba5c0514dbe8a073b1445c0cbb9"}
MIN=15.0
os.makedirs("quarters",exist_ok=True)
log=open("enum_log.txt","a")
for name,acc in accs.items():
    d=dt.date(2026,12,4); empty=0
    while d>dt.date(2023,8,1) and empty<2:
        a=d-dt.timedelta(days=91); fn=f"quarters/{acc}_{a}.json"
        if os.path.exists(fn):
            empty = empty+1 if json.load(open(fn))["total"]==0 else 0
            d=a-dt.timedelta(days=1); continue
        off=0; rows=[]; total=0
        try:
            while True:
                data=get(f"ad-accounts/{acc}/ads",{"period":"custom","date_start":str(a),"date_stop":str(d),"limit":50,"offset":off,"sort_by":"spend","metrics":"spend,impressions,purchases,roas"})
                total=data.get("total",0); items=data["items"]; stop=False
                for it in items:
                    if (it["metrics"].get("spend") or 0)<MIN: stop=True; break
                    rows.append(it)
                if stop or not data.get("has_more") or not items: break
                off+=50
        except RuntimeError as e:
            print(name,a,d,"ERROR",e,file=log,flush=True); break
        json.dump({"account":name,"account_id":acc,"start":str(a),"stop":str(d),"total":total,"items":rows},open(fn,"w"))
        print(name,a,d,"total",total,"kept",len(rows),"calls",atria.CALLS,file=log,flush=True)
        empty = empty+1 if total==0 else 0
        d=a-dt.timedelta(days=1)
print("unique ads done calls",atria.CALLS,file=log,flush=True)
