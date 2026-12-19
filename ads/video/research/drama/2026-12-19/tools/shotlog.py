# merge cuts + words -> shotlog.tsv and speech/cut stats; audio bed level in non-speech gaps
import sys, json, wave, numpy as np, statistics as st
p=sys.argv[1]; c=json.load(open(p+'/cuts.json')); a=json.load(open(p+'/asr.json'))
W=[w for s in a for w in s['words']]
starts=[0]+c['cuts']; L=c['lens']; T=starts[-1]+L[-1]
rows=[]; inside=0; between=0; silentcut=0
for i,(t,l) in enumerate(zip(starts,L)):
    ws=[w['w'] for w in W if w['s']>=t-0.05 and w['s']<t+l-0.05]
    rows.append(f"{i+1}\t{t:.2f}\t{l:.2f}\t{''.join(ws).strip()}")
    if i==0: continue
    # is speech running across the cut? word straddles or gap across cut <0.3
    prev=[w for w in W if w['e']<=t+0.02]; nxt=[w for w in W if w['s']>=t-0.02]
    strad=any(w['s']<t-0.03 and w['e']>t+0.03 for w in W)
    if strad: inside+=1; continue
    if prev and nxt and nxt[0]['s']-prev[-1]['e']<0.35:
        # same sentence? previous word not ending with punctuation
        if not prev[-1]['w'].strip().endswith(('.','?','!')): inside+=1
        else: between+=1
    else: silentcut+=1
open(p+'/shotlog.tsv','w').write('#\tstart\tlen\twords\n'+'\n'.join(rows)+'\n')
# speech coverage
sp=np.zeros(int(T*10)+2,bool)
for w in W: sp[int(w['s']*10):int(w['e']*10)+1]=True
wv=wave.open(p+'/a16.wav'); x=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).astype(np.float32)/32768
fr=1600; n=len(x)//fr; rms=20*np.log10(np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1))+1e-9)
m=min(n,len(sp)); spk=rms[:m][sp[:m]]; gap=rms[:m][~sp[:m]]
first=W[0]['s'] if W else None
wpm=len(W)/(T/60)
print(json.dumps(dict(ad=p[-3:],dur=round(T,1),words=len(W),wpm=round(wpm),speech_cov=round(sp.mean(),2),first_word=round(first,2),
  cuts=len(starts)-1,cut_inside_sentence=inside,cut_between_sentences=between,cut_in_pause=silentcut,
  speech_db=round(float(np.median(spk)),1),gap_db=round(float(np.median(gap)),1),gap_p10=round(float(np.percentile(gap,10)),1))))
