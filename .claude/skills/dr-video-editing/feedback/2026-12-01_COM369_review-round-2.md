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
