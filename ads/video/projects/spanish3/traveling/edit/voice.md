# Voice (traveling)

Original: male doctor character in a picture-in-picture, mid-age, confident; ~185 wpm. Median pitch 147.7 Hz, pitch movement 4.7 semitones (measured on the original mix).

Test: ElevenLabs `eleven_v3`, `language_code: "es"`, speed 1.0, on the first two Spanish sentences (StefanBrain's words), judged by measurement because I cannot listen (`voicetest.py`, files in build/voicetest):

| voice | id | wpm | whisper Spanish prob | words heard right | median pitch / movement |
|---|---|---|---|---|---|
| Roger | `CwhRBWXzGAHq8TQ4Fs17` | 168 | 0.997 | 0.935 | 112.0 Hz / 3.92 st |
| Brian | `nPczCjzI2devNBz1zQrb` | 167 | 0.98 | 1.0 | 105.1 Hz / 4.0 st |
| Chris | `iP95p4xoKVk53GoZ742B` | 174 | 0.996 | 1.0 | 121.7 Hz / 3.09 st |
| George | `JBFqnCBsd6RMkjVDRZzb` | 172 | 0.997 | 1.0 | 140.3 Hz / 3.57 st |
| Daniel | `onwK4e9ZLuTAKqWW03F9` | 157 | 0.987 | 0.968 | 141.9 Hz / 4.44 st |

**Chosen: George** (`JBFqnCBsd6RMkjVDRZzb`): closest pitch with a clean read (140 vs 148 Hz; Daniel 142 Hz but whisper missed words, Roger missed words), Spanish 0.997, 172 wpm.
Recording: one take per sentence (`make_vo.py`), speed 1.05, seed 454, numbers and HSA/FSA spelled for the voice.

The ElevenLabs key cannot list or use the voice library (no `voices_read`), so only ElevenLabs' stock multilingual voices could be tried, not a voice recorded by a native Latino speaker.
**Not confirmed by ear:** whether this sounds like a native US-Latino speaker and a real person has to be judged by someone listening.
