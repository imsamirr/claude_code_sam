"""Download a finished StefanBrain run's brief without pasting it into the conversation.
Usage: python3 -I sbfetch.py <run_id> <out.md>          (status only: sbfetch.py <run_id> -)
Uses the REST endpoint https://stefanbrain.com/api/developers/v1/runs/<run_id> (the proxy adds auth).
Saves the last outputs/*.md artifact and checks its sha256. Polling get_job_status/get_job_result via MCP
pastes every artifact URL and the full answer into context; this keeps context small.
"""
import sys, json, subprocess, hashlib
run, out = sys.argv[1], sys.argv[2]
d = json.loads(subprocess.check_output(["curl", "-sS", f"https://stefanbrain.com/api/developers/v1/runs/{run}"]))
print("status:", d.get("status"))
if out == "-":
    o = d.get("output"); print(o if isinstance(o, str) else json.dumps(o)[:4000]); sys.exit(0)
arts = [a for a in (d.get("artifacts") or []) if a.get("path", "").startswith("outputs/") and a.get("path", "").endswith(".md")]
top = [a for a in arts if a["path"].count("/") == 1]  # prefer outputs/<brief>.md over outputs/analysis/... files
arts = top or arts
if not arts:
    o = d.get("output")
    if isinstance(o, str) and o.strip():
        open(out, "w").write(o); print("no outputs/ artifact; saved the answer text"); sys.exit(0)
    print("no outputs artifact; paths:", [a.get("path") for a in d.get("artifacts") or []]); sys.exit(1)
a = arts[-1]
data = subprocess.check_output(["curl", "-sS", a["download"]["uri"]])
open(out, "wb").write(data)
print(a["path"], len(data), "sha ok" if hashlib.sha256(data).hexdigest() == a.get("sha256") else "SHA MISMATCH")
