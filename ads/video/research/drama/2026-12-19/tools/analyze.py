import sys, json, statistics as st
p=sys.argv[1]; d=json.load(open(p+'/scan.json')); fr=d['frames']
T=fr[-1]['t']; fps=round(1/ (fr[1]['t']-fr[0]['t']))
# merge cuts from pyscenedetect with ffmpeg spikes >0.3
spk=[f['t'] for i,f in enumerate(fr) if f.get('s',0)>0.30]
cuts=sorted(set([round(c,3) for c in d['cuts']]))
allc=sorted(cuts+[t for t in spk if all(abs(t-c)>0.25 for c in cuts)])
# dedupe within 0.12s
m=[]
for c in allc:
    if not m or c-m[-1]>0.12: m.append(c)
cuts=m
idx={round(f['t'],3):i for i,f in enumerate(fr)}
def near(t): return min(range(len(fr)),key=lambda i:abs(fr[i]['t']-t)) 
types=[]
for c in cuts:
    i=near(c); win=fr[max(0,i-8):i+9]; sc=[f.get('s',0) for f in win]; y=[f.get('y',0) for f in win]
    peak=max(sc); elev=sum(1 for x in sc if x>0.08)
    ty='hard'
    yc=[f.get('y',0) for f in fr[max(0,i-2):i+2]]
    if min(yc)<14: ty='black'
    if max(yc)>215 and max(yc)-min(y)>80: ty='white/flash'
    if peak<0.25 and elev>=4: ty='soft'
    types.append((c,ty,round(peak,2),elev))
# gradual runs (dissolve candidates): >=8 consecutive frames 0.03<s<0.25
runs=[];j=0;n=len(fr)
while j<n:
    k=j
    while k<n and 0.03<fr[k].get('s',0)<0.25: k+=1
    if k-j>=8: runs.append((round(fr[j]['t'],2),round(fr[k-1]['t'],2)))
    j=max(k,j+1)
# black / fade segments
blk=[];j=0
while j<n:
    k=j
    while k<n and fr[k].get('y',99)<16: k+=1
    if k-j>=3: blk.append((round(fr[j]['t'],2),round(fr[k-1]['t'],2)))
    j=max(k,j+1)
b=[0]+cuts+[T]; L=[y-x for x,y in zip(b,b[1:])]
Ls=sorted(L)
info=dict(dur=round(T,1),fps=fps,shots=len(L),median=round(st.median(L),2),mean=round(st.mean(L),2),
 p10=round(Ls[len(Ls)//10],2),p90=round(Ls[9*len(Ls)//10],2),max=round(max(L),2),min=round(min(L),2),
 under035=sum(1 for x in L if x<0.35),under1=round(sum(1 for x in L if x<1)/len(L),2),over5=round(sum(1 for x in L if x>5)/len(L),2),
 types={t:sum(1 for x in types if x[1]==t) for t in set(x[1] for x in types)},gradual_runs=runs[:30],black=blk[:30])
json.dump(dict(info=info,cuts=cuts,types=types,lens=L),open(p+'/cuts.json','w'))
print(json.dumps(info))
