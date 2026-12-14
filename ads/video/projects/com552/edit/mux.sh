#!/bin/bash
# join the 4 render chunks, trim the mix to the picture (1 s fade), loudnorm 2-pass to -15 LUFS / -1.5 dBTP, H.264 CRF 18 + AAC 192k
set -e
printf "file 'p_0.mp4'\nfile 'p_1207.mp4'\nfile 'p_1670.mp4'\nfile 'p_2138.mp4'\n" > out/parts/concat.txt
ffmpeg -v error -y -f concat -safe 0 -i out/parts/concat.txt -c copy out/video.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/video.mp4)
ffmpeg -v error -y -i work/mix.wav -t $D -af "afade=t=out:st=$(python3 -c "print($D-1.0)"):d=1.0" -ar 48000 out/mix_trim.wav
J=$(ffmpeg -hide_banner -i out/mix_trim.wav -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i out/video.mp4 -i out/mix_trim.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 \
  -af "loudnorm=I=-15:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
  -c:a aac -b:a 192k -movflags +faststart out/COM552_H1_final.mp4
ffmpeg -v error -y -i out/COM552_H1_final.mp4 -vf scale=540:960 -c:v libx264 -crf 24 -preset medium -c:a aac -b:a 128k -movflags +faststart out/COM552_H1_preview540.mp4
ffprobe -v error -show_entries format=duration:stream=width,height -of compact out/COM552_H1_final.mp4
