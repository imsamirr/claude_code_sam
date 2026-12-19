# per-frame scene score + luma, PySceneDetect adaptive cuts
import sys, subprocess, re, json
p=sys.argv[1]; v=p+'/ad.mp4'
out=subprocess.run(['ffmpeg','-threads','1','-i',v,'-vf',"scale=180:320,select='gte(scene,0)',signalstats,metadata=print:file=-",'-an','-f','null','-'],capture_output=True,text=True).stdout
fr=[]; cur={}
for line in out.splitlines():
    m=re.search(r'pts_time:([\d.]+)',line)
    if m:
        if cur: fr.append(cur)
        cur={'t':float(m.group(1))}
    m=re.search(r'lavfi\.(scene_score|signalstats\.YAVG)=([\d.]+)',line)
    if m: cur['s' if 'scene' in m.group(1) else 'y']=float(m.group(2))
if cur: fr.append(cur)
from scenedetect import open_video, SceneManager
from scenedetect.detectors import AdaptiveDetector, ContentDetector
vid=open_video(v); sm=SceneManager(); sm.add_detector(AdaptiveDetector(min_scene_len=4)); sm.add_detector(ContentDetector(threshold=27,min_scene_len=4))
sm.auto_downscale=True; sm.detect_scenes(vid)
cuts=[s[0].get_seconds() for s in sm.get_scene_list()][1:]
json.dump(dict(frames=fr,cuts=cuts),open(p+'/scan.json','w'))
print(p,len(fr),len(cuts))
