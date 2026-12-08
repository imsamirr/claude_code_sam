for k in com454_ho3 seniors traveling; do
  python render.py $k > build_render_$k.log 2>&1 && python deliver.py $k >> build_render_$k.log 2>&1
  echo "DONE $k" >> build_final.log
  nice python qa_english.py $k > build_qa_$k.log 2>&1 &
done
wait
echo "QA_DONE" >> build_final.log
