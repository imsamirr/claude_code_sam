# stems (Demucs) then caption OCR of both originals; run from decwk2_doc
cd "$(dirname "$0")/.."
python3 tools/separate.py vid1 vid2
for k in vid1 vid2; do
  for w in 0 1 2 3; do python3 tools/ocr_ref.py $k $w 4 & done; wait
  python3 tools/capboxes.py $k
done
echo PREPDONE
