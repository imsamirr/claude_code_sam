#!/bin/bash
# resumable: render + deliver every hook of one ad that has no _final.mp4 yet.   usage: render_v2.sh 471
c=$1; cd /home/user/claude_code_sam/ads/video/projects/com$c/edit
for h in H1 H2 H3; do
  [ -f ../out/COM${c}_${h}_final.mp4 ] && continue
  python engine4.py $h 2>&1 | grep -v -i warn | tail -1
  python deliver.py $h 2>&1 | grep -v -i warn | tail -1
  echo "DONE COM$c $h"
done; echo ALLDONE
