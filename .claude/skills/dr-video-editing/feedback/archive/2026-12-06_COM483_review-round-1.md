date: 2026-12-06
task: COM483 (H1-H3 v1)
source: Notion comment on the task (user)
quote: "The doctor sounds too much like AI. We need to change this voiceover to make him sound more real." / "The hook font size should be 1x bigger (Remove also a little bit of the background shadow. Maybe remove 30% of it)" / "Make sure the hook messaging is within the safety zone of 4:5 within 9:16" / "When Doctor is refering to competitor shoe when he presents their names, can you put an image of the shoe (no background of this image, only the shoe design itself) there so viewers can see what style hes talking about" / "Otherwise, great job!"
fix (v2): voice re-recorded (v1 was a 95 Hz announcer voice; the original doctor measures about 144 Hz with a 16-semitone range; v2 uses a mid-pitch voice, eleven_v3 at the expressive setting, 140-175 Hz) and every avatar clip lip-synced again; hook text doubled, shadow 30 % lighter, top edge inside the 4:5 area (y 285-1635 of 1920); feature labels moved inside it too; a background-free image of each rival shoe sits under its name and price on the doctor's three intro shots, below his face, with the subtitle under the shoe.
rule:
1. Pick the narrator's voice by measuring the reference's voice first (median pitch, pitch range, pace) and choose the closest match; a deep announcer voice reads as AI. Voice cloning is not available on our key.
2. All on-screen text (hook text, labels, subtitles, end card) stays inside the 4:5 safe area of the 9:16 frame: y 285 to 1635 at 1080x1920.
3. This user reads the reference's hook text as too small: start at about twice the measured size and a light shadow.
4. When a presenter names a competitor on camera, show a background-free image of that shoe beside the name; never over the presenter's face.
scope: all long-form; rule 4 for expert / avatar ads
practical (editor, v2): `drive_deliver.py` skips a file whose size matches the one in the folder; a re-timed SRT keeps the same byte size, so the old subtitle file stayed. Move the old SRTs out before uploading a new version. A new voice changes every word time: re-run the short-shot list and `qa_takes.py` before rendering (7 shots ran past their take). Avatar lip-sync for a full re-voice costs about 1,400 Kie credits again; all ten jobs passed first try when sent one at a time.
