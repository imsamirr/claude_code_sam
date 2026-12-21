"""COM556 shot list (Kyro369v2 flat-feet iteration). Each shot: (anchor, src, in-point seconds, options).
anchor = "<section>|<first words of the line the cut lands on>" (cut lands just before that word).
Sources: E = owned Europe b-roll (the Kyro369v2 travel clips), O = owned traveller/product b-roll, SU = creator Susan Ceklosky's Rome and park
b-roll (Drive New Content/2026, she wears our shoes), Y(n) = Drive "Youtube/Tiktok Content" (third-party TikToks and the library's generated
traveller clips; licences listed in the asset sheet), L* = categorized library, SITE:home = live home page (Holiday Sale headline only), STICK, END.
Options: cap="top" (caption in the upper third), fx/fy crop position 0-1, z zoom, gray, mark="x", blur=[(x,y,w,h) in output px] (Skechers logos only),
burst (allowed under 1.2 s), spd."""
import json
from pathlib import Path
A = "../sciatica_v1/assets/"
E, O, SU = A + "misc/Others/Europe B-Roll/", A + "misc/Others/", A + "susan/"
L1, L2, L3, L12, M = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric", "12_Animations", "10_Miscellaneous"))
L10 = M
TT, G = "tiktok/", "gen/pov/"   # creator TikToks of the exact rival models (sources.tsv); POV cobblestone shots generated on Kie from real product frames
_YT = json.load(open(Path(__file__).resolve().parent.parent / "build" / "ytt_list.json")) if (Path(__file__).resolve().parent.parent / "build" / "ytt_list.json").exists() else []
def Y(i): return A + "ytt/" + _YT[i]

# Brief: our shoe in frame 1 against stone, flat feet named in line 1, hook text 0-3 s in a white box at the top (parent's system).
# Scene order after frame 1 follows our 90-day travel winners (research/hooks90): real crowd / landmark, a new view every 1.5-2.5 s.
HOOKS = {   # v2 (user on v1: "The hook style is not similar to the reference. In terms of scene selection and the way the message is written").
 # H1 = Kyro369v2 hook2 shot for shot: night street with suitcases -> Sagrada Familia stairs (question box 0-5.7 s) -> creator holding our shoe ("RESULTS WERE EMBARRASSING") -> selfie on the walk.
 "H1": [("H1|We tested", E + "IMG_5322.MOV", 0.1, {}),
        ("H1|flat feet", E + "IMG_4459.MOV", 0.2, {}),
        ("H1|sightseeing,", "reference/REF_kyro369v2_h2.mp4", 5.75, dict(beat2=1)),
        ("H1|will change", E + "IMG_4350.MOV", 1.0, {})],
 "H2": [("H2|We tested", E + "IMG_5327.MOV", 0.5, {}),
        ("H2|flat feet", E + "IMG_5219.MOV", 0.3, {}),
        ("H2|and what", L10 + "Brianna_Nurse_Holding shoe 01.mov", 5.5, dict(beat2=1)),
        ("H2|how you", E + "IMG_4888.MOV", 0.5, {})],
 "H3": [("H3|We tested", E + "IMG_5321.MOV", 0.5, {}),
        ("H3|across an", E + "IMG_4128.MOV", 0.8, {}),
        ("H3|and what", L10 + "Larissa_Mom_Showing shoes on hand 03.MOV", 2.5, dict(beat2=1)),
        ("H3|how you", SU + "B-Roll - Italy 11.MOV", 0.5, {})],
}
BODY = [
 # P1: frame + Nike
 ("P1|When you're", E + "IMG_5390.MOV", 1.3, dict(cap="top", z=1.25, fy=1.0)),
 ("P1|for ten", SU + "B-Roll - Italy 2.mov", 0.5, {}),
 ("P1|most everyday", Y(23), 0.3, {}),
 ("P1|First up", G + "v_airmax.mp4", 0.15, dict(cap="top")),   # Air Max POV on cobblestones (Air window visible in the first 2 s)
 ("P1|Around $130", TT + "airmax/classickjoker_7569242121207680269.mp4", 3.0, dict(cap="top", z=1.4, fy=1.0)),   # store shot of the Air Max Excee; creator text above the crop
 ("P1|Seems like", TT + "airmax/lyssamariexo__7354472819587140907.mp4", 11.8, {}),
 ("P1|But Nike", Y(149), 0.5, {}),
 ("P1|not 400-year-old", E + "IMG_4129.MOV", 0.5, dict(cap="top", z=1.15, fy=1.0)),
 ("P1|The toe box", TT + "airmax/lyssamariexo__7354472819587140907.mp4", 8.2, dict(cap="top")),
 ("P1|Fine for", Y(93), 1.0, {}),
 ("P1|brutal for", Y(142), 2.0, {}),
 ("P1|By hour four", E + "IMG_4602.MOV", 0.3, {}),
 ("P1|feet feel", Y(22), 0.5, dict(gray=1)),
 ("P1|and you're already", Y(106), 2.0, {}),
 # P2: Hoka
 ("P2|Next, Hokas", G + "v_hoka.mp4", 0.15, dict(cap="top")),
 ("P2|Around $165", Y(165), 3.5, dict(cap="top")),
 ("P2|For the first", E + "IMG_4352.MOV", 0.3, {}),
 ("P2|that thick", Y(213), 4.0, dict(cap="top", z=1.2, fy=0.0)),
 ("P2|But here's", TT + "hoka/run.ant.run_7221069761403211010.mp4", 0.6, dict(cap="top", z=1.75, fy=1.0)),
 ("P2|All that thick", Y(165), 9.0, dict(cap="top")),
 ("P2|absorbs impact", O + "broll lighting hoka shoes.mp4", 0.0, dict(cap="top")),
 ("P2|on a flat", TT + "hoka/run.ant.run_7221069761403211010.mp4", 17.2, dict(cap="top", z=1.75, fy=1.0)),
 ("P2|On cobblestones", E + "IMG_4779.MOV", 0.5, dict(cap="top", z=1.2, fy=1.0)),
 ("P2|your foot rolls", Y(46), 3.0, {}),
 ("P2|and all that foam", Y(213), 16.0, dict(cap="top", z=1.2, fy=0.0)),
 ("P2|When your arch", Y(143), 0.5, dict(z=1.2, fy=1.0)),   # anatomy clip with its "FLAT FOOT COLLAPSE" label cropped off (text gate)
 ("P2|and all that soft", Y(165), 13.0, dict(cap="top")),
 ("P2|By hour six", Y(26), 0.1, {}),
 ("P2|and your knees", Y(24), 0.2, dict(gray=1)),
 # P3: Skechers (logos blurred: Skechers only)
 ("P3|Then Skechers", G + "v_sk.mp4", 0.15, dict(cap="top", blur_tags=1)),
 ("P3|About $70", Y(221), 0.3, dict(cap="top", blurk=[[(0, 565, 935, 180, 120), (0.25, 620, 950, 180, 120), (0.5, 650, 960, 180, 120), (0.75, 560, 960, 180, 120), (1.0, 590, 955, 180, 120), (1.25, 800, 950, 180, 120), (1.5, 790, 935, 180, 120), (1.75, 800, 930, 180, 120), (1.97, 800, 930, 180, 120)], [(0, 745, 1055, 150, 110), (0.25, 860, 1090, 150, 110), (0.5, 920, 1110, 150, 110), (0.75, 900, 1105, 150, 110), (1.0, 880, 1100, 150, 110), (1.25, 1000, 1090, 150, 110), (1.5, 1060, 1085, 150, 110), (1.97, 1060, 1085, 150, 110)], [(1.2, 520, 930, 160, 110), (1.5, 500, 930, 160, 110), (1.75, 570, 910, 160, 110), (1.97, 570, 910, 160, 110)]])),
 ("P3|Comfortable in", Y(39), 4.0, dict(cap="top", blurk=[[(0, 352, 767, 150, 90), (0.37, 342, 757, 150, 90), (0.73, 282, 782, 150, 90), (1.1, 247, 815, 150, 90), (1.47, 237, 815, 150, 90)]])),
 ("P3|but memory", G + "v_sk.mp4", 4.5, dict(cap="top", blur_tags=1)),   # v2: Skechers only in the Skechers section (was a non-Skechers shoe)
 ("P3|it packs", Y(107), 5.6, dict(cap="top", blurk=[[(0, 520, 1050, 260, 170), (0.33, 530, 1060, 260, 170), (0.66, 530, 1050, 260, 170), (0.99, 585, 905, 260, 170), (1.25, 590, 840, 240, 160), (1.63, 580, 840, 240, 160)], [(0, 572, 737, 110, 110), (0.33, 565, 765, 110, 110), (0.66, 600, 765, 110, 110), (0.99, 675, 640, 110, 110), (1.32, 730, 590, 110, 110), (1.63, 730, 590, 110, 110)]])),
 ("P3|and doesn't", E + "IMG_4797.mov", 0.3, {}),
 ("P3|By your second", E + "IMG_3959.MOV", 1.0, dict(burst=1)),
 ("P3|the foam has", O + "Broll showing non-CW shoes.MOV", 0.5, dict(cap="top")),
 ("P3|You're walking", SU + "B-Roll - Italy 5.MOV", 1.0, {}),
 ("P3|with the least", E + "IMG_4615.MOV", 0.3, {}),
 ("P3|The foam gave", O + "Broll Throw in the trash non-CW shoes.MOV", 0.3, dict(cap="top", gray=1, mark="x", burst=1)),
 ("P3|Your feet haven't", SU + "B-Roll - Italy 3.MOV", 0.5, {}),
 # P4: ComfortWear (reveal at ~45 %)
 ("P4|Then we tested", O + "Broll close up view of the purple shoes outdoor while holding it.MOV", 2.0, dict(cap="top", flash=1)),
 ("P4|and this is", SU + "B-Roll - Italy 8.MOV", 0.5, {}),
 ("P4|ComfortWear doesn't", O + "Broll on tiptoe while wearing CW shoes.mov", 1.0, dict(cap="top")),
 ("P4|or gym", Y(204), 3.5, dict(cap="top")),
 ("P4|They make", O + "Broll female traveller walking in the airport with holding the luggage.MOV", 0.2, {}),
 ("P4|have to survive", SU + "B-Roll - Italy 4.MOV", 1.0, {}),
 ("P4|Nurses, healthcare", L1 + "OSCS_Nurse_Arch Support 01.MOV", 0.5, dict(burst=1)),
 ("P4|and women with", SU + "B-Roll - Outside 1.MOV", 0.2, dict(burst=1)),
 ("P4|who want", SU + "B-Roll - Italy 6.mov", 0.5, {}),
 ("P4|the trip they've", E + "IMG_4931.MOV", 0.5, {}),
 ("P4|The sole", O + "Broll showing outsole of the shoes.MOV", 3.6, dict(cap="top")),
 ("P4|to protect", SU + "B-Roll - Italy 10.MOV", 1.0, {}),
 ("P4|but flexible", M + "Larissa_Mom_Flexing shoes 01.MOV", 0.5, dict(cap="top", burst=1)),
 ("P4|that you're not", O + "Broll step on steps and showing flexibility.MOV", 3.0, dict(cap="top")),
 ("P4|The cushioned", O + "Broll showing stride cushion.mp4", 2.0, dict(cap="top")),
 ("P4|and the rocker", O + "Broll stepping on step.MOV", 6.0, dict(cap="top")),
 ("P4|your stride", SU + "B-Roll - Walking on Tile.MOV", 0.2, dict(cap="top")),
 ("P4|so you're not", SU + "B-Roll - Outside 6.MOV", 0.0, dict(cap="top")),
 ("P4|The wide", L2 + "OSCS_Wide Toe Box 03.mov", 8.0, dict(cap="top", burst=1)),
 ("P4|and flexible stretch-knit", L3 + "OSCS_Fabric 02.MOV", 0.5, dict(cap="top")),
 ("P4|let your toes", L2 + "Larissa_Mom_Wide Toe Box 01.MOV", 6.5, dict(cap="top")),
 ("P4|instead of", L12 + "Bunion Animation.mp4", 2.0, dict(cap="top")),
 ("P4|And the arch", L1 + "OSCS_Arch Support 02.mov", 0.4, dict(cap="top")),
 ("P4|at 2", L1 + "OSCS_Arch Support 04.MOV", 0.5, dict(cap="top")),
 ("P4|It's a podiatrist-recommended", L1 + "Brianna_Arch Support_01.MOV", 1.0, dict(cap="top")),
 ("P4|anatomical arch", L1 + "Larissa_Mom_Arch Support 01.MOV", 0.5, dict(cap="top")),
 ("P4|that doesn't flatten", O + "Broll showing arch on shoe heel to toe .MOV", 5.0, dict(cap="top")),
 ("P4|It's still", E + "IMG_4365.MOV", 2.0, dict(cap_y=1470)),
 ("P4|when you're walking", E + "IMG_4083.MOV", 1.0, {}),
 # P5: payoff + offer
 ("P5|After a full", E + "IMG_3810.MOV", 1.0, {}),
 ("P5|22,000 steps", E + "IMG_4658.MOV", 0.3, {}),
 ("P5|through historic", E + "IMG_3823.MOV", 0.2, {}),
 ("P5|the difference", E + "IMG_5328.MOV", 1.7, {}),
 ("P5|Your feet didn't", SU + "B-Roll - Walking on Concrete.MOV", 0.3, dict(cap="top")),
 ("P5|Not even", SU + "B-Roll - Italy 1.mov", 1.0, {}),
 ("P5|That means", O + "Broll Unhappy face, discouraged.mov", 0.2, dict(gray=1)),
 ("P5|cutting the", E + "IMG_5416.MOV", 0.5, dict(gray=1)),
 ("P5|because your", O + "Broll female in pain massaging foot .MOV", 1.6, dict(gray=1)),
 ("P5|You're not sitting", Y(25), 0.2, dict(gray=1)),
 ("P5|watching other", E + "IMG_5283.MOV", 2.0, {}),
 ("P5|what you flew", E + "IMG_3773.MOV", 0.4, {}),
 ("P5|You're still going", SU + "B-Roll - Italy 9.MOV", 1.0, dict(burst=1)),
 ("P5|still exploring", E + "IMG_4887.MOV", 12.0, dict(burst=1)),
 ("P5|still enjoying", E + "IMG_5603.MOV", 9.0, {}),
 ("P5|Right now", "SITE:home", 0, dict(cap_y=1600)),
 ("P5|with 60%", "STICK", 0, {}),
 ("P5|They're also", O + "Broll close up view of the gray shoes outdoor while holding it .MOV", 2.0, dict(cap="top")),
 ("P5|and you get", O + "Broll female traveller doing thumbs up.MOV", 0.1, {}),
 ("P5|to test", O + "Broll female traveller putting on shoes.MOV", 6.0, {}),
 ("P5|Pack them", O + "Broll packing ortho stretch in carryon.mp4", 6.0, dict(cap="top")),
 ("P5|Put them", O + "Broll female traveller showing off shoes at the airport.MOV", 0.6, dict(burst=1)),
 ("P5|museums,", E + "IMG_3954.MOV", 2.0, dict(burst=1)),
 ("P5|and full days", Y(102), 1.0, {}),
 ("P5|If your feet", O + "Broll female showing off shoes while holding a luggage.MOV", 0.3, {}),
 ("P5|than in anything", O + "Broll close up view of the shoes while on top of a luggage__2.MOV", 0.3, dict(cap="top")),
 ("P5|send them", SU + "B-Roll - Outside 7.MOV", 0.5, {}),
 ("P5|Tap the", "END", 0, {}),
]
# Words on screen: hook text and end card from StefanBrain (chat_944a74462c1041438136589e08e3f554) and the brief's StefanBrain end-card line.
HOOK_TEXT = json.load(open(Path(__file__).resolve().parent / "hook_text.json"))
END_CARD = dict(offer="Holiday Sale: 60% Off", guarantee="30-Day Money-Back Guarantee", trust="HSA/FSA Eligible", cta="Shop Now",
                bg=O + "Broll close up view of the shoes outdoor while holding it.MOV", bg_ss=4.0)
STICKER = dict(head="HOLIDAY SALE", big="60% OFF", ribbon="FREE SHIPPING", bg=L3 + "OSCS_Fabric 01.MOV", bg_ss=1.0)
GREEN = {}
MUSIC_DB = -19.0
MUSIC_UNDER_VO = 14.6   # Kyro369v2: music stem 14.6 dB under the voice stem (Demucs, 2026-12-21)
