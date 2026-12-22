# Checks on a finished cartoon cut

Each check exists because the user found that fault in a delivered ad (`user_review_2026-12-03_loom.md`). Record every result in the project's `edit/checks.md` with the numbers and the timestamps of anything found. A check that finds something sends the shot back to its gate; "found but left in" is not a result.

| # | Check | How | Pass |
|---|---|---|---|
| 1 | Still images | For every shot compare a frame near its start with one near its end (mean absolute pixel difference on the subject area, plus your own look at the pair). List every shot where nothing in the scene moves. | Zero, apart from flat-object inserts under 1.5 s and the end card |
| 2 | Freezes | Step through each shot at full frame rate near its end; flag any run of identical frames longer than 4. | Zero |
| 3 | Glitches | Contact sheets of the whole cut at 3 frames per second; look at every sheet. Limbs through furniture, floating figures, objects vanishing from hands, props appearing, extra fingers, warped faces, a figure that looks pasted in. | Zero |
| 4 | Continuity | One sheet with the first frame of every shot in order, grouped by scene; read it against `edit/scene_bible.md`: who is present, where each sits or stands, what each holds, shoes on or off, shoe colour, light. | No change that a shot does not show happening |
| 5 | Line to picture | The cut beside `edit/script_table.md`, row by row: does the shot show what the row says, the right body part, the right shoe? Mark each row yes or no. | Every row yes |
| 6 | Repeats | Any scene or clip used twice. | Zero, unless the script returns to that moment |
| 7 | Our shoe | All product shots on one sheet beside the product photos: knit, panel, sole, laces, tread, colour per character, scale against the room. | The same object every time, true scale, two colours when two people wear it |
| 8 | Competitor shoes | Each rival the script NAMES beside a photo of the real model; an unnamed type beside a typical example. | Named: recognisable design with logo, cartoon style |
| 9 | Text | A frame from every shot with its caption: is the shoe or the named thing covered? Is any caption hard to read? Any top label? | No cover, all readable, no top labels |
| 10 | Offer props | The frames of each offer item the script actually speaks (ComfortWear: HSA/FSA card, guarantee badge, sale tag; another brand: the offer items in its profile). | Read at a glance, look like the real things, wording as the brief |
| 11 | Words | Two transcription passes of the final audio against the script; list brand and medical words and whether each came back right in both. | All right in both; the delivery names any word not confirmed by ear |
| 12 | Persona | The lead beside the brief's persona line. | Obvious without the caption |
| 13 | Reference match | The cut's measured pace, caption style and song numbers beside the reference's. | Stated, with any difference explained |
| 15 | 4:5 safe area | One frame per shot with its caption and the 4:5 guide drawn on it (com469 `edit/safe45.py`): is the subject, the shoe, the caption or the end-card text outside y 285 to 1635? Is the caption style the same in every shot? | Nothing that matters outside the guide; one caption style |
| 14 | Brief re-read | Read the brief and its comments again, then watch the whole cut once more start to finish. | Nothing in the brief is unanswered |
| 16 | Scene joins | One sheet with the LAST frame of every shot beside the FIRST frame of the next. For each pair name what carries over (place, person or object). Also: direction of motion makes sense (boxes being stacked go up), every figure has all its limbs, no box or prop has a part that does not belong (a window in a carton). | Every pair has a carry-over or an establishing shot; zero impossible motions or missing limbs |
17. **World changes** (COM485 round 1): list every cut where the place changes or the story enters a mechanism picture; each is a camera move or a short soft dissolve, none is a bare hard cut, none of the shots on either side is under 1.5 s, and no action is cut off mid-motion.
18. **Feet, cutaways, framing** (COM508 round 1): on the 3 fps sheets mark every walking shot where a foot moves without touching the ground (re-roll: real steps with contact shadows), every cutaway whose window opens the upper and shows skin (reads as a half-pulled sock; open the sole instead), every person's moment framed as body parts with the head cut off, and any hook built from two windows of one clip at the same framing. Pass: none.
