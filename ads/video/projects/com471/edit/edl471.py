"""COM471 v2 "Maybe wait at the hotel tomorrow" (Pixar, Europe). Copy: StefanBrain (pixar3/v2/PIXAR_V2_COPY.md), first-person story (Margaret, 61).
Scene direction: Claude (scenes471.py). 100 % generated footage, one new literal scene every ~3-4 s, no top text, small label for the first 3 s, offer on the end card only.
Each tuple: (first VO words of the shot, clip id in gen2/, in-point in the 8 s clip, extra)."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl2 as X
MUSIC_DB, SUPER_MAX = -16.0, 3.0
WORDS = X.load_words(E)
HOOKS = {
 "H1": [("Outside the Colosseum,", "h1a", 0.0, {}), ("said kindly,", "h1b", 0.2, {}), ("honey. I'll send", "h1b", 4.6, {})],
 "H2": [("If you're over", "h2", 0.0, {}), ("listen before your", "h1a", 1.5, {}), ("wait at the", "h1b", 1.0, {})],
 "H3": [("I spent night", "h3", 0.0, {}), ("scrolling photos David", "h3", 4.0, {}), ("after telling me", "h1b", 2.0, {})],
}
BODY = {
 "P1": [("Hearing David say", "b2a", 0.3, {}), ("I'd spent five", "b2b", 0.0, {}), ("dreaming of walking", "b2b", 4.3, {})],
 "P2": [("Every travel blog", "b3a", 0.0, {}), ("so I packed", "b3a", 3.4, {}), ("convinced they'd protect", "b3a", 6.0, {})],
 "P3": [("But ancient cobblestones", "b4a", 0.0, {}), ("By noon, that", "b4a", 4.0, {}), ("Every stone drove", "b4b", 0.0, {}), ("leaving my arches", "b4c", 0.5, {})],
 "P4": [("That night, alone", "b5a", 0.0, {}), ("I scrolled through", "b5b", 0.0, {}), ("I felt like", "b5b", 4.6, {})],
 "P5": [("On our last", "b6a", 0.0, {}), ("how she easily", "b6a", 4.0, {}), ("She pointed at", "b6b", 0.3, {}), ("and showed me", "b6c", 0.0, {}),
        ("firm anatomical arch", "b6d", 0.0, {}), ("roomy toe space,", "b6e", 0.0, {}), ("and a soft", "b6e", 3.6, {})],
 "P6": [("The second we", "b7a", 0.0, {}), ("Seeing they were", "b7b", 0.0, {}), ("trusted by over", "b7c", 0.0, {}), ("with a thirty-day", "b7a", 4.4, {})],
 "P7": [("Daily neighborhood walks", "b8a", 0.0, {}), ("Four months later,", "b8b", 0.0, {}), ("Cobblestones again, walking", "b8c", 0.0, {}), ("every single day", "b8b", 4.2, {})],
 "P8": [("By day five,", "b9a", 0.0, {}), ("if we could", "b9a", 4.0, {}), ("Best of all,", "b9b", 0.0, {}), ("smiling in every", "b9b", 4.6, {})],
 "P9": [("If Europe's on", "b10a", 0.0, {}), ("It's not your", "b10a", 4.2, {}), ("ComfortWear is running", "b10b", 0.0, {}), ("sixty percent off", "b10b", 4.0, {}),
        ("backed by a", "b8a", 4.6, {}), ("Tap below to", "b10c", 1.0, {"keep": True})],
}
ON = json.load(open(E / "onscreen.json"))
LABELS = ON["labels"]                                              # StefanBrain's call-out labels (shown small, top, first 3 s only)
END_CARD = ((ON["end_card"][0].upper(),), (ON["end_card"][1].upper(),))
build_shots, sections = X.make(P, WORDS, HOOKS, BODY, LABELS, END_CARD)
if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); print(h, len(sh), "shots", "longest", max(s["_d"] for s in sh))
    print(LABELS, END_CARD)
