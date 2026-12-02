"""Generate phone-style photos for the lander with OpenAI's image model, using the studio shoe reference.

Usage: OPENAI_API_KEY=... python3 gen_photos.py photo_prompts.json [key ...]
photo_prompts.json: {"post_1": {"prompt": "...", "ref": "black_purple" | null, "size": "1024x1280", "label": "...", "alt": "..."}}
Writes images/<key>.jpg and merges the entry into photos.json.
"""
import base64
import io
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from PIL import Image

HERE = Path(__file__).parent
REF_DIR = HERE.parents[1] / "ads/brands/comfortwear/reference"
SHOE_RULE = ("The sneaker in the photo MUST be exactly the shoe in the attached reference image, unchanged: same colors, "
             "stretch-knit sock-style upper with pull tab, grid-of-small-squares pattern on the side panel, elastic bungee "
             "laces with a round toggle, chunky rocker midsole with a wavy side profile, lug outsole. Women's shoe worn by a woman. ")
STYLE = ("Candid amateur smartphone photo posted on a Reddit thread: natural indoor lighting, slight grain, ordinary framing, "
         "not a professional ad, no text, no watermarks, no logos of other brands, no readable signage. ")


def gen(key, spec, api_key):
    prompt = STYLE + (SHOE_RULE if spec.get("ref") else "") + spec["prompt"]
    size = spec.get("size", "1024x1280")
    if spec.get("ref"):
        ref = (REF_DIR / f"shoe_{spec['ref']}.png").read_bytes()
        r = requests.post("https://api.openai.com/v1/images/edits", headers={"Authorization": f"Bearer {api_key}"},
                          files=[("image[]", ("ref.png", ref, "image/png"))],
                          data={"model": os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-2"), "prompt": prompt,
                                "size": size, "quality": "high", "n": 1}, timeout=600)
    else:
        r = requests.post("https://api.openai.com/v1/images/generations", headers={"Authorization": f"Bearer {api_key}"},
                          json={"model": os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-2"), "prompt": prompt,
                                "size": size, "quality": "high", "n": 1}, timeout=600)
    r.raise_for_status()
    img = Image.open(io.BytesIO(base64.b64decode(r.json()["data"][0]["b64_json"]))).convert("RGB")
    img.thumbnail((900, 1200))
    out = HERE / "images" / f"{key}.jpg"
    out.parent.mkdir(exist_ok=True)
    img.save(out, quality=82, optimize=True, progressive=True)
    return key, {"src": f"images/{key}.jpg", "w": img.width, "h": img.height,
                 "label": spec.get("label", ""), "alt": spec.get("alt", "")}


def main():
    specs = json.loads(Path(sys.argv[1]).read_text())
    keys = sys.argv[2:] or list(specs)
    api_key = os.environ["OPENAI_API_KEY"]
    pj = HERE / "photos.json"
    photos = json.loads(pj.read_text()) if pj.exists() else {}
    with ThreadPoolExecutor(4) as ex:
        for fut in [ex.submit(gen, k, specs[k], api_key) for k in keys]:
            try:
                k, entry = fut.result()
                photos[k] = entry
                print("ok", k)
            except Exception as e:  # keep the other photos
                print("FAILED", e)
    pj.write_text(json.dumps(photos, indent=1))


if __name__ == "__main__":
    main()
