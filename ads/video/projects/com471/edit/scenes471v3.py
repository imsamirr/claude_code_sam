"""COM471 v3 scene direction (Claude), rebuilt on the cartoon-ads skill from edit/remarks_v3.md (the user's notes + the 14 checks run on v2).
Copy: StefanBrain's v2 script, word for word (edit/vo_script.json). Every shot is an animated clip of the action its words name; one clip per shot; no stills, no push-ins.
S rows: (section, anchor words or None, id, set, refs, keyframe prompt, motion prompt, what the viewer must see, product shot type + scale anchor or "")
python edit/scenes471v3.py -> gen3/jobs_sheet.json, gen3/jobs_kf.json, gen3/jobs_vid.json, edit/script_table.md, edit/scene_bible.md
"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized original characters, soft subsurface shading, warm cinematic lighting, natural depth of field. "
      "One continuous full-frame picture from top to bottom (no bands, no borders, no split screen, no inset pictures). People and objects are at true, natural scale to the room or street around them. "
      "Framing: the faces, hands, shoes and every important object sit in the MIDDLE of the picture, between one fifth and two thirds of the way down; the bottom quarter of the picture is only floor, ground or table and holds nothing important; "
      "the top fifth is only sky, wall or ceiling. No captions, no subtitles, no watermarks. ")
MT = (" Pixar-style 3D animation. Keep every character, face, outfit, shoe and prop exactly as in the first frame for the whole clip: nothing appears, nothing disappears, nothing changes hands unless described. "
      "Hands hold objects firmly, feet stay on the ground, bodies and bags never pass through each other or through furniture. Natural, continuous motion from the first frame to the last, no freeze. "
      "No on-screen text, no subtitles. Quiet ambient sound only, no speech, no voices.")
LOCK = " Locked-off camera, no camera movement."
CSM, CSF, HOKA, ONC, OURS = "gen3/cs_m.png", "gen3/cs_fam.png", "gen3/prop_hoka.png", "gen3/prop_on.png", "gen3/prop_ours.png"
NAVY, PUR = "../../../brands/comfortwear/reference/shoe_navy_blue.png", "../../../brands/comfortwear/reference/shoe_purple.png"

# ---------------- products ----------------
HK = ("pale-pink HOKA Bondi max-cushion running shoes exactly as on the HOKA prop sheet (very thick rounded white foam midsole, pale-pink mesh upper, the HOKA wordmark logo on the side, white laces)")
HKF = ("her worn-out pale-pink HOKA Bondi shoes exactly as the flattened pair on the HOKA prop sheet (the same shoe with the HOKA wordmark, but the white foam midsole is squashed down to half its height, creased and sagging, flat as cardboard under the heel)")
ON = ("white-and-grey On Cloud running shoes exactly as on the On prop sheet (white mesh upper, the sole made of a row of hollow cloud-shaped pods with holes through them, the small 'On' logo on the side)")
NV = ("the navy-blue Ortho Stretch shoes exactly as on the product sheet and product photo (navy stretch-knit sock-style slip-on upper with a heel pull loop, bright-blue collar lining, bright-blue square-dot panel on the side, "
      "black elastic bungee laces with a round toggle, thick white rocker midsole with a wavy sculpted side, black lug outsole)")
PP = ("the purple Ortho Stretch shoes exactly as on the product sheet and product photo (purple stretch-knit sock-style slip-on upper with a heel pull loop, white collar lining, white square-dot panel on the side, purple bungee laces with a round toggle, "
      "thick white rocker midsole with a wavy sculpted side, black lug outsole)")
# ---------------- characters ----------------
MB = "a 61-year-old woman of petite-medium build with a silver-streaked soft blonde bob that ends above the jawline, hazel eyes, laugh lines and rosy cheeks"
MR = "Margaret (from her character sheet, outfit one: " + MB + ", an olive linen short-sleeve button shirt, cream trousers, a tan leather crossbody bag on a strap across her chest, and on her feet " + HK + ")"
MRF = "Margaret (from her character sheet, outfit one: " + MB + ", an olive linen short-sleeve button shirt, cream trousers, a tan leather crossbody bag on a strap across her chest, and on her feet " + HKF + ")"
MRS = "Margaret (from her character sheet, outfit one: " + MB + ", an olive linen short-sleeve button shirt, cream trousers, white ankle socks, no shoes on)"
MN = "Margaret (from her character sheet: " + MB + ", an olive linen short-sleeve button shirt and cream trousers rolled to mid-calf, no bag, barefoot)"
MH = "Margaret (from her character sheet, outfit two: " + MB + ", a soft lilac cardigan over a white T-shirt, blue jeans, grey socks, no bag)"
MHN = "Margaret (from her character sheet, outfit two: " + MB + ", a soft lilac cardigan over a white T-shirt, blue jeans, and on her feet " + NV + ")"
MF = "Margaret (from her character sheet, outfit three: " + MB + ", a navy-and-white striped boat-neck top, cream trousers, a tan leather crossbody bag on a strap across her chest, and on her feet " + NV + ")"
D = "her husband David (from the family sheet: 63, tall with a soft build, neat silver hair, wire-rimmed glasses, a sky-blue polo shirt, khaki shorts, grey sneakers, a camera on a strap around his neck)"
R = "Ruth (from the family sheet: 72, short white pixie hair, bright blue eyes, upright and sprightly, a bright coral windbreaker, navy capri trousers, a small tan backpack, and on her feet " + PP + ")"

# ---------------- scene bible ----------------
BIBLE = {
 "col": "ANCHOR SCENE. THE COLOSSEUM FORECOURT, ROME, sunny late morning, day three of the tour. The Colosseum stands large at the BACK LEFT. A wide forecourt of big, uneven, rounded cobblestones runs from the camera to the arches. "
        "Along the RIGHT edge of the forecourt runs a low stone bench-wall, knee high, with one waist-high round stone bollard at its near end. Margaret is always on the LEFT of a two-shot and David on the RIGHT. "
        "A tour group of eight tourists follows a guide with a small yellow flag, walking AWAY toward the arches at the back; Ruth, in her coral windbreaker and purple shoes, walks briskly at the rear of that group. "
        "Margaret wears the pale-pink HOKA Bondi shoes in every shot here until she takes ONE off on the bench (p3g); pain here is foot pain only: first the right heel, then the right arch.",
 "kit": "MEMORY. MARGARET'S KITCHEN AT HOME, before the trip, warm evening lamplight, cream cabinets, a wooden worktop in the middle of the frame. On the worktop: a big glass jar full of coins and banknotes with a small green-white-red ribbon tied round it, "
        "an open travel brochure with a photo of Rome, a small red toy scooter. Margaret (home outfit) stands at the worktop on the LEFT, David on the RIGHT.",
 "dream": "MEMORY (her daydream). A sunlit Roman street of ochre houses with a soft golden glow at the edges of the picture: Margaret and David stroll side by side, arm in arm, she on the LEFT, he on the RIGHT.",
 "bed": "MEMORY. MARGARET'S BEDROOM AT HOME, bright morning, before the trip. A double bed with a cream quilt in the middle of the frame; on the bed an OPEN brown suitcase, its lid leaning against the headboard; a window with white curtains on the right. "
        "Margaret (home outfit, NO bag) is alone. Any shoes in this room are new and plump (not flattened). Only the shoes named in THIS SHOT are in the picture.",
 "hotel": "ANCHOR SCENE. THE HOTEL ROOM IN ROME, night three. A double bed with a carved wooden headboard against the BACK wall; a bedside table with a lit lamp on the LEFT of the bed; a tall window on the RIGHT wall showing a lit church dome at night. "
          "Margaret sits ALONE on the near edge of the bed facing the camera, barefoot, in her olive shirt and cream trousers; a silver ice bucket full of ice stands on the wooden floor at her feet; her flattened pale-pink HOKA shoes lie on the floor to the LEFT of the bucket. "
          "David's side of the bed is empty. Her phone is always held IN her hand, fingers wrapped round it. No tears fall through the air.",
 "terr": "ANCHOR SCENE. THE HOTEL BREAKFAST TERRACE, the last morning, soft early sun. A stone balustrade runs along the BACK with Rome's rooftops and domes beyond. In the middle of the terracotta-tiled terrace stands ONE small round table with a white cloth, two coffee cups and a basket of rolls, and TWO wicker chairs. "
         "Margaret sits in the chair on the LEFT of the table for the whole scene, in white ankle socks: her flattened pale-pink HOKA shoes stand on the tiles beside her chair. Ruth walks in from the RIGHT, sits in the chair on the RIGHT and stays there until she stands up in p5l. "
         "The two women are turned toward each other with the table between and slightly behind them. Ruth wears the purple pair; she slips her RIGHT shoe off in p5h, holds it until p5k, and puts it back on in p5l. One flattened HOKA goes from the tiles into Ruth's hand in p5g and onto the table in p5k.",
 "liv": "MARGARET'S LIVING ROOM AT HOME, afternoon light. The front door is on the BACK wall at the LEFT with a doormat; a beige sofa stands on the RIGHT with a low wooden coffee table in front of it. Her brown suitcase stands by the front door from the moment she comes in. "
        "Margaret wears the home outfit. There is exactly one pair of pink shoes in the room.",
 "clinic": "MEMORY (what she read). A BRIGHT FOOT CLINIC ROOM: pale wood cabinets, a desk with a model of a foot skeleton, an anatomy poster of a foot without words. A woman doctor in a white coat (dark bob, about 45) stands on the LEFT; a male podiatrist in teal scrubs (short dark hair, about 40) stands on the RIGHT. One navy-blue Ortho Stretch shoe is the only shoe in the room.",
 "park": "MEMORY (other customers). A SUNNY PARK PATH, morning: a wide paved path between lawns and trees. A dozen women of different ages, sizes and skin tones walk toward the camera in a loose group, chatting, every one wearing Ortho Stretch shoes of the same model in different colours (purple, navy-blue, grey with pink, black with white, light grey).",
 "walk": "MARGARET'S STREET AT HOME, bright morning: a straight sidewalk under leafy trees, front gardens on the right. Margaret (home outfit, the navy-blue pair) walks alone, upright, straight down the middle of the sidewalk.",
 "flo": "ANCHOR SCENE. A STREET IN FLORENCE, four months later, golden late-afternoon light. A cobblestone street of honey-coloured houses climbs gently away from the camera; the red-brick cathedral dome rises above the rooftops at the BACK. "
        "On the LEFT side of the street is a small cafe with three round tables and bentwood chairs under a striped awning. Margaret (outfit three: striped top, cream trousers, the NAVY-BLUE pair) is always on the LEFT of a two-shot and David (same polo, shorts, camera) on the RIGHT. Her hands are empty unless the shot says otherwise.",
 "steps": "FLORENCE, the same afternoon: a long flight of wide old stone steps climbing a green hill between cypress trees, the city and the red dome below and behind. Margaret (outfit three, navy-blue pair) climbs ahead on the LEFT, David follows on the RIGHT.",
 "gift": "THE OFFER. A HOLIDAY TABLE in a plain warm studio: a wooden table top, warm golden string lights in soft bokeh behind, pine sprigs, red berries and small gold baubles. An open white shoe box with a wide red satin ribbon holds the pair of navy-blue Ortho Stretch shoes; a pair of purple Ortho Stretch shoes stands beside the box. "
         "The shoes sit in the MIDDLE of the frame; the upper third is only soft warm lights.",
}
ROLE = {"col": "anchor", "hotel": "anchor", "terr": "anchor", "flo": "anchor"}
def K(set_, text): return ST + BIBLE[set_] + " THIS SHOT: " + text
SAME = "Same place, same light, same people, same outfits and the same positions as in the reference scene picture. "

S = []
def add(sec, anchor, sid, set_, refs, kf, motion, see, prod="", lock=True): S.append((sec, anchor, sid, set_, refs, kf, motion + (LOCK if lock else ""), see, prod))

# ============================== HOOK 1 (and the last three shots of hook 2): the sting, Colosseum forecourt ==============================
add("H1", None, "h1a", "col", [CSM, CSF, HOKA, OURS],
    "Wide shot from the forecourt. On the LEFT, " + MR + " has fallen behind: she is bent forward, limping, her right heel lifted off the stones, her left hand gripping the round stone bollard for support, her face tight with pain, looking up toward her husband. "
    "Three steps ahead of her on the RIGHT, " + D + " has stopped and turned back to face her, one hand half raised, his face kind and worried. Behind him the tour group of eight follows the guide's yellow flag away toward the arches; at the rear of the group " + R + " strides briskly, upright.",
    "Margaret limps one painful step with her right heel off the ground, holding on to the stone bollard, and stops; David takes a step back toward her with a worried, kind look and lifts a hand; behind him the tour group keeps walking away and Ruth strides easily at its rear.",
    "Frame 1 is the conflict: she is the one left behind, limping on her right heel and holding the bollard; David has turned back; the group (Ruth in coral and purple shoes at the rear) is leaving. HOKA Bondis on her feet.", "ours on Ruth's feet, far (anchor: the cobbles)")
add("H1", "David said", "h1b", "col", [CSF, CSM, "@K_h1a"],
    SAME + "The camera is now over Margaret's shoulder. Medium close-up of " + D + " facing her, kind and apologetic, eyebrows raised, one hand on her shoulder, the other hand pointing gently back over his own shoulder with his thumb, away from the Colosseum. "
    "In the near foreground at the LEFT edge: the back of Margaret's blonde bob and her olive shoulder. The Colosseum and the departing tour group are behind him.",
    "David speaks gently and kindly to her, gives a small apologetic smile, tilts his head and points back with his thumb toward the hotel; his hand rests on her shoulder; the group walks on behind him.",
    "David saying it, kindly: his hand on her shoulder, his thumb pointing her back to the hotel.")
add("H1", "wait at", "h1c", "col", [CSM, CSF, "@K_h1a"],
    SAME + "The camera is now in front of Margaret. Close-up of Margaret's face and shoulders (olive shirt, crossbody strap), on the LEFT of the frame: her brave smile is failing, her eyes are glistening, her lips pressed together. David's sky-blue shoulder and his hand on her shoulder are at the RIGHT edge. The Colosseum is soft behind her.",
    "Her smile fades; her eyes glisten and drop to the ground; she swallows and gives one small nod, hurt; David's hand stays on her shoulder.",
    "Her face as she hears it: the smile failing, eyes down. No tear effect.")
add("H1", "send you", "h1d", "col", [CSF, CSM, "@K_h1a"],
    SAME + "Medium wide shot from behind Margaret, who stands on the LEFT with her hand on the stone bollard, seen from behind and slightly to the side. On the RIGHT, David has turned to go and is walking away toward the tour group, looking back over his shoulder at her and lifting his camera a little in one hand to show her, with a kind smile. The group and the Colosseum arches are ahead of him.",
    "David lifts his camera a little toward her with an encouraging smile, turns and walks away after the tour group; Margaret stays by the bollard, lifts one hand halfway to wave and lets it drop.",
    "'I'll send you pictures': he lifts the camera and goes; she stays behind at the bollard.")
# ============================== HOOK 2: audience call-out ==============================
add("H2", None, "h2a", "col", [CSM, CSF, HOKA, "@K_h1a"],
    SAME + "Wide shot, a little earlier: the tour group and David walk away up the forecourt in the middle distance with the yellow flag. In the foreground on the LEFT, Margaret hobbles after them alone over the big uneven cobblestones, shoulders tight, arms out a little for balance, wincing, clearly falling behind.",
    "Margaret hobbles forward over the uneven cobblestones with short, painful steps, favouring her right foot, and falls further behind; the group ahead walks on at an easy pace.",
    "A woman over fifty on the Europe trip, falling behind her group on the cobblestones.")
add("H2", "listen", "h2b", "col", [HOKA, CSM, "@K_h1a"],
    SAME + "Low close shot at ground level from the side: Margaret's two pale-pink HOKA Bondi shoes (the HOKA wordmark on the side) on the big rounded cobblestones, cream trouser hems above. Her right foot is set down on the edge of a stone, the thick foam squashed, the ankle tilted.",
    "The right shoe comes down on the rounded edge of a cobblestone; the thick foam squashes flat and the ankle wobbles sideways; she shifts her weight off it at once and the foot hovers.",
    "Her sneakers failing on the cobbles: the HOKA Bondi (logo visible), the wobble.", "rival on feet (anchor: cobbles, trouser hem)")
# ============================== HOOK 3: the low point opener, hotel room ==============================
add("H3", None, "h3a", "hotel", [CSM, HOKA],
    "Wide shot of the room. " + MN + " sits alone on the near edge of the bed, shoulders shaking, crying quietly, one hand over her mouth, her phone held in her other hand on her knee; both bare feet rest in the silver ice bucket on the floor; her flattened pink HOKA shoes lie on the floor to the left of the bucket. The lit dome glows in the window on the right; the other side of the bed is empty.",
    "She cries quietly: her shoulders shake, she presses the back of her hand to her mouth, then wipes her cheek with her fingers and looks down at the phone in her other hand; her feet shift in the ice.",
    "Night three in Rome: she is crying on the hotel bed, alone, feet in the ice bucket, phone in her hand.")
add("H3", "crying", "h3b", "hotel", [CSM, "@K_h3a"],
    SAME + "Close-up of Margaret's face and shoulders as she sits on the bed, lit warm by the lamp from the left and cool by the phone from below: her eyes are red and wet, her chin trembles, she wipes under one eye with the back of her hand. The carved headboard is soft behind her.",
    "Her chin trembles; she wipes under her eye with the back of her hand, sniffs, and looks down toward the phone in her lap.",
    "Her crying face. She wipes her eye with her hand; no drops in the air.")
add("H3", "scrolling", "h3c", "hotel", [CSM, CSF, "@K_h3a"],
    SAME + "Over-the-shoulder shot from behind Margaret's right shoulder as she sits on the bed: her right hand, with her forearm and olive sleeve in frame, holds a smartphone firmly, fingers wrapped round its edges, thumb on the glass. On the screen: a holiday photo of David alone, smiling, in front of a big baroque fountain. Her knee and the bed are below; the phone is in the middle of the frame.",
    "Her thumb swipes the screen: the photo slides away and another photo of David alone at the fountain slides in; she swipes once more; her hand holds the phone steady the whole time.",
    "Scrolling the photos David took without her. The phone is in her hand: fingers, wrist and forearm in frame.")
# ============================== P1: why it hurt ==============================
add("P1", None, "p1a", "col", [CSM, CSF, OURS, "@K_h1a"],
    SAME + "Seen from just behind Margaret on the LEFT (the back of her bob and olive shoulder in the near foreground, her hand on the stone bollard): in the middle distance David catches up with the tour group and waves back at her once; at the rear of the group Ruth in her coral windbreaker walks briskly on the cobblestones in her purple shoes, clearly visible.",
    "David jogs the last steps to the group, turns and waves once, then walks on; Ruth strides easily over the cobblestones at the back of the group in her purple shoes; Margaret's shoulders sink.",
    "She is left behind watching them go; Ruth (72, purple shoes) walks easily at the back of the group: first sight of our shoe, unnamed.", "ours on Ruth's feet, walking (anchor: cobbles, the group)")
add("P1", "broke", "p1b", "col", [CSM, "@K_h1a"],
    SAME + "Close-up of Margaret alone by the bollard, on the LEFT of the frame: her eyes are wet, her face crumples a little, one hand is pressed flat to her chest over her heart. The Colosseum is soft behind her; nobody else is near.",
    "She presses her hand to her chest, her face crumples for a moment, she breathes in shakily and looks down.",
    "'Broke my heart': her hand on her heart, alone.")
add("P1", "five years", "p1c", "kit", [CSM, CSF],
    "Medium shot across the worktop. On the LEFT, " + MH + " drops a handful of coins into the big glass jar with the green-white-red ribbon, smiling with hope; on the RIGHT, " + D + " (at home, without the camera) leans on the worktop watching her fondly. The open Rome brochure and the red toy scooter are beside the jar.",
    "She drops the coins into the jar one after another, then pats the jar proudly with her palm; David smiles and nudges the brochure toward her.",
    "Five years of saving: coins going into the Italy jar at home.")
add("P1", "pension", "p1d", "kit", [CSM, "@K_p1c"],
    SAME + "Close shot on the worktop: the glass jar full of coins and banknotes with the green-white-red ribbon, the red toy scooter and the open brochure with its photo of Rome. Margaret's hand, in its lilac cardigan sleeve, pushes a folded banknote into the slot of the jar lid.",
    "Her hand pushes the folded banknote into the jar and gives the jar a small proud shake so the coins settle; then her finger taps the photo of Rome in the brochure.",
    "Her pension going into the jar for Italy: the jar, the ribbon, the brochure.")
add("P1", "dreaming", "p1e", "dream", [CSM, CSF],
    "Medium wide shot. " + MH + " on the LEFT and " + D + " on the RIGHT stroll toward the camera arm in arm down the glowing Roman street, both smiling, her head tipped toward his shoulder, walking in step.",
    "They stroll toward the camera arm in arm, in step, smiling at each other; she points up at a balcony and he laughs.",
    "The dream: walking beside him. (The picture of the 'after' she wanted, at about 0:13.)", lock=False)
# ============================== P2: what she packed ==============================
add("P2", None, "p2a", "bed", [CSM],
    "Medium shot. " + MH + " sits on the edge of the bed beside the open suitcase, holding a tablet in both hands and reading it with an earnest, trusting nod. On the tablet screen: a travel-blog page with one large photo of a chunky thick-soled sneaker and grey lines where the words would be. The open suitcase beside her holds only folded clothes and a sun hat: there are NO shoes and NO sneakers anywhere in the room in this picture.",
    "She reads the tablet, nods earnestly, scrolls once with her finger and nods again, convinced.",
    "'Every travel blog insisted': she reads the blog and believes it.")
add("P2", "thick cloud", "p2b", "bed", [CSM, HOKA, "@K_p2a"],
    SAME + "Over-the-shoulder close shot of the tablet held in her two hands (lilac sleeves): the screen shows a large photo of a chunky, very thick-soled white running shoe on a pale background and grey lines where the words would be. Her index finger rests on the picture.",
    "Her finger taps the picture of the thick-soled shoe twice and scrolls: a second, similar chunky shoe slides up into view.",
    "'Thick cloud sneakers': the shoes the blog shows.")
add("P2", "so I packed", "p2c", "bed", [CSM, HOKA, ONC, "@K_p2a"],
    SAME + "Medium shot from the foot of the bed. Margaret stands at the bedside, no bag on her, holding the pair of new pale-pink HOKA Bondi shoes, one in each hand, above the open suitcase; the pair of new white On Cloud shoes sits on the quilt beside the suitcase. She looks pleased.",
    "She lowers the two pink HOKA shoes into the suitcase and sets them side by side, then reaches for the white pair on the quilt.",
    "Packing them: the HOKA pair goes into the suitcase. No bag on her body (the v2 glitch).", "rival in hands (anchor: her hands, the suitcase)")
add("P2", "pairs of", "p2d", "bed", [HOKA, CSM, "@K_p2a"],
    SAME + "Medium close shot from the side: Margaret stands at the bedside in profile, facing right, and holds ONE new pale-pink HOKA Bondi shoe up in front of her chest with her two hands, its side toward the camera so the HOKA wordmark is clear and readable, the very thick white foam sole at the bottom; she looks at it, pleased. The open suitcase is on the bed behind the shoe. She has two arms and two hands.",
    "She squeezes the thick soft foam of the sole with her thumbs twice, it springs back; she tilts the shoe a little so the HOKA wordmark faces the camera, and smiles.",
    "'Hokas': the real HOKA Bondi with its logo, held up in her two hands (user note 3).", "rival in hands, profile (anchor: hands, her face)")
add("P2", "On Clouds", "p2e", "bed", [ONC, HOKA, CSM, "@K_p2a"],
    SAME + "Close shot looking down into the open suitcase on the bed: the pink HOKA pair already lies inside on folded clothes; Margaret's hands (lilac sleeves) lower the pair of white On Cloud shoes in beside them, the hollow cloud-pod soles and the small 'On' logo clear.",
    "Her hands set the white On Cloud pair down in the suitcase beside the pink HOKA pair and tuck a rolled scarf next to them.",
    "'On Clouds': the real On design with its pod sole and logo, into the suitcase beside the HOKAs.", "rival in hands, from above (anchor: hands, suitcase)")
add("P2", "convinced", "p2f", "bed", [CSM, "@K_p2a"],
    SAME + "Medium shot. Margaret stands at the bedside with both hands on the suitcase lid, half closed, smiling, confident and proud, chin up. No bag on her.",
    "She closes the suitcase lid with both hands, presses it shut, pats it twice and gives a confident little nod.",
    "'Convinced they'd protect me': she shuts the case, sure of herself.")
# ============================== P3: the cobblestones ==============================
add("P3", None, "p3a", "col", [HOKA, CSM, "@K_h1a"],
    SAME + "Low close shot at ground level from the front: big, uneven, rounded cobblestones fill the lower frame; Margaret's pale-pink HOKA Bondi shoes (HOKA wordmark visible) step toward the camera over them, cream trouser hems above, the Colosseum soft at the back.",
    "The pink shoes take three careful steps toward the camera over the uneven stones; each step lands crooked on a rounded stone and the ankle tips.",
    "Ancient cobblestones under her HOKAs: uneven, hard, every step crooked.", "rival on feet (anchor: cobbles, hems)")
add("P3", "no mercy", "p3b", "col", [CSM, CSF, "@K_h1a"],
    SAME + "Medium full shot from the front: Margaret walks toward the camera on the LEFT of the frame, alone, wincing at each step, shoulders tense, one hand gripping the strap of her crossbody bag; the tour group is far behind her up the forecourt, walking away.",
    "She walks toward the camera with short, careful steps and winces sharply each time her right foot lands; she grips her bag strap tighter.",
    "'No mercy': she winces every time the right foot lands.")
add("P3", "By noon", "p3c", "col", [HOKA, "@K_h1a"],
    SAME + "Extreme low side view at ground level, in profile: ONE pale-pink HOKA Bondi shoe (HOKA wordmark on its side) pressing down on a rounded cobblestone under her weight; the thick white foam midsole is squashed to half its height under the heel and bulges at the sides. Cream trouser hem and ankle above; bright noon sun, short shadows.",
    "Her weight comes down on the shoe: the thick foam midsole squashes flatter and flatter under the heel and bulges; when the foot lifts, the foam stays squashed and creased.",
    "By noon the squishy foam has flattened: the HOKA midsole squashed under her heel, staying flat.", "rival on foot, profile (anchor: ankle, cobble)")
add("P3", "dead wafers", "p3d", "col", [HOKA, CSM, "@K_h1a"],
    SAME + "Close shot from above and in front: Margaret stands still and has tipped her right foot onto its outer edge to look at the sole of her pink HOKA shoe: the white foam under the heel is flat, thin and creased like cardboard. Her hand holds the stone bollard at the left edge; her worried face leans into the top of the frame, looking down.",
    "She tilts her right shoe to look at its sole and presses a fingertip into the flat foam under the heel: it does not spring back; she frowns.",
    "'Dead wafers': the foam flat and thin as cardboard; her finger leaves it flat.", "rival on foot, sole (anchor: her finger, the bollard)")
add("P3", "Every stone", "p3e", "col", [HOKA, CSM, "@K_h1a"],
    SAME + "Low close shot from behind at ground level: Margaret's right heel in the flattened pink HOKA shoe comes down hard on the top of a rounded cobblestone; the thin squashed foam gives no cushion. Cream trouser hems; the forecourt stretches ahead of her.",
    "Her right heel lands hard on the top of a cobblestone, the flat sole gives nothing, and the foot jerks up again at once as if stung; the next step lands gingerly on the toes.",
    "Every stone drives the shock into her heel: the heel strike on stone, the flinch. Daylight, no x-ray.", "rival on foot, from behind (anchor: cobble, hem)")
add("P3", "into my", "p3f", "col", [CSM, HOKA, "@K_h1a"],
    SAME + "Medium full shot at the RIGHT side of the forecourt: " + MRF + " has stopped at the round stone bollard; she holds it with her left hand, stands on her left leg and keeps her right heel lifted off the ground, her right hand reaching down toward that heel, her face screwed up in pain.",
    "She grips the bollard, lifts her right heel off the ground and holds it there, reaches down and cups the back of that heel with her hand, breathing out through her teeth.",
    "Heel pain, one body part: the right heel lifted, her hand on it, the bollard for support.")
add("P3", "leaving", "p3g", "col", [CSM, HOKA, "@K_h1a"],
    SAME + "Medium shot: " + MRS + " now sits on the low stone bench-wall at the RIGHT side of the forecourt, her right ankle resting on her left knee, both hands holding her bare right foot (the sock pushed off the toes onto the bench), thumbs pressed into the arch. Her right HOKA shoe lies on its side on the bench beside her, its sole flattened; her left shoe is still on. Her face is tight with pain.",
    "She kneads the arch of her bare right foot with both thumbs, winces and rocks forward a little, then presses again.",
    "'Leaving my arches burning': now the arch, in her hands, shoe off beside her on the bench. People sit beside the forecourt, not on it.")
add("P3", "like fire", "p3h", "col", [CSM, "@K_p3g"],
    SAME + "Medium close shot of Margaret, 61, sitting on the low stone bench: her face, wincing with her eyes squeezed shut, is in the upper half of the frame; in the lower half her bare right foot rests on her left knee and both her hands grip it, thumbs pressed into the reddened arch. Her right HOKA shoe lies on the bench beside her.",
    "The adult woman winces, presses her thumbs along the sore arch of her foot, sucks in a breath through her teeth and blows it out slowly.",
    "Burning arches: her face and the sore arch under her thumbs in one frame. One body part, no flames.")
# ============================== P4: the low point ==============================
add("P4", None, "p4a", "hotel", [CSM, HOKA, "@K_h3a"],
    SAME + "Wide shot from the foot of the bed, a little to the right of the first picture's camera: Margaret sits alone on the edge of the bed, upright but tired, hands in her lap around her phone, looking at the empty half of the bed beside her; her bare feet are on the floor next to the silver ice bucket; her flattened pink shoes lie to the left of the bucket.",
    "She looks at the empty side of the bed, sighs, and lowers her eyes to the phone in her hands.",
    "That night, alone on the hotel bed: the empty side of the bed, the ice bucket at her feet.")
add("P4", "ice bucket", "p4b", "hotel", [CSM, HOKA, "@K_h3a"],
    SAME + "Low close shot at floor level: Margaret's two bare feet, cream trousers rolled to mid-calf, lowering into the silver ice bucket full of ice cubes; her flattened pink HOKA shoes lie on the wooden floor just to the left of the bucket; the bed edge and quilt above.",
    "Her bare feet lower into the ice; the toes curl at the cold and the ice cubes shift and clink; her heels settle in.",
    "The ice bucket: her sore feet going into the ice, the flattened HOKAs beside it (off, in frame).", "rival on the floor (anchor: her feet, the bucket)")
add("P4", "I scrolled", "p4c", "hotel", [CSM, CSF, "@K_h3a"],
    SAME + "Over-the-shoulder shot from behind Margaret's LEFT shoulder as she sits on the bed: her left hand, with her forearm and olive sleeve in frame, holds the smartphone firmly, fingers wrapped round its edges; her right index finger touches the glass. On the screen: a photo of David alone, grinning, arms wide, in front of a big baroque fountain with statues. The phone is in the middle of the frame, her knees below.",
    "Her finger swipes: the photo of David at the fountain slides away and the next one, David alone tossing a coin over his shoulder at the same fountain, slides in; her hand holds the phone steady.",
    "Pictures of David smiling at the Trevi Fountain without her. Phone held in her hand, forearm in frame (user note 4).")
add("P4", "without me", "p4d", "hotel", [CSM, "@K_h3a"],
    SAME + "Close-up of Margaret's face from the front, lit from below by the phone: she tries to smile at the photo and cannot hold it; her eyes shine. The lamp glows behind her on the left.",
    "She tries to smile at the screen; the smile slips away, her lips press together and her eyes drop.",
    "'Without me': her face. No tear falls on the phone (user note 5).")
add("P4", "I felt", "p4e", "hotel", [CSM, HOKA, "@K_h3a"],
    SAME + "Medium wide shot from the side of the bed: Margaret sits on the bed edge in profile facing right toward the window with the lit dome, shoulders rounded, holding the phone in one hand above the quilt; her feet are in the ice bucket.",
    "She lays the phone face down on the quilt beside her, lets her shoulders sink and her head drop, and looks at her feet in the ice.",
    "'An exhausted burden': she puts the phone face down and sinks.")
# ============================== P5: Ruth and the shoe, breakfast terrace ==============================
add("P5", None, "p5a", "terr", [CSM, CSF, HOKA, OURS],
    "Wide shot of the terrace. On the LEFT of the round table, " + MRS + " sits in the left wicker chair, rubbing her right foot, which rests on her left knee; her two flattened pink HOKA shoes stand on the tiles beside her chair. "
    "From the RIGHT, " + R + " walks in briskly toward the empty right chair, a coffee cup in her hand, cheerful and upright.",
    "Ruth walks in briskly from the right with her coffee, light on her feet, and reaches the empty chair; Margaret, rubbing her foot, looks up at her.",
    "The last morning: Margaret seated, shoes off beside her chair, rubbing her foot; Ruth walks in easily in the purple pair.", "ours on Ruth's feet, walking (anchor: terrace tiles, chair)")
add("P5", "I asked", "p5b", "terr", [CSM, "@K_p5a"],
    SAME + "Medium close-up of Margaret in the left chair, turned to the right, looking up, one hand open in a question, her eyebrows raised, curious and a little desperate; her foot still rests on her knee. The balustrade and rooftops behind her.",
    "She leans forward and asks a question with an open hand, eyebrows raised, then tips her head, waiting for the answer.",
    "'I asked Ruth': Margaret asking.")
add("P5", "seventy-two", "p5c", "terr", [CSF, "@K_p5a"],
    SAME + "Medium shot of Ruth on the RIGHT side of the table: she sets her coffee cup on the table and lowers herself lightly into the right wicker chair, smiling, bright-eyed and sprightly. The table edge and Margaret's olive sleeve are at the left edge.",
    "Ruth puts her cup on the table and sits down lightly in the right chair in one easy movement, smiling warmly, and crosses her ankles.",
    "Ruth, seventy-two, sprightly: she sits down in the right chair (the change of posture is shown).")
add("P5", "out-walked", "p5d", "terr", [OURS, PUR, CSF, "@K_p5a"],
    SAME + "Close shot under the right side of the table at tile level: Ruth's two feet in the purple Ortho Stretch shoes, ankles crossed, navy capri hems above, the white dot panels and wavy white soles clear; a leg of her wicker chair and the terracotta tiles beside them. The shoes are in the middle of the frame.",
    "Ruth uncrosses her ankles and sets both purple shoes flat on the tiles, then lifts her toes and taps them twice, full of energy.",
    "The eyes-down look at the shoes that out-walked the tour group: Ruth's purple pair, close, on her feet.", "ours on feet, eyes-down insert (anchor: chair leg, tiles, hems)")
add("P5", "tour group", "p5e", "terr", [CSM, "@K_p5a"],
    SAME + "Close-up of Margaret in the left chair: her eyes are lowered toward Ruth's feet, then she looks up, impressed and puzzled, mouth a little open.",
    "Her eyes go down toward Ruth's shoes, widen, and come back up to Ruth's face; she shakes her head slowly in disbelief.",
    "Margaret's eyes go down to the shoes and back up.")
add("P5", "She pointed", "p5f", "terr", [CSF, CSM, HOKA, "@K_p5a"],
    SAME + "Medium two-shot across the table: Margaret seated on the LEFT in her socks, Ruth seated on the RIGHT, leaning forward and pointing down with her index finger at Margaret's two flattened pink HOKA shoes standing on the tiles beside Margaret's chair; Ruth has a knowing look; Margaret looks down at her shoes too.",
    "Ruth leans forward and points down at the flattened pink shoes on the tiles, wags her finger at them and shakes her head; Margaret looks down at them.",
    "'She pointed at my squashed sneakers': Ruth's finger, the flattened HOKAs on the tiles, both women seated.")
add("P5", "squashed", "p5g", "terr", [HOKA, CSF, "@K_p5a"],
    SAME + "Close shot above the table edge: Ruth's hand (coral sleeve) holds ONE of Margaret's flattened pink HOKA shoes on its side, heel toward the camera, the HOKA wordmark visible, and her thumb presses into the squashed white foam under the heel, leaving a dent.",
    "Ruth's thumb presses hard into the flattened heel foam: it dents and the dent stays; she turns the shoe to show the flat sole.",
    "The flat-foam proof: a thumb in the HOKA's heel, the dent stays. The real shoe, logo visible.", "rival in a hand (anchor: Ruth's hand)")
add("P5", "and showed", "p5h", "terr", [OURS, PUR, CSF, "@K_p5a"],
    SAME + "Close shot at chair level: Ruth, seated, has lifted her right foot onto her left knee and her hand hooks a finger in the heel loop of her purple Ortho Stretch shoe, slipping it off her foot; a white sock underneath. Her other foot, in its purple shoe, is on the tiles.",
    "Ruth hooks a finger in the heel loop and slips the purple shoe off her right foot in one easy pull, and lifts it up in her hand.",
    "Ruth slips her own shoe off her foot to show it (the shoe leaving her foot is shown).", "ours, slipped off the foot (anchor: her hand, her knee)")
add("P5", "ComfortWear", "p5i", "terr", [OURS, PUR, CSF, CSM, "@K_p5a"],
    SAME + "Medium two-shot across the table: Ruth on the RIGHT holds her purple Ortho Stretch shoe up on her open palm between the two of them, in profile, at chest height; Margaret on the LEFT leans in to look at it, intrigued. Ruth's right foot is in its white sock; the flattened pink HOKA lies on the table in front of Ruth.",
    "Ruth holds the purple shoe up on her palm and turns it slowly so its side faces Margaret; Margaret leans in and studies it.",
    "'Her ComfortWear Ortho shoes': the purple shoe on Ruth's palm between them, at true scale.", "ours on a palm, profile (anchor: hand, both women)")
add("P5", "firm", "p5j", "terr", [OURS, PUR, "@K_p5a"],
    SAME + "Close shot over the table: Ruth's two hands (coral sleeves) hold the purple Ortho Stretch shoe sideways, the sole toward the camera a little, and both thumbs press up hard under the arch of the thick white sole. The arch keeps its curve.",
    "Ruth's thumbs press hard up into the arch of the sole and try to bend it: the arch holds its curve and does not flatten; she presses again and it holds.",
    "Firm anatomical arch support: her thumbs cannot flatten the arch of our sole. The real shoe, no cutaway.", "ours in two hands, arch (anchor: hands)")
add("P5", "resists", "p5k", "terr", [OURS, PUR, HOKA, "@K_p5a"],
    SAME + "Close shot of the table top: the purple Ortho Stretch shoe and the flattened pink HOKA shoe stand side by side on the white cloth in profile, toes pointing the same way, same size; the HOKA's foam is squashed flat under the heel, the purple shoe's sole stands tall and curved. Ruth's palm presses down on the purple shoe's collar. A coffee cup is beside them for scale.",
    "Ruth's palm leans down hard on the purple shoe: its sole keeps its height and shape; her other hand presses on the HOKA and its foam squashes flatter still.",
    "'Resists flattening': the two shoes on one surface; ours holds under her palm, the HOKA squashes.", "two shoes on one surface (anchor: hand, cup, table)")
add("P5", "walking weight", "p5l", "terr", [OURS, PUR, CSF, "@K_p5a"],
    SAME + "Low medium shot at tile level from the side: Ruth slides her right foot back into the purple shoe and stands up from the right chair; both purple shoes are planted on the terracotta tiles, navy capri hems above, the chair leg beside her; the arch of each white sole clear in profile.",
    "Ruth's sock foot slides into the purple shoe; she stands up and shifts her full weight from one foot to the other and rises on her toes: the soles keep their arch under her weight.",
    "'Under walking weight': the shoe goes back on, she stands and loads it, the arch holds.", "ours on feet, profile under load (anchor: chair leg, tiles)")
add("P5", "roomy", "p5m", "terr", [OURS, PUR, "@K_p5a"],
    SAME + "Top view looking straight down, as if through Ruth's own eyes: her two feet in the purple Ortho Stretch shoes side by side on the terracotta tiles, the wide rounded toe boxes toward the top of the frame, her navy capri knees at the bottom edge. The shoes fill the middle of the frame.",
    "Inside the wide toe boxes her toes lift, spread and wiggle; the knit moves gently with each toe.",
    "Roomy toe space: top view of the toe boxes, toes wiggling under the knit.", "ours from above, toes (anchor: her knees, tiles)")
add("P5", "stretch-knit", "p5n", "terr", [OURS, PUR, "@K_p5a"],
    SAME + "Close shot from the front and a little to the side at tile level: the forefoot of Ruth's right purple Ortho Stretch shoe; at the big-toe joint the soft knit is gently rounded over a small bunion bump, smooth, not tight. Her ankle and capri hem above, the tiles below.",
    "She rolls her foot up onto the ball and back: the soft knit over the big-toe joint stretches and relaxes smoothly with the bump under it.",
    "The stretch-knit giving over her bunion: the knit rounded over the joint, moving with it.", "ours on foot, forefoot (anchor: ankle, tiles)")
add("P5", "without rubbing", "p5o", "terr", [CSF, CSM, OURS, "@K_p5a"],
    SAME + "Medium two-shot: Ruth stands on the RIGHT beside her chair, hands on her hips, proud, one purple shoe turned out on its heel; Margaret, still seated on the LEFT in her socks, looks from the shoe up to Ruth with a hopeful smile starting.",
    "Ruth turns her foot out on its heel and back, laughs and nods; Margaret looks at the shoe, then up at Ruth, and a hopeful smile spreads over her face.",
    "Ruth comfortable and sure in her shoes; Margaret, the one in pain, starts to hope.")
# ============================== P6: ordering ==============================
add("P6", None, "p6a", "liv", [CSM, CSF, HOKA],
    "Wide shot of the living room. The front door at the back left is open: " + MH[:-1] + ", and on her feet " + HKF + ") comes in through the door pulling her brown suitcase, tired; behind her in the doorway " + D + " carries two bags. She is already taking her phone out of her cardigan pocket.",
    "Margaret comes in through the front door pulling the suitcase, stands it by the door, and pulls her phone out of her pocket as she walks toward the sofa; David comes in behind her with the bags.",
    "'The second we landed home': through the front door with the luggage, phone already coming out.")
add("P6", "ordered", "p6b", "liv", [CSM, OURS, NAVY, "@K_p6a"],
    SAME + "Medium close shot: Margaret has sat down on the arm of the sofa on the RIGHT, still in her cardigan; she holds her phone in her left hand, fingers wrapped round it, forearm in frame, and her right thumb is over the screen. On the screen: a product page with one large photo of a navy-blue Ortho Stretch shoe and a big plain button under it. The suitcase stands by the door behind her.",
    "She looks at the navy shoe on the phone, nods, and presses the big button firmly with her thumb; she lets out a breath and smiles.",
    "'I ordered a pair': her thumb on the button, the navy pair on the screen, the suitcase still by the door.", "ours on a phone screen (anchor: her hand)")
add("P6", "Seeing", "p6c", "clinic", [OURS, NAVY],
    "Medium shot. The woman doctor in the white coat on the LEFT holds the navy-blue Ortho Stretch shoe in both hands at chest height and looks at the camera with a warm, sure nod; the podiatrist in teal scrubs on the RIGHT stands beside the desk with the foot-skeleton model, watching the shoe.",
    "The doctor turns the navy shoe in her hands to show its side, presses the arch of the sole with her thumb, and gives the camera a warm, approving nod.",
    "Doctor-recommended: a doctor with our shoe in her hands, approving. A doctor character, no name.", "ours in hands (anchor: the doctor's hands)")
add("P6", "podiatrist-recommended,", "p6d", "clinic", [OURS, NAVY, "@K_p6c"],
    SAME + "Medium close shot of the podiatrist in teal scrubs on the RIGHT, beside the foot-skeleton model on the desk: he now holds the navy-blue shoe in one hand next to the model and points with a pen from the arch of the skeleton foot to the arch of the shoe's sole.",
    "The podiatrist points his pen at the arch of the foot model, then at the arch of the navy shoe's sole, and nods to the camera with a confident smile.",
    "Podiatrist-recommended: the podiatrist matching the shoe's arch to the foot model.", "ours in a hand (anchor: his hand, the foot model)")
add("P6", "trusted", "p6e", "park", [OURS, NAVY, PUR, "../../../brands/comfortwear/reference/shoe_grey_pink.png", "../../../brands/comfortwear/reference/shoe_black_white.png"],
    "Wide shot down the park path: the dozen women walk toward the camera in a loose, cheerful group filling the path, full bodies visible from head to shoes, every pair of feet on the ground in Ortho Stretch shoes of different colours.",
    "The group of women walk toward the camera together at an easy pace, chatting and laughing; every foot steps naturally on the path.",
    "'Trusted by over 500,000 customers': many women, all in the shoe, walking. Feet on the ground.", "ours on many feet (anchor: the path, full bodies)", lock=False)
add("P6", "customers", "p6f", "park", [OURS, "@K_p6e"],
    SAME + "Medium full shot of just TWO women from the group walking side by side toward the camera on the park path, whole bodies in frame from head to shoes: on the left a woman of about 55 with short grey curls, a teal top and white trousers, wearing a matching pair of purple Ortho Stretch shoes; on the right a woman of about 40 with dark skin, a yellow top and blue jeans, wearing a matching pair of navy-blue Ortho Stretch shoes. They are laughing together. The rest of the group is soft behind them.",
    "The two women walk toward the camera side by side, laughing and chatting, each step landing naturally on the path.",
    "Customers: two of them close, whole bodies, each in a matching pair of the shoe.", "ours on feet, two colours (anchor: path, full bodies)", lock=False)
add("P6", "thirty-day", "p6g", "liv", [CSM, OURS, NAVY, "@K_p6a"],
    SAME + "A few days later, same room: Margaret (home outfit, grey socks) kneels at the low coffee table in front of the sofa; on the table is an open white shoe box with tissue paper, the pair of navy-blue Ortho Stretch shoes inside; her hands hold the lid she has just lifted off. The space above the box on the right is plain wall. Her old flattened pink shoes stand on the doormat by the door at the back.",
    "She lifts the lid fully away and sets it down, folds the tissue paper back with both hands and looks at the navy pair with a delighted smile.",
    "The pair arrives; the guarantee badge is drawn beside the box by the edit ('thirty-day money-back guarantee').", "ours in the box (anchor: her hands, the table)")
add("P6", "made it easy", "p6h", "liv", [CSM, OURS, NAVY, "@K_p6a"],
    SAME + "Medium shot: Margaret sits on the sofa on the RIGHT with the open box on the coffee table in front of her; she has ONE navy-blue Ortho Stretch shoe in her two hands and is sliding her socked right foot into it, smiling. The other navy shoe is in the box.",
    "She slides her right foot into the navy shoe, pulls the heel loop, sets the foot on the floor and presses down on it, then looks up with a relieved smile.",
    "'Made it easy': her first try-on of the navy pair (her colour; Ruth's is purple).", "ours going on her foot (anchor: her hands, sofa)")
# ============================== P7: the trial ==============================
add("P7", None, "p7a", "walk", [CSM, OURS, NAVY],
    "Medium full shot from the front: " + MHN + " walks briskly toward the camera straight down the middle of the sidewalk, upright, arms swinging, smiling, her whole body visible, navy shoes clear on the pavement.",
    "She walks briskly toward the camera with easy heel-to-toe steps, arms swinging, breathing easily, smiling.",
    "Daily neighbourhood walks: her, upright and brisk, in the navy pair.", "ours on her feet, walking (anchor: sidewalk, full body)", lock=False)
add("P7", "weightless", "p7b", "walk", [OURS, NAVY, CSM, "@K_p7a"],
    SAME + "Low close shot at sidewalk level from the side: Margaret's two navy-blue Ortho Stretch shoes in mid-stride on the pavement, blue jeans hems above, the bright-blue dot panels and wavy white soles clear, leaves and garden fence soft behind.",
    "The navy shoes stride past with a light, springy heel-to-toe roll, three steps.",
    "'Felt weightless': the navy shoes rolling lightly along the sidewalk.", "ours on feet, profile, walking (anchor: pavement, hems)", lock=False)
add("P7", "Four months", "p7c", "flo", [CSM, CSF, OURS, NAVY],
    "Wide shot up the street. " + MF + " on the LEFT and " + D + " on the RIGHT walk up the cobblestone street away from the cafe toward the camera, hand in hand, both smiling, the red dome above the roofs behind them.",
    "They walk toward the camera hand in hand over the cobblestones at a steady, easy pace, looking around happily; pigeons lift off behind them.",
    "Four months later, Florence: the two of them together, her striped top, the navy pair on cobblestones.", "ours on her feet (anchor: cobbles, full bodies)", lock=False)
add("P7", "Cobblestones", "p7d", "flo", [OURS, NAVY, CSM, "@K_p7c"],
    SAME + "Low close shot at street level from the front-side: Margaret's two navy-blue Ortho Stretch shoes stepping over big uneven cobblestones in golden light, cream trouser hems above, the bright-blue dot panels and white wavy soles clear. The shoes are in the middle of the frame.",
    "The navy shoes take three firm steps over the uneven stones: each lands flat and stable, the sole keeps its shape, no wobble.",
    "Cobblestones again: this time the navy shoes land flat and steady on the stones.", "ours on feet on cobbles (anchor: cobbles, hems)")
add("P7", "twenty thousand", "p7e", "flo", [CSM, CSF, OURS, "@K_p7c"],
    SAME + "Medium shot from the side, moving with them: Margaret on the LEFT strides up the street with long confident steps, chin up, half a step ahead of David on the RIGHT, who walks beside her smiling at her.",
    "Margaret strides up the street with long, confident steps, half a step ahead; David keeps up beside her and smiles at her.",
    "Twenty thousand steps: she strides, half a step ahead of him.", lock=False)
add("P7", "every single", "p7f", "steps", [CSM, CSF, OURS, NAVY],
    "Wide shot from the foot of the steps. " + MF + " climbs the old stone steps on the LEFT, three steps ahead, looking back down with a grin and beckoning; " + D + " climbs behind on the RIGHT, one hand on his knee. The city and the red dome lie below and behind them.",
    "Margaret climbs two more steps easily, turns and beckons David on with a grin; David pushes on his knee and climbs after her.",
    "Every single day across historic hills: she climbs ahead and beckons.", "ours on her feet (anchor: stone steps)")
# ============================== P8: the payoff ==============================
add("P8", None, "p8a", "flo", [CSF, CSM, OURS, "@K_p7c"],
    SAME + "Medium wide shot: on the RIGHT David has stopped in the street, bent forward with one hand on his knee, out of breath, cheeks puffed; on the LEFT Margaret stands tall two steps ahead, turned back toward him, hands on her hips, amused. The cafe tables are at the left edge.",
    "David puffs, bent over with a hand on his knee, and raises one finger to ask for a moment; Margaret, standing tall, turns back to him and laughs.",
    "By day five David is the one who needs to stop: he is bent and puffing, she stands tall.")
add("P8", "asking", "p8b", "flo", [CSF, "@K_p7c"],
    SAME + "Medium close-up of David on the RIGHT of the frame, still a little bent, pleading comically, pointing with his whole arm across the street toward the cafe tables under the striped awning on the left.",
    "David points pleadingly toward the cafe tables, puts his palms together, begging, and nods hopefully.",
    "David asking to stop: pointing at the cafe.")
add("P8", "espresso", "p8c", "flo", [CSM, CSF, "@K_p7c"],
    SAME + "Medium two-shot at a round cafe table under the striped awning on the LEFT side of the street: David has dropped into a bentwood chair on the RIGHT, relieved, a tiny espresso cup in front of him; Margaret stands on the LEFT beside the table, laughing, one hand on the back of the other chair, not even sitting.",
    "David lifts the tiny espresso cup with a relieved sigh and sips; Margaret, still standing beside the table, laughs and shakes her head.",
    "The espresso stop: he sits, she is still on her feet.")
add("P8", "Best of all", "p8d", "flo", [CSM, CSF, "@K_p7c"],
    SAME + "Medium two-shot from the front in the street: Margaret on the LEFT and David on the RIGHT stand shoulder to shoulder, cheeks together, both beaming at a smartphone that Margaret holds up at arm's length in her left hand; her whole arm is in frame, fingers wrapped round the phone, the back of the phone toward the camera. The red dome is behind them. Each of them has exactly two hands; no other hands in the picture.",
    "They squeeze together cheek to cheek and grin at the phone Margaret holds up at arm's length; she presses the button with her thumb and they both laugh.",
    "'I was right beside him': the selfie, the two of them together. Her arm holds the phone; two people, four hands.")
add("P8", "smiling", "p8e", "flo", [CSM, CSF, "@K_p7c"],
    SAME + "Close over-the-shoulder shot: Margaret's left hand, with her striped sleeve and forearm in frame, holds the smartphone firmly, fingers wrapped round it; her right index finger touches the screen. On the screen: a photo of Margaret and David together, both smiling, in front of the red dome. David's shoulder leans in at the right edge. The phone is in the middle of the frame.",
    "Her finger swipes: the photo of the two of them slides away and another photo of the two of them together, smiling on a bridge, slides in; then a third; her hand holds the phone steady.",
    "Smiling in every single photo: photo after photo with both of them. Phone held in her hand.")
add("P8", "photo.", "p8f", "flo", [CSM, CSF, "@K_p7c"],
    SAME + "Medium close two-shot: Margaret on the LEFT and David on the RIGHT, heads together, looking down at the phone in her hands and laughing; he has an arm round her shoulders.",
    "They look at the phone together and laugh; David squeezes her shoulders and kisses the top of her head.",
    "The two of them, together, happy with the photos.")
# ============================== P9: the lesson and the offer ==============================
add("P9", None, "p9a", "flo", [CSM, HOKA, OURS, "@K_p7c"],
    SAME + "Medium shot: Margaret stands alone in the street on the LEFT of the frame, facing the camera, speaking warmly to the viewer; in her right hand she holds up ONE old flattened pale-pink HOKA shoe by its heel (the HOKA wordmark visible, the foam squashed flat). Her navy-blue shoes are on her feet. The cafe and the dome are behind her.",
    "She speaks warmly to the camera, lifts the old flattened pink shoe a little higher and gives it a rueful look, then looks back at the camera.",
    "To the viewer: she holds up the old flattened HOKA; the navy pair is on her feet.")
add("P9", "collapsing", "p9b", "flo", [HOKA],
    "Golden late-afternoon light. Close shot: a woman's two hands (navy-and-white striped sleeves) hold the old pale-pink HOKA shoe on its side, the HOKA wordmark visible, and her thumb pushes into the collapsed white foam under the heel, which folds like cardboard.",
    "Her thumb pushes into the collapsed heel foam: it folds flat like cardboard and stays; she squeezes the whole sole and it crumples.",
    "Collapsing foam: the HOKA's heel folding flat under her thumb.", "rival in hands (anchor: her hands)")
add("P9", "not your age", "p9c", "flo", [CSM, "@K_p7c"],
    SAME + "Close-up of Margaret on the LEFT of the frame, facing the camera, kind and sure, shaking her head a little, one finger raised.",
    "She shakes her head gently with a kind, knowing smile and raises one finger, speaking to the camera.",
    "'It's not your age': her face, kind and sure.")
add("P9", "structural", "p9d", "flo", [OURS, NAVY, CSM, "@K_p7c"],
    SAME + "Low close shot at street level in profile: Margaret's right navy-blue Ortho Stretch shoe planted on a big rounded cobblestone, her weight on it, cream trouser hem and ankle above; the thick white sole keeps its tall, curved arch on the stone. The shoe is in the middle of the frame.",
    "She rocks her full weight from heel to toe on the cobblestone and back: the sole keeps its height and its arch, steady on the stone.",
    "Real structural support: our sole holding its arch under her weight on a cobblestone (the same test the HOKA failed in p3c).", "ours on foot, profile under load (anchor: ankle, cobble)")
add("P9", "ComfortWear is", "p9e", "gift", [OURS],
    "A single tall vertical picture that fills the whole 9:16 frame from the top edge to the bottom edge: the real wooden table top runs all the way down to the bottom edge and real string lights fill the top; no blurred bands, no letterbox, no picture-in-picture. Medium close shot looking slightly down at the holiday table: the white shoe box with the red ribbon in the middle of the frame, its lid tilted up on one side by a woman's two hands in striped navy-and-white sleeves, the navy-blue pair visible inside in tissue paper. The purple pair stands on the table beside the box on the right.",
    "The two hands lift the lid away: inside lies the pair of navy-blue Ortho Stretch shoes in tissue paper; the string lights twinkle.",
    "The Holiday Sale: the gift box opens on the navy pair, the purple pair beside it.", "pack shot, both colours (anchor: hands, box)")
add("P9", "sixty percent", "p9f", "gift", [OURS, NAVY, PUR, "../../../brands/comfortwear/reference/shoe_grey_pink.png", "../../../brands/comfortwear/reference/shoe_black_white.png"],
    "The same holiday table and warm string lights: a row of four Ortho Stretch shoes of the same model standing side by side in three-quarter view among the pine sprigs: navy-blue, purple, grey with pink accents, black with white accents (each exactly as in its product photo). A woman's hand in a striped navy-and-white sleeve hovers over the row.",
    "The hand moves along the row of shoes, hesitates, and picks up the navy-blue one and turns it to show its side.",
    "Sitewide: a row of colours, a hand choosing. The offer lines are set by the edit above the shoes.", "pack shot, four colours (anchor: hand)")
add("P9", "backed by", "p9g", "gift", [OURS, NAVY, "@K_p9e"],
    SAME + "Close shot of the holiday table: the open white box with the navy-blue pair inside on the LEFT half of the frame; the RIGHT half of the table is clear wood with pine sprigs and soft lights behind (room for the guarantee badge). A woman's hand in a striped sleeve rests on the edge of the box.",
    "The hand lifts one navy shoe out of the box, turns it once and sets it down on the table in front of the box; the lights twinkle.",
    "The guarantee: the pair in its box, the certificate-style 30-day badge drawn beside it by the edit.", "pack shot (anchor: hand, box)")
add("P9", "Tap below", "p9h", "flo", [CSM, CSF, OURS, "@K_p7c"],
    SAME + "Medium wide shot up the street: Margaret on the LEFT walks away from the cafe up the cobblestone street toward the camera, pulling David, on the RIGHT, along by the hand; she is laughing and looking at the camera, he grins and lets himself be pulled. The upper third of the frame is sky and the red dome.",
    "Margaret walks toward the camera pulling David along by the hand, laughing; she points down toward the bottom of the frame with her free hand and nods to the camera.",
    "The closing beat: the opening reversed. She leads, he follows, she points down ('Tap below').", "ours on her feet (anchor: cobbles, full bodies)", lock=False)

# ---- keyframe corrections after the storyboard read-through (gate 5): each line is appended to that shot's keyframe prompt
FAR = " David, Ruth and the tour group are far away now, tiny figures by the arches at the back: nobody stands near Margaret and nobody watches her."
KFIX = {
 "p2f": " There are NO shoes anywhere in this picture: the bedside table holds only a lamp.",
 "p3a": " This is a LOW CLOSE shot of her two shoes only: the frame shows her legs from the knees down and the cobblestones, no faces." + FAR,
 "p3d": FAR, "p3f": FAR, "p3g": FAR,
 "p3e": " The frame shows only her legs from the knees down, seen from behind, on ordinary rounded cobblestones (no boulder, no bollard)." + FAR,
 "p5n": " Ruth's leg above the shoe is a bare ankle and calf below a NAVY-BLUE capri hem (not purple, not leggings).",
 "p6b": " On her feet she still wears her old flattened pale-pink HOKA shoes (she does NOT have the navy-blue shoes yet: the only navy-blue shoe in the picture is the photo on the phone screen).",
 "p6f": " ONE single tall vertical photograph: the paved path fills the lower two thirds from edge to edge and the lawn and trees continue behind the legs up to the top edge. Not a collage, no horizontal strip, no inset panel.",
 "p8b": " ONLY David is in this picture (Margaret is out of frame).",
 "h1b": " His mouth is closed in a gentle, apologetic smile; he is NOT speaking.",
 "p6c": " Both have closed mouths and calm smiles; nobody is speaking. The doctor looks down at the shoe in her hands.",
 "p6d": " His mouth is closed in a calm smile; he is not speaking; he looks at the shoe and the foot model, not at the camera.",
 "p9b": " ONLY the two hands and the shoe are in this picture, large and close; behind them just the blurred honey-coloured Florence street continuing to the top and bottom edges of ONE single tall vertical photograph (not a collage, no blurred bars, no inset panel, no table).",
}
S = [(a, b, c, d, e, f + KFIX.get(c, ""), g, h, i) for a, b, c, d, e, f, g, h, i in S]
# ---- motion prompts reworded after Veo refused them (no talking verbs; refusals cost nothing)
MFIX = {
 "h1b": "The man gives a small, kind, apologetic smile, tilts his head and gestures back over his shoulder with his thumb; his other hand rests on her shoulder; the group walks on behind him.",
 "p5b": "She leans forward with an open hand, eyebrows raised, curious, then tips her head and waits.",
 "p5f": "The woman in coral leans forward, points down at the flattened pink shoes on the tiles and shakes her head with a knowing smile; the other woman looks down at them.",
 "p6c": "The doctor silently turns the navy shoe in her hands to show its side and presses the arch of the sole with her thumb; the man beside her watches the shoe. Nobody speaks; mouths stay closed.",
 "p6d": "The man silently points his pen at the arch of the foot model, then at the arch of the navy shoe's sole. He does not speak; his mouth stays closed.",
 "p8b": "The man points toward the cafe tables, puts his palms together in a pleading gesture and nods hopefully.",
 "p9c": "She shakes her head gently with a kind, knowing smile and raises one finger.",
 "p3c": "The woman's weight presses down on the shoe: the thick white sole compresses thinner and flatter under the heel, like a pressed sponge, and stays thin and creased when the heel lifts a little. The sole keeps its smooth shape: no bubbles, no bulges, no inflating.",
 "p5m": "She lifts the fronts of both purple shoes a little off the tiles and sets them down again, twice, then rocks both feet gently side to side. The shoes stay closed and whole and keep their design the entire time.",
 "p9g": "The hand gently turns the open box a little toward the camera and smooths the tissue paper; the navy-blue shoes stay in the box, unchanged; the string lights twinkle.",
 "h1b": "The man silently tilts his head with a gentle closed-mouth smile and points back over his shoulder with his thumb; the group walks on behind him. He does not speak.",
}
S = [(a, b, c, d, e, f, (MFIX[c] + (LOCK if LOCK in g else "")) if c in MFIX else g, h, i) for a, b, c, d, e, f, g, h, i in S]
SID = [s[2] for s in S]; assert len(SID) == len(set(SID)), "duplicate ids"
KLING = ("h1b", "p6c", "p6d")
MASTERS = "h1a h3a p1c p2a p5a p6a p6c p6e p7a p7c p7f p9e".split()      # Nano Banana Pro 2K; coverage shots take their master as a reference
SHEETS = [
 {"id": "cs_m", "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "refs": [NAVY],
  "prompt": "Pixar-quality 3D animated feature film character model sheet, ORIGINAL character, appealing stylized proportions, soft subsurface skin shading, expressive eyes, clean neutral light-gray studio background, soft 3-point lighting. No text, no labels. "
            "ONE character, Margaret, " + MB + ", a warm retired teacher, shown in three outfits with exactly the same face, hair and body. "
            "LEFT, outfit one (Rome): an olive linen short-sleeve button shirt, cream trousers, a tan leather crossbody bag on a strap across her chest, and pale-pink HOKA Bondi max-cushion running shoes (very thick rounded white foam midsole, pale-pink mesh upper, HOKA wordmark on the side, white laces): full-body front view and full-body side view. "
            "MIDDLE, outfit two (home): a soft lilac cardigan over a white T-shirt, blue jeans, grey socks, no bag: full-body front view. "
            "RIGHT, outfit three (Florence): a navy-and-white striped boat-neck top, cream trousers, the same tan crossbody bag, and on her feet the exact shoe from the product photo reference (navy-blue stretch-knit sock-style slip-on sneaker, bright-blue collar lining, bright-blue square-dot panel on the side, black bungee laces with a round toggle, thick white rocker midsole with a wavy side, black lug outsole): full-body front view and full-body side view. "
            "Along the bottom: four head close-ups: radiant joy, wincing pain, holding back tears, a kind sure smile."},
 {"id": "cs_fam", "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "refs": [PUR],
  "prompt": "Pixar-quality 3D animated feature film character model sheet, ORIGINAL characters, appealing stylized proportions, soft subsurface skin shading, clean neutral light-gray studio background. No text, no labels. TWO characters. "
            "LEFT HALF: David, 63, tall with a soft build, neat silver hair, wire-rimmed glasses, a kind face, a sky-blue polo shirt, khaki shorts, grey sneakers, a camera on a strap around his neck: full-body front view, full-body side view, and two head close-ups (kind and apologetic; out of breath and laughing). "
            "RIGHT HALF: Ruth, a sprightly 72-year-old woman, short white pixie haircut, bright blue eyes, laugh lines, upright energetic posture, a bright coral windbreaker, navy capri trousers, a small tan backpack, and on her feet the exact shoe from the product photo reference (purple stretch-knit sock-style slip-on sneaker with a white collar lining, a white square-dot panel on the side, purple bungee laces with a round toggle, a thick white rocker midsole with a wavy side, a black lug outsole): full-body front view, full-body side view, and two head close-ups (a knowing smile; laughing)."},
 {"id": "prop_hoka", "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "refs": [],
  "prompt": "Pixar-quality 3D animated film prop model sheet on a clean neutral light-gray studio background: HOKA Bondi max-cushion running shoes, faithful to the real shoe's design, drawn in a stylized 3D animated-film look: a very thick, tall, rounded white EVA foam midsole with the Bondi's smooth rocker shape and sculpted side walls, a pale-pink engineered-mesh upper with white overlays, white flat laces, a padded heel collar with a pull tab, and the HOKA wordmark logo in capital letters clearly readable on the outer side of the upper. "
            "TOP ROW, the new shoe: outer side view, three-quarter front view, top view looking straight down. BOTTOM ROW, the SAME shoe worn out and flattened: outer side view and view from behind, the white foam midsole squashed down to half its height, creased and sagging, flat as cardboard under the heel, the upper a little dusty. No other text, no labels."},
 {"id": "prop_on", "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "refs": [],
  "prompt": "Pixar-quality 3D animated film prop model sheet on a clean neutral light-gray studio background: one pair of On Cloud running shoes (On Running Cloud 5 style), faithful to the real shoe's design, drawn in a stylized 3D animated-film look: a white engineered-mesh upper with light-grey overlays, elastic speed laces, and the distinctive CloudTec sole made of a row of separate hollow cloud-shaped rubber pods with holes right through them, and the small 'On' logo on the outer side of the upper. Shown three times in a row: outer side view, three-quarter front view, and the sole seen from below. No other text, no labels."},
 {"id": "prop_ours", "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "refs": [NAVY, PUR],
  "prompt": "Pixar-quality 3D animated film prop model sheet on a clean neutral light-gray studio background, faithful to the product photos (first reference: the navy-blue shoe; second reference: the same model in purple). TOP ROW: the navy-blue shoe exactly as in the first photo (navy stretch-knit sock-style slip-on upper with a heel pull loop, bright-blue collar lining, a bright-blue square-dot panel on the side, black elastic bungee laces with a round toggle, a thick white rocker midsole with a wavy sculpted side, a black lug outsole) shown as: outer side view, three-quarter front view, top view looking straight down (showing the wide rounded toe box), and view from behind. "
            "BOTTOM ROW: the same four views of the same shoe model in purple with a white collar lining, a white square-dot panel and purple bungee laces with a round toggle. Same stylized 3D film look, true to the real shoe's shape and details. No text, no labels."},
]
if __name__ == "__main__":
    G = P / "gen3"; G.mkdir(exist_ok=True); kf, vid = [], []
    for sec, anchor, sid, set_, refs, k, m, see, prod in S:
        master = sid in MASTERS
        kf.append({"id": "K_" + sid, "kind": "image", "model": "nano-banana-pro" if master else "nano-banana-2", "res": "2K", "prompt": K(set_, k), "refs": refs})
        if sid in KLING:      # Veo 3.1 Lite and Fast refused these (audio) five times; Kling 3.0 pro, no sound, 5 s
            vid.append({"id": "V_" + sid, "kind": "video", "model": "kling-3.0/video", "first": "@K_" + sid, "prompt": m + MT,
                        "input": {"image_urls": ["@first"], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False}})
        else:
            vid.append({"id": "V_" + sid, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "1080p", "first": "@K_" + sid, "prompt": m + MT})
    kf.sort(key=lambda j: j["id"][2:] not in MASTERS)
    json.dump(SHEETS, open(G / "jobs_sheet.json", "w"), indent=1); json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    T = {r["id"]: r["text"] for r in json.load(open(P / "edit" / "vo_script.json"))}
    md = ["# COM471 v3 script table: line by line, what the viewer must see", "",
          "Copy: StefanBrain's v2 script, unchanged. Every shot is an animated clip (Veo 3.1 Lite from a Nano Banana keyframe), one clip per shot, locked camera unless the shot follows a walk. "
          "Ruth wears the purple pair; Margaret's pair is navy-blue; her old shoes are HOKA Bondis (pale pink), with an On Cloud pair in the suitcase.", "",
          "| Line | Words the shot starts on | Shot | Set | What the viewer must SEE (who, doing what, where, which shoes) and what it proves | Product shot type and scale anchor |", "|---|---|---|---|---|---|"]
    for sec, anchor, sid, set_, refs, k, m, see, prod in S:
        md.append(f"| {sec} | {'(line start) ' + ' '.join(T[sec].split()[:5]) + ' …' if not anchor else '… ' + anchor + ' …'} | {sid} | {set_} | {see} | {prod} |")
    md += ["", "## The lines in full", ""] + [f"- **{k}**: {v}" for k, v in T.items()]
    (P / "edit" / "script_table.md").write_text("\n".join(md) + "\n")
    from collections import Counter
    n = Counter(s[3] for s in S)
    (P / "edit" / "scene_bible.md").write_text("# COM471 v3 scene bible\n\nNobody and nothing appears, vanishes, changes seat or changes hands between shots unless a shot shows it happen. "
        "Ruth wears the purple pair; Margaret's pair is navy-blue. Margaret is on the left of every two-shot. Anchor scenes are covered by a wide, each face and inserts; memory locations get 1 to 3 shots.\n\n"
        + "\n".join(f"- **{k}** ({ROLE.get(k, 'memory')}, {n[k]} shots): {v}" for k, v in BIBLE.items()) + "\n")
    print(len(S), "shots;", len(MASTERS), "masters; per set:", dict(n), "; product-typed shots:", sum(1 for s in S if s[8]))
