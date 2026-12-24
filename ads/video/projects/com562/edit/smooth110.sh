#!/bin/bash
# v4 (Mica: "speed up the voiceover slightly (around 1.1x)"): the doctor footage at 1.1x in ONE interpolation pass from the true frames.
# COM55 avatar: 30 fps container holding 24 fps (every 5th frame repeated) -> decimate -> 1.1x -> minterpolate to 30 fps.
# Lip-sync clips (Kie volcengine, 25 fps) -> 1.1x -> minterpolate to 30 fps. Never fps=30 (repeats frames; user on COM562 v2).
cd "$(dirname "$0")/.."
MI="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,unsharp=3:3:0.35"
# COM55 0-41.5 s in 4 chunks (minterpolate is single-threaded), each with 1 s of lead-in that is trimmed after interpolation
for i in 0 1 2 3; do
  a=$(python3 -c "print(max(0,$i*10.5-1))"); lead=$(python3 -c "print(($i*10.5-max(0,$i*10.5-1))/1.1)"); d=$(python3 -c "print(10.5/1.1)")
  ( ffmpeg -v error -y -ss $a -t 12 -i reference/COM55_notion.mp4 -an -vf "decimate=cycle=5,setpts=PTS/1.1,$MI,trim=start=$lead:duration=$d,setpts=PTS-STARTPTS" -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p build/sm/c$i.mp4; echo c$i done ) &
done
wait
printf "file 'c0.mp4'\nfile 'c1.mp4'\nfile 'c2.mp4'\nfile 'c3.mp4'\n" > build/sm/list.txt
ffmpeg -v error -y -f concat -i build/sm/list.txt -c copy reference/COM55_smooth110.mp4
for k in S H N B V; do
  ( ffmpeg -v error -y -i gen/lip/$k.mp4 -an -vf "setpts=PTS/1.1,$MI" -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p gen/lip/${k}_110.mp4; echo $k done ) &
  [ $k = H ] && wait
done
wait; echo ALLDONE
