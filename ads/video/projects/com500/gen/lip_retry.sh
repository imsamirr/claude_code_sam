#!/bin/bash
# volcengine lip-sync retries until a deadline (Kie "server busy"); one job at a time
cd "$(dirname "$0")/.."
END=$(( $(date +%s) + ${1:-1500} ))
while [ $(date +%s) -lt $END ]; do
  left=0
  for id in dP2 dP3 dP6; do
    [ -f gen/doc/$id.mp4 ] && continue; left=1
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  [ $left -eq 0 ] && break
  sleep 45
done
echo RETRYDONE
