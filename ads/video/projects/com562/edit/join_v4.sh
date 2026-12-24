#!/bin/bash
# v4: opener (per hook) + body (shared) joined without re-encoding, audio added, loudness to -15 LUFS -> out/COM562_<H>_v4.mp4 + .srt
cd "$(dirname "$0")/.."
for h in "$@"; do
  printf "file 'COM562_${h}_raw_open_v.mp4'\nfile 'COM562_body_raw_v.mp4'\n" > out/_cat_$h.txt
  ffmpeg -v error -y -f concat -safe 0 -i out/_cat_$h.txt -i out/COM562_body_raw_a.wav -c:v copy -c:a aac -b:a 192k -shortest out/COM562_${h}_raw.mp4
  m=$(ffmpeg -hide_banner -i out/COM562_${h}_raw.mp4 -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | python3 -c "import sys,re,json; print(json.dumps(json.loads(re.findall(r'\{[^{}]+\}', sys.stdin.read())[-1])))")
  af=$(python3 -c "import json,sys; m=json.loads(sys.argv[1]); print(f\"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true\")" "$m")
  ffmpeg -v error -y -i out/COM562_${h}_raw.mp4 -c:v copy -af "$af" -ar 48000 -c:a aac -b:a 192k -movflags +faststart out/COM562_${h}_v4.mp4
  cp out/COM562_v4.srt out/COM562_${h}_v4.srt; rm -f out/COM562_${h}_raw.mp4 out/_cat_$h.txt
  ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames -of csv=p=0 out/COM562_${h}_v4.mp4 | tr '\n' ' '; echo " $h"
done
