#!/bin/bash
# body render -> masters -> SRT -> OCR scan of H1 and of the hooks of H2/H3 -> scans of the presenter sections
cd "$(dirname "$0")/.."
NAME="COM581_COM494 H3 Spanish_Ortho_Disney_Ever green_AI+ExistingFootage_Iteration_Disney_Claude_Mica"
python3 edit/render.py body
for h in H1 H2 H3; do
  ffmpeg -v error -y -f concat -safe 0 -i build/cat_$h.txt -i build/audio_$h.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "out/${NAME}_${h}.mp4"
done
python3 edit/srt.py
python3 edit/qa_english.py "out/${NAME}_H1.mp4" 2>&1 | grep -vi warn > qa/qa_english_H1.txt
for h in H2 H3; do python3 edit/qa_english.py build/video_${h}_hook.mp4 2>&1 | grep -vi warn > qa/qa_english_${h}_hook.txt; done
echo FINALDONE
