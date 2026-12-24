#!/bin/bash
# one volcengine job at a time; alternate lite/basic on retries (DECWK2-ES: lite stayed busy, basic went through)
cd "$(dirname "$0")/.."
for k in "$@"; do
  for try in $(seq 1 10); do
    [ -f gen/lip/$k.mp4 ] && break
    python3 -c "
import json
j=[x for x in json.load(open('gen/lip/jobs.json')) if x['id']=='$k']
if $try % 2 == 0: j[0]['input']={'mode':'basic','video_url':j[0]['input']['video_url'],'audio_url':j[0]['input']['audio_url']}
json.dump(j,open('gen/lip/one_$k.json','w'))"
    python3 edit/kie_task.py gen/lip/one_$k.json gen/lip
    [ -f gen/lip/$k.mp4 ] || sleep 60
  done
done
