# COM498 checks (spanish-ads step 7), v1

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside the original | Same 50 cuts, same order (picture is the original warped through `edit/timeline.py`; nothing added or dropped). H2 replaces 0:00-0:16.4 with the brief's new opener. Slowed spans listed in README (×1.05-1.64). |
| 2 | Each text element, original beside Spanish | Headline: same navy box and position, 2 lines. Captions: same label style, font size (~36 px at 720) and positions; labels grow to cover the English. Animation labels: same red, place and cap height; "LA ESPUMA SE APLASTA" shrunk to stay in frame. FREE GIFTS pill → 60% OFF sticker + ribbon in its place. Lower third and end card added because the brief asks for them (not in the original). |
| 3 | OCR for leftover English, every 5th frame (`edit/qa_english.py`) | See below |
| 4 | Spanish voice transcribed against the card | Every sentence matches word for word (whisper small, es), apart from digits written as numbers by the transcriber. Re-takes: p6a "envío gratis", p1b2 "espuma". |
| 5 | Voice gender, tone, accent | Female like the original. eleven_v3 Laura with a Mexican-accent tag; 217 Hz against ~195 Hz. **Not confirmed by ear** (Latin American accent, no Spain "th"). |
| 6 | Music and loudness | The original's own music stem, 19 dB under the voice as in the original. Masters -14.1 LUFS (original -14.1). |
| 7 | Whole cut beside the original | 0.5 fps sheets of both masters checked. Nothing differs but voice, text, the doctor's mouth, the timing stretch, and the brief's added lower third, end card and H2 opener. |
| 8 | Covered regions at full size | Headline, captions on moving footage (0:13, 0:36, 1:24), animation labels, sticker and end card checked at 1080. No English ghost. Two fixes were needed first: the end card cover patch (now inpaint + scrim) and the label patch over the leg (now letters-only inpaint). |
| 9 | Speaking mouths at 3 fps, beside the original | All 7 lip-sync clips: same doctor, mouth follows the Spanish, no new jumps (`edit/qa_lip.py`; every jump > 4x median is in the source too, at punch-ins and caption changes). Small doctor (S1/S2): the caption label covers her mouth on most frames, as in the original. |
