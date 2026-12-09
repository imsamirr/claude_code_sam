# v2 masters (720 + 1080 in one pass), SRT, OCR check
export UPSCALE=1.5
for k in traveling com454_ho3 seniors; do
  n=$(python -c "print({'com454_ho3':'COM454_HO3','seniors':'Seniors','traveling':'Traveling'}['$k'])")
  python render.py $k > build_renderv2_$k.log 2>&1 && python deliver.py $k >> build_renderv2_$k.log 2>&1 && ffmpeg -v error -y -i $k/build/picture_1080.mp4 -i $k/build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $k/out/SPANISH3_${n}_ES_final_1080.mp4
  echo "DONE $k" >> build_v2.log
  nice python qa_english.py $k > build_qa_$k.log 2>&1 &
done
wait
echo ALL >> build_v2.log
