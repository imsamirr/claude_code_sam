# COM552 voice

Reference baby's voice: an adult man (Demucs vocal stem of the first 30 s: median 131 Hz, p10 104, p90 221). The original doctor: median 161 Hz.
Chosen: ElevenLabs speech-to-speech `eleven_english_sts_v2` on the original voice stem, so every word keeps its timing (no picture change), stability 0.5, similarity 0.8, style 0.3.

| STS test (first 16 s) | median Hz | p10 | p90 |
|---|---|---|---|
| original | 161 | 116 | 296 |
| Brian | 91 | 76 | 135 |
| Adam | 155 | 110 | 199 |
| Chris | 107 | 78 | 151 |
| Eric | 164 | 119 | 255 |
| **Will** (chosen) | 110 | 81 | 161 |
| Liam | not available on this key | | |

Will: closest to the reference's register among the younger-sounding stock voices (Adam is as close in pitch but reads as an announcer voice). Full take: 112 Hz.
New line: "Plus, we give you 30 days to test them. Wear them on your shifts." TTS `eleven_multilingual_v2`, Will, same settings, atempo 0.93 (4.24 s), replacing 88.89-93.93 s of the converted take; level matched to the 4 s before it.
Check: whisper transcript of edit/vo/vo_final.wav matches the script word for word (whisper misspells Hokas/Brooks/screaming/Go Walk and skips "hour six" on the long pass; the 52-56 s re-check hears "by hour six").
Mix: voice matched to the original voice stem's loudness, music stem untouched; master loudness in checks.md. Not confirmed by ear.
