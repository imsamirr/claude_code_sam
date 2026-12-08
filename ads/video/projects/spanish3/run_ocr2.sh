export OMP_NUM_THREADS=1
for k in seniors traveling; do
  for w in 0 1 2; do python ocr_ref.py $k $w 3 4 & done; wait
done
echo ALLOCR
python separate.py com454_ho3 seniors traveling
