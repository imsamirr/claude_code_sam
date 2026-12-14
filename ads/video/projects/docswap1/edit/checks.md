# DOCSWAP1 v1 checks (spanish-ads step 7, adapted: only the doctor and the voice change)
| # | Check | Result |
|---|---|---|
| 1 | Cut list vs original (scene detection) | All 27 cuts identical to the frame; length 92.2 s; no span stretched |
| 2 | Captions | Copied pixel for pixel from the original (edit/capbox*.py, edit/cap_pass.py); edit/qa_captions.py flags were checked by eye at 53.5/60.5/61.0/62.0/64.0/76.2 s: identical (flags are the man's tie inside measured rects) |
| 3 | Leftover English / text | n/a: no text changed; end card is the original's |
| 4 | Voice vs script | Whisper transcript of the new voice matches the captions word for word (edit/vo/transcript_vo.txt) |
| 5 | Voice gender/accent | Female (216 Hz median vs 146 Hz original). Accent inherited from the original Spanish recording by speech-to-speech. Not confirmed by ear |
| 6 | Music and loudness | Original music stem (Demucs) untouched; voice matched to the original voice stem; mix -14.2 LUFS like the original, TP -1 dB |
| 7 | Whole cut beside original | 1 frame / 2 s sheet: same shots, same shoes at the same moments, same PiP shots |
| 9 | Speaking mouth | Every avatar shot lip-synced to the Spanish (Kling ai-avatar-pro); face crops at 2 fps across 0-86 s: same woman, no teeth/jaw/edge glitches seen |
| 8 | Where the man was removed (PiP) | Full-size checks on 4 PiP groups: no trace of him; pockets beside her neck filled from b-roll; not inspected on every frame in motion — say so |
