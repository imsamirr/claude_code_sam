for k in seniors traveling; do
  python render.py $k > build_render_$k.log 2>&1 && python deliver.py $k >> build_render_$k.log 2>&1
  echo "DONE $k" >> build_final2.log
  nice python qa_english.py $k > build_qa_$k.log 2>&1 &
done
wait
echo "QA_DONE" >> build_final2.log
