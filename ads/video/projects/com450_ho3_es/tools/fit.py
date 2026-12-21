"""Place each Spanish take: start no earlier than 0.35 s before its English start and after the previous take; speed up to MAXT;
report the lag behind the next English start. python fit.py <k>"""
import json,sys
k=sys.argv[1]; MAXT=float(sys.argv[2]) if len(sys.argv)>2 else 1.12
S=json.load(open(f"{k}/build/sentences.json")); V=json.load(open(f"{k}/build/vo/vo.json")); END={"vid1":169.76,"vid2":107.48,"ho3":215.67}[k]
prev=0; out=[]; bad=[]
for i,s in enumerate(S):
    nxt=S[i+1]["s"] if i+1<len(S) else END-0.1
    st=max(s["s"]-0.35, prev+0.08 if i else 0)
    d=V[s["id"]]["dur"]; t=min(MAXT,max(1.0,d/max(0.1,nxt-0.08-st)))
    en=st+d/t; lag=en-(nxt-0.08)
    out.append({"id":s["id"],"start":round(st,3),"tempo":round(t,3),"end":round(en,3),"lag":round(lag,2)})
    if lag>0.25: bad.append((s["id"],round(lag,2),round(d/t,2)))
    prev=en
json.dump(out,open(f"{k}/build/fit.json","w"),indent=0)
print(k,"lagging >0.25 s:",bad)
