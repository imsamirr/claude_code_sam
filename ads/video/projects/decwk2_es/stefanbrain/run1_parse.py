import json,re,sys
t=open("stefanbrain/run1_answer.md").read()
for k in ("vid1","vid2"):
    L={}
    for m in re.finditer(r"\|\s*(%s-\d\d)\s*\|\s*\d+\s*\|\s*\d+\s*\|\s*(.+?)\s*\|\s*$"%k.upper(),t,re.M):
        L["VID"+m.group(1)[-2:]]=m.group(2)
    json.dump({"lines":L},open(f"{k}/build/es.json","w"),ensure_ascii=False,indent=0); print(k,len(L))
