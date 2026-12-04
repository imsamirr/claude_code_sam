"""COM480 v2 scene direction (Claude), rebuilt after the user's Loom review of v1 (2026-12-03) on animation_kie.md "Production rules after the Loom review".
Every shot is an animated clip of the action its lyric line names. No stills, no punch-ins. One clip per shot.
SHOTS rows: (line, anchor words or None, id, set, refs, keyframe prompt, motion prompt, what the viewer must see)
python edit/scenes480v2.py            -> gen3/jobs_kf.json, gen3/jobs_vid.json, edit/script_table.md, edit/scene_bible.md
"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized original characters, soft subsurface shading, warm cinematic lighting, natural depth of field. "
      "One continuous full-frame picture from top to bottom (no bands, no borders, no split screen, no inset pictures). People and objects are at true, natural scale to the room around them. "
      "The key action sits in the upper two-thirds and the floor or ground continues naturally to the bottom edge. Every person, hand, arm, leg and foot has deep brown skin (a Black family). No captions, no watermarks. ")
MT = (" Pixar-style 3D animation. Keep every character, body shape, outfit, shoe and prop exactly as in the first frame for the whole clip: nothing appears, nothing disappears, nothing changes hands unless described. "
      "Feet stay on the ground, bodies never pass through furniture. Natural, continuous motion from the first frame to the last, no freeze. No on-screen text, no subtitles. Quiet ambient sound only, no speech, no voices.")
LOCK = " Locked-off camera, no camera movement."
CSL, CSF, HOKA, OURS = "gen3/cs_lou.png", "gen3/cs_fam.png", "gen3/prop_hoka.png", "gen3/prop_ours.png"
NAVY, PUR, TREAD = "../../../brands/comfortwear/reference/shoe_navy_blue.png", "../../../brands/comfortwear/reference/shoe_purple.png", "gen3/ref_tread.png"

# ---------------- characters ----------------
BODY = ("a clearly plus-size Black woman in her mid-forties, about 300 pounds, with a very large round body, a big soft belly, very wide hips, thick arms and thick legs, a soft double chin and full round cheeks "
        "(exactly the same very large body as on her character sheet), shoulder-length natural coily black hair held back by a mustard-yellow headband")
HK = ("white-and-light-blue HOKA Bondi max-cushion running shoes exactly as on the HOKA prop sheet (very thick rounded white foam midsole, light-blue mesh upper, the HOKA wordmark logo on the side, white laces)")
NV = ("the navy-blue Ortho Stretch shoes exactly as on the product sheet and product photo (navy stretch-knit sock-style slip-on upper with a heel pull loop, bright-blue collar lining, bright-blue square-dot panel on the side, "
      "black elastic bungee laces with a round toggle, thick white rocker midsole with a wavy sculpted side, black lug outsole)")
PP = ("the purple Ortho Stretch shoes exactly as on the product sheet and product photo (purple stretch-knit sock-style slip-on upper, white collar lining, white square-dot panel on the side, purple bungee laces with a round toggle, "
      "thick white rocker midsole with a wavy sculpted side, black lug outsole)")
LB = "Louise (from her character sheet, outfit one: " + BODY + ", a loose dusty-blue long T-shirt, charcoal-grey leggings, and on her feet " + HK + ")"
LBARE = "Louise (from her character sheet: " + BODY + ", a loose dusty-blue long T-shirt and charcoal-grey leggings)"
LS = LBARE[:-1] + ", plain grey house slippers on her feet)"
LN = LBARE[:-1] + ", and on her feet " + NV + ")"
LA = "Louise (from her character sheet, outfit two: " + BODY + ", a coral-orange wrap top, dark indigo ankle-length leggings, and on her feet " + NV + ")"
D = "her 15-year-old daughter (from the family sheet: slim, long box braids in a high ponytail with yellow beads, sunflower-yellow T-shirt, light denim shorts, white canvas sneakers)"
DPJ = "her 15-year-old daughter (from the family sheet: slim, long box braids in a high ponytail with yellow beads) in yellow-striped pyjamas, barefoot"
HB = "her husband (from the family sheet: around fifty, broad with a soft belly, bald head, short salt-and-pepper beard, rectangular glasses, teal polo shirt, khaki trousers, brown loafers)"
HPJ = "her husband (from the family sheet: around fifty, broad with a soft belly, bald head, short salt-and-pepper beard, rectangular glasses) in blue-striped pyjamas"
C = ("her cousin (from the family sheet: a stylish plus-size woman in her mid-forties with a curvy full figure, long thin goddess braids to her waist with gold cuffs, large gold hoop earrings, "
     "an emerald-green wide-leg jumpsuit with a gold belt, and on her feet " + PP + ")")

# ---------------- scene bible (floor plans; nothing appears, vanishes or changes seat unless a shot shows it) ----------------
BIBLE = {
 "park": "PARK, sunny afternoon. A pale gravel walking path crosses the BACK of the picture from right to left and curves away to the back left between lawns. In the FOREGROUND, on the GRASS well beside the path (never on the gravel), "
         "stands a big old oak tree on the right; in its shade on the grass sits ONE green folding camp chair facing left. Three steps behind the chair, also on the grass, is a wooden picnic table with a red cooler, and a second green folding camp chair leans folded against it. "
         "Present the whole scene: Louise SEATED in the chair (she never stands in this scene), her daughter (standing; she leaves along the path in L03 and is only on the path after that), her husband (standing at the picnic table until L04, "
         "then seated in the second chair on Louise's right, close beside her, for the rest of the scene), and a family group of five relatives (a grandmother in a lilac dress, an uncle in a white shirt, an aunt in a pink blouse, two small boys in red and blue) on the path, walking away.",
 "home": "LOUISE'S KITCHEN, evening lamplight, butter-yellow walls, white cabinets. A ROUND WOODEN TABLE with four wooden chairs stands in the centre and is visible in every kitchen shot. The stove and counter run along the LEFT wall, the sink with a mop and a yellow bucket and a small wet patch on the floor tiles is on the BACK wall, "
         "and the back door with a doormat is on the back wall at the RIGHT. A wall calendar hangs beside the back door.",
 "bed": "LOUISE'S BEDROOM: a double bed with a grey quilt, a bedside table on the right with a small round retro alarm clock with two bells and a lamp, a window with pale curtains.",
 "street": "LOUISE'S STREET at dawn: a straight pale concrete sidewalk with one long crack across a slab, white picket fences with square posts along small front lawns on the right, the road on the left, street lamps still lit, soft pink-blue light. "
           "Louise walks alone. Pain here is FOOT pain only: the right heel.",
 "bath": "LOUISE'S BATHROOM at dawn: pale-green tiles, a white bathtub along the right wall, a sink with a tap on the left, a folded white washcloth, a window with grey light, the door on the left.",
 "front": "LOUISE'S HOUSE FRONT at night: a blue-grey wooden house with a covered porch, three wide wooden steps with a white handrail, a warm porch light, a white front door, a concrete path to the kerb.",
 "hall": "LOUISE'S HALLWAY at night: warm lamps, a staircase on the left, the open front door behind, a wooden floor, an arch into the kitchen ahead.",
 "kit": "THE KITCHEN TALK, same kitchen as 'home', evening. Fixed positions: the round wooden table is in the centre; the cousin's big patterned tote bag sits ON the table from the moment she enters. The cousin sits on the chair at the LEFT of the table and Louise on the chair at the RIGHT, both turned toward each other with the table edge between and behind them. "
        "The pair of HOKA shoes starts on the doormat by the back door; the cousin picks ONE up in L23 and holds it until she sets it on the table in L28, where it stays. Louise is in house slippers until she puts on the navy-blue pair in L33; the cousin wears the purple pair the whole time. "
        "The navy-blue pair comes out of the tote in L32 and goes from the cousin's hands into Louise's hands in the same shot.",
 "mem": "A MEMORY of an earlier visit, shown in soft faded grey-brown tones: a living room with a floral sofa, an old floor lamp and a rug.",
 "walk": "THE MORNING WALKS, weeks one and two: the same street as 'street' in brighter sunrise light. Louise in outfit two and the navy-blue shoes walks STRAIGHT down the middle of the sidewalk, upright and confident, arms swinging, never touching or veering toward the fence.",
 "yard": "LOUISE'S HOUSE FRONT in morning sun (same house as 'front'): the living-room window is to the left of the front door and looks onto the lawn and the sidewalk.",
 "dinner": "SUNDAY DINNER: the same kitchen in bright afternoon sun, opening on the right into a dining room with a long wooden table set for twelve; relatives arrive and sit. Louise is on her feet the whole scene in outfit two, an apron and the navy-blue shoes.",
 "stroll": "THE PARK WALK, golden hour then dusk: the same park path as 'park'. Louise (outfit two, navy-blue shoes) on the LEFT, her husband on the RIGHT, walking hand in hand on the gravel path; they stop under the same old oak.",
 "cook": "THE REUNION COOKOUT, golden hour, the same park and the same oak as 'park': the same green folding camp chair stands on the grass in the oak's shade beside the path. On the lawn to the LEFT: a smoking barrel grill tended by the uncle in a white shirt and apron, picnic tables with checked cloths, paper lanterns and bunting from the oak, a party speaker on a picnic table, "
         "relatives dancing on the lawn. Louise wears outfit two and the navy-blue shoes; the daughter her yellow T-shirt; the husband his teal polo; the cousin in emerald green dances among the relatives in her purple shoes.",
}
def K(set_, text): return ST + BIBLE[set_] + " THIS SHOT: " + text
SAME = "Same place, same light, same people, same outfits and the same positions as in the reference scene picture. "

S = []
def add(line, anchor, sid, set_, refs, kf, motion, see, lock=True): S.append((line, anchor, sid, set_, refs, kf, motion + (LOCK if lock else ""), see))

# =====================================================================================================================
# VERSE 1 + CHORUS: the park (hook)
# =====================================================================================================================
add("L01", None, "01a", "park", [CSL, CSF, HOKA], "Wide shot from the lawn. " + LB + " sits heavily in the green folding camp chair on the grass under the oak, clearly seated, her face sad, one hand on her right knee. On her left stands " + D + ", holding her mother's other hand with both hands and leaning back toward the path, pleading. Behind them at the picnic table stands " + HB + ", watching quietly, one hand on the folded second chair. On the gravel path at the back, the five relatives walk away to the left.",
    "The girl tugs her seated mother's hand and nods toward the path, pleading; the mother stays seated, slowly shakes her head with a sad forced smile and rubs her right knee; behind them the father watches with concern; on the path the relatives keep walking away.",
    "Frame 1 is the conflict: the daughter tugging the hand of her SEATED mother (chair on the grass beside the path), father behind at the picnic table, family walking away. Hokas on her feet.")
add("L01", "Mama", "01b", "park", [CSF, CSL, "@K_01a"], SAME + "The camera is now over the seated mother's shoulder. Close on " + D + " STANDING upright on her feet (not kneeling, not crouching) in front of the chair, eyebrows raised, pleading down at her mother, holding her mother's hand. In the near foreground at the right edge: the back of the seated mother's head with the mustard headband and her large dusty-blue shoulder, clearly lower than the girl because she is sitting. The path and the walking relatives are behind the girl.",
    "The girl pleads with big eyes, gives the hand a little tug and tilts her head toward the path behind her; the seated mother's head shakes slightly.",
    "The daughter asking; the mother's head and shoulder low in the foreground prove she is sitting.")
add("L01", "sittin", "01c", "park", [CSL, HOKA, "@K_01a"], SAME + "The camera is now in front of the mother. Medium full shot of " + LB + " seated in the green folding camp chair on the grass, her whole very large body and the chair visible, shoulders slumped, eyes down, one hand rubbing her right shin just above her HOKA shoe; her daughter's arm in yellow still holds her other hand from the left edge.",
    "She sits heavily in the chair, looks down at her feet, sighs, and rubs her sore right shin and ankle above the shoe; her shoulders sink; she glances up to the left with sad eyes and looks down again.",
    "Her in that chair, acting sad, hand going to the sore foot. The whole chair and her whole body are in frame.")
add("L02", None, "02a", "park", [CSF, CSL, "@K_01a"], SAME + "Seen from just behind the mother, who is SITTING in the green folding camp chair (she is NOT standing): in the right foreground we see the green fabric backrest of the chair with the back of her head, headband and broad shoulders above it, her head no higher than the standing girl's chest. " + D + " stands on the left, turned half toward the path, one arm stretched out pointing at the five relatives who walk away along the gravel path at the back, looking back at her mother.",
    "The girl points at the relatives walking along the path and beckons with her whole arm, bouncing on her toes; on the path the relatives stroll away, one small boy skipping.",
    "The family walking round the park, the daughter pointing at them, the mother seated in the foreground.")
add("L02", "I want", "02b", "park", [CSF, "@K_01a"], SAME + "Close-up of " + D + " standing in front of the chair, bending forward a little toward her seated mother, both hands pressed together under her chin, begging with a hopeful little smile; the path and relatives soft behind her; in the bottom right corner, low in the frame, the top of the seated mother's headband and coily hair.",
    "She presses her hands together and begs with a hopeful smile; when no answer comes her smile fades into a small disappointed pout and her hands drop.",
    "The daughter's 'I want you there', then her disappointment.")
add("L03", None, "03a", "park", [CSL, HOKA, CSF, "@K_01a"], SAME + "Medium shot from the front-left: " + LB + " seated in the folding chair on the grass, one hand raised in a bright little wave toward the left, a brave forced smile, sad eyes. In the left foreground, walking away from the chair toward the path with her back to the camera, " + D + " looks back over her shoulder.",
    "The daughter walks away toward the path, looking back; the seated mother waves with a bright brave smile until the girl turns away, then the wave slows and the smile slips.",
    "She waves from her seat; we SEE the daughter leave toward the path.")
add("L03", "like I", "03b", "park", [CSL, CSF, HOKA, "@K_01a"], SAME + "Wide shot: on the gravel path at the back left " + D + " jogs to catch up with the five relatives; in the foreground on the grass " + LB + " sits alone in the folding chair under the oak, seen from behind and the side, looking after them, one hand still half raised; " + HB + " stands at the picnic table behind her, looking at her.",
    "On the path the girl catches up with the relatives and they walk on; the seated mother lowers her hand into her lap and keeps watching them, pretending to enjoy the view; behind her the father picks up the folded chair.",
    "Her view from the seat: the family on the path, daughter now with them. Father still at the table, picking up the second chair.")
add("L04", None, "04a", "park", [CSL, CSF, "@K_01a"], SAME + "Wide shot from the front: " + HB + " walks across the grass from the picnic table toward his seated wife, carrying the second green folding camp chair half unfolded in both hands. " + LB + " sits in her chair on the left of him, looking down at her lap. The daughter is no longer here; the path behind is empty except for the far relatives.",
    "He walks the last steps across the grass, unfolds the second folding chair and sets it down on the grass right beside hers on her right side, and lowers himself into it.",
    "The husband carries the chair over and sets it beside hers, on the grass: we see where he and the chair come from.")
add("L04", "Somehow", "04b", "park", [CSL, CSF, "@K_04a"], "Same park, light and outfits as the reference picture. Medium two-shot from the front: " + LB + " seated in the left folding chair, eyes down, smile gone; " + HB + " seated in the right folding chair close beside her, leaning toward her, looking at her face with quiet understanding. Both chairs on the grass under the oak.",
    "He looks at her and gives a small knowing nod; she keeps her eyes down, her chin trembles, and she glances at him and away.",
    "He knew: seated beside her, reading her face.")
add("L05", None, "05a", "park", [CSL, CSF, "@K_04b"], SAME + "Closer two-shot from the front at chest height: the two seated side by side; his hand is reaching across the armrests for her hand, which lies on her lap; both their faces in the upper part of the frame, hers looking down at the hands.",
    "His hand takes hers and folds around it; she looks down at their hands, breathes in and squeezes back.",
    "He takes her hand (both people in frame, hands in the middle).")
add("L05", "I leaned", "05b", "park", [CSL, CSF, "@K_04b"], SAME + "Medium two-shot from the front: she is leaning sideways out of her chair toward him, her head coming to rest on his shoulder, their hands joined on the armrest between the two folding chairs; he tilts his head toward hers.",
    "She leans her head onto his shoulder and closes her eyes; he rests his cheek on her hair and strokes her hand with his thumb.",
    "She leans into his side.")
add("L06", None, "06a", "park", [CSL, CSF, "@K_04b"], SAME + "Seen from behind the two folding chairs: the backs of the seated couple, her head on his shoulder, his arm now around her broad shoulders; beyond them the lawn, the gravel path and the far relatives walking.",
    "He holds her and sits perfectly patient; her shoulders shake once with a quiet sob and settle; leaves move in the oak above.",
    "He lets her have her minute: from behind, the two of them and the path they are not on.")
add("L06", "while I", "06b", "park", [CSL, CSF, "@K_04b"], SAME + "ONE single close-up picture filling the whole frame: Louise's round face resting on her husband's teal shoulder (his bearded chin and glasses at the top right), eyes closed, a tear on her cheek, mustard headband, the neckline of her dusty-blue T-shirt at the bottom; soft green park blur behind. No chairs or legs visible.",
    "A tear rolls down her cheek, her chin trembles and she breathes out slowly; his hand comes up and gently wipes her cheek.",
    "Her crying, close.", lock=False)
add("L07", None, "07a", "park", [CSF, CSL, "@K_04b"], "Same park, light and outfits as the reference picture. Seen from behind the two seated parents (their heads and shoulders low in the foreground, hers with the mustard headband on the left, his bald head on the right): out on the gravel path, at a distance, " + D + " has stopped and turned back toward them, hands cupped at her mouth, calling; the relatives wait a little further along the path.",
    "On the path the girl calls back to them and waves an arm, asking one more time; in the foreground the mother's head shakes gently and she lifts a hand to wave her on.",
    "The daughter is ON THE PATH now, calling back; the parents are seated in the foreground.")
add("L07", "I’ll sit", "07b", "park", [CSL, CSF, "@K_04b"], SAME + "Medium two-shot from the front: Louise seated in her folding chair calls out toward the left with one hand raised, waving the others on with a brave smile; her husband seated close on her right, holding her other hand, watching her.",
    "She calls out and waves them on with a brave bright smile, then pats the armrest of her chair twice as if to say she is staying right here; her husband squeezes her hand.",
    "'I'll sit right here': she waves them on and pats her chair.")
add("L08", None, "08a", "park", [CSF, "@K_04b"], "Same park and light as the reference picture. Medium shot on the gravel path: " + D + " walks backwards along the path facing the camera, blowing a big kiss with one hand, smiling; the five relatives walk ahead of her, away from the camera; lawn and trees around.",
    "She blows a big kiss toward the camera with her whole arm and waves, still walking backwards, then turns around and jogs after the relatives.",
    "She blows a kiss from the path.")
add("L08", "till the", "08b", "park", [CSF, CSL, "@K_04b"], "Same park, light and outfits as the reference picture. Wide shot from behind the two seated parents (their heads and the tops of the folding chairs low in the foreground): far along the gravel path the daughter in yellow and the relatives reach the bend where the path curves behind trees.",
    "The girl and the relatives walk around the bend of the path and disappear behind the trees; the path is empty; in the foreground the mother's hand slowly lowers.",
    "The path curves clear: they go out of sight while the parents stay seated.")
add("L09", None, "09a", "home", [CSL], "Medium shot at the wall calendar beside the back door, seen from her side: " + LS + " stands at the calendar holding a red marker, drawing a circle around one day square low on the page; the calendar shows only a plain grid of day squares with small numerals (no words). The round kitchen table is behind her.",
    "She draws a firm red circle around the day square, then counts back up the rows of weeks with the marker tip, tapping each row: six taps.",
    "The deadline: she circles the cookout day and counts six weeks.")
add("L09", "I wanted", "09b", "home", [CSL, "@K_09a"], SAME + "Close-up of Louise's face in profile at the calendar, the red marker still in her hand, looking at the circled square with a wistful half smile, kitchen lamp glow on her cheek.",
    "She looks at the circled day, and her head and shoulders begin to sway gently side to side as if she hears a song; a small hopeful smile grows.",
    "'I wanted one dance': her face, swaying to a song only she hears. No cut-in from another scene.", lock=False)
add("L10", None, "10a", "home", [CSL, CSF, "@K_09a"], SAME + "Louise stands at the kitchen sink window on the back wall, seen from behind and the side, one hand on the counter, looking out through the window into the evening back yard, where " + D + " practises a dance step alone on the lawn under a yard light.",
    "Outside the window the girl practises a dance step, spins and laughs at herself; inside, the mother watches her with one hand on the counter and lifts her sore right heel off the floor.",
    "Next time she asks: the daughter dancing outside, the mother watching from inside, heel lifted.")
add("L10", "I wanted", "10b", "home", [CSL, "@K_09a"], SAME + "Close-up of Louise's face at the window, lit by the yard light, eyes set, jaw firm, a determined look, her reflection faint in the glass.",
    "Her wistful look hardens into determination; she nods once, slowly, and presses her lips together.",
    "'I wanted that chance': the decision on her face.", lock=False)

# =====================================================================================================================
# VERSE 2: the Hokas, two blocks
# =====================================================================================================================
add("L11", None, "11a", "bed", [CSL, HOKA], "Evening, bedside lamp on. " + LBARE + ", barefoot, sits on the edge of her bed with an open shoebox on her wide lap, lifting out a brand-new pair of " + HK + " with both hands, looking at them with real hope. Her whole seated body is in frame.",
    "She lifts the pair of thick-soled running shoes out of the box, turns one in her hands to look at its side, and smiles with hope.",
    "She bought the Hokas: the real Bondi shape and logo, in her hands, at true size.")
add("L11", "thick", "11b", "bed", [HOKA, CSL, "@K_11a"], SAME + "Close shot over her lap: her two hands hold one HOKA Bondi shoe in side view above the open box on her knees (her dusty-blue T-shirt and the grey quilt behind), her thumbs squeezing the very thick white foam midsole; the HOKA wordmark on the side is readable. The shoe is a normal shoe size in her hands.",
    "Her thumbs squeeze the thick white foam sole twice: it squashes in softly and springs back; she turns the shoe to look at the thick heel.",
    "The thick foam sole, squeezed by her own hands; the logo readable.")
add("L12", None, "12a", "bed", [CSL, HOKA, "@K_11a"], "Same bedroom, lamp on, night. " + LBARE + " sits on the edge of the bed, leaning to the bedside table, one hand winding the key on the back of the small round retro alarm clock, whose hands show six o'clock; the new HOKA shoes stand ready on the floor by her bare feet.",
    "She winds the alarm clock, sets it down on the bedside table facing her, taps its top, and reaches to switch off the lamp.",
    "She sets the clock for six; the Hokas wait by the bed.")
add("L12", "Two blocks", "12b", "street", [CSL, HOKA], "Full-body front view. " + LB + " walks straight toward the camera down the middle of the sidewalk with a determined, hopeful face, arms pumping. Her whole very large body and both HOKA shoes are visible.",
    "She walks straight toward the camera with determined steps and pumping arms, breathing steadily, eyes on the road ahead.",
    "Two blocks was the goal: her setting off, straight down the sidewalk, in the Hokas.")
add("L13", None, "13a", "street", [HOKA, "@K_12b"], SAME + "Low side view at sidewalk level: her two feet in the HOKA Bondi shoes mid-stride on the concrete beside the long crack, charcoal-grey leggings above, the HOKA logo readable on the side of the near shoe. The shoes are in the upper half of the frame.",
    "The shoes walk three steps along the slab; with each landing of the RIGHT heel the thick foam under it squashes flatter than before and the step gets shorter.",
    "Halfway down the second block: the Hokas' foam giving way under the right heel.")
add("L13", "that old", "13b", "street", [CSL, HOKA, "@K_12b"], SAME + "Full-body front view: Louise has stopped in the middle of the sidewalk, her face screwed up in a wince, standing on her LEFT leg with her RIGHT foot lifted so only the toe of the shoe touches the ground, looking down at her right heel; both arms out for balance. Her upper body is upright: only the right foot hurts.",
    "She stops mid-stride with a sharp wince, takes her weight off her right foot so the heel hovers off the ground, looks down at that heel and gingerly tries to put it down, wincing again.",
    "The heel pain comes back: ONE body part, the right heel; she winces at the foot.")
add("L14", None, "14a", "street", [CSL, HOKA, "@K_12b"], SAME + "Side-on medium wide shot: Louise has turned around to go home and limps from right to left along the fence, her right hand gripping the top of a white fence post, her right foot touching the ground only on its toes, her face tight. The row of square fence posts runs along the frame.",
    "Leaning on the fence post, she limps two small steps with her right heel kept off the ground, reaches for the next post and grips it.",
    "She leans on fence posts on the way back, limping on the same right foot.")
add("L14", "on the long", "14b", "street", [CSL, HOKA, "@K_12b"], SAME + "Wide shot from behind her: Louise limps away from the camera along the long line of white fence posts toward a distant blue-grey house, small steps, right hand on a post, right heel raised; the long sidewalk stretches ahead.",
    "She limps slowly away from the camera, from one fence post to the next, right heel never touching down, the long sidewalk still ahead of her.",
    "The long walk back: how far home is.")
add("L15", None, "15a", "bath", [CSL, HOKA], "Medium full shot: " + LB + " lowers herself onto the edge of the white bathtub, one hand on the tub rim, exhausted, the HOKA shoes still tied on both feet, her right foot held off the floor.",
    "She lowers herself heavily onto the edge of the tub with a long breath out, keeping her right foot off the floor, and bends forward toward her shoes.",
    "She sits on the edge of the tub with the shoes still tied on.")
add("L15", "shoes", "15b", "bath", [CSL, HOKA, "@K_15a"], SAME + "Closer shot, from her knees down to the floor with her hands in frame and her bent face at the top: seated on the tub edge, she has her right ankle resting on her left knee and is pulling the still-tied HOKA shoe off her right heel with both hands, the laces still in a bow.",
    "Without untying the bow she works the shoe off her right heel and pulls it free, sock and all, and lets the still-tied shoe drop onto the tiles beside her left foot.",
    "Shoes still tied: she pulls the tied shoe off the sore foot. From here the sore foot is BARE.")
add("L16", None, "16a", "bath", [CSL, HOKA, "@K_15a"], SAME + "Medium shot: Louise sits on the edge of the tub with her BARE right foot resting on her left knee, pressing a folded wet white washcloth against the bare heel with one hand, wincing; the tap at the sink drips; one HOKA shoe lies on the floor tiles, still tied, the other is still on her left foot.",
    "She presses the cold wet cloth against her bare right heel, winces, eases, and holds it there, rocking slightly.",
    "Cold cloth on her BARE heel (the shoe is off, on the floor).")
add("L16", "and Lord", "16b", "bath", [CSL, "@K_15a"], SAME + "Close-up of Louise's face as she sits on the tub edge, tears on both cheeks, eyes squeezed shut, her free hand at her forehead, pale-green tiles behind.",
    "She cries with her eyes shut, shoulders shaking, and wipes one cheek with the back of her hand.",
    "'Lord, how I cried': her face.", lock=False)
add("L17", None, "17a", "bath", [CSF, CSL, "@K_15a"], SAME + "From inside the bathroom looking at the door on the left: the door is half open and " + DPJ + " leans in around it, sleepy, one hand on the door frame, looking toward her mother with a hopeful, worried face; in the right foreground the edge of the tub and her mother's shoulder.",
    "The girl pushes the door a little wider, leans in and tilts her head, asking a question with raised eyebrows.",
    "Her girl asking, at the bathroom door, early morning.")
add("L17", "Mama", "17b", "bath", [CSL, "@K_15a"], SAME + "Medium close shot of Louise on the tub edge turned toward the door on the left, quickly wiping her tears with the washcloth and forcing a smile, the bare foot still on her knee.",
    "She quickly wipes her eyes with the cloth, forces a bright smile toward the door and gives a small shake of the head.",
    "'Mama, you coming too?': she hides the tears and cannot say yes.")
add("L18", None, "18a", "bed", [CSL, HOKA, "@K_11a"], "Same bedroom in grey dawn light. " + LBARE + ", her right foot bare, limps in from the left carrying the pair of HOKA shoes by their laces in one hand, looking at the small round alarm clock with two bells on the bedside table.",
    "She limps two steps to the bedside table on her bare sore foot, looks at the alarm clock and picks it up in her free hand.",
    "The alarm that did no good: she limps back to it, shoes in her hand.")
add("L18", "if I", "18b", "bed", [CSL, HOKA, "@K_11a"], "Same bedroom in grey dawn light. " + LBARE + " sits slumped on the edge of the bed, the alarm clock in her hands on her lap, looking down at it; the pair of HOKA shoes lies dropped on the floor by her bare feet.",
    "She looks at the clock in her hands, shakes her head, lays it face down on the bedside table and lets her shoulders drop.",
    "'If I couldn't make it through': she puts the clock face down; the Hokas lie on the floor.")

# =====================================================================================================================
# VERSE 3: the cousin arrives
# =====================================================================================================================
add("L19", None, "19a", "front", [CSF, OURS, PUR], "Night. A yellow taxi stands at the kerb with its boot open; " + C + " has just stepped out and stands on the concrete path with a large rolling suitcase beside her and a travel bag on her shoulder, waving up at the house with a big grin. Her whole body and both purple shoes are visible, feet flat on the ground.",
    "She waves up at the house with a huge grin, grabs the handle of her rolling suitcase and starts walking up the path toward the porch steps with quick, easy steps; the taxi's boot lid closes behind her.",
    "The cousin has just flown in: taxi, suitcase, travel bag. She walks, feet on the ground.")
add("L19", "on a Friday", "19b", "front", [CSL, CSF, "@K_19a"], "Same house front, night and porch light as the reference picture. On the porch the white front door is swinging open and " + LS + " stands in the doorway holding the door, lighting up with a surprised, delighted smile, one hand going to her chest.",
    "The front door opens wide; she steps into the doorway on careful sore feet, sees who is on the path, gasps and breaks into a delighted smile, opening one arm.",
    "Friday night: Louise opens the door to her.")
add("L20", None, "20a", "front", [CSF, OURS, PUR, "@K_19a"], SAME + "Side view of the three wide porch steps: " + C + " climbs them carrying the big suitcase in one hand and the travel bag in the other, upright and strong, one purple shoe planted flat on the middle step and the other on the step below. Her whole body, both bags and both shoes are visible; the white handrail beside her.",
    "She climbs the three porch steps with a bag in each hand as if they weigh nothing, each purple shoe landing flat and firm on a step, and reaches the top.",
    "Two bags up the front steps: full body, both bags, feet planted on the steps (no floating).")
add("L20", "like she’d", "20b", "front", [CSL, CSF, OURS, "@K_19b"], "Same porch, night and porch light as the reference picture. In the open doorway " + C + " comes in through the front door with the suitcase in one hand, her other arm going around " + LS + " in a big hug; the travel bag hangs from her shoulder.",
    "She steps through the doorway with her suitcase, wraps her free arm around Louise and rocks her in a big laughing hug; Louise hugs back with both arms.",
    "She comes through the door with her luggage and hugs Louise.")
add("L21", None, "21a", "hall", [CSL, CSF], "A MEMORY, in soft faded grey-brown tones: a living room with a floral sofa and an old lamp. Two plus-size cousins sit side by side on the sofa, each with both bare feet in a plastic basin of steaming water on the rug: on the left the cousin with long thin braids, on the right Louise with her coily hair and headband; both lean back exhausted, worn sneakers kicked off on the rug.",
    "Both women sink back into the sofa with tired groans, wiggling their toes in the steaming water; they look at each other and laugh wearily.",
    "Last time: both of them soaking sore feet (memory look).")
add("L21", "soaked", "21b", "mem", ["@K_21a"], "The same living room, the same two women on the same sofa and the same faded grey-brown tones as the reference picture; the camera is now lower and closer. One simple picture: the two women's lower legs from the knees down, each woman with both bare feet in her own round basin of steaming water on the rug, the front edge of the floral sofa behind their calves. No faces. Nothing else in the picture.",
    "The two pairs of feet shift and wiggle in the steaming water; a hand reaches down and rubs one heel under the water.",
    "The feet soaking, moving in the water.")
add("L22", None, "22a", "hall", [CSF, CSL, OURS], "Medium shot just inside the open front door: " + C + " bends slightly and closes her hand around the raised handle of the big rolling suitcase, grinning back over her shoulder; behind her " + LS + " reaches for the same handle a moment too late, surprised.",
    "The cousin grabs the suitcase handle before Louise can, tips the suitcase onto its wheels and sets off down the hallway with it; Louise's hand is left in the air.",
    "She grabs the suitcase handle herself.")
add("L22", "kept right", "22b", "hall", [CSF, CSL, OURS, "@K_22a"], SAME + "Seen from behind Louise (her broad back and headband in the right foreground, slippers on her feet): the cousin strides away down the hallway toward the kitchen arch pulling the rolling suitcase, upright and light on her purple shoes, her braids swinging.",
    "The cousin walks briskly down the hallway with the suitcase rolling behind her, a bounce in every step; Louise follows slowly on sore feet, shaking her head.",
    "Kept right on beat: the cousin strides ahead; Louise, in pain, trails behind.")
add("L23", None, "23a", "kit", [CSF, CSL, OURS, "@K_42a"], "The SAME kitchen as in the reference kitchen picture (same butter-yellow walls, white cabinets, round table, back door, sink, mop and yellow bucket), now in evening lamplight. Wide shot of the whole kitchen: " + C + " has just come in through the hallway arch on the left, has set her big patterned tote bag on the round table, and has stopped, looking across the room at the doormat by the back door on the right, where a pair of white-and-light-blue HOKA shoes sits. " + LS + " comes in behind her. The round table with its four chairs is in the centre.",
    "The cousin sets her tote bag on the table, notices something across the room and walks around the table toward the back door, pointing at the shoes on the doormat; Louise follows a few steps behind.",
    "The kitchen is established: table and four chairs in the centre, tote on the table, the Hokas on the doormat. She sees them.")
add("L23", "Hokas", "23b", "kit", [HOKA, CSF, OURS, "@K_23a"], SAME + "Low shot at the doormat by the back door: the pair of HOKA Bondi shoes on the mat, their thick foam creased and crushed at the heels, the HOKA logo readable; beside them the cousin's two feet in purple Ortho Stretch shoes and emerald trouser hems; her hand is reaching down toward one shoe. A table leg and chair legs behind.",
    "The cousin's hand comes down, picks up one of the two shoes from the doormat by its heel and lifts it out of frame; the other shoe stays on the mat.",
    "Those Hokas by the kitchen door (real Bondi, logo, crushed heels); she picks ONE up.")
add("L24", None, "24a", "kit", [CSF, HOKA, CSL, "@K_23a"], SAME + "Medium shot by the back door: the cousin stands holding up ONE HOKA shoe in her right hand at chest height, one eyebrow raised, looking toward Louise, who stands on the right by the table with one hand on a chair back.",
    "The cousin holds the shoe up, turns it over to look at its crushed heel, raises an eyebrow and tilts her head at Louise, asking.",
    "'How far'd you get?': the cousin asking, the Hoka in her hand.")
add("L24", "heels", "24b", "kit", [CSL, "@K_23a"], SAME + "Only Louise is in this shot (the cousin is out of frame). Medium full shot of " + LS + " standing by the table with one hand gripping a chair back, her right foot lifted out of its slipper so the bare heel hovers off the floor, wincing a little, looking down at it.",
    "Holding the chair back, she eases her right heel out of the slipper, rolls the ankle with a wince and sets the foot down again gently.",
    "Her heels got sore: at home, out of shoes, she nurses the right heel.")
add("L25", None, "25a", "kit", [CSL, "@K_23a"], SAME + "Close-up of Louise by the table, sheepish, holding up two fingers, eyes sliding away to the side.",
    "She holds up two fingers with an embarrassed little shrug and looks away, then glances back.",
    "'Two blocks.'", lock=False)
add("L25", "She pulled", "25b", "kit", [CSF, HOKA, OURS, "@K_23a"], SAME + "Medium wide shot at the round table: the cousin, still holding the one HOKA shoe in her right hand, has her left hand on the back of the chair at the LEFT of the table and is pulling it out from under the table. Her tote bag is on the table. Louise stands at the right of the table.",
    "The cousin pulls the chair out from the table, turns it to face the other chair and sits down on it, the shoe still in her hand; her legs stay in front of the chair.",
    "She pulls up a chair FROM THE TABLE that has been there all along, and sits.")
add("L26", None, "26a", "kit", [CSF, CSL, HOKA, OURS, "@K_23a"], SAME + "Two-shot at the table: the cousin sits on the LEFT chair with the one HOKA shoe on her lap and pats the seat of the RIGHT chair, which she has turned toward her; Louise lowers herself toward that chair with both hands on the table edge, careful of her feet.",
    "The cousin pats the seat beside her; Louise takes hold of the table edge and lowers herself slowly and heavily onto the right chair, easing her sore feet out in front of her.",
    "'Come sit beside me': Louise sits down at the table, slowly, because she is the one in pain.")
add("L26", "Lemme", "26b", "kit", [CSF, CSL, OURS, PUR, "@K_26a"], "Same kitchen table, light, outfits and seats as the reference picture. Two-shot: the cousin, seated on the left, has crossed her right ankle over her left knee and points with her finger at the purple Ortho Stretch shoe on that raised foot; Louise, seated on the right, leans forward to look at it. The HOKA shoe now stands on the table next to the tote bag.",
    "The cousin wiggles her raised foot and taps the side of her purple shoe with one finger, proud; Louise leans in to look and raises her eyebrows.",
    "'Lemme show you my pair': the purple pair on the cousin's own foot. The Hoka is now on the table.")

# =====================================================================================================================
# VERSE 4: the swap at the kitchen table
# =====================================================================================================================
add("L27", None, "27a", "kit", [HOKA, CSF, CSL, "@K_26a"], SAME + "Medium close two-shot at the table, both women SEATED on their chairs (cousin left, Louise right), nobody else and no other hands in the picture: the cousin holds the HOKA Bondi shoe in her left hand above the table with its opening facing up and presses her right thumb down into the insole at the heel. The shoe is a normal shoe size in her hands; the HOKA logo is readable.",
    "The cousin pushes her thumb down into the heel of the insole: the soft foam gives way and her thumb sinks in deep; she holds it there.",
    "She presses her thumb into my shoe: a real shoe, real foam, sinking under a thumb.")
add("L27", "See how", "27b", "kit", [HOKA, CSF, CSL, "@K_26a"], SAME + "Close two-shot: the cousin tilts the HOKA shoe toward Louise so both look into it; a deep thumb-shaped dent stays pressed into the heel of the insole; Louise leans in, frowning at it.",
    "She lifts her thumb away and tilts the shoe toward Louise: the dent stays in the foam and does not spring back; Louise leans closer and her mouth falls open.",
    "'See how deep that goes?': the dent that stays, and Louise seeing it.")
add("L28", None, "28a", "kit", [CSF, HOKA, "@K_26a"], SAME + "Medium close-up of the cousin seated on the left, setting the HOKA shoe down on the table beside her tote bag with one hand and looking straight at Louise with a kind, serious, asking face.",
    "The woman in green lowers the shoe onto the table and rests her hands on her knee, tilting her head gently; she blinks and breathes, silent.",
    "'Now tell me how that feels': the question. The Hoka goes onto the table and stays there.")
add("L28", "by the time", "28b", "kit", [CSL, "@K_26a"], SAME + "Medium close-up of Louise seated on the right, listening, her eyes dropping to her own feet, one hand rubbing the top of her thigh, thinking of the walk home.",
    "She listens, looks down at her feet, lets out a breath and slowly nods, remembering.",
    "'By the time you're home': Louise's answer starting on her face.")
add("L29", None, "29a", "kit", [CSL, CSF, "@K_26a"], SAME + "Two-shot conversation at the table from slightly behind the cousin's shoulder: Louise, seated on the right, explains with both hands, palms up, a small bounce in them, an honest tired face; the cousin listens, nodding. The table, tote bag and HOKA shoe are beside them.",
    "The woman on the right lifts her open hands and lets them bounce lightly twice with a small smile; the woman on the left gives one nod. Silent scene.",
    "A conversation at the table: 'soft when I start'.")
add("L29", "sore", "29b", "kit", [CSL, "@K_26a"], SAME + "Medium shot of Louise on her chair: she has lifted her right foot out of its slipper onto her left knee and rubs the bare heel with both thumbs, wincing.",
    "She rubs her bare right heel with both thumbs, winces and sucks in a breath through her teeth.",
    "'Sore when I stop': the heel, in her hands.")
add("L30", None, "30a", "kit", [CSL, HOKA, "@K_26a"], SAME + "Medium shot: Louise leans forward on her chair and, with the HOKA shoe taken from the table in her hands, points with one finger at the front of the shoe, the tapered toe box, looking at her cousin.",
    "She takes the shoe from the table, turns its toe toward her cousin and taps the narrow front of it with her finger, shaking her head.",
    "'By noon my toes': she points at the narrow toe box of the Hoka.")
add("L30", "toes", "30b", "kit", [HOKA, CSL, "@K_26a"], SAME + "TOP VIEW looking straight down at the kitchen floor beside her chair: ONE light-blue HOKA Bondi shoe with Louise's right foot INSIDE it (her charcoal-grey legging and bare ankle come out of the shoe's opening). The toe box is too NARROW for her wide foot: at the big-toe joint a round bunion bump pushes the mesh outward on the inner side, the little toe bulges it on the outer side, and toe shapes press up under the mesh. Her two hands hold the shoe's heel. Only this one shoe and foot, the floor tiles around.",
    "Her hands tug the heel of the shoe; inside the closed shoe the foot presses forward and the bumps at the sides of the mesh bulge a little more; the shoe stays closed and whole, no bare toes are ever visible.",
    "Top view: the narrow toe box, toes pressing up, the bunion pushing out at the side.")
add("L31", None, "31a", "kit", [CSF, OURS, CSL, "@K_26a"], SAME + "Medium full shot: the cousin stands up from her chair on the left, one hand on her curvy hip, the other sweeping down her own full figure, proud and playful; Louise, seated on the right, looks up at her. The table with the tote bag is beside them.",
    "The cousin rises from her chair in one easy motion, puts a hand on her hip and sweeps the other hand down her own curves with a proud, playful shimmy.",
    "'I've got curves too, sis': the cousin, confident on her feet.")
add("L31", "Here’s", "31b", "kit", [CSF, OURS, PUR, "@K_26a"], SAME + "Full-body shot of the cousin standing by the table, pointing down with both index fingers at the purple Ortho Stretch shoes on her feet, one foot turned out on its heel to show the shoe's side, a confident grin.",
    "She points down at her purple shoes, turns one foot out on its heel to show it off, then takes two confident, bouncy steps in place.",
    "'Here's what I wear': her purple pair, on her feet, and she is sure in them.")
add("L32", None, "32a", "kit", [CSF, OURS, NAVY, "@K_26a"], SAME + "Medium shot at the table: the cousin, standing, has both hands in her patterned tote bag on the table and is lifting out a second pair of Ortho Stretch shoes, this pair NAVY-BLUE with bright-blue dots and collar (exactly the navy product photo), smiling at Louise.",
    "She reaches into the tote bag on the table and lifts out a pair of navy-blue shoes, one in each hand, and holds them up.",
    "A second pair, navy-blue, comes out of her bag (hers are purple; this pair is a different colour).")
add("L32", "Then she", "32b", "kit", [CSF, CSL, OURS, NAVY, "@K_32a"], "Same kitchen table, light, outfits and seats as the reference picture. Two-shot: the cousin, standing on the left, holds the pair of navy-blue Ortho Stretch shoes out toward Louise with both hands; Louise, seated on the right, reaches up with both hands, her fingers about to close around them. Both faces and the shoes are in frame.",
    "The cousin places the pair of navy-blue shoes into Louise's open hands; Louise takes them, lowers them onto her lap and looks down at them, turning one over.",
    "She hands me her pair: the shoes pass from the cousin's hands into Louise's, in one shot.")
add("L33", None, "33a", "kit", [CSL, OURS, NAVY, "@K_32a"], "Same kitchen table, light and outfits as the reference picture. Medium full shot of Louise on her chair, bent forward over her big body, pulling one navy-blue Ortho Stretch shoe onto her bare right foot by its heel loop; the other navy shoe is already on her left foot; her grey slippers lie pushed aside. The whole chair, her whole body and the floor are in frame; the shoes are a normal size on her feet.",
    "She pulls the navy-blue shoe onto her right foot by its heel loop, wriggles the heel in, and sets both feet flat on the floor, looking at them.",
    "ComfortWear Ortho Stretch, named as she puts the navy pair on her own feet. True scale.")
add("L33", "Stand up", "33b", "kit", [CSL, CSF, OURS, NAVY, "@K_32a"], "Same kitchen table, light and outfits as the reference picture. Two-shot, full bodies: Louise, now wearing the navy-blue shoes, is halfway up out of her chair, one hand pushing on the table edge and the other held firmly by her cousin, bracing for pain with a wary face; the cousin stands beside her, steady and smiling, in her purple shoes.",
    "Louise pushes herself slowly up out of the chair, wary and stiff, leaning on the table and on her cousin's hand until she is standing upright; her cousin stands steady and encouraging.",
    "'Stand up': Louise is the one who struggles up; the cousin is steady and sure.")
add("L33", "Take your", "33c", "kit", [CSL, OURS, NAVY, "@K_33b"], "Same kitchen, light and outfits as the reference picture. Medium shot of Louise standing by the table in the navy-blue shoes, one hand still on the table edge, looking down at her feet, her wary face just beginning to change into surprise.",
    "She shifts her weight carefully onto her right foot, waits for the pain, and her wary face slowly opens into surprise; she lets go of the table.",
    "'Take your time': she tests the foot and the pain she expects does not come.")
add("L34", None, "34a", "kit", [OURS, NAVY, CSL, CSF, "@K_33b"], "Same kitchen, light and outfits as the reference picture. Low shot from knee height near the floor, at normal scale: Louise's two lower legs in charcoal leggings and her feet in the navy-blue Ortho Stretch shoes standing on the kitchen floor, seen from the side, with the chair legs and table legs behind and the cousin crouching beside her, pointing at the arch of the near shoe. The shoes take up about a quarter of the frame height.",
    "Louise rocks her weight slowly onto the near foot and the shoe's arch holds her foot up; the crouching cousin traces the curve of the arch along the side of the sole with her finger.",
    "'Feel that arch?': the arch of the shoe on her foot, at normal scale in the kitchen, the cousin pointing to it.")
add("L34", "That’s what", "34b", "kit", [CSF, OURS, PUR, "@K_33b"], "Same kitchen, light and outfits as the reference picture. Full-body shot of the cousin by the table doing a happy little spin on her purple shoes, arms out, laughing; Louise stands behind her by her chair, smiling.",
    "The cousin does a light, confident spin on her purple shoes and lands with a little bounce, laughing.",
    "'What I love in mine': the cousin moving freely in her own pair.")
add("L35", None, "35a", "kit", [OURS, NAVY, CSL, "@K_33b"], "Same kitchen, light and outfits as the reference picture. Low side-on tracking view at floor level: Louise's feet in the navy-blue Ortho Stretch shoes walking from left to right across the kitchen floor past the table legs, the leading foot landing on its heel. Charcoal leggings above.",
    "The navy-blue shoes walk across the floor: each heel lands and the thick white sole compresses softly, then the foot rolls forward over the curved sole and pushes off the toes, step after step.",
    "Cushion at the heel, roll through the stride: the shoe doing both, walking.", lock=False)
add("L35", "a little roll", "35b", "kit", [CSL, CSF, OURS, NAVY, "@K_33b"], "Same kitchen, light and outfits as the reference picture. Full-body shot: Louise walks across the kitchen from the table toward the stove in the navy-blue shoes, upright now, arms a little out, an amazed smile; the cousin stands by the table watching her with her hands clasped.",
    "Louise walks across the kitchen with growing confidence, looking down at her feet and then up with an amazed laugh; the cousin claps her hands once.",
    "Her whole body walking across the kitchen, amazed.")
add("L36", None, "36a", "kit", [OURS, NAVY, CSL, "@K_33b"], "Same kitchen floor and light as the reference picture. Her own point of view, looking straight down at her two feet standing side by side on the kitchen floor tiles, WEARING the navy-blue Ortho Stretch shoes, toes pointing UP toward the top of the frame and her charcoal-grey legging hems and ankles at the bottom of the frame. The shoes are closed-toe: the navy knit covers the toes completely (no bare skin visible on the feet). The two wide, rounded toe boxes fill the middle of the frame, the knit lying relaxed with room to spare.",
    "She shifts her weight slowly from one foot to the other and turns the right shoe a little outward and back; the navy knit uppers flex softly. The sneakers stay solid and unchanged.",
    "Stretch across the toes: only the toe box, top view, toes moving freely.")
add("L36", "when your", "36b", "kit", [OURS, NAVY, CSL, "@K_33b"], "Same kitchen floor and light as the reference picture. Only Louise is in this picture. Close shot from the front at floor level: Louise bends down to her own feet, which are both WEARING the navy-blue shoes (her charcoal-grey leggings above them), and pinches the navy knit over the toes of the shoe on her right foot between finger and thumb, lifting it a little. Exactly two shoes in the picture, both on her feet.",
    "Her fingers lift the knit over her toes a little way and let it go: it stretches slightly and settles back snug on her foot; she does it once more. The shoes stay on her feet.",
    "The knit stretching over the toe box, shown by her own fingers.")
add("L37", None, "37a", "kit", [CSF, OURS, PUR, TREAD, "@K_26a"], "Same kitchen table, light and outfits as the reference picture. Medium shot: the cousin sits on her chair on the left, one purple Ortho Stretch shoe taken off and held in both hands, tipping it onto its side so its underside faces Louise and the camera: a black rubber outsole with curved lugs around the rim and two translucent amber-orange gum rubber zones with round pods (exactly the outsole on the product sheet). Louise, standing by the table in the navy pair, bends to look.",
    "The cousin tips the purple shoe onto its side and turns its underside toward Louise, running a finger across the tread.",
    "'See that tread?': she tips one on its side. Our real tread (black lugs, amber pads).")
add("L37", "She tipped", "37b", "kit", [OURS, TREAD, PUR, CSF, "@K_26a"], "Same kitchen table and light as the reference picture. Only the cousin is in this picture. Medium close shot: the cousin sits at the table and holds ONE purple Ortho Stretch shoe in both hands at chest height, a NORMAL shoe size (no longer than her forearm, smaller than her head and shoulders), its underside turned toward the camera; her smiling face is above it. The underside: black rubber outsole, curved lugs around the rim, a large translucent amber-orange forefoot zone and a smaller amber heel zone with round suction-cup pods and curved bars, exactly as in the outsole photo. Her emerald sleeves and the table edge are in frame.",
    "Her thumb presses along the amber forefoot pods and the black lugs of the outsole, flexing the sole slightly so the tread opens and closes.",
    "The tread itself, close: the real pattern, her thumb on it.")
add("L38", None, "38a", "kit", [CSF, OURS, PUR, CSL, "@K_23a"], SAME + "Wide shot of the kitchen: the cousin, both purple shoes on, walks from the table toward the sink at the back, straight across the wet patch of floor tiles by the mop and yellow bucket, one hand on her hip, looking back over her shoulder at Louise with a grin. Louise stands by the table in the navy pair.",
    "The cousin strolls straight across the wet floor tiles by the sink, sure-footed, hand on hip, without slowing down, and looks back with a grin.",
    "'That's for my kitchen': she walks across the wet floor.")
add("L38", "when the floor", "38b", "kit", [OURS, PUR, "@K_23a"], SAME + "Low shot at floor level by the sink: the cousin's feet in the purple Ortho Stretch shoes stepping through a shallow puddle on the kitchen floor tiles, emerald trouser hems above, the mop and yellow bucket behind; small splashes under the sole.",
    "The purple shoes take three firm steps through the puddle: each one lands flat, grips and pushes off with a small splash, no slide at all.",
    "'When the floor ain't dry': the shoes walking through water, gripping.")

# =====================================================================================================================
# VERSE 5: four blocks, then six
# =====================================================================================================================
add("L39", None, "39a", "bed", [CSL, OURS, NAVY, "@K_11a"], "Same bedroom at dawn. " + "Louise (from her character sheet: " + BODY + ", in a loose grey sleep T-shirt and dark indigo leggings) sits on the edge of the bed, one hand pressing down the top of the ringing alarm clock on the bedside table, already pushing her right foot into a navy-blue Ortho Stretch shoe on the floor; the other navy shoe waits beside it.",
    "She slaps the ringing alarm clock quiet, slides her right foot into the navy-blue shoe, then her left into the other one, and pushes herself up off the bed.",
    "Week one, same alarm: she gets up and steps into the navy pair.")
add("L39", "same crack", "39b", "walk", [OURS, NAVY, CSL, "@K_12b"], "The SAME street as in the reference street picture (same sidewalk, same white picket fence with square posts on the right, same houses), in brighter sunrise light. The camera is ON THE GROUND: an extreme low-angle close view at sidewalk level that shows ONLY her legs from the knees down (no torso, no face): Louise's feet in the navy-blue Ortho Stretch shoes and her dark indigo leggings, walking toward the camera down the middle of the sidewalk, one foot stepping right over the long crack in the slab.",
    "The navy-blue shoes walk straight toward the camera with even, steady steps and step over the crack in the slab without a pause.",
    "Same crack in the street: the new shoes step over it.")
add("L40", None, "40a", "walk", [CSL, OURS, NAVY, "@K_39b"], SAME + "Full-body front view: " + LA + " walks straight toward the camera down the middle of the sidewalk and is just slowing at a street corner, looking down at her own feet with a puzzled, hopeful face.",
    "She slows to a stop in the middle of the sidewalk, looks down at her feet, lifts her right heel and sets it down, waiting for pain; none comes, and she smiles in surprise and walks on.",
    "She reaches the second block and looks down at her feet: no pain.")
add("L40", "looked down", "40b", "walk", [OURS, NAVY, CSL, "@K_39b"], SAME + "The camera is ON THE GROUND: a low close view at sidewalk level that shows ONLY her legs from the knees down: Louise's feet in the navy-blue Ortho Stretch shoes standing still on the slab, indigo leggings above, the right heel just lifting off the ground.",
    "The right heel lifts off the ground, hovers, and comes back down to rest flat; the foot presses down firmly twice, then both shoes walk on out of frame toward the camera.",
    "Looked down at my feet: what she sees. The heel that used to hurt goes down flat.")
add("L41", None, "41a", "walk", [CSL, OURS, NAVY, "@K_39b"], SAME + "Full-body front view: " + LA + " strides straight toward the camera down the middle of the sidewalk, upright, shoulders back, arms swinging, a confident smile. The white picket fence is well to the side; she is not near it.",
    "She strides straight toward the camera, upright and confident, arms swinging in rhythm, smiling.",
    "Four blocks Monday: she walks STRAIGHT and confident, nowhere near the fence.")
add("L41", "By Friday", "41b", "walk", [CSL, OURS, NAVY, "@K_39b"], SAME + "Side-on tracking view in warmer, brighter sunrise light: " + LA + " walks from left to right down the middle of the sidewalk, tall and easy, arms swinging, head up; the row of white fence posts passes behind her, an arm's length away, untouched.",
    "She walks briskly from left to right, upright, never touching the fence; the fence posts pass behind her one after another.",
    "By Friday, six: further, faster, upright, past the posts she once leaned on.", lock=False)
add("L42", None, "42a", "home", [CSL, OURS, NAVY], "Bright morning sun in the kitchen. " + LA + " stands at the stove on the left wall, seen full-body from the side, stirring scrambled eggs in a skillet with a spatula, a small pot of grits steaming beside it, a towel over her shoulder; she stands easily on both feet in the navy-blue shoes. The round table is behind her.",
    "She stirs the eggs in the skillet, shifts her weight easily from one foot to the other in time with a tune, and spoons grits onto a plate.",
    "She cooks her eggs and grits standing at the stove in the shoes, at ease on her feet.")
add("L42", "made my", "42b", "home", [CSL, OURS, NAVY, "@K_42a"], SAME + "Low shot at the stove from floor level: Louise's feet in the navy-blue Ortho Stretch shoes on the kitchen tiles in front of the oven door, her dark indigo leggings and the hem of her coral top above; she stands on them comfortably, one heel lifting in rhythm.",
    "Her feet sway at the stove: one heel lifts and taps, then the other, relaxed, standing comfortably the whole time.",
    "Her feet in the shoes while she cooks: comfortable standing.")
add("L43", None, "43a", "walk", [CSL, OURS, NAVY], "A long tree-lined avenue with tall maples and golden morning light. Medium close tracking shot from the front: " + LA + " walks toward the camera, seen from the knees up, relaxed and glowing, breathing easily, a contented smile.",
    "She walks toward the camera at an easy, comfortable pace, breathing in the morning air, smiling to herself.",
    "Week two, the long way home: her walking comfortably, close.", lock=False)
add("L43", "took the", "43b", "walk", [OURS, NAVY, CSL, "@K_43a"], "Same tree-lined avenue and golden light as the reference picture. Low tracking close-up at pavement level, from the side: Louise's navy-blue Ortho Stretch shoes walking along the avenue's sidewalk with a smooth heel-to-toe roll, dark indigo leggings above, leaf shadows on the ground.",
    "The navy-blue shoes walk on and on with a smooth, even heel-to-toe roll, unhurried and comfortable.",
    "A walking close-up of the shoes: comfortable stride.", lock=False)
add("L44", None, "44a", "yard", [CSF, CSL, OURS], "INSIDE the living room, looking over the husband's shoulder out of the front window: " + HPJ + " stands at the window with a coffee mug in his hand, seen from behind and the side; through the glass, out on the sidewalk in the morning sun, " + LA + " walks past the house with a strong, easy stride.",
    "He lifts his coffee mug to drink, sees her walking past outside the window, stops with the mug halfway and leans toward the glass, his jaw dropping; outside she walks steadily across the view.",
    "My man at the window in his pyjamas, and WHAT HE SEES: her walking past outside.")
add("L45", None, "45a", "yard", [CSF, "@K_44a"], SAME + "Medium shot from inside the room, from the side: the husband in his blue-striped pyjamas sets his coffee mug down on the windowsill with one hand, already turning toward the front door with a huge grin, one brown loafer on his right foot and only a sock on his left.",
    "He sets the mug down on the windowsill, turns and hurries toward the front door, hopping as he tries to get his second loafer on and giving up.",
    "He sets down his coffee and runs for the door with one shoe on.")
add("L45", "came out", "45b", "yard", [CSF, "@K_19a"], "OUTSIDE, the SAME blue-grey wooden house with the covered porch, three wooden steps, white handrail and white front door as in the reference picture, now in morning sun. " + HPJ + " bursts out of the white front door and down the porch steps onto the lawn, one brown loafer on his right foot and only a grey sock on his left, arms thrown wide, beaming. His whole body is in frame, feet on the steps.",
    "He bursts out of the front door, comes down the porch steps in one loafer and one sock and runs onto the lawn, arms wide.",
    "He comes out in one shoe: full body, the sock foot visible.")
add("L46", None, "46a", "yard", [CSF, CSL, OURS, "@K_45b"], "Same house front and morning sun as the reference picture. Wide shot: on the lawn the husband in pyjamas, one shoe and one sock, cheers with both fists in the air; on the sidewalk in front of the lawn " + LA + " walks past from left to right, laughing, turning her head toward him.",
    "On the lawn he pumps both fists and cheers her on; on the sidewalk she keeps walking straight past, laughing, and waves back at him.",
    "'Go on, girl!': him cheering on the lawn, her walking past, both in one shot.")
add("L46", "Look", "46b", "yard", [CSL, OURS, NAVY, "@K_45b"], "Same house front and morning sun as the reference picture. Medium shot of " + LA + " striding along the sidewalk from left to right in front of the lawn, laughing out loud with her head back, one arm raised in a wave, her navy-blue shoes in step.",
    "She strides along laughing with her head back, waves a big wave and does one proud little skip without breaking her stride.",
    "'Look at you!': her, strong and laughing.", lock=False)

# =====================================================================================================================
# VERSE 6: Sunday dinner; the park walk
# =====================================================================================================================
add("L47", None, "47a", "dinner", [CSL, OURS, NAVY, CSF, "@K_48a"], "The SAME house as in the reference picture: we are now INSIDE the dining room that is seen through the doorway there, with its LONG rectangular wooden dining table (room for twelve) running away from the camera, a chandelier above, butter-yellow walls. Wide shot down the dining room: " + LA + " in an apron walks along the long table carrying a stack of white plates on one arm, setting a plate down at a place; three relatives (the grandmother in lilac, the uncle in a white shirt, a small boy) are taking their seats. Her whole body and the navy-blue shoes are visible.",
    "She walks along the long table setting down one plate after another from the stack on her arm, moving briskly on her feet; relatives pull out chairs and sit.",
    "Sunday dinner, twelve plates: she is on her feet, walking the table, setting them out.", lock=False)
add("L47", "twelve", "47b", "dinner", [CSL, OURS, "@K_47a"], SAME + "Seen from the far end of the long table, looking down its length past two rows of white plates: Louise in her apron reaches the end of the table and sets down the last plate; relatives are seated along both sides.",
    "She sets down the last plate at the head of the table, straightens up, counts the places along the table with a finger and nods, satisfied.",
    "Twelve plates down the length of the table, and she set them.")
add("L48", None, "48a", "dinner", [CSL, OURS, NAVY, "@K_42a"], "The SAME kitchen and the same stove as in the reference kitchen picture (butter-yellow walls, white cabinets). At the stove on the left wall of the kitchen: " + LA + " in her apron stands at the stove, seen from the waist up and the side, stirring a big pot of dark collard greens with a wooden spoon, steam rising, tasting from the spoon.",
    "She stirs the pot of greens, lifts the spoon to taste, nods and stirs again.",
    "Greens on the stove: she is cooking them.")
add("L48", "pot roast", "48b", "dinner", [CSL, "@K_48a"], SAME + "Close on the stovetop from her side: beside the pot of greens, a golden-brown pot roast with carrots sizzles on a cast-iron grill pan; Louise's hands in oven mitts lift it with two forks to turn it, her apron and coral sleeves in frame, steam and sizzle.",
    "Her mitted hands turn the pot roast on the grill pan with two forks: it sizzles and steams; she bastes it with a spoon.",
    "Pot roast on the grill: her hands turning it.")
add("L49", None, "49a", "dinner", [CSF, CSL, OURS, "@K_48a"], SAME + "Medium wide shot: " + D + " carries a wooden kitchen chair from the round table toward her mother at the stove, kind and matter-of-fact, as she has always done; Louise, standing at the stove in her apron, turns her head toward her.",
    "The girl carries the chair over and sets it down behind her mother at the stove, patting its seat; her mother turns, sees it and laughs softly.",
    "My girl brings my chair, like before.")
add("L50", None, "50a", "dinner", [CSL, CSF, OURS, "@K_48a"], SAME + "Two-shot at the stove: Louise, standing tall in her apron, holds out a big oval dish of golden baked macaroni and cheese in oven mitts toward her daughter, smiling and shaking her head at the chair, which stands unused beside her.",
    "Louise shakes her head at the chair with a smile and puts the big dish of macaroni and cheese into her daughter's hands instead; the girl takes it, surprised.",
    "'Grab the mac and cheese': she does not need the chair; the dish goes to the daughter.")
add("L50", "There’s", "50b", "dinner", [CSL, CSF, OURS, "@K_47a"], "Same dining room, light and outfits as the reference picture. Wide shot: Louise carries the spare wooden chair to the long dining table and sets it down at an empty corner as an extra place; seated relatives shuffle their chairs to make room; her daughter sets the dish of macaroni and cheese on the table.",
    "The woman in the apron sets the wooden chair down at the table and gestures to it with an open hand; the seated people shift their chairs a little; a dish is set on the table.",
    "'Room for one more': her old chair becomes a guest's seat.")
add("L51", None, "51a", "stroll", [CSL, CSF, OURS], "Golden hour. Medium two-shot from the front on the gravel path: " + HB + " on the right holds out his open hand; " + LA + " on the left is putting her hand into it, smiling up at him. Both full bodies and her navy-blue shoes are visible.",
    "He holds out his hand, she lays hers in it, and they set off walking toward the camera side by side.",
    "Week four: he takes my hand at the park (she is on the path this time).")
add("L51", "took my hand", "51b", "stroll", [CSL, CSF, OURS, "@K_51a"], SAME + "From behind them at hip height, walking: their two joined hands swinging gently between them, his teal sleeve and her coral sleeve, their backs and the gravel path ahead leading into golden light.",
    "They walk away from the camera along the path, their joined hands swinging gently between them.",
    "Their hands joined, walking.", lock=False)
add("L52", None, "52a", "stroll", [CSL, CSF, OURS, "@K_51a"], SAME + "Medium two-shot from the front, walking toward the camera on the path: she is telling a story with her free hand, he is laughing with his head back. Later, lower sun.",
    "They walk toward the camera hand in hand; she talks with her free hand, he laughs out loud; she bumps his shoulder with hers.",
    "Three miles of talking: walking and talking.", lock=False)
add("L52", "till it", "52b", "stroll", [CSL, CSF], "Dusk in the same park: the sky deep orange fading to violet, the first park lamps coming on along the gravel path. Wide shot: the two of them, small, walk hand in hand along the path away from the camera, her coral top and his teal shirt still readable.",
    "The two small figures keep walking hand in hand along the path as another park lamp flickers on ahead of them.",
    "Till it nearly got dark: still walking at dusk.")
add("L53", None, "53a", "stroll", [CSL, CSF, OURS], "Dusk under the big old oak beside the path, warm park-lamp light. Medium two-shot: " + LA + " on the left and " + HB + " on the right have stopped and face each other, holding hands, the oak's trunk behind them.",
    "They slow to a stop under the oak and turn to face each other, still holding hands; he looks at her for a long moment.",
    "By that old oak tree: they stop there.")
add("L53", "he gave", "53b", "stroll", [CSL, CSF, "@K_53a"], SAME + "Close shot at waist height: his large hand closing warmly around hers between their two bodies (teal shirt on the right, coral top on the left), his gold wedding band catching the lamp light; their arms and the oak bark behind.",
    "His hand squeezes hers, slow and warm, and his thumb strokes her knuckles; her fingers squeeze back.",
    "He gives my hand a squeeze.")
add("L54", None, "54a", "stroll", [CSF, "@K_53a"], SAME + "Close-up of the husband's face looking down at her with tender, proud eyes and a soft smile, lamp light on his glasses, the oak leaves dark behind; her coily hair and headband at the left edge of the frame.",
    "He looks at her with soft, proud eyes; his lips move in a few quiet words and curve into a smile.",
    "'Been a while since we took our time like this': his face.", lock=False)
add("L54", "like this", "54b", "stroll", [CSL, "@K_53a"], SAME + "Close-up of Louise's round face looking up at him, eyes glistening, a moved, happy smile, lamp glow on her cheek; his teal shoulder at the right edge.",
    "Her eyes fill and shine, her smile widens, and she leans forward until her forehead rests against his chest.",
    "'Louise': her face.", lock=False)

# =====================================================================================================================
# VERSE 7 + FINAL CHORUS: the reunion
# =====================================================================================================================
add("L55", None, "55a", "cook", [CSL, CSF, OURS, "@K_01a"], "The SAME park, the same oak, the same green folding camp chair standing on the GRASS in the oak's shade (not on the gravel) and the same gravel path as in the reference park picture, now at golden hour with a party. Wide establishing shot from the lawn: the cookout in full swing on the left (grill smoking, picnic tables, lanterns and bunting from the oak, relatives dancing by the speaker), and on the right, on the grass in the oak's shade beside the gravel path, " + LA + " sitting in the green folding camp chair, small in the frame, watching the party.",
    "Smoke drifts across the golden light and the lanterns sway; the people on the lawn dance gently; the woman in the folding chair taps her foot.",
    "Week six, same park: the cookout, and her in the same chair in the same shade.")
add("L55", "smoke", "55b", "cook", [CSF, "@K_55a"], SAME + "Medium shot at the barrel grill: the uncle in a white shirt and an apron turns racks of glazed ribs and corn with long tongs, sweet blue smoke curling up through shafts of sunlight; lanterns and dancing relatives behind.",
    "The uncle turns the ribs with his tongs; they sizzle and sweet smoke billows up through the sunlight; he fans it and grins.",
    "Smoke sweet in the air: the grill, a person working it.")
add("L56", None, "56a", "cook", [CSL, OURS, NAVY, "@K_55a"], SAME + "Medium full shot from the front-left, the same angle as the opening of the story: " + LA + " sits in the green folding camp chair on the grass under the oak, relaxed and smiling, hands on the armrests, one navy-blue shoe tapping; the gravel path behind her, the party off to the left.",
    "She sits back in the folding chair, smiling at the party, nodding her head and tapping one navy-blue shoe in time with the music.",
    "Same patch of shade, same folding chair: but relaxed, foot tapping, navy shoes on.")
add("L57", None, "57a", "cook", [CSF, CSL, "@K_55a"], SAME + "Seen from just behind the seated mother (her headband, coral shoulder and the chair's backrest low in the right foreground): " + D + " runs across the lawn straight toward her from the dancing crowd, mid-stride, beaming, one arm waving.",
    "The girl runs across the lawn toward the camera, waving and calling, braids flying, and reaches the chair.",
    "My baby girl comes running across the lawn, toward her seated mother.")
add("L58", None, "58a", "cook", [CSF, CSL, OURS, "@K_56a"], SAME + "Two-shot at the folding chair: the daughter, breathless, has grabbed her seated mother's hand with both of hers and points back over her shoulder toward the party with her chin, bouncing on her toes; her mother looks up at her, eyebrows raised, smiling. The same picture as the day in the park, but both are happy.",
    "The girl tugs her mother's hand with both of hers, bouncing on her toes, and jerks her head back toward the party; her mother laughs and leans forward in the chair.",
    "'Mama, come quick!': the same hand-tug as frame 1, now joyful.")
add("L58", "They’re", "58b", "cook", [CSF, "@K_55a"], SAME + "Medium shot at a picnic table with a big party speaker: the cousin in the emerald-green jumpsuit and purple shoes presses a button on the phone plugged into the speaker and throws her other hand in the air; relatives around her cheer and start to dance; lanterns above.",
    "The cousin taps the phone, the speaker starts to thump, and she throws both hands up; the relatives around her cheer and begin to dance.",
    "'They're putting our song on': someone puts the song on, people react.")
add("L59", None, "59a", "park", [CSL, HOKA, "@K_01a"], "A MEMORY in soft faded grey tones, the same park and the same day as the reference picture: " + LB + " sits ALONE (nobody near her) in the green folding camp chair on the grass under the oak and waves with a brave forced smile toward the left, sad eyes, shoulders low.",
    "She waves with a brave forced smile, then lets her hand sink and looks down at her lap.",
    "'I used to say go on, baby': the old her, in the same chair (memory look).")
add("L59", "I’ll sit", "59b", "park", [CSL, HOKA, CSF, "@K_01a"], "A MEMORY in soft faded grey tones, the same park and day as the reference picture. Wide shot from behind the folding chair: the seated mother, alone under the oak, watches the daughter in the distance walk away along the gravel path with the relatives.",
    "The seated mother watches the girl and the relatives walk away along the path; her raised hand lowers slowly.",
    "'I'll sit right here': alone in the chair while they walk (memory look).")
add("L60", None, "60a", "cook", [CSL, CSF, OURS, NAVY, "@K_56a"], SAME + "Two-shot, full bodies: holding her daughter's hand, " + LA + " is rising out of the green folding camp chair in one strong, easy movement, already half standing, laughing; the daughter pulls gently. The navy-blue shoes are planted on the grass.",
    "She takes her daughter's hand, pushes up out of the folding chair in one easy movement and stands tall; the two walk off toward the left together, leaving the chair empty.",
    "This time I took her hand: she gets up out of that chair, easily.")
add("L60", "Which foot", "60b", "cook", [CSL, CSF, OURS, NAVY, "@K_55a"], SAME + "Medium full two-shot on the lawn among the dancing relatives: mother and daughter face each other holding both hands; the mother looks down at her own navy-blue shoes, lifting her left foot and then her right as if asking which to start with; the daughter grins.",
    "Holding hands, the mother looks down, lifts her left foot, then her right, asking; the daughter laughs and nods at the left one.",
    "'Which foot first, my dear?': on the lawn, about to dance.")
add("L61", None, "61a", "cook", [CSF, "@K_60b"], "Same cookout, light and outfits as the reference picture. Close-up of the daughter laughing out loud, eyes squeezed shut, holding her mother's hands (coral sleeves at the right edge), lanterns blurred behind.",
    "She throws her head back laughing, then looks down at the feet and calls out, pointing with her chin.",
    "She laughed: 'Left, Mama!'", lock=False)
add("L61", "I stepped", "61b", "cook", [OURS, NAVY, CSL, CSF, "@K_60b"], "Same cookout lawn and golden light as the reference picture. Low shot at grass level, both dancers visible from the knees down: on the right the mother's navy-blue Ortho Stretch shoes and indigo leggings, on the left the daughter's white canvas sneakers and bare shins, facing each other; the mother's left shoe is stepping forward toward the daughter's toe.",
    "The navy-blue shoe steps forward and lands on the toe of a white sneaker by mistake; the sneaker hops back; both pairs of feet stop, then start again, stepping side to side together.",
    "'I stepped on her shoe': exactly that, then they find the step.")
add("L62", None, "62a", "cook", [CSL, CSF, OURS, NAVY, "@K_60b"], SAME + "Medium full shot: the mother dances with both arms up and a huge joyful smile, leading with a confident two-step in her navy-blue shoes; the daughter, facing her, watches her feet to copy; relatives clap in a loose circle behind them.",
    "The mother dances a confident two-step with her arms up, leading; the daughter watches and copies her a beat behind, laughing; the relatives clap in rhythm.",
    "By the second chorus: she is leading the dance.")
add("L62", "following", "62b", "cook", [CSF, CSL, "@K_60b"], SAME + "Medium shot of the daughter from over her mother's shoulder (coral shoulder and coily hair in the right foreground): the girl copies her mother's arm move and step, concentrating and grinning.",
    "The girl copies each move she sees a beat late: arms up, a step, a turn of the hips, laughing when she gets it.",
    "She was following MY moves: the daughter copying.")
add("L63", None, "63a", "cook", [CSF, "@K_55a"], SAME + "Medium shot at the food table by the grill: " + HB + " stands in the food line holding a loaded paper plate in each hand, leaning out of the line to see the dancing, a big loving grin; relatives in line behind him, the uncle at the grill.",
    "He leans out of the food line with a loaded plate in each hand, spots the dancing, and his face lights up.",
    "My husband held our plates, in the food line.")
add("L63", "hollered", "63b", "cook", [CSF, "@K_63a"], "Same cookout, light and outfits as the reference picture. Closer shot of the husband in the food line, both loaded plates held high, mouth open in a happy holler toward the left, eyes crinkled.",
    "He lifts both plates high and hollers across the lawn with a huge grin, then does a little shoulder shimmy without spilling a thing.",
    "He hollered from the line.", lock=False)
add("L64", None, "64a", "cook", [CSL, CSF, OURS, "@K_60b"], SAME + "Medium two-shot of mother and daughter mid-dance, both turned toward the right where the call came from, laughing; the mother points at him with one hand and crooks a finger, inviting.",
    "Still dancing, they both turn toward the call, burst out laughing, and the mother beckons him with a crooked finger.",
    "'Save a dance for me': they hear him and wave him over.")
add("L64", "when y’all", "64b", "cook", [CSF, CSL, OURS, "@K_55a"], SAME + "Wide shot of the lawn: mother and daughter dancing in the middle of the clapping relatives, and the husband, plates set down on a picnic table, dancing his way over from the food line toward them with his arms out.",
    "The husband dances his way across the lawn toward them with his arms out; the mother laughs and dances to meet him while the daughter claps.",
    "He comes over for his dance.")
add("L65", None, "65a", "cook", [CSF, CSL, OURS, "@K_60b"], SAME + "The light a little lower and warmer, lanterns glowing. Medium full shot: the daughter has stopped dancing, bent forward with her hands on her knees, out of breath and laughing; her mother keeps dancing beside her in the navy-blue shoes, fresh and beaming.",
    "The girl bends over with her hands on her knees, puffing and laughing; her mother keeps dancing beside her, not tired at all.",
    "Two songs later: the daughter is out of breath, the mother still dancing.")
add("L65", "Mama", "65b", "cook", [CSF, "@K_60b"], SAME + "Close-up of the daughter straightening up, flushed and breathless, grinning, holding up one finger; glowing lanterns behind.",
    "She straightens up, catches her breath, holds up one finger and raises her eyebrows, asking.",
    "'Mama, one more?'", lock=False)
add("L66", None, "66a", "cook", [CSL, "@K_60b"], SAME + "Medium close-up of Louise, glowing, laughing warmly down at her daughter, one hand pointing toward the speaker off to the left; lanterns and bunting behind.",
    "She laughs, wipes her brow with the back of her hand, points toward the speaker and nods eagerly.",
    "'Baby, pick a good one.'", lock=False)
add("L66", "That’s what", "66b", "cook", [CSL, CSF, OURS, "@K_55a"], SAME + "Wide shot: mother, daughter and husband dance together in the middle of the lawn under the glowing lanterns, relatives dancing around them; far behind them on the right, the green folding camp chair stands empty in the oak's shade.",
    "The three of them dance together under the lanterns, the mother in the middle spinning under her husband's raised hand; behind them the folding chair stays empty.",
    "'That's what I came for': the three of them dancing; the chair empty behind.")
add("L67", None, "67a", "cook", [CSL, CSF, "@K_56a"], SAME + "The green folding camp chair stands EMPTY on the grass in the oak's shade in the foreground, a paper cup on its armrest; beyond it, in soft focus, the family dances on the lantern-lit lawn.",
    "The empty folding chair sits in the shade while, behind it, the family dances; a breeze tips the paper cup off the armrest and it rolls on the grass.",
    "'If you've waved from that chair': the chair, empty now, the dance behind it.", lock=False)
add("L67", "when you", "67b", "cook", [CSL, OURS, "@K_60b"], SAME + "Medium shot of Louise turning from the dance to look straight into the camera, warm and direct, a little breathless, one hand gesturing back toward the empty chair behind her.",
    "She turns from the dance, looks straight into the camera with a warm, knowing smile and tips her head back toward the empty chair.",
    "'When you wanted to dance': she speaks to the viewer.", lock=False)
add("L68", None, "68a", "cook", [CSL, OURS, NAVY, "@K_60b"], SAME + "Medium full shot of Louise facing the camera on the lawn: she has stuck her right foot out on its heel to show her navy-blue Ortho Stretch shoe and points down at it with both index fingers, a proud grin.",
    "She sticks her right foot out on its heel, points down at her navy-blue shoe with both fingers, then points one finger straight down toward the bottom of the frame and nods.",
    "'Tap below and give my ComfortWears a chance': she shows the shoe on her foot and points down.")
add("L68", "ComfortWears", "68b", "cook", [OURS, NAVY, CSL, "@K_60b"], SAME + "Low medium shot at grass level from the front-side: Louise's navy-blue Ortho Stretch shoes dancing on the grass, the bright-blue dot panels and white wavy soles clear, indigo leggings above, lantern light and dancing feet soft behind.",
    "The navy-blue shoes dance a happy step-touch on the grass, turning to show their sides.",
    "My ComfortWears: the shoes, dancing, close.", lock=False)
add("L69", None, "69a", "cook", [OURS, NAVY, CSL, "@K_60b"], SAME + "From above and in front, close: Louise's two feet WEARING the navy-blue Ortho Stretch shoes on the grass (her indigo leggings and ankles come down into the shoes from the top of the frame), the wide rounded toe boxes toward the camera, her toes lifting inside the stretchy knit. No other shoes anywhere.",
    "She shifts her weight slowly from one foot to the other and lifts one heel a little and sets it down; the navy knit uppers flex softly. The sneakers stay solid and unchanged.",
    "Room for your toes: the toe box.")
add("L69", "support", "69b", "cook", [OURS, NAVY, CSL, "@K_60b"], SAME + "Low side view at grass level: Louise's navy-blue shoes in profile, standing then stepping, the curved arch of the white sole clear against the grass, indigo leggings above.",
    "She rises onto her toes and comes down, then takes two steps: the arch of the sole holds its curve under her foot each time.",
    "Support for your feet: the arch, side view, under load.")
add("L70", None, "70a", "cook", [OURS, NAVY, CSL, "@K_60b"], SAME + "Low view from behind her at grass level: Louise's lower legs in indigo leggings, from the calves down, continuing out of the top of the frame, and the heels of her navy-blue Ortho Stretch shoes with their pull loops and thick white heels, stepping in rhythm on the grass; the dancing crowd and lanterns ahead of her.",
    "Her heels land in rhythm, left, right, left: each time the thick white heel of the sole cushions the landing and springs back.",
    "Cushion at your heels, when you step to the beat: the heels landing on the beat.")
add("L70", "when you step", "70b", "cook", [CSL, CSF, OURS, "@K_55a"], SAME + "Wide shot of the whole dance under the glowing lanterns: Louise in the middle dancing with her daughter and husband, relatives all around, the cousin in emerald green dancing nearby.",
    "The people on the lawn dance together in rhythm, the woman in the coral top in the middle with her arms up; lanterns sway.",
    "Step to the beat: everybody, her in the middle.", lock=False)
add("L71", None, "71a", "cook", [CSL, CSF, OURS, "@K_55a"], SAME + "Medium wide shot: Louise and her daughter dance toward the camera side by side, laughing, relatives behind, lanterns glowing; the upper third of the frame is tree canopy and lanterns.",
    "Mother and daughter dance toward the camera side by side, laughing, in step with each other.",
    "The last story shot: the offer comes in over it.", lock=False)
add("L71", "sitewide", "71b", "cook", [OURS, NAVY, PUR], "A festive holiday table at dusk in the same park, warm golden string lights in soft bokeh, pine sprigs, red berries and small gold baubles: an open white gift box with a wide red satin ribbon holds a pair of navy-blue Ortho Stretch shoes (exactly the navy product photo), and beside the box stands a pair of purple Ortho Stretch shoes (exactly the purple product photo). The shoes sit in the LOWER half of the frame; the upper half is only soft warm lights. Two women's hands rest on the box lid at the left edge.",
    "The hands lift the lid of the gift box fully away; the string lights twinkle; a little tissue paper settles; the camera eases slowly toward the shoes.",
    "The holiday offer: both colours of the shoe in a gift setting, hands opening the box.", lock=False)
add("L72", None, "72a", "cook", [OURS, NAVY, PUR, "../../../brands/comfortwear/reference/shoe_grey_pink.png", "../../../brands/comfortwear/reference/shoe_black_white.png"], "The same festive holiday table and warm golden string lights. A row of four Ortho Stretch shoes of the same model standing side by side in three-quarter view on the wooden table among pine sprigs: navy-blue, purple, grey with pink accents, black with white accents (each exactly as in its product photo). A woman's hand hovers over the row. The shoes sit in the LOWER half of the frame; the upper half is only soft warm lights.",
    "The hand moves along the row of shoes, hesitates, and picks up the navy-blue one; the string lights twinkle.",
    "'Pick your pair': a row of colours, a hand choosing.", lock=False)

AFTER_SETS = ("walk", "yard", "dinner", "stroll", "cook")
def auto_refs(set_, refs, k):
    """one outfit per reference: the model mixed outfits and shoe colours when it was shown sheets with two outfits or three people."""
    out = []; t = k.lower()
    if "louise" in t or "mother" in t:
        out.append("gen3/ref_lou_after.png" if ("outfit two" in t or "coral" in t or (set_ in AFTER_SETS and "dusty-blue" not in t)) else "gen3/ref_lou_before.png")
    if "daughter" in t or "girl" in t: out.append("gen3/ref_daughter.png")
    if "husband" in t or "father" in t: out.append("gen3/ref_husband.png")
    if "cousin" in t: out.append("gen3/ref_cousin.png")
    if "hoka" in t: out.append(HOKA)
    if "navy" in t: out.append("gen3/ref_navy.png")
    if "purple" in t: out.append("gen3/ref_purple.png")
    out += [r for r in refs if r not in (CSL, CSF, OURS, HOKA, NAVY, PUR)]
    return out[:8]
def wardrobe(line, sid, set_):
    n = int(line[1:])
    if set_ == "park": return " WARDROBE AND PLACE CHECK: Louise wears the dusty-blue T-shirt, charcoal-grey leggings and LIGHT-BLUE HOKA shoes (never navy shoes). The folding chairs stand on the GRASS; the gravel path is behind them in the background, never under the chairs."
    if set_ == "kit":
        lou = "grey house slippers (no sneakers on her feet)" if (n < 33) else "the NAVY-BLUE Ortho Stretch shoes"
        return " WARDROBE CHECK: the cousin wears her EMERALD-GREEN jumpsuit and PURPLE Ortho Stretch shoes (never white shoes, never slippers, never a coral or purple outfit). Louise wears her dusty-blue T-shirt, charcoal-grey leggings and " + lou + " (never a coral top here)."
    if set_ == "cook": return " WARDROBE CHECK: Louise wears the coral-orange wrap top, indigo leggings and navy-blue Ortho Stretch shoes; the cousin wears emerald green and purple shoes. No loose shoes lie on the grass."
    return ""
SID = [s[2] for s in S]; assert len(SID) == len(set(SID)), "duplicate ids"
MASTERS = "01a 09a 11a 12b 15a 19a 21a 22a 23a 39b 42a 43a 44a 45b 47a 48a 51a 52b 53a 55a 71b 72a".split()   # Nano Banana Pro 2K; coverage shots take their master as a reference
if __name__ == "__main__":
    G = P / "gen3"; G.mkdir(exist_ok=True); kf, vid = [], []
    for line, anchor, sid, set_, refs, k, m, see in S:
        master = sid in MASTERS
        kf.append({"id": "K_" + sid, "kind": "image", "model": "nano-banana-pro", "res": "2K" if master else "1K", "prompt": K(set_, k) + wardrobe(line, sid, set_), "refs": auto_refs(set_, refs, k)})
        vid.append({"id": "V_" + sid, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + sid, "prompt": m + MT})
    json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    L = {r["id"]: r["text"] for r in json.load(open(P / "edit" / "lyrics.json"))["body"]}
    md = ["# COM480 v2: line by line, what the viewer must see", "", "Every shot is an animated clip (Veo 3.1 Lite from a Nano Banana keyframe). One clip per shot.", "", "| Line | Lyric | Shot | Set | What must be seen |", "|---|---|---|---|---|"]
    for line, anchor, sid, set_, refs, k, m, see in S:
        md.append(f"| {line} | {L[line] if not anchor else '… ' + anchor + ' …'} | {sid} | {set_} | {see} |")
    (P / "edit" / "script_table.md").write_text("\n".join(md) + "\n")
    (P / "edit" / "scene_bible.md").write_text("# COM480 v2 scene bible\n\nNobody and nothing appears, vanishes, changes seat or changes hands between shots unless a shot shows it happen. The cousin wears the purple pair; Louise's pair is navy-blue.\n\n" + "\n".join(f"- **{k}**: {v}" for k, v in BIBLE.items()) + "\n")
    masters = MASTERS
    print(len(S), "shots;", len(masters), "masters; lines covered:", len({s[0] for s in S}), "of 72; est credits", sum(18 if s[2] in masters else 8 for s in S) + 30 * len(S))
    print("masters:", ",".join("K_" + m for m in masters))
