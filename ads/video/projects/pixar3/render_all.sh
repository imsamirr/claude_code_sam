#!/bin/bash
# resumable: render + deliver every hook that has no _final.mp4 yet
cd /home/user/claude_code_sam/ads/video/projects
for c in 471 472 473; do
  ( cd com$c/edit
    for h in H1 H2 H3; do
      [ -f ../out/COM${c}_${h}_final.mp4 ] && continue
      python engine4.py $h 2>&1 | grep -v -i warn | tail -1
      python deliver.py $h 2>&1 | grep -v -i warn | tail -2
      echo "DONE COM$c $h"
    done ) &
done
wait; echo ALLDONE
