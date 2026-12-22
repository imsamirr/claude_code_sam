"""Kie.ai helper for animation projects (references/animation_kie.md).

  python kie.py balance
  python kie.py upload <file> <uploadPath>                      -> public URL
  python kie.py jobs <jobs.json> <outdir> [--only id1,id2] [--force]
      jobs.json: [{"id": "s01", "kind": "image", "prompt": ..., "refs": [urls or local files]},
                  {"id": "v01", "kind": "video", "prompt": ..., "first": url|file|"@s01", "model": "veo3_fast"|"veo3_lite"|"bytedance/v1-pro-fast-image-to-video",
                   "duration": 8, "resolution": "720p"}]
      Submits every job not already done (outdir/<id>.png|.mp4), polls all in parallel, downloads,
      records task ids + urls + credits in outdir/_kie_log.json (resumable: rerun to continue).
"""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}
API = "https://api.kie.ai/api/v1"

def balance():
    return requests.get(f"{API}/chat/credit", headers=H, timeout=30).json()["data"]

BRAND = os.environ.get("VIDEO_BRAND", "comfortwear")   # another brand: VIDEO_BRAND=<slug>; only names the temp upload path
def upload(path, up=BRAND + "/anim"):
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
    if st == "success":
        r = json.loads(d["resultJson"])
        if "resultUrls" not in r:                       # 1080p Veo: nested {"data": {"result_urls": [upsampled], "origin_urls": [720p]}}
            dd = r.get("data") or {}
            if dd.get("high_resolution_pending"): return "waiting", None
            r = {"resultUrls": dd.get("result_urls") or dd.get("origin_urls")}
        return "success", (r["resultUrls"], d.get("creditsConsumed"))
    if st == "fail": return "fail", d.get("failMsg") or d.get("failCode")
    return st or "waiting", None

def run_jobs(jf, outdir, only=None, force=False):
    os.makedirs(outdir, exist_ok=True)
    jobs = json.load(open(jf)); logf = f"{outdir}/_kie_log.json"
    log = json.load(open(logf)) if os.path.exists(logf) else {}
    def save():
        # merge-save: another kie.py run may be writing the same log; only overwrite the entries this run owns
        cur = {}
        for _ in range(5):                       # another run may be mid-write: retry the read, then write atomically
            try: cur = json.load(open(logf)) if os.path.exists(logf) else {}; break
            except json.JSONDecodeError: time.sleep(0.3)
        for k in mine | {"_uploads", "_spend"}:
            if k in log: cur[k] = {**cur.get(k, {}), **log[k]} if k == "_uploads" else log[k]
        tmp = f"{logf}.{os.getpid()}.tmp"; json.dump(cur, open(tmp, "w"), indent=1); os.replace(tmp, logf)
    mine = set()
    ext = lambda j: "png" if j["kind"] == "image" else "mp4"
    url_cache = log.setdefault("_uploads", {})
    def pub(x):
        if x.startswith("http"): return x
        if x.startswith("@"):                        # a keyframe made earlier in this outdir: always use the file on disk (it may have been re-rolled)
            f = next((f"{outdir}/{x[1:]}.{e}" for e in ("png", "jpg", "mp4") if os.path.exists(f"{outdir}/{x[1:]}.{e}")), None)
            if f is None: return json.load(open(logf))[x[1:]]["url"]
            x = f
        key = f"{x}|{os.path.getsize(x)}|{int(os.path.getmtime(x))}"       # cache by content stamp, not just path
        if key not in url_cache:
            import shutil, tempfile
            tmp = os.path.join(tempfile.mkdtemp(), f"{int(os.path.getmtime(x))}_{os.path.basename(x)}"); shutil.copy(x, tmp)
            url_cache[key] = upload(tmp, BRAND + "/" + os.path.basename(os.path.abspath(outdir))); save()
        return url_cache[key]
    b0 = balance(); print("balance", b0, flush=True)
    pending = []
    for j in jobs:
        if only and j["id"] not in only: continue
        out = f"{outdir}/{j['id']}.{ext(j)}"
        if os.path.exists(out) and not force: continue
        e = log.get(j["id"])
        if e and e.get("task") and not force and e.get("state") not in ("fail",) and e.get("prompt") == j["prompt"]:
            mine.add(j["id"]); pending.append(j); continue  # resume polling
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
            if "/" in j.get("model", ""):               # Kie market model (e.g. bytedance/v1-pro-fast-image-to-video): 5 or 10 s, 720p/1080p
                if "input" in j:                         # model-specific input; "@first" is replaced by the first-frame URL
                    inp = json.loads(json.dumps({"prompt": j["prompt"], **j["input"]}).replace('"@first"', json.dumps(first)))
                else:
                    inp = {"prompt": j["prompt"], "image_url": first, "resolution": j.get("resolution", "720p"), "duration": str(j.get("duration", 5))}
                tid = create(j["model"], inp)
            else:
                tid = create("veo-3-1", inp)
        log[j["id"]] = {"task": tid, "kind": j["kind"], "prompt": j["prompt"], "state": "submitted", "t": time.time()}; mine.add(j["id"]); save()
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
    elif c == "upload": print(upload(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else BRAND + "/anim"))
    elif c == "jobs":
        a = sys.argv[2:]; only = None; force = "--force" in a
        if "--only" in a: only = set(a[a.index("--only") + 1].split(","))
        run_jobs(a[0], a[1], only, force)
