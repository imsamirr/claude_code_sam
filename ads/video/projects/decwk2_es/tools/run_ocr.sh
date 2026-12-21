cd "$(dirname "$0")/.."
for k in vid1 vid2; do
  for w in 0 1 2; do python3 tools/ocr_ref.py $k $w 3 & done; wait
done
echo ALLOCR
