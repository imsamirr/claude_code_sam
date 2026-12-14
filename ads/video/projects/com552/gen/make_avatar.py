"""Baby doctor avatar lip-synced to the converted VO with Kie kling/ai-avatar-pro (one job per avatar span of the original).
    python gen/make_avatar.py submit F1 F5 ...   -> gen/avatar/tasks.json
    python gen/make_avatar.py poll               -> gen/avatar/<name>.mp4"""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; D = "gen/avatar"
SEG = json.load(open(f"{D}/segments.json")); TF = f"{D}/tasks.json"
tasks = json.load(open(TF)) if os.path.exists(TF) else {}
PROMPT = {"K_office": "A cute baby doctor in black glasses and a small white lab coat over blue scrubs sits behind a desk in a podiatry office and talks confidently to the camera in English; natural blinking, small natural head movements, baby-like expressions; his little hands stay clasped together on the desk with only small movements; static camera, office background unchanged.",
          "K_green2": "A cute baby doctor in black glasses and a small white lab coat over blue scrubs talks confidently to the camera in English, hands clasped in front of him with small gestures; natural blinking, small natural head movements, baby-like expressions; static camera, plain flat green screen background stays perfectly uniform and unchanged."}
def up(path):
    for a in range(4):
        try: return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")}, data={"uploadPath": "comfortwear/com552", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
        except Exception as e: print("upload retry", e); time.sleep(5)
def save(): json.dump(tasks, open(TF, "w"), indent=1)
if sys.argv[1] == "submit":
    keys = {}
    for n in sys.argv[2:]:
        k = SEG[n][4]
        if k not in keys: keys[k] = up(f"gen/keys/{k}.jpg")
        r = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": "kling/ai-avatar-pro", "input": {"image_url": keys[k], "audio_url": up(f"{D}/{n}.wav"), "prompt": PROMPT[k]}}, timeout=60).json()
        print(n, r.get("code"), r.get("msg"), flush=True)
        if r.get("code") == 200: tasks[n] = {"task": r["data"]["taskId"], "key": k, "prompt": PROMPT[k]}; save()
else:
    left = {n for n in tasks if not os.path.exists(f"{D}/{n}.mp4") and "fail" not in tasks[n]}
    while left:
        for n in sorted(left):
            d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tasks[n]["task"]}, headers=H, timeout=60).json().get("data") or {}
            if d.get("state") == "success":
                u = json.loads(d["resultJson"])["resultUrls"][0]; open(f"{D}/{n}.mp4", "wb").write(requests.get(u, timeout=600).content)
                tasks[n].update(url=u, credits=d.get("creditsConsumed")); left.discard(n); print("done", n, d.get("creditsConsumed"), flush=True)
            elif d.get("state") == "fail": tasks[n]["fail"] = d.get("failMsg"); left.discard(n); print("FAIL", n, d.get("failMsg"), flush=True)
        save(); time.sleep(15) if left else None
    print("credits", sum(t.get("credits") or 0 for t in tasks.values()))
