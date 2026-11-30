"""Kie.ai helper for animation projects (references/animation_kie.md).

  python kie.py balance
  python kie.py upload <file> <uploadPath>                      -> public URL
  python kie.py jobs <jobs.json> <outdir> [--only id1,id2] [--force]
      jobs.json: [{"id": "s01", "kind": "image", "prompt": ..., "refs": [urls or local files]},
                  {"id": "v01", "kind": "video", "prompt": ..., "first": url|file|"@s01", "model": "veo3_fast"|"veo3_lite",
                   "duration": 8, "resolution": "720p"}]
      Submits every job not already done (outdir/<id>.png|.mp4), polls all in parallel, downloads,
      records task ids + urls + credits in outdir/_kie_log.json (resumable: rerun to continue).
"""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}
API = "https://api.kie.ai/api/v1"

def balance():
    return requests.get(f"{API}/chat/credit", headers=H, timeout=30).json()["data"]

def upload(path, up="comfortwear/anim"):
    for a in range(4):
        try:
            r = requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H,
                              files={"file": open(path, "rb")}, data={"uploadPath": up, "fileName": os.path.basename(path)}, timeout=180).json()
            return r["data"]["downloadUrl"]
        except Exception as e:
            print("upload retry", path, e, flush=True); time.sleep(5 * (a + 1))
    raise RuntimeError("upload failed " + path)

def create(model, inp):
    for a in range(4):
        r = requests.post(f"{API}/jobs/createTask", headers=H, json={"model": model, "input": inp}, timeout=60).json()
        if r.get("code") == 200: return r["data"]["taskId"]
        print("create error", r, flush=True)
        if r.get("code") in (402, 401, 422): raise RuntimeError(r)
        time.sleep(10 * (a + 1))
    raise RuntimeError(r)

def status(tid):
    d = requests.get(f"{API}/jobs/recordInfo", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
    st = d.get("state")
    if st == "success": return "success", (json.loads(d["resultJson"])["resultUrls"], d.get("creditsConsumed"))
    if st == "fail": return "fail", d.get("failMsg") or d.get("failCode")
    return st or "waiting", None

def run_jobs(jf, outdir, only=None, force=False):
    os.makedirs(outdir, exist_ok=True)
    jobs = json.load(open(jf)); logf = f"{outdir}/_kie_log.json"
    log = json.load(open(logf)) if os.path.exists(logf) else {}
    save = lambda: json.dump(log, open(logf, "w"), indent=1)
    ext = lambda j: "png" if j["kind"] == "image" else "mp4"
    url_cache = log.setdefault("_uploads", {})
    def pub(x):
        if x.startswith("http"): return x
        if x.startswith("@"):
            return log[x[1:]]["url"]
        if x not in url_cache: url_cache[x] = upload(x, "comfortwear/" + os.path.basename(os.path.abspath(outdir))); save()
        return url_cache[x]
    b0 = balance(); print("balance", b0, flush=True)
    pending = []
    for j in jobs:
        if only and j["id"] not in only: continue
        out = f"{outdir}/{j['id']}.{ext(j)}"
        if os.path.exists(out) and not force: continue
        e = log.get(j["id"])
        if e and e.get("task") and not force and e.get("state") not in ("fail",) and e.get("prompt") == j["prompt"]:
            pending.append(j); continue  # resume polling
        if j["kind"] == "image":
            inp = {"prompt": j["prompt"], "image_input": [pub(r) for r in j.get("refs", [])], "aspect_ratio": j.get("aspect", "9:16"),
                   "resolution": j.get("res", "1K"), "output_format": "png"}
            tid = create(j.get("model", "nano-banana-2"), inp)
        else:
            first = pub(j["first"]) if j.get("first") else None
            inp = {"model": j.get("model", "veo3_lite"), "prompt": j["prompt"], "aspect_ratio": "9:16",
                   "duration": j.get("duration", 8), "resolution": j.get("resolution", "720p")}
            if first:
                inp["image_urls"] = [first] + ([pub(j["last"])] if j.get("last") else [])
                inp["generation_type"] = "FIRST_AND_LAST_FRAMES_2_VIDEO"
            tid = create("veo-3-1", inp)
        log[j["id"]] = {"task": tid, "kind": j["kind"], "prompt": j["prompt"], "state": "submitted", "t": time.time()}; save()
        print("submitted", j["id"], tid, flush=True); pending.append(j); time.sleep(1.5)
    t0 = time.time()
    while pending and time.time() - t0 < 3600:
        time.sleep(8); left = []
        for j in pending:
            e = log[j["id"]]; st, res = status(e["task"])
            if st == "success":
                url = res[0][0]; e.update(state="success", url=url, credits=res[1])
                data = requests.get(url, timeout=300).content
                open(f"{outdir}/{j['id']}.{ext(j)}", "wb").write(data); print("done", j["id"], len(data), flush=True)
            elif st == "fail":
                e.update(state="fail", err=str(res)); print("FAIL", j["id"], res, flush=True)
            else: left.append(j)
            save()
        pending = left
    tot = sum(v.get("credits") or 0 for k, v in log.items() if not k.startswith("_"))
    print("project credits (sum of creditsConsumed, all jobs in this outdir):", tot, flush=True)
    b1 = balance(); log.setdefault("_spend", []).append({"jobs": jf, "before": b0, "after": b1, "used": round(b0 - b1, 2), "at": time.strftime("%F %T")}); save()
    print("balance", b1, "used", round(b0 - b1, 2), "still pending", [j["id"] for j in pending], flush=True)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "balance": print(balance())
    elif c == "upload": print(upload(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "comfortwear/anim"))
    elif c == "jobs":
        a = sys.argv[2:]; only = None; force = "--force" in a
        if "--only" in a: only = set(a[a.index("--only") + 1].split(","))
        run_jobs(a[0], a[1], only, force)
