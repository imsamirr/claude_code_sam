# DECWK2-VID1-DOC and DECWK2-VID2-DOC: the DECWK2 winners with a green-screen AI doctor

User (2026-12-21): "Can you redo these ad creatives, but add a AI avatar doctor (1 ad will be a Male doctor with lab coat in his late 40s,
handsome and 1 ad will be Dr. Sarah Adams that we have already been using). Keep the AI avatar as green screen in the corner and also
incorporate the doctor throughout the video". No Notion card exists (searched the board for "DECWK2 doctor avatar" and "CWRC72"): delivered without one.

Drive "DECWK2 Doctor avatar (in review)" (under ComfortWear - Full Video): https://drive.google.com/drive/folders/1E2rdxbtf6tCaBC7mxVFHFhSWwLEOrPC6
Review rows (Drive-linked, asset store full): https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#DECWK2-VID1-DOC-v1 and #DECWK2-VID2-DOC-v1

| ad | doctor | master | SRT | length | voice |
|---|---|---|---|---|---|
| VID1 podiatrist scorecard (1.66 ROAS) | Dr. Sarah Adams (COM514/COM555 look: navy scrubs, curly brown hair) | https://drive.google.com/file/d/1PWoG8POwNBkYFRC2RpdQcQnLCSjU6IDe/view | https://drive.google.com/file/d/1aKTbBRg03W8zhPn1yQb4Hd9itFxUnFKo/view | 169.7 s, same 5,090 frames | the original narrator (unchanged soundtrack) |
| VID2 voice-over explainer | new male podiatrist, late 40s, white lab coat over a light-blue shirt | https://drive.google.com/file/d/1G_snb4xu3g4GWEUwpNNfG4FmbzR435Ya/view | https://drive.google.com/file/d/1Z-y80H8ZohW7YZ-QlUHhUZSAgSFmLkCK/view | 107.4 s, same 3,221 frames | ElevenLabs STS "Chris" over the original read |

Doctor-to-ad pairing is the dispatcher's reading (VID1 already had a female podiatrist narrator, so her voice stays as Sarah's); swap on request.

## What changed and what did not
- Same picture frame for frame, same cuts, same words, same music, same hook banner, pills, sticker and captions (OCR of the original's
  caption band: same words, breaks and frames), all text redrawn at 1080 over a cleaned band so it sits on top of the doctor.
- Added: the doctor keyed in a bottom corner from frame 1 to the last frame, lip-synced to every word (Kling ai-avatar-pro).
  VID1 bottom-right (Sarah's still runs off its right edge, so that edge sits off-screen), face below the pills and beside the karaoke
  captions; VID2 bottom-left, captions on his chest (the COM423 pattern).
- Turns: VID1 Sarah full frame over the clinic plate exactly where the original podiatrist was on camera (10 shots, 38.3 s), larger for
  the CTA (5.2 s). VID2 larger in the hook and on the 60% line (9.6 s), full frame on "So you did. But guess what?", "Big brands make
  good shoes...", "After research...", "Real support... Now's your chance...", "Order yours today." (5 returns, 14.4 s).
- Rival names on the pills and captions spelled correctly (the original wrote N*w B*lance, Br00ks Gh0st, H0kas, OnCl0ud): house_style
  Precedence 2. Caption and text sizes stay the original's (58/60 px captions, under the 83 px floor) because the task is "same edit";
  say if you want the floor sizes.

## Pipeline (tools/, run from this folder; media in vid1/ vid2/, not committed)
gdl.py → separate.py (Demucs) → ocr_ref.py ×4 + capboxes.py (prep.sh) → words.py → gen/stills*.json (Kie nano-banana-pro) +
gen/greenify.py (matte onto #00B140) → sts.py (VID2 voice tests + full take) → plan.py → lip.py → lipcheck.py + jumpscan.py →
caps.py → cleanband.py → mix.py → render.py → sbs.py → drive_deliver.py. Small records in build_meta/.

## Stills
- Sarah: nano-banana-pro would not swap her clinic wall for green (two tries kept the wall equipment), so her COM514 keyframe K0 itself was
  matted (isnet head/hair + u2net_human_seg body, edge colours decontaminated) onto green: she is pixel-identical to the account's Sarah.
  Plate for her full-frame turns: K0's room with her removed (nano-banana-pro).
- Male: nano-banana-pro text-to-image (first roll read early 50s and grey, second had a REC overlay; third, "47, dark brown hair with a
  little grey at the temples", kept), matted the same way; empty-room plate from it.

## Voice (VID2)
Four male voices by speech-to-speech on a 20 s piece of the original voice stem: Brian 101 Hz / 0.978 word match, Eric 148 Hz / 0.978,
Chris 113 Hz / 0.993 and 10.9 st movement (picked), Bill 153 Hz / 0.993. STS keeps every word and its timing (5 ms lag measured), so the
picture never moves. Voice set to the original voice stem's level over the original music stem, -14.4 LUFS (original -14.3). Not judged by ear.

## Credits
Revana: $0.05 balance, could not pay (first in the order). Kie: 162 credits stills (8 nano-banana-pro jobs) + 5,597.1 lip-sync (27 Kling
ai-avatar-pro jobs, 277.3 s at 20.2/s: VID1 3,427.3, VID2 2,169.8) = 5,759.1 of the 7,000 cap. VidLab $0 (not needed).
ElevenLabs: STS of 4×20 s tests + 107 s. StefanBrain: 0 asks (no new words).

## Gates
- Generated-asset gate: all 27 clips 30 fps, 5.3-7.4 Mbps, audio lag 0 ms against their segment. Jump scan: two pose snaps in VID1
  (s06 frame 245 = 67.35 s, s08 frame 214 = 86.72 s), both on a b-roll hard cut (67.40, 86.70), left as is. Lip-sync segments meet in
  speech gaps, mostly at a size change; inside one size they get a 4-frame dissolve.
- Resolution: 1080x1920, Lanczos + unsharp on the 720p picture, doctor from 1072x1920 clips (downscaled for the corner), text drawn at 1080.
- Reference-match: qa/sbs_vid*_*.jpg and qa/side_by_side.md.
- Only Skechers blurred: no Skechers in either ad; no blur added; the original's text misspellings of rival names corrected.

## v2 (user 2026-12-22: "the AI doctor avatar will get cut off from the aspect ratio of Meta. Can you also make the text size a bit bigger. Please look at the editing of our winning ads and apply that editing style")
- Winners measured (COM423 and COM483 frames with the 4:5 box; winners data face_y 0.62-0.65): the keyed expert is big, face centre at 60-66 % of the height, head and shoulders inside 4:5, captions on the chest.
- Doctor: VID1 scale 0.52, chin y 1290 (face centre ~61 %), bottom-right; VID2 scale 0.55, chin y 1330 (~63 %), bottom-left. Head and shoulders inside y 285-1635 on every frame (qa/v*_master_v2.jpg, 4:5 box drawn). The cut-out's bottom edge fades out below 1635. Full-frame turns moved down (VID1 +250, VID2 +90) so the bigger hook and sticker never touch the face.
- Text: captions 83 px (was 58/60), outline 4 px, the block always ending by y 1620; hook 78 px (VID1 now 2 lines, VID2 3), sticker 78 px re-split into two lines, pills 76 px in place (they cross Sarah's neck, not her face). Every new box covers the old burned-in one.
- Same lip-sync clips, words, cuts and audio: no new credits.
- Masters: VID1 https://drive.google.com/file/d/14A5EaN31FFmCRPoODYEAsGDFs8T6zJuO/view , VID2 https://drive.google.com/file/d/1MwjrHy3UX1PeBRycjv-Xo341nrIeW5Et/view (same folder; v1 files kept). Rows #DECWK2-VID1-DOC-v2 and #DECWK2-VID2-DOC-v2; v1 rows superseded.
