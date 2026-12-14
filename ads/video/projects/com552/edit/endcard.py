"""End card offer patch (output 1080x1920) on the original's settled card (source 99.5 s on, static layout):
headline -> "HOLIDAY SALE", bar -> "60% OFF SITEWIDE", badge "45 DAYS" -> "30 DAYS", plus "HSA/FSA ELIGIBLE" under the shoe.
Lines from StefanBrain (COM552 chat, 2026-12-14). Free-shipping badge, logo, shoes and DOCTOR-RECOMMENDED stay as they are."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
FD = "/home/user/claude_code_sam/ads/video/fonts/"
S = 1.5
NAVY = (12, 22, 92)          # RGB, sampled from the card text
def _fill_rows(a, x0, y0, x1, y1):
    """repaint a rectangle with the card background, interpolated per row between its left and right edges"""
    L = a[y0:y1, x0 - 3:x0].mean(axis=1); R = a[y0:y1, x1:x1 + 3].mean(axis=1)
    w = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = (L[:, None] * (1 - w) + R[:, None] * w).astype(np.uint8)
def _fit(font, text, maxw, maxh, d):
    for s in range(200, 10, -1):
        f = ImageFont.truetype(FD + font, s); b = d.textbbox((0, 0), text, font=f)
        if b[2] - b[0] <= maxw and b[3] - b[1] <= maxh: return f
def patch_end(img):
    a = img.copy()
    _fill_rows(a, int(135 * S), int(250 * S), int(585 * S), int(400 * S))                  # headline
    _fill_rows(a, int(130 * S), int(584 * S), int(184 * S), int(615 * S))                  # "45" inside the black band
    im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    f = _fit("BebasNeue-400.ttf", "HOLIDAY SALE", 430 * S, 120 * S, d)
    d.text((360 * S, 325 * S), "HOLIDAY SALE", font=f, fill=NAVY, anchor="mm")
    d.rounded_rectangle((115 * S, 407 * S, 610 * S, 477 * S), int(8 * S), fill=(18, 27, 102))
    f = _fit("Montserrat-800.ttf", "60% OFF SITEWIDE", 450 * S, 44 * S, d)
    d.text((362 * S, 442 * S), "60% OFF SITEWIDE", font=f, fill=(255, 255, 255), anchor="mm")
    f = _fit("BebasNeue-400.ttf", "HSA/FSA ELIGIBLE", 230 * S, 34 * S, d)
    d.text((190 * S, 1066 * S), "HSA/FSA ELIGIBLE", font=f, fill=NAVY, anchor="mm")
    # "30" in the badge: heavy white, sheared like the badge's italic
    t = Image.new("L", (int(80 * S), int(44 * S)), 0); dt = ImageDraw.Draw(t)
    fo = _fit("Montserrat-900.ttf", "30", 46 * S, 26 * S, dt); dt.text((int(40 * S), int(22 * S)), "30", font=fo, fill=255, anchor="mm")
    t = t.transform(t.size, Image.AFFINE, (1, 0.2, -0.2 * t.size[1] / 2, 0, 1, 0), resample=Image.BICUBIC)
    im.paste(Image.new("RGB", t.size, (255, 255, 255)), (int(117 * S), int(577 * S)), t)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
if __name__ == "__main__":
    o = cv2.imread("work/e_100.png"); o = cv2.resize(o, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite("work/endcard_test.jpg", np.hstack([cv2.resize(o, (540, 960)), cv2.resize(patch_end(o), (540, 960))]))
