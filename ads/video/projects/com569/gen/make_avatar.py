"""Dr. Rodriguez (base ad COM284_HO1 podiatrist, AI avatar) lip-synced to our VO with Kie kling/ai-avatar-pro, one job per span.
    python gen/make_avatar.py submit d1 d3 ...  -> gen/avatar/tasks.json ;  python gen/make_avatar.py poll -> gen/avatar/<name>.mp4"""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; D = "gen/avatar"
SEG = json.load(open(f"{D}/segments.json")); TF = f"{D}/tasks.json"
tasks = json.load(open(TF)) if os.path.exists(TF) else {}
BASE = "A woman podiatrist in teal-blue scrubs with a stethoscope talks warmly and confidently to the camera in English; natural blinking, small natural head movements and facial expressions; static camera; "
PROMPT = {"K_green": BASE + "her hands stay together in front of her; the plain flat green screen background stays perfectly uniform and unchanged.",
          "K_clinic": BASE + "her hands stay clasped on the desk; exam-room background unchanged.",
          "K_skx_b": BASE + "she holds the dark sneaker up steadily beside her, the shoe keeps its exact shape; exam-room background unchanged.",
          "K_hoka": BASE + "she holds the two pink HOKA shoes steadily in both hands, the shoes and their logos keep their exact shape; exam-room background unchanged.",
          "K_nb": BASE + "she holds the grey New Balance shoes steadily, the shoes and the N logo keep their exact shape; exam-room background unchanged.",
          "K_on": BASE + "she holds the white On running shoes steadily in both hands, the shoes keep their exact shape; exam-room background unchanged.",
          "K_cw": BASE + "she holds the black and purple knit sneakers steadily in both hands, the shoes keep their exact shape; exam-room background unchanged."}
def up(path):
    for a in range(4):
        try: return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")}, data={"uploadPath": "comfortwear/com569", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
        except Exception as e: print("upload retry", e); time.sleep(5)
def save(): json.dump(tasks, open(TF, "w"), indent=1)
if sys.argv[1] == "submit":
    keys = {}
    for n in sys.argv[2:]:
        if n in tasks and "fail" not in tasks[n]: continue
        k = SEG[n]["key"]
        if k not in keys: keys[k] = up(f"gen/keys/{k}_1080.jpg")
        for a in range(5):
            r = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": "kling/ai-avatar-pro", "input": {"image_url": keys[k], "audio_url": up(f"{D}/{n}.wav"), "prompt": PROMPT[k]}}, timeout=60).json()
            print(n, r.get("code"), r.get("msg"), flush=True)
            if r.get("code") == 200: tasks[n] = {"task": r["data"]["taskId"], "key": k}; save(); break
            time.sleep(20 * (a + 1))
        time.sleep(8)
else:
    left = {n for n in tasks if not os.path.exists(f"{D}/{n}.mp4") and "fail" not in tasks[n]}
    while left:
        for n in sorted(left):
            d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tasks[n]["task"]}, headers=H, timeout=60).json().get("data") or {}
            if d.get("state") == "success":
                u = json.loads(d["resultJson"])["resultUrls"][0]; open(f"{D}/{n}.mp4", "wb").write(requests.get(u, timeout=600).content)
                tasks[n].update(url=u, credits=d.get("creditsConsumed")); left.discard(n); print("done", n, d.get("creditsConsumed"), flush=True)
            elif d.get("state") == "fail": tasks[n]["fail"] = d.get("failMsg"); left.discard(n); print("FAIL", n, d.get("failMsg"), flush=True)
        save(); time.sleep(20) if left else None
    print("credits", sum(t.get("credits") or 0 for t in tasks.values()))
