# COM391 voice (spanish-ads step 3)

Original: male narrator (the podiatrist character), brisk, about 174 words per minute.

Chosen: ElevenLabs premade voice **Roger** (`CwhRBWXzGAHq8TQ4Fs17`), model `eleven_v3`, `language_code: "es"`, speed setting 1.2, one continuous take per section (`make_vo_es.py`), pauses capped at 0.28 s inside a sentence and 0.48 s after one (`timeline.py`), then per-sentence tempo of at most 1.12 and only where the sentence would not fit its span (`plan2.py`, target ceiling 185 words per minute).

Tested on the first two body sentences (2026-12-04, files in build/voicetest), judged by whisper transcription because I cannot listen:
| voice | pace at speed 1.0 | whisper language confidence | words whisper got wrong |
|---|---|---|---|
| Roger | 125 wpm | 0.97 | none |
| Brian | 122 wpm | 0.90 | none |
| Chris | 141 wpm | 0.95 | subes, and the numbers |
| Eric | 127 wpm | 0.76 | recorres, Epcot, and the numbers |

Why Roger: same gender as the original, a mature mid-range male voice like the doctor character, and the cleanest Spanish read of the four.

**Not confirmed by ear.** These are ElevenLabs' stock English-named voices speaking Spanish; whether Roger sounds like a native US-Latino speaker and like a real person has to be judged by someone listening. The API key cannot list or use the voice library (no `voices_read` permission), so a library voice recorded by a native Latino speaker could not be tried; if the user names one, only `VO_VOICE` changes.

v2 re-recorded three takes to restore the brief's words (C3, F, H3); the rest are the v1 recordings (same voice, same settings).
