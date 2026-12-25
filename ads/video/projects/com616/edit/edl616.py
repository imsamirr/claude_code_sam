"""COM616 shot list (Kyro369v2 iteration: 4-shoe ranking by a keyed podiatrist, Comfortwear by ~0:45).
Each shot: (anchor, src, in-point seconds, options). anchor = "<section>|<first words the cut lands on>".
No shot of the parent ad is used (brief: "replace 100% of the original Kyro369v2 clips"): Europe clips are the ones the parent did not use
(build/cat_europe.jpg, checked against reference/sheets). Rival sections show that rival's own model with its logo; only Skechers logos are blurred.
Options: fx/fy crop position 0-1, z zoom, gray, flash, blurk (tracked Skechers logo boxes in output px), blur_tags, burst, beat2 (second hook text hit starts here)."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = "../sciatica_v1/assets/"
E, O, SU, YT, INS = A + "misc/Others/Europe B-Roll/", A + "misc/Others/", A + "susan/", A + "ytt/", A + "insoles/"
L1, L2, L3, M, PF, NU = (A + d + "/" for d in ("lib/01_Cushion and Arch Support", "lib/02_Wide Toe Box", "lib/03_Adaptive Stretch Fabric", "lib/10_Miscellaneous", "misc/Plantar Fasciitis", "misc/Nurses"))
TT, G = "tiktok/", "gen/pov/"
def _c556():
    """the tracked Skechers logo boxes measured for COM556 (same clips, same in-points, same framing)"""
    src = (HERE.parent.parent / "com556" / "edit" / "edl556.py").read_text().replace('def Y(i): return A + "ytt/" + _YT[i]', 'def Y(i): return "Y%d" % i')
    ns = {"__file__": str(HERE.parent.parent / "com556" / "edit" / "edl556.py")}; exec(src, ns)
    return {a: o for a, _, _, o in ns["BODY"]}
_B = _c556()
def _ext(tracks, add):
    """longer shots than COM556's: more keyframes (t, cx, cy, w, h) read off build/logo_grid_<n>.jpg, per track index"""
    out = [list(t) for t in tracks]
    for i, keys in add.items(): out[i] = out[i] + list(keys)
    return out
NONCW = O + "Broll showing non-CW shoes.MOV"
HOOKS = {
 # reference pattern (Kyro369v2 hook2): street crowd at night -> landmark stairs -> a shoe held up; here the third beat is worn rival sneakers (our shoe stays hidden until the reveal).
 "H1": [("H1|If you're", E + "IMG_5327.MOV", 0.5, {}),
        ("H1|in Europe,", SU + "B-Roll - Italy 5.MOV", 1.0, {}),
        ("H1|four popular", NONCW, 0.5, dict(beat2=1))],
 "H2": [("H2|Women spend", E + "IMG_3823.MOV", 0.3, {}),
        ("H2|on sneakers", YT + "hf_20261004_055036_cf72207b-b3d2-4890-9015-e7fea55c1f88.mp4", 0.2, {}),
        ("H2|I ranked", E + "IMG_5283.MOV", 1.0, dict(beat2=1)),
        ("H2|and only", NONCW, 1.5, {})],
 "H3": [("H3|Sightseeing means", E + "IMG_5283.MOV", 1.0, {}),
        ("H3|on stone,", E + "IMG_4128.MOV", 0.8, dict(burst=1)),
        ("H3|stairs,", E + "IMG_4932.MOV", 0.5, dict(burst=1)),
        ("H3|and museum", E + "IMG_5219.MOV", 0.5, {}),
        ("H3|Here's how", NONCW, 0.5, dict(beat2=1))],
}
BODY = [
 # P1 Hoka (4th, 3/10)
 ("P1|Fourth place:", YT + "snaptik_7626962630917229845_v3.mp4", 3.5, {}),
 ("P1|Around $165,", YT + "snaptik_7678836700084210975_v3.mp4", 4.0, dict(z=1.2, fy=0.0)),
 ("P1|with thick", TT + "hoka/run.ant.run_7221069761403211010.mp4", 0.6, dict(z=1.75, fy=1.0)),
 ("P1|On cobblestones,", G + "v_hoka.mp4", 0.15, {}),
 ("P1|leaving your", YT + "hf_20261004_060355_087cf813-ed13-4e70-8819-0945f9aee0ce.mp4", 0.2, dict(gray=1)),
 # P2 Nike Air Max (3rd, 4/10)
 ("P2|Third place:", TT + "airmax/classickjoker_7569242121207680269.mp4", 3.0, dict(z=1.4, fy=1.0)),
 ("P2|four out", TT + "airmax/lyssamariexo__7354472819587140907.mp4", 11.8, {}),
 ("P2|Around $130,", G + "v_airmax.mp4", 0.15, {}),
 ("P2|their narrow", TT + "airmax/lyssamariexo__7354472819587140907.mp4", 8.2, dict(repeat_ok="same creator clip, another moment (toe box)")),
 ("P2|Once feet", YT + "snaptik_7601578512855715094_v3 (1).mp4", 0.5, dict(z=1.2, fy=1.0)),
 ("P2|feel crushed", YT + "generated_video.mp4", 0.2, dict(gray=1)),
 # P3 Skechers Memory Foam (2nd, 5/10): logos blurred (Skechers only)
 ("P3|Second place:", YT + "snaptik_7685099374661078286_v3 (1).mp4", 0.3, dict(blurk=_ext(_B["P3|About $70"]["blurk"], {0: [(2.5, 580, 982, 220, 140), (3.0, 580, 985, 220, 140)]}))),
 ("P3|five out", YT + "snaptik_7530193914104515862_v3.mp4", 5.6, dict(blurk=_B["P3|it packs"]["blurk"])),
 ("P3|About $70,", YT + "sketchers.mp4", 4.0, dict(blurk=_ext(_B["P3|Comfortable in"]["blurk"], {0: [(2.0, 287, 732, 170, 120), (2.5, 294, 797, 170, 120), (3.0, 294, 800, 170, 120)]}))),
 ("P3|but memory", INS + "BROKEN INSOLES_2.mov", 0.5, {}),
 ("P3|leaving almost", INS + "BROKEN INSOLES_5.mov", 0.3, {}),
 ("P3|arch support", YT + "snaptik_7529058644164381974_v3.mp4", 2.0, {}),
 # P4 Comfortwear (1st, 10/10): real product footage only
 ("P4|First place:", O + "Broll close up view of the shoes outdoor while holding it.MOV", 4.0, dict(flash=1)),
 ("P4|Comfortwear doesn't", O + "Broll on tiptoe while wearing CW shoes.mov", 1.0, {}),
 ("P4|They build", NU + "Broll nurse in CW shoes doing tiptoe, hop, walk in place .MOV", 6.0, {}),
 ("P4|and travelers", SU + "B-Roll - Italy 8.MOV", 0.5, {}),
 ("P4|The sole", SU + "B-Roll - Italy 10.MOV", 1.0, {}),
 ("P4|and the slip-resistant", O + "Broll showing outsole of the shoes.MOV", 3.6, {}),
 ("P4|grips slick", SU + "B-Roll - Walking on Tile.MOV", 0.2, {}),
 ("P4|Inside, an", PF + "scene revise 4 (1).mp4", 0.3, {}),
 ("P4|and cushioned", PF + "Broll Anim 1 render revise 5.mp4", 8.0, {}),
 ("P4|hold your", L1 + "OSCS_Arch Support 04.MOV", 0.5, {}),
 ("P4|And the wide", L2 + "OSCS_Wide Toe Box 03.mov", 8.0, dict(burst=1)),
 ("P4|with a stretch-knit", L3 + "Brianna_Nurse_Showing fabric 01.mov", 4.0, dict(burst=1)),
 ("P4|and elastic", NU + "Broll pulling the lace of the shoes.MOV", 0.5, dict(burst=1)),
 ("P4|lets your", L2 + "Larissa_Mom_Wide Toe Box 01.MOV", 6.5, {}),
 ("P4|Across 20,000", SU + "B-Roll - Italy 2.mov", 0.5, {}),
 ("P4|your feet stay", SU + "B-Roll - Walking on Concrete.MOV", 0.3, {}),
 ("P4|so you're still", SU + "B-Roll - Italy 12.MOV", 1.0, {}),
 ("P4|instead of", YT + "hf_20261004_064037_d5a8f844-0b5e-4713-a65e-dbeb9a24558d.mp4", 0.2, dict(gray=1)),
 ("P4|watching everyone", E + "IMG_5077.MOV", 1.0, {}),
 ("P4|what you flew", SU + "B-Roll - Italy 7.MOV", 1.0, {}),
 # P5 offer + CTA
 ("P5|Over 500,000", O + "Broll female traveller showing off shoes at the airport.MOV", 0.6, {}),
 ("P5|Right now,", O + "Broll close up view of the gray shoes outdoor while holding it .MOV", 2.0, {}),
 ("P5|under $60", O + "Broll packing ortho stretch in carryon.mp4", 6.0, {}),
 ("P5|and you get", O + "Broll female traveller putting on shoes.MOV", 6.0, {}),
 ("P5|Test them", SU + "B-Roll - Outside 5.MOV", 0.0, {}),
 ("P5|If they", O + "Broll showing top view of 2pairs of CW shoes.MOV", 0.5, {}),
 ("P5|send them", M + "Larissa_Mom_Showing shoes on hand 03.MOV", 2.5, {}),
 ("P5|Tap below", "END", 0, {}),
]
# Words on screen: all StefanBrain's (chat_7ea40d4857ff4cbb8283b699ba73ac8f, sb/com616_script_v2.md).
TEXT = json.load(open(HERE / "hook_text.json"))
END_CARD = dict(rows=TEXT["end_rows"], bg=O + "Broll close up view of the purple shoes outdoor while holding it.MOV", bg_ss=2.0)
# display-only fixes (the voice is unchanged): product wording per brand.md section 10, and digits on screen (house_style Captions)
CAPTION_FIX = [(r"\barch-support insole\b", "arch\u00a0support insole"),
               (r"\bthree out of ten\b", "3 out of 10"), (r"\bfour out of ten\b", "4 out of 10"), (r"\bfive out of ten\b", "5 out of 10"), (r"\bten out of ten\b", "10 out of 10"),
               (r"\bhour seven\b", "hour 7"), (r"\bhour five\b", "hour 5"), (r"\bhour nine\b", "hour 9"), (r"\bpast two in\b", "past 2 in"), (r"\beight to ten hours\b", "8 to 10 hours"),
               (r"\brank four popular\b", "rank 4 popular"), (r"\branked four popular\b", "ranked 4 popular"), (r"\bhow four popular\b", "how 4 popular")]
DOC = dict(scale=0.72, x=-6, chin_y=1330, chin_src=440)    # keyed doctor, bottom-left: face centre ~63 % of the height, head and shoulders inside 4:5 (house_style keyed-expert gate)
CAP_Y = 1500                                              # ONE caption position for the whole ad: on his chest, block ends by y 1620
MUSIC_UNDER_VO = 14.6                                     # Kyro369v2: bed 14.6 dB under the voice (Demucs, COM556 study)

# Caption chunks: StefanBrain's words in order, only the breaks are set here (no chunk splits a product or rival name or ends on a dangling word).
CAPS = {
 "H1": "If you're packing | for 20,000 steps a day | in Europe, | here's how I rank | four popular travel shoes.",
 "H2": "Women spend up to $165 | on sneakers | before a trip. | I ranked | four popular pairs, | and only one holds up.",
 "H3": "Sightseeing means | eight to ten hours | on stone, stairs, | and museum lines. | Here's how | four popular travel shoes rank.",
 "P1": "Fourth place: Hoka, | three out of ten. | Around $165, | with thick foam | built for flat roads. | On cobblestones, | your foot rolls sideways, | leaving your knees aching | by hour seven.",
 "P2": "Third place: | Nike Air Max, | four out of ten. | Around $130, | their narrow toe box | suits running tracks. | Once feet swell, | your toes feel crushed | by hour five.",
 "P3": "Second place: | Skechers Memory Foam, | five out of ten. | About $70, | soft at first, | but memory foam compresses | over long walks, | leaving almost zero | arch support | by afternoon.",
 "P4": "First place: Comfortwear, | ten out of ten. | Comfortwear doesn't build | shoes for athletes. | They build them for nurses | on 12-hour shifts | and travelers | walking all day. | The sole protects | against cobblestones | without feeling clunky, | and the slip-resistant | lug outsole | grips slick stone. | Inside, | an arch-support insole | and cushioned heel cup | hold your arch steady | past two in the afternoon. | And the wide toe box | with a stretch-knit upper | and elastic no-tie laces | lets your toes spread | as feet swell. | Across 20,000 steps, | your feet stay supported, | so you're still going | at hour nine | instead of sitting on a bench | watching everyone else see | what you flew there to see.",
 "P5": "Over 500,000 customers | trust Comfortwear. | Right now, | they're up to 40% off, | under $60 | with free shipping, | and you get 30 days | to try them. | Test them on long walks | before your trip. | If they don't hold up better | than anything you've packed, | send them back | for a full refund. | Tap below | and grab your pair.",
}
