import json,os,sys,io,re,requests,collections
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
SP=sys.argv[1]; RAW=os.environ.get("RAW",f"{SP}/atria_ads/raw.jsonl"); TH=f"{SP}/atria_ads/thumbs"; OUT=sys.argv[2]; GAL=sys.argv[3]
os.makedirs(TH,exist_ok=True); os.makedirs(OUT,exist_ok=True); os.makedirs(f"{GAL}/sprites",exist_ok=True)
ads=[json.loads(l) for l in open(RAW)]
print("ads",len(ads))
def prev(a):
    if a.get("videos"): return a["videos"][0].get("preview_image_url")
    if a.get("images"): return a["images"][0]["url"]
def vid(a): return a["videos"][0]["url"] if a.get("videos") else ""
CW,CH=144,192
def dl(a):
    p=f"{TH}/{a['id']}.jpg"; hp=p+".h"
    if os.path.exists(hp): return a["id"],open(hp).read()
    u=prev(a)
    if not u: return a["id"],""
    for t in range(3):
        try:
            r=requests.get(u,timeout=60)
            if r.status_code!=200: continue
            im=Image.open(io.BytesIO(r.content)).convert("RGB")
            g=im.convert("L").resize((9,8),Image.LANCZOS); px=list(g.tobytes())
            h=0
            for y in range(8):
                for x in range(8): h=(h<<1)|(px[y*9+x]>px[y*9+x+1])
            im.thumbnail((CW*2,CH*2)); im.save(p,"JPEG",quality=80)
            open(hp,"w").write(f"{h:016x}"); return a["id"],f"{h:016x}"
        except Exception as e: err=e
    return a["id"],""
with ThreadPoolExecutor(32) as ex: H=dict(ex.map(dl,ads))
print("hashed",sum(1 for v in H.values() if v))
# product tagging for multi-product brands
def product(a):
    c=a["_competitor"]; u=(a.get("link_url") or "").lower(); t=" ".join([u,a.get("title") or "",a.get("body") or ""]).lower()
    def first(rules,default):
        for ks,name,rel in rules:
            if any(k in u for k in ks): return name,rel
        for ks,name,rel in rules:
            if any(k in t for k in ks): return name,rel
        return default
    if c=="INIA":
        return first([(["fascior"],"FASCIOR body device",1),(["turbo"],"TURBO waist belt",1),(["pulse-red","pulse "],"PULSE red-light core belt",1),
            (["curvify"],"Curvify EMS shorts",1),(["sphera"],"Sphera RF/EMS body device",1),
            (["facial","face","mask","flare","glow","lumin","haute","glace","regen","cap","eye","neck"],"Face / hair device",0)],("Other INIA product",0))
    if c=="Lifepro":
        return first([(["allevared"],"AllevaRed red-light belt",1),(["vibrared"],"VibraRed red light",1),(["bioremedy","sauna"],"Infrared sauna blanket",0),
            (["vibration","waver","rumblex","plate"],"Vibration plate",0)],("Other Lifepro product",0))
    if c=="Revomadic":
        return first([(["face-geni","face genie","facegenie"],"Face Genie",0),(["walking","treadmill"],"Walking pad",0),(["genie-smart-wand","genie wand"],"Genie wand",0),
            (["revo-wave"],"Revo Wave",0),(["cupp","cupper","sculptor","revo-bundle","cellulite"],"Smart Cupper (body)",1)],("Other Revomadic product",0))
    return "",1
fam=lambda a: a["_competitor"].split(" (")[0]
# group within family+format by dhash hamming<=6 (+duration within 1s for video)
par={a["id"]:a["id"] for a in ads}
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
byk=collections.defaultdict(list)
for a in ads: byk[(fam(a),a["media_format"])].append(a)
for k,L in byk.items():
    L=[a for a in L if H.get(a["id"])]
    hv=[int(H[a["id"]],16) for a in L]; dv=[a.get("video_duration") or 0 for a in L]
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            if bin(hv[i]^hv[j]).count("1")<=6 and abs(dv[i]-dv[j])<=1.0:
                ri,rj=f(L[i]["id"]),f(L[j]["id"])
                if ri!=rj: par[ri]=rj
G=collections.defaultdict(list)
for a in ads: G[f(a["id"])].append(a)
groups=[]
for L in G.values():
    L.sort(key=lambda a:-a["days_running"]); r=L[0]
    groups.append(dict(id=r["id"],competitor=fam(r),page=r["brand_name"],format="Video" if r["media_format"]=="video" else ("Static"),
      product=product(r)[0],rel=product(r)[1],days=r["days_running"],start=(min(a["start_date"] for a in L) or "")[:10],
      end=(max((a.get("last_seen_date") or a.get("end_date") or "") for a in L))[:10],
      active=any(a["status"]=="active" for a in L),n_ads=len(L),
      copies=len({(a.get("title") or "",(a.get("body") or "")[:300]) for a in L}),
      title=r.get("title") or "",body=r.get("body") or "",cta=r.get("cta_text") or "",link=r.get("link_url") or "",
      dur=round(r.get("video_duration") or 0),themes=r.get("themes") or [],
      meta=f"https://www.facebook.com/ads/library/?id={r['platform_native_id']}",preview=prev(r) or "",video=vid(r),
      all_ids=[a["id"] for a in L]))
groups.sort(key=lambda g:-g["days"])
print("groups",len(groups),collections.Counter((g["competitor"],g["format"]) for g in groups))
# sprites
N=100; COLS=10
for si in range(0,len(groups),N):
    sp=Image.new("RGB",(CW*COLS,CH*((min(N,len(groups)-si)+COLS-1)//COLS)),(24,24,27))
    for k,g in enumerate(groups[si:si+N]):
        p=f"{TH}/{g['id']}.jpg"
        if os.path.exists(p):
            im=Image.open(p); im.thumbnail((CW,CH))
            x=(k%COLS)*CW+(CW-im.width)//2; y=(k//COLS)*CH+(CH-im.height)//2; sp.paste(im,(x,y))
        g["sp"]=[si//N,k]
    sp.save(f"{GAL}/sprites/s{si//N:03d}.jpg","JPEG",quality=72,optimize=True)
# gallery data: one record per line
keys=["id","competitor","page","format","product","rel","days","start","end","active","n_ads","copies","title","body","cta","link","dur","themes","meta","preview","video","sp"]
with open(f"{GAL}/ads.json","w") as fo:
    fo.write("[\n"+",\n".join(json.dumps({k:g[k] for k in keys},ensure_ascii=False) for g in groups)+"\n]\n")
# CSV + XLSX
import csv
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment
cols=["Preview","Competitor","Page","Format","Product","Body/skin device ad?","Days running (max)","First seen","Last seen","Active now","Ads using this creative","Copy variants","Headline","Primary text","CTA","Landing page","Video length (s)","Themes (Atria)","Atria ad ID","Meta Ad Library","Preview image","Video file","All Atria ad IDs"]
def row(g,img=True): return [f'=IMAGE("{g["preview"]}")' if img and g["preview"] else "",g["competitor"],g["page"],g["format"],g["product"],"Yes" if g["rel"] else "No",g["days"],g["start"],g["end"],"Yes" if g["active"] else "No",g["n_ads"],g["copies"],g["title"],g["body"],g["cta"],g["link"],g["dur"] or "",", ".join(g["themes"]),g["id"],g["meta"],g["preview"],g["video"]," ".join(g["all_ids"])]
with open(f"{OUT}/competitor_creatives_15plus_days.csv","w",newline="") as fo:
    w=csv.writer(fo); w.writerow(cols[1:]); [w.writerow(row(g,False)[1:]) for g in groups]
with open(f"{OUT}/competitor_ads_15plus_days_all.csv","w",newline="") as fo:
    w=csv.writer(fo); w.writerow(["Competitor","Page","Format","Days running","Start","End/last seen","Status","Headline","Primary text","Landing page","Video length (s)","Atria ad ID","Meta Ad Library","Preview image","Video file","Creative group (Atria ID)"])
    for a in sorted(ads,key=lambda a:-a["days_running"]):
        w.writerow([fam(a),a["brand_name"],a["media_format"],a["days_running"],(a["start_date"] or "")[:10],(a.get("last_seen_date") or a.get("end_date") or "")[:10],a["status"],a.get("title") or "",a.get("body") or "",a.get("link_url") or "",round(a.get("video_duration") or 0) or "",a["id"],f"https://www.facebook.com/ads/library/?id={a['platform_native_id']}",prev(a) or "",vid(a),f(a["id"])])
wb=Workbook(); ws=wb.active; ws.title="Creatives (deduped)"
ws.append(cols)
for g in groups: ws.append(row(g))
for c in ws[1]: c.font=Font(bold=True)
for i,wd in enumerate([22,14,22,9,16,10,10,11,11,8,9,9,30,60,10,30,8,24,20,30,30,30,30],1): ws.column_dimensions[ws.cell(1,i).column_letter].width=wd
for r in range(2,ws.max_row+1):
    ws.row_dimensions[r].height=120
    ws.cell(r,14).alignment=Alignment(wrap_text=True,vertical="top")
    for c in (20,21,22):
        v=ws.cell(r,c).value
        if v: ws.cell(r,c).hyperlink=v
ws.freeze_panes="B2"
s2=wb.create_sheet("Summary"); s2.append(["Competitor","Format","Creatives","Ads","Active now","Longest run (days)"])
agg=collections.defaultdict(lambda:[0,0,0,0])
for g in groups:
    x=agg[(g["competitor"],g["format"])]; x[0]+=1; x[1]+=g["n_ads"]; x[2]+=g["active"]; x[3]=max(x[3],g["days"])
for (c,fm),x in sorted(agg.items()): s2.append([c,fm]+x)
wb.save(f"{OUT}/competitor_creatives_15plus_days.xlsx")
json.dump({f"{c}|{fm}":x for (c,fm),x in agg.items()},open(f"{GAL}/summary_debug.json","w"))
print("done")
