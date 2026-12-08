for k in com454_ho3 seniors traveling; do
  for w in 0 1 2; do python ocr_ref.py $k $w 3 & done; wait
done
echo ALLOCR
