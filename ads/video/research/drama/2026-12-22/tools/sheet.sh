#!/bin/sh
# sheet.sh clip.mp4 out.jpg : 5 frames at 0.3, 2, 4, 6, 7.6 s, each 432 px wide, side by side
d=$(mktemp -d); i=0; for t in 0.3 2 4 6 7.6; do i=$((i+1)); ffmpeg -v error -y -ss $t -i "$1" -frames:v 1 -vf "scale=432:-2" $d/$i.png; done
ffmpeg -v error -y -i $d/1.png -i $d/2.png -i $d/3.png -i $d/4.png -i $d/5.png -filter_complex hstack=5 -q:v 3 "$2"
