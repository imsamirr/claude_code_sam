"""COM514 v2: presenter clips re-lip-synced with Kie kling/ai-avatar-pro (OmniHuman long clips jumped every 1-2 s).
Same audio as v1 (gen/doc/<seg>.wav), keyframes gen/doc2/<key>_1080.jpg (K1/K3/K4 with clear logos).
    python gen/make_avatar.py submit d1 d3 ...   -> gen/doc2/tasks.json
    python gen/make_avatar.py poll               -> gen/doc2/<seg>.mp4"""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; D = "gen/doc2"
SEG = json.load(open("gen/doc/segments.json")); TF = f"{D}/tasks.json"
tasks = json.load(open(TF)) if os.path.exists(TF) else {}
PROMPT = ("A woman podiatrist in navy scrubs sits in her clinic and talks warmly and naturally to the camera in English, like she is explaining to a patient; "
          "natural blinking, small natural head movements; she holds the shoe steady at chest height with both hands the whole time; "
          "the shoe keeps its exact shape, colour and logo; static camera, office background unchanged.")
def up(path):
    for a in range(4):
        try: return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")}, data={"uploadPath": "comfortwear/com514", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
        except Exception as e: print("upload retry", e); time.sleep(5)
def save(): json.dump(tasks, open(TF, "w"), indent=1)
if sys.argv[1] == "submit":
    for n in sys.argv[2:]:
        k = SEG[n]["key"]
        for a in range(4):
            r = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": "kling/ai-avatar-pro", "input": {"image_url": up(f"{D}/{k}_1080.jpg"), "audio_url": up(f"gen/doc/{n}.wav"), "prompt": PROMPT}}, timeout=60).json()
            print(n, r.get("code"), r.get("msg"), flush=True)
            if r.get("code") == 200: tasks[n] = {"task": r["data"]["taskId"], "key": k}; save(); break
            time.sleep(15)
        time.sleep(3)
else:
    left = {n for n in tasks if not os.path.exists(f"{D}/{n}.mp4") and "fail" not in tasks[n]}
    t0 = time.time()
    while left and time.time() - t0 < 3000:
        for n in sorted(left):
            d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tasks[n]["task"]}, headers=H, timeout=60).json().get("data") or {}
            if d.get("state") == "success":
                u = json.loads(d["resultJson"])["resultUrls"][0]; open(f"{D}/{n}.mp4", "wb").write(requests.get(u, timeout=600).content)
                tasks[n].update(url=u, credits=d.get("creditsConsumed")); left.discard(n); print("done", n, d.get("creditsConsumed"), flush=True)
            elif d.get("state") == "fail": tasks[n]["fail"] = d.get("failMsg"); left.discard(n); print("FAIL", n, d.get("failMsg"), flush=True)
        save(); time.sleep(15) if left else None
    print("credits", sum(t.get("credits") or 0 for t in tasks.values()), "left", sorted(left))
