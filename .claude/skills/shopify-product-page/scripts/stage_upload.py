"""Upload a file to a Shopify staged-upload target (videos and other large files).

usage: python3 stage_upload.py TARGET.json FILE
TARGET.json: one stagedTargets entry from `stagedUploadsCreate` ({"url", "resourceUrl", "parameters": [{name, value}]}).
Prints the HTTP status (204 = done). Then call `fileCreate` with originalSource = the target's resourceUrl.

The staged `fileSize` must be the EXACT byte count of FILE (`stat -c %s FILE`) as it is now: the policy's
content-length-range is [size, size]. Re-encoding a video changes its size, so stage after the final render.
"""
import json, os, sys, urllib.error, urllib.request

target = json.load(open(sys.argv[1])); path = sys.argv[2]
B = '----stagedUploadBoundary7d1'
body = b''
for p in target['parameters']:
    body += f'--{B}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
mime = 'video/mp4' if path.endswith('.mp4') else 'application/octet-stream'
body += (f'--{B}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\n'
         f'Content-Type: {mime}\r\n\r\n').encode() + open(path, 'rb').read() + f'\r\n--{B}--\r\n'.encode()
req = urllib.request.Request(target['url'], data=body, method='POST',
                             headers={'Content-Type': f'multipart/form-data; boundary={B}'})
try:
    print(urllib.request.urlopen(req, timeout=600).status)
except urllib.error.HTTPError as e:
    print(e.code, e.read()[:400].decode(errors='replace'))
