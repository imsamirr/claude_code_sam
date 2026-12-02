"""Download finished StefanBrain image jobs into images/<key>.jpg and register them in photos.json."""
import io, json, sys
from pathlib import Path
import requests
from PIL import Image

HERE = Path(__file__).parent
API = "https://stefanbrain.com/api/developers/v1"
H = {"Authorization": "Bearer dummy"}  # the session proxy injects the real key
JOBS = {"closet": "279ce22a-ddad-4bc7-8627-58c8c8c5a205", "pov_shift": "3d0bf2b2-d4b9-442d-b537-d99359041434",
        "breakroom": "a9894f82-0a2e-4f24-b3ab-d71db8207950", "frontdoor": "0bf5d4c6-103d-4a91-85e9-6db0f12e68bd"}
specs = json.loads((HERE / "photo_prompts.json").read_text())
pj = HERE / "photos.json"
photos = json.loads(pj.read_text()) if pj.exists() else {}
for key, job in JOBS.items():
    if len(sys.argv) > 1 and key not in sys.argv[1:]:
        continue
    d = requests.get(f"{API}/jobs/{job}", headers=H, timeout=60).json()
    if d.get("status") != "succeeded":
        print(key, d.get("status")); continue
    arts = d.get("artifacts") or d.get("data", {}).get("artifacts") or []
    img = next(a for a in arts if a["name"].endswith((".jpg", ".png", ".webp")))
    r = requests.get(img["contentUri"], headers=H, timeout=120); r.raise_for_status()
    im = Image.open(io.BytesIO(r.content)).convert("RGB"); im.thumbnail((900, 1200))
    out = HERE / "images" / f"{key}.jpg"; out.parent.mkdir(exist_ok=True)
    im.save(out, quality=82, optimize=True, progressive=True)
    photos[key] = {"src": f"images/{key}.jpg", "w": im.width, "h": im.height,
                   "label": specs[key].get("label", ""), "alt": specs[key].get("alt", "")}
    print("ok", key, im.size)
pj.write_text(json.dumps(photos, indent=1))
