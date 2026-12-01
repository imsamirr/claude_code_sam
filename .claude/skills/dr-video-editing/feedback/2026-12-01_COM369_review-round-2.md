- date: 2026-12-01
- task: COM369 (v3 reviewed)
- source: chat
- quote: "Overall, good" + the notes below

## Notes (each one is the user's words) and the rule it becomes
1. "Background music needs to change asap. You need to make it Very SIMILAR to the reference video I provide you"
   → Music is matched to the task's reference video, not chosen by mood. Separate the reference's music from its voice (Demucs), describe it (tempo, key feel, instruments, where it rises and drops) and generate a bed to that description; A/B it against the reference stem before the render. A generic "soft piano bed" is wrong unless the reference has one. All tasks.
2. "Do NOT repeat the same b-roll scenes multiple times"
   → Each clip once per ad, the same rule COM429 v2 was rebuilt on. Run the duplicate check in the EDL (`python edit/edl<code>.py` prints clips used more than once) and get it to zero before rendering. All tasks.
3. "There are some scenes you are just adding as 'fluff', please analyze the shotlists"
   → Every shot must show the thing its own voiceover words name or prove the claim being made. Before rendering, go through the shot list line by line and cut or replace any shot whose only job is to fill time (generic product beauty, random lifestyle). All tasks.
4. "The video does not seem engaging enough or adds any urgency. I don't sense a reason to buy. We need to fix that"
   → The cut needs a reason to buy now: stakes that build through the body and an offer section that lands (what it costs to wait, what she gets, risk removed, why now). The words come from StefanBrain; the edit carries them with pace, proof shots and an offer build. Urgency must be true (current sale, guarantee), never an invented deadline. All tasks.
5. "Sometimes you mention the pain points the customer can experience with wearing the wrong shoes, like heel pain and calf fatigue but the scene does not emphasize it"
   → When the voiceover names a pain, the shot shows that pain on that body part at that moment (hand on the heel, calf being rubbed, a wince on the step), close enough to read. All tasks.
6. "The quality seems really low for the final video. Can you upscale ALL final concepts once its approved? ... Once I drag the task in Notion to 'Ready to Launch' you can upload the final file link with the upscaled version"
   → What the user watches on the review platform is a small compressed preview (432x768, about 13 MB, the platform's file limit). The master is 1080x1920 at about 10 Mbps and has always been what goes to Drive at Ready to Launch. Say so in every In Review comment, and at Ready to Launch upload the 1080p masters and comment the Drive link. Interpretation (mine): "upscaled" means the full-quality master, not a 4K upscale. All tasks.
- scope: all video tasks

## What v4 did with each note (editor, 2026-12-01)
1. Music: measured the reference (Atria m994577819689767) with Demucs + librosa. It has NO music bed: the non-voice stem is noise floor at -53.8 dB, 37 dB under the voice, no pitch or beat, and the pauses fall to digital silence. v4 is voice only (`MUSIC_DB = -99`), nothing generated. Details: ads/video/projects/com369/reference/REF_breakdown.md section 5.
   → rule refined: "match the reference's music" starts with measuring whether it HAS music. A voice-only reference means a voice-only cut. Separate the stems before generating anything (it cost 0 credits to find out).
2. Repeats: v3 used 35 clips more than once; v4 uses 0 (`python edit/edl369.py` prints the count for every hook). Two different files that show the same person in the same room doing the same thing also count as a repeat on screen: caught four of those on the shot sheet and swapped them.
3. Filler: the EDL is now an explicit list (anchor words, clip, in-point) like COM429 v2; removed shots are listed in the delivery comment.
4. Pain on screen: every named pain has a close shot of that body part at its words (aching feet, sore knees, back, ankles, knees, tendons up the leg, heel bone, heel pain, calves, knee joints).
5. Reason to buy: StefanBrain rewrote P3, P4, P5, P7, P8, P9, P10 and the end card (chat_e34cbcd195c840658b022de5e5bf8f01). Six of its lines broke a claims rule and went back with the reason (invented stack height, competitor timeframe, "relief today", a price comparison with other brands, "500,000 women ... made the switch", "risk-free trial").
6. House rules new this week: the foam line has real hands-on shots (thumb into a Skechers insole in the store, a flattened insole held up, then the thumb press on our arch and cushion, and both shoes held side by side). Expert picture-in-picture not used: this brief has no talking-expert footage (no AI allowed, and real named podiatrists stay faceless), and a silent stock doctor in a corner for a minute would be the filler the user asked to remove. The doctor returns full frame at the turns instead (P1, P9).
- practical: the Drive library is about 65 GB (lib 27 + misc 38), more than a fresh container holds. Pull single files with `ads/video/scripts/library_get.py` (index once, then `get` paths), not `library_pull.py pull lib ""`.
