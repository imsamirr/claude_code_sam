"""Doctor lip-sync (spanish-ads step 5): each on-camera podiatrist span of the warped base + the Spanish VO for the same span ->
Kie volcengine/video-to-video-lip-sync (lite), mouth only. Small-doctor split shots are cropped (x0-300, y800-1280) and upscaled 2x first.
python gen/mk_lip.py prep | run [ids]   -> gen/lip/<id>.mp4, gen/lip/_log.json (task, credits)"""
import json, os, sys, subprocess, time, requests
sys.path.insert(0,"edit"); sys.path.insert(0,"../../scripts"); import warp
SPANS={"D1":(16.433,22.967,"full"),"S1":(22.967,24.70,"crop"),"S2":(27.40,36.067,"crop"),"D2":(65.00,71.40,"full"),"D3":(113.20,115.967,"full"),"D4":(120.30,127.333,"full")}
CROP="crop=300:480:0:800,scale=600:960"
def jobs():
    J=[]
    for H in ["H1","H2"]:
        tl=warp.load(H)
        for k,(a,b,kind) in SPANS.items():
            if H=="H2" and k!="D1": continue                     # the body after the opener is identical in both cuts
            T0=warp.out_t(tl,a); T1=warp.out_t(tl,b); jid=f"{k}_{H}" if k=="D1" else k
            J.append({"id":jid,"H":H,"T0":round(T0,3),"T1":round(T1,3),"kind":kind})
    return J
if sys.argv[1]=="prep":
    for j in jobs():
        vf=["-vf",CROP] if j["kind"]=="crop" else []
        d=j["T1"]-j["T0"]
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(j["T0"]),"-i",f"build/{j['H']}/base.mp4","-t",f"{d:.3f}","-an",*vf,"-c:v","libx264","-crf","16","-pix_fmt","yuv420p",f"gen/lip/src_{j['id']}.mp4"],check=True)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(j["T0"]),"-i",f"build/{j['H']}/vo.wav","-t",f"{d:.3f}","-ac","1","-ar","44100",f"gen/lip/{j['id']}.wav"],check=True)
        print(j["id"],round(d,2),"s",j["kind"])
    json.dump(jobs(),open("gen/lip/jobs.json","w"),indent=1)
else:
    import kie
    only=set(sys.argv[2:]); log=json.load(open("gen/lip/_log.json")) if os.path.exists("gen/lip/_log.json") else {}
    for j in jobs():
        if only and j["id"] not in only: continue
        if os.path.exists(f"gen/lip/{j['id']}.mp4") or (j["id"] in log and log[j["id"]].get("state")!="fail"): continue
        v=kie.upload(f"gen/lip/src_{j['id']}.mp4","comfortwear/com498"); a=kie.upload(f"gen/lip/{j['id']}.wav","comfortwear/com498")
        tid=kie.create("volcengine/video-to-video-lip-sync",{"mode":"lite","video_url":v,"audio_url":a,"align_audio":True,"align_audio_reverse":True})
        log[j["id"]]={"task":tid,"state":"submitted","t":time.time()}; json.dump(log,open("gen/lip/_log.json","w"),indent=1); print("submitted",j["id"],tid,flush=True)
        time.sleep(2)
    t0=time.time()
    while time.time()-t0<5400:
        left=[k for k,v in log.items() if v["state"]=="submitted"]
        if not left: break
        time.sleep(15)
        for k in left:
            st,res=kie.status(log[k]["task"])
            if st=="success":
                log[k].update(state="success",url=res[0][0],credits=res[1]); open(f"gen/lip/{k}.mp4","wb").write(requests.get(res[0][0],timeout=300).content); print("done",k,res[1],flush=True)
            elif st=="fail": log[k].update(state="fail",err=str(res)); print("FAIL",k,res,flush=True)
        json.dump(log,open("gen/lip/_log.json","w"),indent=1)
    print("credits",sum(v.get("credits") or 0 for v in log.values()))
