"""ElevenLabs v3 per line -> gen/vo/<id>.mp3 (+ .wav 48k). Voices per character. Skips existing."""
import json, os, requests, subprocess, sys
V = {"Sarah": "XrExE9yKIg1WjnnlVkGX",   # Matilda: mature warm (used for 48-58 nurse on earlier builds)
     "Maya": "56AoDkrOh6qfVPDXZ7Pt",    # Cassidy: crisp, direct, clear (deadpan lead)
     "Denise": "g6xIsTj2HwM6VR4iXFCw",  # Jessica Anne Bogart: chatty, friendly, lowest pitch of the candidates
     "Lisa": "lcMyyd2HUfFzxdCaC4Ta"}    # Lucy: fresh, casual
SAY = {"comfortorthowear.com": "comfort ortho wear dot com", "ComfortWear": "Comfort Wear"}  # pronunciation only, same words
L = json.load(open("edit/lines.json")); only = set(sys.argv[1:]); chars = 0
for l in L:
    if only and l["id"] not in only: continue
    out = f"gen/vo/{l['id']}.mp3"
    if os.path.exists(out) and not only: continue
    t = l["text"]
    for a, b in SAY.items(): t = t.replace(a, b)
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{V[l['who']]}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": t, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    r.raise_for_status(); open(out, "wb").write(r.content); chars += len(t)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", out, "-ar", "48000", "-ac", "1", out[:-4] + ".wav"])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    print(l["id"], l["who"], f"{d:.2f}s")
print("chars", chars)
