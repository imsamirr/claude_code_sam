#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 5 rounds
cd "$(dirname "$0")/.."
IDS="dP1b dP2 dP3 dP6"
for round in 1 2 3 4 5; do
  for id in $IDS; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  n=0; for id in $IDS; do [ -f gen/doc/$id.mp4 ] && n=$((n+1)); done; [ $n -eq 4 ] && break
  sleep 60
done
echo ALLDONE
