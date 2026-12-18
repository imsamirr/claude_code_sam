"""Drive helper: python edit/gd.py find '<name contains>' | get <id> <out>"""
import os, sys, requests
def tok():
    return requests.post("https://oauth2.googleapis.com/token",data={"client_id":os.environ["GDRIVE_CLIENT_ID"],"client_secret":os.environ["GDRIVE_CLIENT_SECRET"],"refresh_token":os.environ["GDRIVE_REFRESH_TOKEN"],"grant_type":"refresh_token"},timeout=60).json()["access_token"]
H={"Authorization":f"Bearer {tok()}"}
if sys.argv[1]=="find":
    q="name contains '%s' and trashed=false"%sys.argv[2].replace("'","\\'")
    r=requests.get("https://www.googleapis.com/drive/v3/files",headers=H,params={"q":q,"fields":"files(id,name,size,parents,mimeType)","supportsAllDrives":True,"includeItemsFromAllDrives":True,"corpora":"allDrives","pageSize":50},timeout=60).json()
    for f in r.get("files",[]): print(f["id"],f.get("size"),f["mimeType"].split("/")[-1],f["name"])
    if "error" in r: print(r["error"]["message"])
elif sys.argv[1]=="ls":
    r=requests.get("https://www.googleapis.com/drive/v3/files",headers=H,params={"q":f"'{sys.argv[2]}' in parents and trashed=false","fields":"files(id,name,size,mimeType)","supportsAllDrives":True,"includeItemsFromAllDrives":True,"pageSize":1000},timeout=60).json()
    for f in r.get("files",[]): print(f["id"],f.get("size"),f["mimeType"].split("/")[-1],f["name"])
else:
    with requests.get(f"https://www.googleapis.com/drive/v3/files/{sys.argv[2]}",params={"alt":"media","supportsAllDrives":True},headers=H,stream=True,timeout=900) as r:
        r.raise_for_status(); open(sys.argv[3],"wb").write(r.content)
    print("ok",os.path.getsize(sys.argv[3]))
