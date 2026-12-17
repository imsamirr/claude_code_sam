#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 6 rounds
cd "$(dirname "$0")/.."
IDS="dH2 dH3 d6 d3 d5"
for round in $(seq 1 14); do
  for id in $IDS; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  all=1; for id in $IDS; do [ -f gen/doc/$id.mp4 ] || all=0; done; [ $all = 1 ] && break
  sleep 150
done
echo ALLDONE
