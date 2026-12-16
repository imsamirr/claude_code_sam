# DOCSWAP1 v2 → v3: voice tone changes on the brand names (user, 2026-12-15)

Quote: "There is a big issue here with the voiceover when the doctor is is naming the shoe brands, Her tone of voice changes." … "PLease apply your high quality skill to perfect this editing."

Cause (measured): v1/v2 used ElevenLabs speech-to-speech on the original male recording. That recording jumps up in pitch on every brand call-out (~190 Hz vs ~130 Hz body); converted into a woman's voice the call-outs landed at 280-360 Hz against a ~200 Hz body. Lowering the source's pitch (Praat PSOLA) before conversion did not hold: the conversion imposes its own prosody.
Fix (v3): one consistent text-to-speech read of the whole script (same voice, Matilda, eleven_multilingual_v2, one take per sentence with previous_text/next_text, speed 1.0-1.2 chosen per sentence to fit its original span, tempo ≤ 1.12, starts within 0.17 s of the original), then every avatar shot re-lip-synced to it. Brand call-outs now 184-224 Hz against a 199 Hz overall median; loudness within ±1.5 dB.
Rule: speech-to-speech carries the source's prosody, including any jumps between separately recorded lines; before using it, measure the source's per-phrase pitch (brand names, scores, offer lines) and if any phrase sits far from the body, use one consistent TTS read for the whole ad instead. Check every voice for per-phrase pitch and loudness spread (brand/score phrases within ~15 % of the body median) before lip-sync.
Scope: every voice swap or Spanish voice (spanish-ads step 3, checks 5 and 9).
