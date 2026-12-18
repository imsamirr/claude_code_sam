# COM563 voice (spanish-ads step 3)

Original: male podiatrist, ElevenLabs stock voice **Eric** (`cjVigY5qzO86Huf0OWal`), eleven_v3, ~150 Hz, ~160-175 wpm.
Brief: "same man ... the same voice all video long ... neutral US Spanish". User (2026-12-09): "sound like someone from latin america rather than someone from Spain".

Tested on the first two Spanish sentences, eleven_v3, `language_code: es`, with and without the audio tag `[Mexican Spanish accent]` (`edit/voicetest.py`, results in `edit/voicetest/results.json`):
| voice | tag | median pitch | range | wpm | Whisper word match |
|---|---|---|---|---|---|
| Eric | none | 155 Hz | 14.8 st | 142 | 0.93 |
| **Eric** | **Mexican** | **150 Hz** | 14.4 st | 138 | 0.93 |
| Roger | none / Mexican | 111 / 113 Hz | 18.9 / 15.1 st | 144 / 148 | 0.93 / 0.90 |
| Chris | none / Mexican | 114 / 117 Hz | 13.9 / 14.7 st | 182 / 163 | 0.94 / 0.93 |
| George | none / Mexican | 133 / 133 Hz | 14.4 / 11.8 st | 145 / 143 | 0.94 / 0.97 |
| Brian | none / Mexican | 93 / 98 Hz | 12.5 / 12.6 st | 141 / 140 | 0.94 / 0.94 |

Chosen: **Eric with the `[Mexican Spanish accent]` tag**: the English ad's own doctor voice (the brief's "same man, same voice"), pitch closest to the original (150 vs ~144-155 Hz), every word transcribed. Accent asked for: Mexican / neutral Latin American (no Castilian "th", no vosotros: the script has none).
Takes: hooks one each; body A = P1-P5, B = P6-P8, C = P9-P10 (same split as COM483), pauses capped at 0.6 s, tempo x1.12 (`edit/make_vo_es.py`). Result 164-189 wpm per section (P2 245 wpm, same as the English P2 at 249).
Our ElevenLabs key has no voices_read permission, so a library voice recorded by a native Latin American man could not be tried.
**Not confirmed by ear**: whether it sounds Latin American (no "th" on c/z in "zapatos", "gracias"-type words) and like a real person needs a listener.
