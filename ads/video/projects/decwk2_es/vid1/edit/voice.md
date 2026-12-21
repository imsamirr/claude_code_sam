# VID1 voice (spanish-ads step 3)

Original voice: female, median F0 204.2 Hz, spread 2.76 semitones (Demucs vocal stem, first two sentences).

Test: ElevenLabs eleven_v3, language_code es, audio tag `[Mexican Spanish accent]`, first two Spanish lines (`tools/voicetest.py`, results `build/voicetest/voicetest.json`). The key cannot read the voice library, so only stock voices could be tried (no voice recorded by a native Latin American woman).

| voice | F0 Hz | spread st | wpm | whisper word match |
|---|---|---|---|---|
| Laura | 194.9 | 4.91 | 171 | 0.976 |
| Sarah | 218.8 | 3.29 | 178 | 0.976 |
| Jessica | 192.7 | 5.77 | 179 | 0.94 |
| Matilda | 218.8 | 4.22 | 179 | 0.976 |
| River | 169.7 | 5.33 | 163 | 0.976 |

**Chosen: Sarah (`EXAVITQu4vr4xnSDxMaL`) with the `[Mexican Spanish accent]` tag**, both ads: closest pitch and pitch movement to the original narrator among voices that transcribed cleanly, and the fastest natural pace, which matters because the English runs 202-217 wpm. Accent asked for: Mexican / neutral Latin American; the script has no vosotros and uses Latin American words (tenis, chueco, lindos, angosto).

**Not confirmed by ear:** whether it sounds Latin American (no Spain "th" on c/z, e.g. "zapatos", "cede") and like a real woman needs a listener.
