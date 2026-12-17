#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 6 rounds
cd "$(dirname "$0")/.."
IDS="dH1 d2 d3 d4 d5 d6 dH2 dH3"
for round in 1 2 3 4 5 6; do
  for id in $IDS; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  all=1; for id in $IDS; do [ -f gen/doc/$id.mp4 ] || all=0; done; [ $all = 1 ] && break
  sleep 60
done
echo ALLDONE
