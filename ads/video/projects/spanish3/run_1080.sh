# 1080x1920 masters: UPSCALE=1.5 render (Lanczos + light unsharp, captions drawn at 1080) + the same mix
export UPSCALE=1.5
for k in com454_ho3 seniors traveling; do
  n=$(python -c "print({'com454_ho3':'COM454_HO3','seniors':'Seniors','traveling':'Traveling'}['$k'])")
  python render.py $k > build_render1080_$k.log 2>&1 && ffmpeg -v error -y -i $k/build/picture_1080.mp4 -i $k/build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $k/out/SPANISH3_${n}_ES_final_1080.mp4
  echo "DONE $k" >> build_1080.log
done
echo ALL >> build_1080.log
