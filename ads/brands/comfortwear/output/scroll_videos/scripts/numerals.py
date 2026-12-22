"""Samir's rule (2026-12-22): prices, discounts and the guarantee show as numerals on screen ($165, 60%, 30-day),
not spelled out. Mechanical conversion of the spoken forms StefanBrain used in older scroll scripts."""
import re
PAIRS = [
    ("one hundred sixty to two hundred dollars", "$160 to $200"),
    ("one hundred sixty-five dollar", "$165"), ("one hundred sixty-five dollars", "$165"),
    ("one hundred forty dollar", "$140"), ("one hundred forty dollars", "$140"),
    ("one hundred eighty dollars", "$180"), ("one hundred eighty dollar", "$180"),
    ("three hundred dollar", "$300"), ("three hundred dollars", "$300"),
    ("ninety dollar", "$90"), ("ninety dollars", "$90"),
    ("fifty-nine ninety-five", "$59.95"),
    ("five hundred thousand", "500,000"),
    ("sixty percent", "60%"), ("forty percent", "40%"),
    ("two free gifts when you buy two pairs", "2 free gifts when you buy 2 pairs"),
    ("two free gifts", "2 free gifts"),
    ("thirty-day", "30-day"), ("within thirty days", "within 30 days"),
    ("December thirty-first", "December 31st"),
    ("January first through fifteenth", "January 1st through 15th"), ("January fifteenth", "January 15th"),
]
def convert(t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])):
        t = re.sub(re.escape(a), b, t)
        t = re.sub(re.escape(a[0].upper() + a[1:]), b, t)
    return t
