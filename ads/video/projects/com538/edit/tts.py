"""ElevenLabs eleven_v3, one call per speaker turn (a turn is never spliced).  python edit/tts.py <voice_id> <stability> <sec> <out.mp3>"""
import json, os, sys, requests
S = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
def say(t):
    return (t.replace("ComfortWear's", "Comfort Wear's").replace("ComfortWear", "Comfort Wear").replace("60%", "sixty percent").replace("30-day", "thirty-day")
             .replace("HSA and FSA", "H S A and F S A").replace("Hokas", "Hoh-kahs").replace("Dr. Paul", "Doctor Paul"))
def tts(voice, stab, sec, out):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": say(S[sec]), "model_id": "eleven_v3", "voice_settings": {"stability": float(stab), "similarity_boost": 0.8, "speed": 1.0}}, timeout=600)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)
if __name__ == "__main__": tts(*sys.argv[1:5])
