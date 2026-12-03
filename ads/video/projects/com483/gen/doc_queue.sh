#!/bin/sh
# submit failed avatar lines two at a time (the provider failed 8 of 10 when all were sent at once)
python3 make_doc.py --poll
set -- D_P6 D_P1 D_P3 D_P4 D_P10 D_P9 D_H2 D_H3
while [ $# -gt 0 ]; do
  a=$1; shift; b=$1; [ $# -gt 0 ] && shift
  python3 make_doc.py $a $b; python3 make_doc.py --poll
done
echo QUEUE_DONE
