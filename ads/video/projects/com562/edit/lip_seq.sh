#!/bin/bash
# one volcengine job at a time (parallel jobs answer "server busy"); retries with a pause
cd "$(dirname "$0")/.."
for k in "$@"; do
  for try in $(seq 1 12); do
    [ -f gen/lip/$k.mp4 ] && break
    python3 -c "import json;j=[x for x in json.load(open('gen/lip/jobs.json')) if x['id']=='$k'];json.dump(j,open('gen/lip/one_$k.json','w'))"
    python3 edit/kie_task.py gen/lip/one_$k.json gen/lip
    [ -f gen/lip/$k.mp4 ] || sleep 90
  done
done
