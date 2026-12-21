#!/bin/bash
# per segment: Kie volcengine video-to-video lip-sync (re-mouths her real take) once; if Kie answers "server busy", Kling ai-avatar-pro
# from a real frame of the same take. One job at a time. Log which model made which segment in gen/doc/_log.json.
cd "$(dirname "$0")/.."
for id in dH1 d7 d8 d10 dH2 dH3; do
  [ -f gen/doc/$id.mp4 ] && continue
  python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
  python -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  if [ ! -f gen/doc/$id.mp4 ]; then
    python3 -c "import json;L=json.load(open('gen/doc/_log.json'));L.pop('$id',None);json.dump(L,open('gen/doc/_log.json','w'))"
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/kjobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/kjob_$id.json','w'))"
    python -u edit/kie_task.py gen/doc/kjob_$id.json gen/doc
  fi
done
echo ALLDONE
