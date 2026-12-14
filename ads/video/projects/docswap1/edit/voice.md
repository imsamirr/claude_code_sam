# DOCSWAP1 voice (spanish-ads step 3)

Original: male doctor, Spanish, about 190-200 words per minute, the ad's own recording (separated from the music with Demucs htdemucs).

Chosen: **ElevenLabs speech-to-speech** (`eleven_multilingual_sts_v2`) with the stock voice **Matilda** (`XrExE9yKIg1WjnnlVkGX`, ElevenLabs' middle-aged female voice), run on the original's voice stem.
Why speech-to-speech rather than text-to-speech: it keeps the original's words, pacing, pauses and pronunciation and changes only the voice, so every line lands exactly where it was (picture timing untouched, no stretched spans) and the accent is the original recording's. eleven_v3 TTS ran 125-153 wpm and ignores the speed setting, so the script would not fit the picture without speeding the voice ~1.35x.

Measured (I cannot listen):
| test | pitch median | language prob | words |
|---|---|---|---|
| original male stem | 146 Hz | es 0.99 | - |
| STS Matilda | 216 Hz | es 0.96 | every word of the first 13 s, incl. "Los Hoka" |
| STS Sarah | 215 Hz | es 0.98 | dropped "Los Crocs Classics" |
| STS Laura | 219 Hz | es 0.99 | dropped "Los Crocs Classics" |
| STS Jessica | 246 Hz | es 0.98 | "tu pie no" heard as "tu piano" |
Envelope correlation with the original stem 0.90-0.94 for all (same timing). Full 92 s take transcribed word for word against the captions (edit/vo/transcript_vo.txt).

Accent: inherited from the original Spanish recording (its vocabulary is Latin American: tenis, carro, agarrar, trapeado, pavor). The ElevenLabs key has no voice-library, voice-design or user-read permission, so a voice recorded by a native Latin American woman could not be tried. **Not confirmed by ear**: whether it sounds Latin American (no Spain "th" on c/z) and like a real woman of about 50 needs a listener.
Level: voice matched to the original voice stem's loudness, music stem untouched, mix normalised to the original's -14.2 LUFS (true peak -1 dB).
