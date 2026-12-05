import os, requests, time, json
B="https://api.tryatria.com/open/v1/"
s=requests.Session(); s.headers["X-API-Key"]=os.environ["ATRIA_API_KEY"]
CALLS=0
def get(path, params):
    global CALLS
    for t in range(12):
        try:
            r=s.get(B+path, params=params, timeout=180)
        except requests.RequestException as e:
            time.sleep(10); continue
        CALLS+=1
        if r.status_code in (429,502,503,504): time.sleep(min(15*(t+1),90)); continue
        d=r.json()
        if d.get("code")==42901: time.sleep(min(15*(t+1),90)); continue
        if d.get("code")!=0: raise RuntimeError(f"{path} {d.get('code')} {d.get('message')}")
        time.sleep(3)
        return d["data"]
    raise RuntimeError("gave up "+path)
