#!/bin/bash
# fallback: kling/ai-avatar-pro, one job at a time, retries
cd "$(dirname "$0")/.."
for round in 1 2 3 4 5 6 7 8; do
  for id in dP2 dP3 dP6; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs_kling.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/jobk_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc/jobk_$id.json gen/doc
  done
  n=0; for id in dP2 dP3 dP6; do [ -f gen/doc/$id.mp4 ] && n=$((n+1)); done; [ $n -eq 3 ] && break
  sleep 60
done
echo KDONE
