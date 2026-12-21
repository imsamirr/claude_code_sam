# VID2 voice (spanish-ads step 3)

Original voice: female, median F0 227.8 Hz, spread 4.08 semitones (Demucs vocal stem, first two sentences).

Test: ElevenLabs eleven_v3, language_code es, audio tag `[Mexican Spanish accent]`, first two Spanish lines (`tools/voicetest.py`, results `build/voicetest/voicetest.json`). The key cannot read the voice library, so only stock voices could be tried (no voice recorded by a native Latin American woman).

| voice | F0 Hz | spread st | wpm | whisper word match |
|---|---|---|---|---|
| Laura | 203.0 | 3.01 | 211 | 0.936 |
| Sarah | 231.8 | 3.56 | 188 | 0.958 |
| Jessica | 196.1 | 7.42 | 186 | 0.87 |
| Matilda | 203.0 | 4.29 | 181 | 1.0 |
| River | 185.1 | 7.34 | 189 | 0.917 |

**Chosen: Sarah (`EXAVITQu4vr4xnSDxMaL`) with the `[Mexican Spanish accent]` tag**, both ads: closest pitch and pitch movement to the original narrator among voices that transcribed cleanly, and the fastest natural pace, which matters because the English runs 202-217 wpm. Accent asked for: Mexican / neutral Latin American; the script has no vosotros and uses Latin American words (tenis, chueco, lindos, angosto).

**Not confirmed by ear:** whether it sounds Latin American (no Spain "th" on c/z, e.g. "zapatos", "cede") and like a real woman needs a listener.
