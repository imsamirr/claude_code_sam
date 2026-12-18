# COM498 voice (spanish-ads step 3)

Original: one female voice throughout (the podiatrist, on and off camera), warm, ~190 wpm English, median pitch ~195 Hz (COM500 measurement of the same ad).

Test (`edit/voicetest.py`): ElevenLabs `eleven_v3`, `language_code: "es"`, first doctor lines ("Soy podóloga y eso es un error. Vas a empacar…"), each voice plain and with the audio tag "[warm, natural Mexican Spanish accent]". The key has no `voices_read`, so only stock voices could be tried (no voice recorded by a Latin American woman).

| voice | tag | wpm | median pitch | pitch movement | Spanish prob | every word heard |
|---|---|---|---|---|---|---|
| River | plain / mx | 175 / 184 | 172 / 185 Hz | 5.3 / 4.9 st | 0.985 / 0.994 | yes |
| Matilda | plain / mx | 212 / 206 | 223 / 253 Hz | 5.3 / 5.4 st | 0.997 | "impacar" plain; yes with tag |
| Sarah | plain / mx | 203 / 191 | 241 / 218 Hz | 3.5 / 4.3 st | 0.997 / 0.996 | yes |
| **Laura** | **mx** | **214** | **217 Hz** | **3.9 st** | **0.996** | **yes** |

**Chosen: Laura (`FGY2WhTYpPnrIDTdsKH5`) with the Mexican-accent tag.** Same gender, close in pitch (217 vs ~195 Hz), and the fastest natural pace of the set, which matters because the card's Spanish is 568 words against a 136 s picture. River is closer in pitch but 15 % slower (the ad would run ~3:05).
Recording: one take per sentence (`edit/make_vo.py`, seed 498; p6a and p1b2 re-taken with seed 511 for "envío gratis" and "espuma"), silence trimmed, then 1.12x tempo with rubberband (pitch kept). Numbers spoken in words ("veinte mil", "sesenta por ciento", "cien por ciento"); HSA/FSA spelled in Spanish letters ("hache ese a o efe ese a").
Transcription check: every sentence matches the card word for word apart from digits written as numbers by the transcriber.
**Not confirmed by ear:** whether the accent reads as Latin American (no Spain "th" on c/z, e.g. "zapatos", "cerca") and whether it sounds like a real woman needs a listener.
