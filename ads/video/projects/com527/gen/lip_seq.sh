#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 6 rounds
cd "$(dirname "$0")/.."
for round in 1 2 3 4 5 6; do
  for id in d10 dH2 dH3; do
    [ -f gen/doc/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc/job_$id.json','w'))"
    python -u edit/kie_task.py gen/doc/job_$id.json gen/doc
  done
  ls gen/doc/d10.mp4 gen/doc/dH2.mp4 gen/doc/dH3.mp4 >/dev/null 2>&1 && break
  sleep 60
done
echo ALLDONE
