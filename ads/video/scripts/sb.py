"""StefanBrain helper.  ask:  python sb.py ask <new|chat_id> "<title>" <message_file> <out_prefix> [files to stage...]  (message <= 32,000 chars; long content goes in staged files)
   (polls until done, writes <out_prefix>_answer.md and <out_prefix>_result.json, prints chat id + output files)
   read: python sb.py read <chat_id>:outputs/<file> <out_file>"""
import json, sys, time, requests
B = "https://stefanbrain.com/api/developers/v1"; H = {"Authorization": "Bearer stefan_sk_dummy", "Content-Type": "application/json"}
def post(path, body): r = requests.post(f"{B}/{path}", headers=H, json=body, timeout=300); r.raise_for_status(); return r.json()
def get(path): r = requests.get(f"{B}/{path}", headers=H, timeout=120); r.raise_for_status(); return r.json()
cmd = sys.argv[1]
if cmd == "ask":
    chat, title, mf, out = sys.argv[2:6]; files = sys.argv[6:]     # optional local files to stage (text/pdf/images; not audio/video)
    import mimetypes, os
    fids = []
    for f in files:                                                   # REST callers stage via POST /files (multipart field "files"), free
        ct = mimetypes.guess_type(f)[0] or "text/plain"
        r = requests.post(f"{B}/files", headers={"Authorization": H["Authorization"]}, files={"files": (os.path.basename(f), open(f, "rb"), ct)}, timeout=300)
        r.raise_for_status(); fid = r.json()["files"][0]["id"]; fids.append(fid); print("staged", f, fid, flush=True)
    args = {"chat": chat, "title": title, "message": open(mf).read()}
    if fids: args["file_ids"] = fids
    if os.environ.get("SB_PROJECT"): args["project"] = os.environ["SB_PROJECT"]
    j = post("tools/ask_stefanbrain", {"arguments": args})
    txt = j["content"][0]["text"]
    if "run_id: " not in txt:                      # fast turns answer inline, no job to poll
        open(out + "_answer.md", "w").write(txt); json.dump(j, open(out + "_result.json", "w")); print("succeeded inline chat", j.get("chat")); sys.exit(0)
    run = txt.split("run_id: ")[1].split()[0]; print("chat", j.get("chat"), "run", run, flush=True)
    t0 = time.time()
    while True:
        s = get(f"jobs/mcp_ask/{run}")
        if s["status"] in ("succeeded", "failed", "cancelled"): break
        time.sleep(15)
    r = get(f"jobs/mcp_ask/{run}/result"); json.dump(r, open(out + "_result.json", "w"))
    d = r.get("data", {}); open(out + "_answer.md", "w").write(d.get("answer") or json.dumps(d)[:20000])
    print(s["status"], f"{(time.time()-t0)/60:.1f} min", "chat", d.get("chat"), "files", [k for k in json.dumps(d).split('"') if k.startswith("outputs/")][:20])
elif cmd == "read":
    f, out = sys.argv[2:4]; frm, buf = 1, []
    while True:
        j = post("tools/read_file", {"arguments": {"file": f, "range": {"from": frm, "count": 200}}})
        sc = j.get("structured_content") or {}
        buf.append(sc.get("text", j["content"][0]["text"]))
        if not sc.get("hasMore"): break
        frm = sc["nextFrom"]
    txt = "\n".join(b.rstrip("\n") for b in buf) + "\n"; open(out, "w").write(txt); print("wrote", out, len(txt))
