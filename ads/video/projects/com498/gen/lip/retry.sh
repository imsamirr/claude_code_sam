#!/bin/bash
# wait for the first runner, then resubmit "server busy" failures until all 7 clips exist (max ~2.5 h)
while pgrep -f "mk_lip.py run" >/dev/null; do sleep 20; done
for i in $(seq 1 30); do
  n=$(ls gen/lip/D1_H1.mp4 gen/lip/S1.mp4 gen/lip/S2.mp4 gen/lip/D2.mp4 gen/lip/D3.mp4 gen/lip/D4.mp4 gen/lip/D1_H2.mp4 2>/dev/null | wc -l)
  [ "$n" = 7 ] && echo ALLDONE && exit 0
  python3 gen/mk_lip.py run >> gen/lip/run.log 2>&1
  sleep 240
done
