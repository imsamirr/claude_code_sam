"""ElevenLabs speech-to-speech: python sts.py <voice_id> <in.wav> <out.mp3> [seed]
Keeps every word and its timing of the original read (presenter_swap.md step 3). Key from env ElevenLabKey (never printed)."""
import os, sys, requests
vid, src, dst = sys.argv[1:4]; seed = sys.argv[4] if len(sys.argv) > 4 else "47"
for a in range(4):
    r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{vid}?output_format=mp3_44100_192", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      files={"audio": open(src, "rb")}, data={"model_id": "eleven_english_sts_v2", "seed": seed, "remove_background_noise": "false",
                      "voice_settings": '{"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":true}'}, timeout=600)
    if r.ok: open(dst, "wb").write(r.content); print("ok", dst, len(r.content)); break
    print("err", r.status_code, r.text[:200])
