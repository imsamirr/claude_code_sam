set -e
i=$1; S="src/COM466_Stick Man_Hook $i.mp4"; O=out/h$i; mkdir -p $O
# head: frames 0-89 (0-3.75 s, three source GOPs), banner on frames 0-71 (0.000-2.958 s), x264 SPS/PPS id 1 so it never collides with the source's id 0
ffmpeg -v error -y -i "$S" -i banner_1080.png -filter_complex "[1]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[b];[0:v][b]overlay=format=yuv420:enable='lt(n,72)'[v]" -map "[v]" -frames:v 90 \
  -c:v libx264 -preset slow -crf 12 -profile:v main -level 4.1 -bf 0 -refs 1 -g 30 -keyint_min 30 -sc_threshold 0 -x264-params sps-id=1 -bsf:v dump_extra -f h264 $O/head.h264
# tail: every packet from 3.75 s on, stream-copied, with the source's SPS/PPS repeated in-band at each keyframe
ffmpeg -v error -y -ss 3.75 -i "$S" -map 0:v -c copy -bsf:v h264_mp4toannexb,dump_extra -f h264 $O/tail.h264
cat $O/head.h264 $O/tail.h264 > $O/v.h264
ffmpeg -v error -y -framerate 24 -i $O/v.h264 -i "$S" -map 0:v -map 1:a -c copy -video_track_timescale 24000 -movflags +faststart -metadata creation_time= "$O/COM466B_H${i}_PFbanner_v1.mp4"
echo done $i
