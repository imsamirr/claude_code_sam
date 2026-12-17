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
_YT = json.load(open(Path(__file__).resolve().parent.parent / "build" / "ytt_list.json")) if (Path(__file__).resolve().parent.parent / "build" / "ytt_list.json").exists() else []
def Y(i): return A + "ytt/" + _YT[i]

# Brief: our shoe in frame 1 against stone, flat feet named in line 1, hook text 0-3 s in a white box at the top (parent's system).
# Scene order after frame 1 follows our 90-day travel winners (research/hooks90): real crowd / landmark, a new view every 1.5-2.5 s.
HOOKS = {
 "H1": [("H1|We tested", SU + "B-Roll - Outside 4.MOV", 0.4, dict(z=1.12, fy=1.0)),
        ("H1|for women", E + "IMG_4350.MOV", 1.0, {}),
        ("H1|to see", E + "IMG_5322.MOV", 0.1, {}),
        ("H1|a full day", E + "IMG_5077.MOV", 2.2, {})],
 "H2": [("H2|If you", SU + "B-Roll - Outside 5.MOV", 1.6, dict(z=1.1, fy=1.0)),
        ("H2|and you're packing", O + "Broll packing ortho stretch in carryon.mp4", 1.0, dict(cap="top")),
        ("H2|don't buy", O + "Broll showing non-CW shoes.mov", 1.0, {}),
        ("H2|until you", E + "IMG_4459.MOV", 0.2, {})],
 "H3": [("H3|We took", SU + "B-Roll - Outside 2.MOV", 0.0, dict(z=1.1, fy=1.0)),
        ("H3|to Europe", E + "IMG_5321.MOV", 0.5, {}),
        ("H3|keeps women", E + "IMG_4128.MOV", 0.8, {}),
        ("H3|after ten", Y(115), 0.0, dict(cap="top"))],
}
BODY = [
 # P1: frame + Nike
 ("P1|When you're", E + "IMG_5390.MOV", 1.3, dict(cap="top", z=1.25, fy=1.0)),
 ("P1|for ten", SU + "B-Roll - Italy 2.mov", 0.5, {}),
 ("P1|what we found", Y(23), 0.3, {}),
 ("P1|First up", Y(34), 4.0, dict(cap="top", z=1.45, fy=1.0)),
 ("P1|Around $130", Y(34), 8.0, dict(cap="top", z=1.45, fy=1.0)),
 ("P1|Seems like", Y(34), 10.0, dict(cap="top", z=1.45, fy=1.0)),
 ("P1|But Nike", Y(149), 0.5, {}),
 ("P1|not 400-year-old", E + "IMG_4129.MOV", 0.5, dict(cap="top", z=1.15, fy=1.0)),
 ("P1|The toe box", Y(34), 12.0, dict(cap="top", z=1.45, fy=1.0)),
 ("P1|Fine for", Y(93), 1.0, {}),
 ("P1|brutal for", Y(142), 2.0, {}),
 ("P1|By hour four", E + "IMG_4602.MOV", 0.3, {}),
 ("P1|feet feel", Y(22), 0.5, dict(gray=1)),
 ("P1|and you're already", Y(106), 2.0, {}),
 # P2: Hoka
 ("P2|Next, Hokas", Y(30), 0.3, dict(cap="top")),
 ("P2|Around $165", Y(165), 3.5, dict(cap="top")),
 ("P2|For the first", E + "IMG_4352.MOV", 0.3, {}),
 ("P2|that thick", Y(213), 3.0, dict(cap="top")),
 ("P2|But here's", Y(160), 1.0, dict(cap="top")),
 ("P2|All that thick", Y(165), 9.0, dict(cap="top")),
 ("P2|absorbs impact", Y(214), 0.3, dict(cap="top")),
 ("P2|on a flat", Y(213), 12.0, dict(cap="top")),
 ("P2|On cobblestones", E + "IMG_4779.MOV", 0.5, dict(cap="top", z=1.2, fy=1.0)),
 ("P2|your foot rolls", Y(46), 3.0, {}),
 ("P2|and all that foam", O + "broll lighting hoka shoes.mp4", 0.0, dict(cap="top")),
 ("P2|almost nothing", Y(213), 16.0, dict(cap="top")),
 ("P2|When your arch", Y(143), 0.5, {}),
 ("P2|and all that soft", Y(165), 13.0, dict(cap="top")),
 ("P2|By hour six", Y(26), 0.1, {}),
 ("P2|and your knees", Y(24), 0.2, dict(gray=1)),
 # P3: Skechers (logos blurred: Skechers only)
 ("P3|Then Skechers", Y(221), 0.3, dict(cap="top", blurk=[[(0, 565, 935, 180, 120), (0.25, 620, 950, 180, 120), (0.5, 650, 960, 180, 120), (0.75, 560, 960, 180, 120), (1.0, 590, 955, 180, 120), (1.25, 800, 950, 180, 120), (1.5, 790, 935, 180, 120), (1.75, 800, 930, 180, 120), (1.97, 800, 930, 180, 120)], [(0, 745, 1055, 150, 110), (0.25, 860, 1090, 150, 110), (0.5, 920, 1110, 150, 110), (0.75, 900, 1105, 150, 110), (1.0, 880, 1100, 150, 110), (1.25, 1000, 1090, 150, 110), (1.5, 1060, 1085, 150, 110), (1.97, 1060, 1085, 150, 110)], [(1.2, 520, 930, 160, 110), (1.5, 500, 930, 160, 110), (1.75, 570, 910, 160, 110), (1.97, 570, 910, 160, 110)]])),
 ("P3|About $70", Y(230), 1.0, dict(cap="top", blurk=[[(0, 570, 575, 280, 100), (0.33, 590, 590, 280, 100), (0.66, 560, 605, 240, 100), (0.99, 580, 615, 280, 100), (1.32, 620, 640, 260, 110), (1.65, 660, 655, 200, 110), (1.7, 660, 655, 200, 110)], [(0, 370, 900, 120, 210), (0.33, 380, 900, 120, 210), (0.66, 385, 900, 120, 210), (0.99, 410, 905, 130, 210), (1.32, 500, 925, 150, 220), (1.65, 620, 955, 200, 210), (1.7, 630, 958, 200, 210)]])),
 ("P3|Comfortable in", Y(39), 4.0, dict(cap="top", blurk=[[(0, 352, 767, 150, 90), (0.37, 342, 757, 150, 90), (0.73, 282, 782, 150, 90), (1.1, 247, 815, 150, 90), (1.47, 237, 815, 150, 90)]])),
 ("P3|but memory", M + "Brianna_Nurse_Dissatisfied old shoe 01.mov", 0.5, dict(cap="top")),
 ("P3|it packs", Y(107), 5.6, dict(cap="top", blurk=[[(0, 520, 1050, 260, 170), (0.33, 530, 1060, 260, 170), (0.66, 530, 1050, 260, 170), (0.99, 585, 905, 260, 170), (1.25, 590, 840, 240, 160), (1.63, 580, 840, 240, 160)], [(0, 572, 737, 110, 110), (0.33, 565, 765, 110, 110), (0.66, 600, 765, 110, 110), (0.99, 675, 640, 110, 110), (1.32, 730, 590, 110, 110), (1.63, 730, 590, 110, 110)]])),
 ("P3|and doesn't", E + "IMG_5327.MOV", 1.0, {}),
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
