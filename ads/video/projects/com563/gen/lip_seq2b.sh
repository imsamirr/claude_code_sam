#!/bin/bash
# one lip-sync job at a time (Kie answers "server busy" to parallel jobs); retries up to 6 rounds
cd "$(dirname "$0")/.."
IDS="${@:-D_P1 D_P3 D_P4 D_P5 D_P6 D_P9 D_P10 D_H1 D_H2 D_H3}"
for round in $(seq 1 ${ROUNDS:-6}); do
  for id in $IDS; do
    [ -f gen/doc2b/$id.mp4 ] && continue
    python3 -c "import json;j=[x for x in json.load(open('gen/doc2b/jobs.json')) if x['id']=='$id'];json.dump(j,open('gen/doc2b/job_$id.json','w'))"
    python3 -u edit/kie_task.py gen/doc2b/job_$id.json gen/doc2b
  done
  n=0; for id in $IDS; do [ -f gen/doc2b/$id.mp4 ] || n=$((n+1)); done; [ $n -eq 0 ] && break
  sleep ${PAUSE:-60}
done
echo ALLDONE
