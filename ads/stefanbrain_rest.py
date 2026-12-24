"""StefanBrain over the REST Agent Runs API (bills the prepaid API wallet, not the plan allowance).

Use when the MCP lane (ads/stefanbrain.py) is refused because the monthly plan allowance is used up.
Same brief, same project, same JSON schema as `stefanbrain.py write --kind longform`.

    python ads/stefanbrain_rest.py write --brand <brand> --brief <brief.md> --out <file.json> [--key <idempotency key>]
    python ads/stefanbrain_rest.py followup --brand <brand> --chat <chat id> --out <file.json> "<message>"
"""
import argparse, json, os, sys, time, hashlib
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent))
from stefanbrain import LONGFORM_SCHEMA, brand_cfg, HOST

RUNS = f"{HOST}/api/developers/v1/runs"
MAX_WAIT_S = 50 * 60


def _h(extra=None):
    key = os.getenv("STEFANBRAIN_API_KEY") or "proxy-injected"
    h = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    h.update(extra or {})
    return h


def run(message, project=None, chat=None, idem=None, schema=True):
    body = {"message": message}
    if project and not chat:
        body["project"] = project
    if chat:
        body["chat"] = chat
    if schema:
        body["output_config"] = {"format": {"type": "json_schema", "schema": LONGFORM_SCHEMA}}
    idem = idem or hashlib.sha1((message + str(chat)).encode()).hexdigest()[:32]
    r = requests.post(RUNS, headers=_h({"Idempotency-Key": idem}), json=body, timeout=120)
    if r.status_code not in (200, 202):
        raise SystemExit(f"start failed: HTTP {r.status_code} {r.text[:600]}")
    d = r.json()
    rid = d["run_id"]
    print(f"run {rid} chat {d.get('chat')} status {d.get('status')}", flush=True)
    t0 = time.time()
    while d.get("status") not in ("completed", "failed", "cancelled"):
        if time.time() - t0 > MAX_WAIT_S:
            raise SystemExit(f"run {rid} still {d.get('status')} after 50 min")
        time.sleep(20)
        try:
            g = requests.get(f"{RUNS}/{rid}", headers=_h(), timeout=60)
            if g.status_code == 200:
                d = g.json()
        except requests.RequestException:
            pass
    return d


def save(d, out, session=None):
    so = d.get("structured_output")
    if not so:
        try:
            so = json.loads(d.get("output") or "")
        except Exception:
            Path(str(out) + ".raw.txt").write_text(json.dumps(d, ensure_ascii=False, indent=1))
            raise SystemExit(f"run {d.get('run_id')} ended {d.get('status')} without JSON: {str(d.get('last_error'))[:400]} (raw saved)")
    chat = d.get("chat")
    cid = str(chat).replace("chat_", "")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps({"session": session, "chat": chat, "url": f"{HOST}/chat/{cid}", "lane": "rest",
                                     "run_id": d.get("run_id"), "usage": d.get("usage"), **so}, ensure_ascii=False, indent=1))
    print(f"{len(so.get('concepts', []))} concepts -> {out} · chat {chat}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write"); w.add_argument("--brand", required=True); w.add_argument("--brief", required=True)
    w.add_argument("--out", required=True); w.add_argument("--key"); w.add_argument("--session")
    f = sub.add_parser("followup"); f.add_argument("--brand", required=True); f.add_argument("--chat", required=True)
    f.add_argument("--out", required=True); f.add_argument("message")
    a = p.parse_args()
    _, _, sb = brand_cfg(a.brand)
    if a.cmd == "write":
        d = run(Path(a.brief).read_text(), project=sb["project_id"], idem=a.key)
        save(d, a.out, a.session)
    else:
        d = run(a.message, chat=a.chat)
        save(d, a.out)


if __name__ == "__main__":
    main()
