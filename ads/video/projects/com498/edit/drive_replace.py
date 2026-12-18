"""Replace a Drive file's content in place (same id and link; Drive keeps the old revision). python edit/drive_replace.py <file_id> <local file>"""
import os, sys, requests
tok=requests.post("https://oauth2.googleapis.com/token",data={"client_id":os.environ["GDRIVE_CLIENT_ID"],"client_secret":os.environ["GDRIVE_CLIENT_SECRET"],"refresh_token":os.environ["GDRIVE_REFRESH_TOKEN"],"grant_type":"refresh_token"},timeout=60).json()["access_token"]
fid,p=sys.argv[1],sys.argv[2]; sz=os.path.getsize(p)
r=requests.patch(f"https://www.googleapis.com/upload/drive/v3/files/{fid}",params={"uploadType":"resumable","supportsAllDrives":True},
  headers={"Authorization":f"Bearer {tok}","X-Upload-Content-Type":("application/x-subrip" if p.endswith(".srt") else "video/mp4"),"X-Upload-Content-Length":str(sz)},json={},timeout=60); r.raise_for_status()
loc=r.headers["Location"]; off=0; CH=64<<20
with open(p,"rb") as f:
    while off<sz:
        f.seek(off); b=f.read(CH); q=requests.put(loc,headers={"Content-Range":f"bytes {off}-{off+len(b)-1}/{sz}"},data=b,timeout=600)
        if q.status_code not in (200,201,308): raise SystemExit(q.text[:200])
        off+=len(b)
m=requests.get(f"https://www.googleapis.com/drive/v3/files/{fid}",params={"fields":"size,name","supportsAllDrives":True},headers={"Authorization":f"Bearer {tok}"}).json()
print(m["name"],m["size"],"local",sz)
