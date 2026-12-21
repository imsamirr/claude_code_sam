"""Kie kling/ai-avatar-pro lip-sync of every plan segment from the doctor's green still.
    python lip.py <k>   (submits each missing segment one at a time, then polls; resumable)  -> <k>/build/lip/<seg>.mp4
Task ids and credits in <k>/build/lip/tasks.json (one process per ad: never run two on the same file)."""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; k = sys.argv[1]; D = f"{k}/build/lip"; os.makedirs(D, exist_ok=True)
STILL = {"vid1": "gen/stills/S2_green_1080.jpg", "vid2": "gen/stills/M3_green_1080.jpg"}[k]
PROMPT = {"vid1": "A woman podiatrist in navy scrubs talks warmly and naturally to the camera in English, like she is explaining to a patient; "
                  "natural blinking, small natural head nods and movements, relaxed shoulders, mouth clearly forming every word; "
                  "the flat green screen background stays plain, even green and unchanged; static camera, no zoom.",
          "vid2": "A male podiatrist in a white lab coat talks warmly and confidently to the camera in English, like he is explaining to a patient; "
                  "natural blinking, small natural head nods and movements, relaxed shoulders, mouth clearly forming every word; "
                  "the flat green screen background stays plain, even green and unchanged; static camera, no zoom."}[k]
segs = json.load(open(f"{k}/build/plan.json"))["segs"]; TF = f"{D}/tasks.json"
tasks = json.load(open(TF)) if os.path.exists(TF) else {}
def save(): json.dump(tasks, open(TF + ".tmp", "w"), indent=1); os.replace(TF + ".tmp", TF)
def up(path):
    for a in range(5):
        try: return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")}, data={"uploadPath": f"comfortwear/decwk2doc_{k}", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
        except Exception as e: print("upload retry", e, flush=True); time.sleep(5 * (a + 1))
    raise RuntimeError("upload " + path)
img = tasks.get("_img") or up(STILL); tasks["_img"] = img; save()
for s in segs:
    n = s["id"]
    if os.path.exists(f"{D}/{n}.mp4") or (n in tasks and "fail" not in tasks[n]): continue
    for a in range(5):
        r = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": "kling/ai-avatar-pro", "input": {"image_url": img, "audio_url": up(f"{k}/build/seg/{n}.wav"), "prompt": PROMPT}}, timeout=60).json()
        print("submit", n, r.get("code"), r.get("msg"), flush=True)
        if r.get("code") == 200: tasks[n] = {"task": r["data"]["taskId"], "dur": round(s["e"] - s["s"], 2)}; save(); break
        time.sleep(20)
    time.sleep(3)
left = {n for n in tasks if n.startswith("s") and not os.path.exists(f"{D}/{n}.mp4") and "fail" not in tasks[n]}
t0 = time.time()
while left and time.time() - t0 < 7000:
    for n in sorted(left):
        try: d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tasks[n]["task"]}, headers=H, timeout=60).json().get("data") or {}
        except Exception as e: print("poll err", e, flush=True); continue
        if d.get("state") == "success":
            u = json.loads(d["resultJson"])["resultUrls"][0]; open(f"{D}/{n}.mp4", "wb").write(requests.get(u, timeout=600).content)
            tasks[n].update(url=u, credits=d.get("creditsConsumed")); left.discard(n); print("done", n, d.get("creditsConsumed"), flush=True)
        elif d.get("state") == "fail": tasks[n]["fail"] = d.get("failMsg"); left.discard(n); print("FAIL", n, d.get("failMsg"), flush=True)
    save(); time.sleep(20) if left else None
print("credits", round(sum(t.get("credits") or 0 for n, t in tasks.items() if n.startswith("s")), 1), "left", sorted(left), "failed", [n for n, t in tasks.items() if n.startswith("s") and "fail" in t], flush=True)
