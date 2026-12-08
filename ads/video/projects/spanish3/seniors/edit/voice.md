# Voice (seniors)

Original: male doctor character in a white coat, mature, energetic; ~200 wpm. Median pitch 145.2 Hz, pitch movement 5.98 semitones (measured on the original mix).

Test: ElevenLabs `eleven_v3`, `language_code: "es"`, speed 1.0, on the first two Spanish sentences (StefanBrain's words), judged by measurement because I cannot listen (`voicetest.py`, files in build/voicetest):

| voice | id | wpm | whisper Spanish prob | words heard right | median pitch / movement |
|---|---|---|---|---|---|
| Roger | `CwhRBWXzGAHq8TQ4Fs17` | 185 | 0.995 | 0.958 | 113.9 Hz / 4.69 st |
| Brian | `nPczCjzI2devNBz1zQrb` | 185 | 0.929 | 1.0 | 100.6 Hz / 4.16 st |
| Chris | `iP95p4xoKVk53GoZ742B` | 224 | 0.99 | 1.0 | 100.9 Hz / 4.86 st |
| George | `JBFqnCBsd6RMkjVDRZzb` | 185 | 0.996 | 1.0 | 137.8 Hz / 4.11 st |
| Daniel | `onwK4e9ZLuTAKqWW03F9` | 183 | 0.976 | 1.0 | 133.1 Hz / 4.1 st |

**Chosen: George** (`JBFqnCBsd6RMkjVDRZzb`): closest median pitch to the original (138 vs 145 Hz; Roger/Brian/Chris are 100-114 Hz, a much deeper man), every word heard, Spanish 0.996, natural pace 185 wpm.
Recording: one take per sentence (`make_vo.py`), speed 1.05, seed 454, numbers and HSA/FSA spelled for the voice.

The ElevenLabs key cannot list or use the voice library (no `voices_read`), so only ElevenLabs' stock multilingual voices could be tried, not a voice recorded by a native Latino speaker.
**Not confirmed by ear:** whether this sounds like a native US-Latino speaker and a real person has to be judged by someone listening.
