#!/bin/sh
# retry each missing avatar line up to 5 times, one at a time (provider returns intermittent "internal error")
for n in D_H1 D_P3 D_P4 D_P5 D_P6 D_P1 D_P9 D_P10 D_H2 D_H3; do
  i=0
  while [ ! -f doc/$n.mp4 ] && [ $i -lt 5 ]; do
    python3 make_doc.py $n; python3 make_doc.py --poll | grep -v FAIL; i=$((i+1)); [ -f doc/$n.mp4 ] || sleep 20
  done
  echo "$n tries=$i ok=$([ -f doc/$n.mp4 ] && echo yes || echo no)"
done
echo RETRY_DONE
