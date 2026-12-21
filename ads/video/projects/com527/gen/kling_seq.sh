#!/bin/bash
# v2 presenter: Kie kling/ai-avatar-pro from a real frame of the actor's take + our cloned-voice segment, one job at a time
# (volcengine video-to-video lip-sync answered "server busy" for an hour on 2026-12-21)
cd "$(dirname "$0")/.."
for round in 1 2 3 4 5; do
  for id in dH1 dH2 dH3 d8 d10; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/kjobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/kjob_$id.json','w'))"
    python -u edit/kie_task.py gen/doc/kjob_$id.json gen/doc
  done
  n=$(ls gen/doc/d*.mp4 2>/dev/null | grep -vc src); [ "$n" -ge 6 ] && break
  sleep 60
done
echo ALLDONE
