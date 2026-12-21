#!/bin/bash
# resubmit "server busy" failures until all doctor clips exist (max ~2 h)
cd "$(dirname "$0")/.."
for i in $(seq 1 30); do
  n=$(ls vid1/build/lip/*_lip.mp4 2>/dev/null | wc -l)
  [ "$n" -ge 10 ] && echo ALLDONE && exit 0
  sleep 180
  python3 tools/lip.py run >> vid1/build/lip/run.log 2>&1
done
