"""Generic Kie market task runner: python edit/kie_task.py <jobs.json> <outdir>
jobs: [{"id","model","input"{...}, "ext":"mp3|mp4"}]; local file paths in input values prefixed with 'file:' are uploaded."""
import json, os, sys, time, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../scripts"))
import kie
jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
logf = f"{out}/_log.json"; log = json.load(open(logf)) if os.path.exists(logf) else {}
def pub(v):
    if isinstance(v, str) and v.startswith("file:"):
        p = v[5:]; key = f"{p}|{os.path.getsize(p)}|{int(os.path.getmtime(p))}"
        if key not in log.setdefault("_up", {}): log["_up"][key] = kie.upload(p, "comfortwear/com511")
        return log["_up"][key]
    if isinstance(v, list): return [pub(x) for x in v]
    return v
b0 = kie.balance(); print("balance", b0, flush=True)
pend = {}
for j in jobs:
    f = f"{out}/{j['id']}.{j.get('ext','mp3')}"
    if os.path.exists(f): continue
    if j["id"] in log and log[j["id"]].get("task"): pend[j["id"]] = log[j["id"]]["task"]; continue
    inp = {k: pub(v) for k, v in j["input"].items()}
    t = kie.create(j["model"], inp); log[j["id"]] = {"task": t, "model": j["model"]}; pend[j["id"]] = t
    json.dump(log, open(logf, "w"), indent=1); print("submitted", j["id"], t, flush=True)
ext = {j["id"]: j.get("ext", "mp3") for j in jobs}
while pend:
    time.sleep(8)
    for i, t in list(pend.items()):
        st, r = kie.status(t)
        if st == "success":
            urls, cr = r; open(f"{out}/{i}.{ext[i]}", "wb").write(requests.get(urls[0], timeout=300).content)
            log[i].update(url=urls[0], credits=cr); del pend[i]; print("done", i, cr, flush=True)
        elif st == "fail":
            log[i].update(fail=r, task=None); del pend[i]; print("FAIL", i, r, flush=True)
    json.dump(log, open(logf, "w"), indent=1)
print("balance", kie.balance(), "spent", round(b0 - kie.balance(), 2))
