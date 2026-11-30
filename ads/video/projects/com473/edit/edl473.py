"""COM473 v2 "You can wait on the bench like last time" (Pixar, plus-size mom at the park). Copy: StefanBrain (pixar3/v2/PIXAR_V2_COPY.md), first-person story (Clara, 49).
Scene direction: Claude (scenes473.py). 100 % generated, generic theme park (no castle, ears or characters), no top text, small label for the first 3 s, offer on the end card only."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl2 as X
MUSIC_DB, SUPER_MAX = -16.0, 3.0
WORDS = X.load_words(E)
# crops on b8b / b6b remove garbled lettering on the generated park-gate signs
HOOKS = {
 "H1": [("Outside the ride", "h1a", 0.0, {}), ("my ten-year-old daughter", "h1b", 0.0, {}), ("You can wait", "h1b", 4.4, {})],
 "H2": [("If you've got", "h2", 0.0, {}), ("listen before your", "h1a", 2.0, {}), ("can wait on", "h1b", 1.5, {})],
 "H3": [("Back at the", "h3", 0.0, {}), ("with zero pictures", "h3", 4.0, {}), ("after Mia said", "h1b", 1.5, {})],
}
BODY = {
 "P1": [("Mia was trying", "b2a", 0.3, {}), ("I'd spent eleven", "b2b", 0.0, {}), ("saving every spare", "b2b", 4.2, {})],
 "P2": [("But by noon", "b3a", 0.0, {}), ("miles of baking", "b3b", 0.0, {}), ("My marshmallow sneakers", "b3b", 3.8, {}), ("my heels felt", "b3c", 0.0, {}), ("and my swollen", "b3d", 0.0, {})],
 "P3": [("Everyone always told", "b4a", 0.0, {}), ("So I bought", "b4b", 0.0, {}), ("convinced more pillow", "b4b", 4.2, {})],
 "P4": [("That night at", "b5a", 0.0, {}), ("while soaking my", "b5a", 4.2, {}), ("I wasn't in", "b5b", 0.3, {}), ("I'd spent half", "b5c", 0.3, {})],
 "P5": [("The next morning", "b6a", 0.0, {}), ("who's also plus-size", "b6b", 0.0, {"crop": (0.1, 0.2, 0.8, 0.8)}), ("She laughed:", "b6a", 4.0, {}), ("Cloud shoes were", "b6c", 0.3, {}),
        ("She showed me", "b6b", 4.0, {"crop": (0.1, 0.2, 0.8, 0.8)}), ("firm arch support", "b6d", 0.0, {}), ("a wide toe", "b6e", 0.0, {}), ("that gently relaxes", "b6e", 3.8, {})],
 "P6": [("I ordered a", "b7a", 0.0, {}), ("They're podiatrist and", "b7b", 0.0, {}), ("trusted by over", "b7c", 0.0, {}), ("with a thirty-day", "b7a", 4.4, {})],
 "P7": [("Neighborhood test walks", "b8a", 0.0, {}), ("When we returned", "b8b", 0.0, {"crop": (0.125, 0.25, 0.75, 0.75)}), ("straight through the", "b8c", 0.3, {})],
 "P8": [("Back at the", "b9a", 0.0, {}), ("you're in all", "b9b", 0.3, {})],
 "P9": [("It took me", "b10a", 0.0, {}), ("Putting all my", "b10a", 3.8, {}), ("If you've got", "b8b", 4.4, {"crop": (0.125, 0.25, 0.75, 0.75)}), ("ComfortWear is running", "b10b", 0.0, {}),
        ("sixty percent off", "b10b", 4.0, {}), ("backed by a", "b8a", 4.6, {}), ("Tap below to", "b10c", 1.0, {"keep": True})],
}
ON = json.load(open(E / "onscreen.json"))
LABELS = ON["labels"]                                              # StefanBrain's call-out labels (shown small, top, first 3 s only)
END_CARD = ((ON["end_card"][0].upper(),), (ON["end_card"][1].upper(),))
build_shots, sections = X.make(P, WORDS, HOOKS, BODY, LABELS, END_CARD)
if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); print(h, len(sh), "shots", "longest", max(s["_d"] for s in sh))
    print(LABELS, END_CARD)
