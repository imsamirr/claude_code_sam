#!/bin/bash
# one volcengine job at a time (parallel jobs answer "server busy"); retries with a pause, alternating lite and basic (DECWK2-ES retro)
cd "$(dirname "$0")/.."
for k in "$@"; do
  for try in $(seq 1 14); do
    [ -f gen/lip/$k.mp4 ] && break
    if [ $((try % 2)) -eq 0 ]; then python3 -c "import json;j=json.load(open('gen/lip/one_$k.json'));j[0]['input']={'mode':'basic','video_url':j[0]['input']['video_url'],'audio_url':j[0]['input']['audio_url']};json.dump(j,open('gen/lip/try_$k.json','w'))"; else cp gen/lip/one_$k.json gen/lip/try_$k.json; fi
    python3 edit/kie_task.py gen/lip/try_$k.json gen/lip
    [ -f gen/lip/$k.mp4 ] || sleep 60
  done
done
echo LIPDONE
