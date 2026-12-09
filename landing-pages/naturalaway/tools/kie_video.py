"""Image-to-video clips on Kie.ai (Kling). usage: python3 kie_video.py jobs.json OUTDIR
jobs.json: [{"name": "...", "prompt": "...", "image": "https://...", "duration": "5"}]. Key from $KIE_AI."""
import json, os, sys, time, urllib.request
API = 'https://api.kie.ai/api/v1/jobs'
KEY = os.environ['KIE_AI']

def call(method, url, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': f'Bearer {KEY}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
pending = {}
idf = os.path.join(out, 'tasks.json')
if os.path.exists(idf):
    pending = {k: v for k, v in json.load(open(idf)).items() if not os.path.exists(os.path.join(out, v + '.mp4'))}
for j in jobs:
    if os.path.exists(os.path.join(out, j['name'] + '.mp4')) or j['name'] in pending.values():
        continue
    r = call('POST', f'{API}/createTask', {'model': 'kling/v3-turbo-image-to-video', 'input': {
        'prompt': j['prompt'], 'image_urls': [j['image']], 'duration': j.get('duration', '5'), 'resolution': '720p'}})
    if r.get('code') != 200:
        print('submit failed', j['name'], r, flush=True); continue
    pending[r['data']['taskId']] = j['name']; json.dump(pending, open(idf, 'w')); print('submitted', j['name'], flush=True); time.sleep(5)
deadline = time.time() + 1500
while pending and time.time() < deadline:
    time.sleep(15)
    for tid, name in list(pending.items()):
        try: d = call('GET', f'{API}/recordInfo?taskId={tid}')['data']
        except Exception: continue
        if d.get('state') == 'success':
            url = json.loads(d['resultJson'])['resultUrls'][0]
            urllib.request.urlretrieve(url, os.path.join(out, name + '.mp4')); print('done', name, flush=True); del pending[tid]
        elif d.get('state') == 'fail':
            print('FAILED', name, d.get('failMsg'), flush=True); del pending[tid]
for n in pending.values(): print('TIMEOUT', n, flush=True)
