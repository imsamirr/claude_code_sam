# Voice (com454_ho3)

Original: female podiatrist character (Dr. Sarah Adams), warm, conversational; ~192 wpm. Median pitch 204.2 Hz, pitch movement 5.66 semitones (measured on the original mix).

Test: ElevenLabs `eleven_v3`, `language_code: "es"`, speed 1.0, on the first two Spanish sentences (StefanBrain's words), judged by measurement because I cannot listen (`voicetest.py`, files in build/voicetest):

| voice | id | wpm | whisper Spanish prob | words heard right | median pitch / movement |
|---|---|---|---|---|---|
| Sarah | `EXAVITQu4vr4xnSDxMaL` | 168 | 0.997 | 1.0 | 227.8 Hz / 3.91 st |
| Laura | `FGY2WhTYpPnrIDTdsKH5` | 176 | 0.995 | 1.0 | 215.1 Hz / 5.02 st |
| Jessica | `cgSgspJ2msm6clMCkdW9` | 188 | 0.997 | 1.0 | 203.0 Hz / 2.91 st |
| Matilda | `XrExE9yKIg1WjnnlVkGX` | 176 | 0.998 | 0.949 | 208.9 Hz / 4.08 st |
| Alice | `Xb7hH8MSUJpSbSDYk0k2` | 166 | 0.998 | 1.0 | 216.3 Hz / 3.83 st |

**Chosen: Laura** (`FGY2WhTYpPnrIDTdsKH5`): closest pitch movement to the original (5.0 vs 5.7 semitones; the others 2.9-4.1 sound flatter by the numbers), median pitch within one semitone (215 vs 204 Hz), whisper heard every word, Spanish detected at 0.995.
Recording: one take per sentence (`make_vo.py`), speed 1.05, seed 454, numbers and HSA/FSA spelled for the voice.

The ElevenLabs key cannot list or use the voice library (no `voices_read`), so only ElevenLabs' stock multilingual voices could be tried, not a voice recorded by a native Latino speaker.
**Not confirmed by ear:** whether this sounds like a native US-Latino speaker and a real person has to be judged by someone listening.
