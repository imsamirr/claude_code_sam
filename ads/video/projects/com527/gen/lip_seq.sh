#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 8 rounds
cd "$(dirname "$0")/.."
for round in $(seq 1 40); do
  for id in dH1 dH2 dH3 d7 d8 d10; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  n=$(ls gen/doc/d*.mp4 2>/dev/null | grep -vc src); [ "$n" -ge 6 ] && break
  sleep 120
done
echo ALLDONE
