"""Batch image-to-video on Kie.ai (Veo 3.1). usage: python3 kie_video.py jobs.json OUTDIR
jobs.json: [{"name","prompt","image","duration":8,"aspect_ratio":"16:9","tier":"veo3_fast"}]. Skips finished names."""
import json, os, sys, time, urllib.request
KEY = os.environ['KIE_AI']; API = 'https://api.kie.ai/api/v1/jobs'
def call(m, u, b=None):
    r = urllib.request.Request(u, method=m, data=json.dumps(b).encode() if b else None, headers={'Authorization': f'Bearer {KEY}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=60) as x: return json.load(x)
def find_url(o):
    if isinstance(o, str) and o.startswith('http') and '.mp4' in o: return o
    if isinstance(o, dict): it = o.values()
    elif isinstance(o, list): it = o
    else: return None
    for v in it:
        u = find_url(v)
        if u: return u
jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); pend = {}
for j in jobs:
    if os.path.exists(f"{out}/{j['name']}.mp4"): print('have', j['name'], flush=True); continue
    time.sleep(3)
    b = {'model': 'veo-3-1', 'input': {'prompt': j['prompt'], 'image_urls': j['image'] if isinstance(j['image'], list) else [j['image']], 'generation_type': 'FIRST_AND_LAST_FRAMES_2_VIDEO', 'model': j.get('tier', 'veo3_fast'), 'aspect_ratio': j.get('aspect_ratio', '16:9'), 'duration': j.get('duration', 8), 'resolution': '720p'}}
    r = call('POST', f'{API}/createTask', b)
    if r.get('code') != 200: print('submit failed', j['name'], r, flush=True); continue
    pend[r['data']['taskId']] = j['name']; print('submitted', j['name'], flush=True)
end = time.time() + 3600
while pend and time.time() < end:
    time.sleep(15)
    for t, n in list(pend.items()):
        try: d = call('GET', f'{API}/recordInfo?taskId={t}')['data']
        except Exception: continue
        if d.get('state') == 'success':
            u = find_url(json.loads(d['resultJson']) if d.get('resultJson') else d)
            urllib.request.urlretrieve(u, f'{out}/{n}.mp4'); print('done', n, d.get('creditsConsumed'), flush=True); del pend[t]
        elif d.get('state') == 'fail': print('FAILED', n, d.get('failMsg'), flush=True); del pend[t]
for n in pend.values(): print('TIMEOUT', n, flush=True)
