"""Writes the skill's study and mapping files from the measurements (spanish-ads steps 1 and 2):
    python docs.py <k>  -> <k>/reference/ORIGINAL_breakdown.md, <k>/edit/rows.md"""
import json, sys, subprocess
k = sys.argv[1]; FPS = 30
INFO = {
 "com454_ho3": dict(title="COM454_HO3 (fix discount)", voice="female podiatrist character ('Dr. Sarah Adams'), warm and conversational, on camera 0-24 s (talking head over a website screenshot in the hook, then seated with the shoe); voiceover over b-roll after that",
     onscreen="0-16 s: presenter cut out over a ComfortWear product-page screenshot (lip movement in English); 16-24 s: presenter seated on camera (English lip movement); 24 s on: b-roll, no lips except short UGC clips",
     text="hook captions: white Montserrat Medium on translucent dark labels, lower left (0-16 s); title box 'BEST HSA/FSA HACK FOR NURSES' white heavy caps on black, mid frame (0-16 s); website bar 'HSA/FSA ELIGIBLE | END-OF-YEAR SALE UP TO 40% OFF' (stale 40%); body captions: black Montserrat ExtraBold on white rounded labels, 1-2 lines, centred, position moves per shot; lower third 'Dr. Adams, DPM / PODIATRIST PHYSICIAN' types on at 16.5 s; '60% OFF' sticker 59 s; 'FREE SHIPPING' red burst 62.7 s; Christmas Sale end card from 77 s",
     bar="Edited like a native social ad: hard cuts every 1-2 s on the beat of the words, literal b-roll for each phrase (toe box -> toes spreading, slip resistant -> wet floor), product shown in hand and on foot, captions on every word group. Must keep: the same shot order and cut points; the caption rhythm (a new label every 2-5 words); the offer graphics and end card in the same design."),
 "seniors": dict(title="2026's Favorite Shoes For Seniors", voice="male doctor character in a white coat (AI presenter), mature, energetic, ~200 wpm; on camera for the hook and sections between b-roll, small picture-in-picture over some b-roll",
     onscreen="presenter speaks on camera 0-14 s, 54-58 s, 63-66 s, 89-98 s (PIP), 118-131 s: English lip movement throughout (no lip-sync asked)",
     text="TikTok-style comment-reply bubble 0-6 s; body captions black Montserrat ExtraBold on white labels, 1-2 lines, centred, positions vary; top banner 'HOLIDAY SALE: 60% OFF SITE-WIDE / THE PERFECT GIFT FOR SORE FEET' 14.8-27.6 s; '60% OFF' sticker 127 s; gold 30-day money-back seal 130 s; red arrows (no text) 128-138 s; Christmas Sale end card from 139 s",
     bar="Reply-to-comment format: the question is the hook, the doctor answers with three non-negotiables, then pain b-roll (3D swelling feet), persona b-roll (teacher, grocery, kitchen) and the offer. Must keep: comment bubble hook; every b-roll shot in order with its cut; offer stickers and end card in the same design."),
 "traveling": dict(title="2026's Favorite Shoes For Traveling", voice="male doctor character (white coat) in a picture-in-picture at the bottom centre for the whole ad, confident, ~185 wpm",
     onscreen="presenter PIP speaks for the whole ad (English lip movement throughout, no lip-sync asked)",
     text="captions: white TikTok-Sans-style bold with a thin dark outline, no box, 1-2 lines, centred at ~75 % height (over the PIP); '60% OFF' sticker + 'FREE SHIPPING*' corner ribbon 150.6-153.2 s; 'BLACK FRIDAY / sale is here / 60% OFF + 2 FREE GIFTS / 45 DAYS / FREE SHIPPING' end card from 162.9 s (stale offer)",
     bar="Test-format travel ad: European street b-roll for every place named, competitor shoes shown when named, 3D anatomy for impact, a steady PIP narrator. Must keep: every shot and cut; the PIP; the caption style (outline text, no box); the end card in the same design with the current offer."),
}[k]
cuts = json.load(open(f"{k}/build/cuts.json")); els = json.load(open(f"{k}/build/elements.json"))
sents = json.load(open(f"{k}/build/sentences.json")); es = json.load(open(f"{k}/build/es.json"))
vo = json.load(open(f"{k}/build/vo/vo.json"))
dur = cuts["n_frames"] / FPS; C = [0] + cuts["cuts"] + [cuts["n_frames"]]
shots = [(a / FPS, b / FPS) for a, b in zip(C, C[1:])]
L = [f"# {INFO['title']}: study of the original (spanish-ads step 1)\n",
     f"Source: Drive file in the SPANISH3 folder, 720x1280, 30 fps, {dur:.1f} s. Measured with cuts.py (frame-difference peaks), transcribe_ref.py (faster-whisper small.en, word times), ocr_ref.py + elements.py (every caption, frame-exact), and the contact sheets in build/sheets (whole ad at 1 frame / 2 s, hook at 2 fps).\n",
     "## Quality bar\n", INFO["bar"] + "\n",
     "## Voice\n", INFO["voice"] + f". {len(sents)} sentences, {sum(s['n'] for s in sents)} words, {60 * sum(s['n'] for s in sents) / max(1, sents[-1]['e'] - sents[0]['s']):.0f} wpm overall.\n",
     "## Who speaks on camera\n", INFO["onscreen"] + "\n",
     "## Text on screen\n", INFO["text"] + f". {len(els)} caption elements catalogued (build/elements.json: words, lines, box, first and last frame).\n",
     "## Music\n", "Music and effects bed under the voice for the whole ad; separated from the voice with Demucs htdemucs (build/stems/no_vocals.wav) and kept as it is.\n",
     f"## Shot list ({len(shots)} shots; Spanish version keeps every one)\n", "| # | in | out | length |", "|---|---|---|---|"]
L += [f"| {i + 1} | {a:.2f} | {b:.2f} | {b - a:.2f} |" for i, (a, b) in enumerate(shots)]
open(f"{k}/reference/ORIGINAL_breakdown.md", "w").write("\n".join(L) + "\n")
R = [f"# {INFO['title']}: English -> Spanish rows (spanish-ads step 2)\n",
     "Spanish by StefanBrain (chat_26157498c0e049deb171e789426990d2); 'first draft' shows the line before it was shortened to fit the picture. Words/s = Spanish words over the English span.\n",
     "| id | span (s) | English | Spanish (voiced and captioned) | words/s | captions in the span |", "|---|---|---|---|---|---|"]
for s in sents:
    t = es["lines"][s["id"]]; first = es.get("lines_run1", {}).get(s["id"], t)
    E = [e for e in els if e.get("sent") == s["id"]]
    span = s["e"] - s["s"]
    R.append(f"| {s['id']} | {s['s']:.1f}-{s['e']:.1f} | {s['en']} | {t}" + (f" (first draft: {first})" if first != t else "") +
             f" | {len(t.split()) / max(span, 0.3):.1f} | {len(E)}: " + " / ".join(e["text"].replace("|", "/") for e in E) + " |")
open(f"{k}/edit/rows.md", "w").write("\n".join(R) + "\n")
print(k, "docs written")
