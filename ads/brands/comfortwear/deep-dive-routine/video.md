# Role: video reviewer (one helper per 1–2 ads)

The coordinator gives you 1–2 ads: concept name, Atria ad id, why they're included, and their 7-day
metrics.

For each ad:
1. `get_ad_account_ad` (Atria account a829d015648d481fb70eb471556cdb77). Metrics:
   spend,roas,cost_per_purchase,thumbstop_ratio,hold_rate,video_play_rate_p25,video_play_rate_p50,
   video_play_rate_p75,video_play_rate_p95. Record ad text, headline, CTA, landing URL, video URL and
   duration.
2. **Script, word for word.**
   - Try `get_ad_account_video_transcript` first (free cache).
   - If it isn't cached, do NOT spend credits. Download the mp4 to `W/vids/` and transcribe locally with
     faster-whisper ("small", int8, CPU; `pip install faster-whisper` if missing). Pipe audio through
     ffmpeg into a numpy float32 array, because PyAV file opening is broken here.
   - If Atria has no video URL, say so in the reply.
3. **Frames.** Use ffmpeg:
   - a hook sheet: 0–6s at 2 fps, with timestamp overlay
   - a body sheet: 1 frame per 4s, at most 24 tiles

   Keep tiles small (about 320px wide). View each sheet **once**.
4. Write `W/video_<concept>.md`, **at most ~700 words**:
   - metrics line (spend, ROAS, CPA, hook, hold, p25/p50/p75/p95), landing URL, offer/guarantee as said
     and as written
   - the hook: visual + words (0–3s)
   - first appearance of the doctor/expert and of the ComfortWear product (timestamps), against p95
   - b-roll types, medical graphics, pain-acting and payoff shots, captions, end card
   - tags: awareness stage, angle/sub-angle, ICP, structure, visual style, face, language
   - whether an unaware or symptom opening hands off to the mechanism before p50
   - the peak-hold section (a lead-with-the-peak candidate, citing the retention point)
   - leaks:
     - ad text, landing page and offer mismatch with the video
     - "Black Friday" or "45 days" left in
     - late reveal
     - missing proof
     - missing "podiatrist-recommended" or the 30-day guarantee
     - objections left open
     - customer words vs marketer words
   - if it's underperforming: wrong bet or weak execution, and why
   - the full transcript, as a compact block at the end. It doesn't count toward the word limit.

Reply with one line per ad: `video_<concept>.md written`, plus any problem.
