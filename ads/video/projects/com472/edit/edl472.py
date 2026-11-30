"""COM472 v2 "Evelyn can't keep up anymore" (Pixar, ICU nurse). Copy: StefanBrain (pixar3/v2/PIXAR_V2_COPY.md), first-person story (Evelyn, 53).
Scene direction: Claude (scenes472.py). 100 % generated, hospital world only, no top text, small label for the first 3 s, offer on the end card only."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl2 as X
MUSIC_DB, SUPER_MAX = -16.0, 3.0
WORDS = X.load_words(E)
HOOKS = {
 "H1": [("A code was", "h1a", 0.0, {}), ("and our charge", "h1b", 0.0, {}), ("Evelyn can't keep", "h1b", 4.6, {})],
 "H2": [("If you work", "h2", 0.0, {}), ("listen before your", "h1b", 0.0, {}), ("that you can't", "h1b", 4.4, {})],
 "H3": [("I sat in", "h3", 0.0, {}), ("typing a desk-job", "b5a", 0.3, {}), ("after my charge", "h1b", 1.0, {})],     # h3 drifts off-model after ~3 s: wide part only
}
BODY = {
 "P1": [("That comment stung", "b2a", 0.3, {}), ("For twenty-five years", "b2b", 0.0, {}), ("the first one", "b2b", 4.0, {})],
 "P2": [("I'd been silently", "b3a", 0.0, {}), ("hour-six heel pain", "b3b", 0.0, {}), ("swollen feet suffocating", "b3c", 0.0, {}), ("driving home completely", "b3d", 0.5, {})],
 "P3": [("I tried everything", "b4a", 0.0, {}), ("plush running Hokas,", "b4a", 4.0, {}), ("and double compression", "b4b", 0.0, {}), ("Nothing lasted past", "b4b", 4.0, {})],
 "P4": [("My lowest point", "b5a", 2.2, {}), ("crying while typing", "b5a", 5.0, {})],
 "P5": [("Then Dolores, sixty-four", "b6a", 0.0, {}), ("caught me.", "b6a", 4.2, {}), ("She handed me", "b6b", 0.0, {}), ("Stop buying running", "b6c", 0.0, {}),
        ("She showed me", "b6b", 4.0, {}), ("reinforced anatomical arch", "b6d", 0.0, {}), ("wide toe room,", "b6e", 0.0, {}), ("and a breathable", "b6e", 3.8, {})],
 "P6": [("I ordered a", "b7a", 0.0, {}), ("They're doctor and", "b7b", 0.0, {}), ("backed by over", "b7c", 0.0, {}), ("and carry a", "b7a", 4.4, {})],
 "P7": [("On my next", "b8a", 0.0, {}), ("By hour eight,", "b8b", 0.0, {}), ("I worked three", "b8a", 4.2, {}), ("and walked straight", "b8c", 0.3, {})],
 "P8": [("During the very", "b9a", 0.0, {}), ("My charge nurse", "b9b", 0.3, {}), ("That night, I", "b9c", 0.5, {})],
 "P9": [("If you stand", "b10a", 0.0, {}), ("Collapsing running shoes", "b10a", 3.8, {}), ("ComfortWear is running", "b8c", 4.4, {}), ("sixty percent off", "b10b", 0.0, {}),
        ("Click below to", "b10b", 3.6, {"keep": True})],
}
ON = json.load(open(E / "onscreen.json"))
LABELS = ON["labels"]                                              # StefanBrain's call-out labels (shown small, top, first 3 s only)
END_CARD = ((ON["end_card"][0].upper(),), (ON["end_card"][1].upper(),))
build_shots, sections = X.make(P, WORDS, HOOKS, BODY, LABELS, END_CARD)
if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); print(h, len(sh), "shots", "longest", max(s["_d"] for s in sh))
    print(LABELS, END_CARD)
