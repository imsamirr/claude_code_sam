"""COM508 scene direction (Claude). "Two plus-size friends at the theme park: 3 parks and the last firework vs cancelled after day one."
Reference: Hollow Socks (Atria m1001297932604734), the same reference as COM507: an animated two-person A/B story with cutaways through the shoe.
User rule from COM507 (2026-12-09): "Here it needs to also be animation/cartoon style" -> animated, whatever the brief's "UGC + existing footage" says.
COM507 was claymation; the brief says keep COM507 and COM508 visually distinct, so COM508 is a polished 3D animated family-film look with
different characters: Sarah (plus-size, auburn side braid, white visor, coral tee, denim capris, ComfortWear Grey Pink) and
Jen (plus-size, deep brown skin, straw sun hat, turquoise blouse, khaki capri shorts, purple backpack, Hoka Bondi; navy ComfortWear only in the last shot).
Brand safety (dispatcher 2026-12-13): no Disney characters, castles, mouse ears, logos or park trademarks on screen; a GENERIC theme park.
Sides fixed in every two-shot: Jen LEFT, Sarah RIGHT (the brief's split: left Jen, right Sarah).
Row: (set, id, line, refs, keyframe prompt, motion prompt, model)   model: v = Veo 3.1 Lite 6 s, v4 = Veo 4 s, k = Kling 3.0 4 s
python edit/scenes508.py -> gen/jobs_kf.json, gen/jobs_vid.json, edit/script_table.md"""
import json
from pathlib import Path
ST0 = ("Still from an original 3D animated family film, vertical 9:16, polished stylized CG, warm saturated colours, characters exactly as on their character sheets. One full-frame picture, no split screen. ")
NOTEXT = "No text, no letters, no signs with words, no logos, no captions, no watermarks. "
SAFE = "Generic invented park: no castle, no mouse ears, no costumed characters, no logos. "
MT = " 3D animated film. Keep the characters, outfits, shoes and set exactly as in the first frame; natural motion; nothing new appears; no on-screen text; no speech, no voices."
OURS = "the Grey Pink knit shoe from the product reference (light-grey knit, pink collar, bungee laces with black toggle, pink square grid, heel tab, thick white rocker sole)"
NAVY = "the navy knit shoes from the navy product reference (navy knit, bright-blue accents, bungee laces, thick white rocker sole)"
HOKA = "Hoka Bondi running shoes (white mesh, light-blue accents, laces, very thick white foam midsole, blue HOKA word on the side)"
SF = "plus-size, auburn side braid, white visor, coral tee, denim capris, mint crossbody bag"
JF = "plus-size, deep brown skin, curly black hair, a wide-brimmed straw sun hat, turquoise sleeveless blouse, khaki capri shorts and a small purple backpack"
SARAH = "Sarah (Sarah sheet: " + SF + ", wearing " + OURS + ")"
JEN = "Jen (Jen sheet: " + JF + ", wearing " + HOKA + ")"
JENX = "Jen (Jen sheet, no hat, no backpack, barefoot)"
PARK = ("the sunny main avenue of a generic theme park: candy-coloured shopfronts with striped awnings, tall palm trees, a big white Ferris wheel and a looping roller coaster in the distance, "
        "a balloon cart, pale concrete pavement, cartoon visitors strolling. " + SAFE)
PLAZA = ("the same theme park's round central plaza at night: a lit fountain, the Ferris wheel glowing in coloured lights behind, a crowd of cartoon visitors looking up, colourful fireworks bursting in a dark-blue sky. " + SAFE)
QUEUE = ("a long outdoor switchback queue for a ride at the theme park in blazing midday sun: silver metal queue rails, pale baking concrete, palm trees, a colourful rocket-ship ride behind, people packed in line. " + SAFE)
ROOM = ("a resort hotel room: two beds with tropical leaf-print bedspreads (Jen's bed on the LEFT, Sarah's on the RIGHT), a nightstand with a lamp, beige carpet, "
        "a big window with palm trees and a distant Ferris wheel outside")
DOOR = "the open doorway of the same resort hotel room in morning light: beige carpet ending at a tiled threshold, a bright open-air corridor with palm trees beyond"
WALK = ("the theme park's long straight concrete exit walkway in late-afternoon golden light: lamp posts and benches along the side, palm trees, an open-air striped parking tram far away at the end. " + SAFE)
STREET = ("a cobblestone old-town street inside the theme park: pastel storybook shopfronts, flower boxes, lanterns, warm sun. " + SAFE)
RESORT = "the sunny front entrance of a resort hotel in the morning: a canopy, potted palms, a bench, clean paving"
STUDIO = "a sunny warm-beige tabletop with a softly blurred tropical palm-leaf backdrop and small warm string lights"
CUT = ("an extreme close-up side view at ground level of ONE foot in a shoe; the side wall of the shoe is cut away like a clean window so the inside is visible in cross-section")
JSK, SSK = "deep brown", "fair lightly tanned"
CSS, CSJ, PROP, GP, NB = "cs_sarah", "cs_jen", "prop_shoes", "GP", "NB"

S = [
 # ---------------- HOOK 1: the outcome split, winner first (as the reference) ----------------
 ("PARK", "h1_walk", "H1 One of these plus-size women did three Disney parks.", [CSS, GP],
  "Medium-wide shot on " + PARK + SARAH + " walks briskly toward the camera down the middle of the avenue with a bright happy smile, arms swinging, whole body and both shoes visible, the Ferris wheel behind her.",
  "She walks briskly toward the camera with light, bouncy steps, swinging her arms and smiling; visitors stroll behind her.", "v"),
 ("PARK", "h1_bench", "H1 The other cancelled the rest of her trip", [CSJ],
  "Medium shot on " + PARK + JEN + " sits slumped on a green park bench at the side of the avenue, exhausted, her right foot pulled up across her left knee, both hands gripping that shoe, her face wincing. Visitors walk past in the background.",
  "She rubs her foot through the shoe, winces, and her shoulders sag; visitors walk past behind her.", "v"),
 ("ROOM", "h1_pack", "H1 after the first day.", [CSJ],
  "Medium shot in " + ROOM + " in the evening, lamp on. " + JENX.replace(", barefoot", ", in white socks") + " sits on the edge of the LEFT bed, sadly zipping an open turquoise suitcase shut beside her; her white-and-blue running shoes lie on the carpet.",
  "She pulls the suitcase zipper closed slowly, then sighs and lets her head drop.", "v"),
 # ---------------- HOOK 2: the interview ----------------
 ("PARK", "h2_ask", "H2 We asked 2 plus-sized women", [CSJ, CSS],
  "Medium-wide shot on " + PARK + JEN + " on the LEFT and " + SARAH + " on the RIGHT sit side by side on a green park bench, whole bodies and all four shoes visible, both looking a little to the right of the camera with friendly faces; a bare hand holds a small black handheld microphone in from the right edge of the frame.",
  "The two women glance at each other and laugh, then lean toward the microphone; the hand holds the microphone steady.", "v"),
 ("PARK", "h2_mic", "H2 Disney, which shoes they were wearing?", [CSJ, CSS, "@K_h2_ask"],
  "v2 (user note H2 2.4): closer shot over the tour guide's shoulder, his hand holds the mic to Sarah; prompt in edit/v2jobs.py.",
  "The guide holds the microphone toward Sarah; she laughs and answers.", "v"),
 ("PARK", "h2_hoka", "H2 One said her Hokas", [CSJ, PROP, "@K_h2_ask"],
  "Same bench and light as the reference picture; the camera is now close and low. Close-up of Jen's foot (" + JSK + " skin, khaki capri hem) lifted toward the camera in one Hoka Bondi running shoe (white mesh with light-blue accents, the word HOKA in blue capitals on the side); its thick white foam midsole is visibly squashed and creased; her finger points at the creased foam.",
  "Her finger presses into the creased foam of the sole and she turns the shoe a little to show it; the shoe keeps its shape and logo.", "k"),
 ("PARK", "h2_ours", "H2 the other showed us", [CSS, GP, "@K_h2_ask"],
  "Same bench and light as the reference picture; the camera is now close and low. Close-up of Sarah's foot (" + SSK + " skin, denim capri hem) stretched out toward the camera in " + OURS + ", shown proudly from the side, clean and new.",
  "She turns her foot proudly from side to side and wiggles it; the knit flexes softly. The shoe keeps its exact design.", "k"),
 # ---------------- HOOK 3: fireworks vs the ice pack ----------------
 ("PARK", "h3_gate", "H3 Two plus-size friends went to Disney:", [CSJ, CSS],
  "Wide shot of the colourful arched entrance plaza of " + PARK + "in the morning: " + JEN + " on the LEFT and " + SARAH + " on the RIGHT walk side by side toward the camera through the plaza, excited, whole bodies visible.",
  "They walk side by side toward the camera; Sarah points ahead excitedly and Jen laughs.", "v"),
 ("PLAZA", "h3_fire", "H3 one was there for every single firework night,", [CSS],
  "Medium-wide shot in " + PLAZA + SARAH + " stands in the crowd facing the camera, whole body visible, clapping and laughing, her face lit by the coloured firework light.",
  "Fireworks burst and sparkle above; she claps and bounces on her toes, laughing.", "v"),
 ("ROOM", "h3_ice", "H3 and the other spent the vacation", [CSJ],
  "Medium-wide shot in " + ROOM + " in daytime, curtains half drawn. " + JENX + " lies propped on pillows on the LEFT bed, a blue gel ice pack resting on her bare feet, looking glumly toward the window where the distant Ferris wheel turns; her running shoes lie on the carpet.",
  "She shifts the ice pack on her feet, sighs and turns her head to the window.", "v"),
 ("ROOM", "h3_icefoot", "H3 icing her feet", [CSJ, "@K_h3_ice"],
  "Same room and light as the reference picture; the camera is now close. Close-up of Jen's bare swollen feet (" + JSK + " skin) on the tropical-print bedspread, her hand pressing a blue gel ice pack against her heel; her khaki capri hem visible.",
  "Her hand presses the ice pack against the heel and her toes curl slightly.", "k"),
 # ---------------- BODY ----------------
 ("PLAZA", "b01_fire", "L01 Sarah is still standing", [CSS],
  "Wide shot in " + PLAZA + SARAH + " stands among the crowd, seen three-quarter from behind, whole body and both shoes visible, looking up at the fireworks with her arms half raised.",
  "Fireworks burst overhead in many colours; she raises both arms in delight and sways.", "v"),
 ("PLAZA", "b01_face", "L01 watching the fireworks,", [CSS, "@K_b01_fire"],
  "Same plaza and light as the reference picture. Medium close-up of Sarah's face and shoulders, laughing with delight, lit by colourful firework light, pointing up at the sky with one hand.",
  "She points up and laughs; coloured firework light flickers across her face.", "v4"),
 ("ROOM", "b01_room", "L01 but her friend Jen", [CSJ],
  "Medium-wide shot in " + ROOM + " at night, lamp on. " + JENX + " sits on the edge of the LEFT bed, her bare swollen feet resting across an upside-down silver ice bucket on the carpet, a few ice cubes scattered; her white-and-blue running shoes lie tipped over nearby; tiny fireworks glow far away through the window.",
  "She sighs and slumps her shoulders; tiny fireworks flicker in the window.", "v"),
 ("ROOM", "b01_bucket", "L01 with her feet", [CSJ, "@K_b01_room"],
  "Same room and light as the reference picture; the camera is now low and close. Close-up of two bare swollen feet (" + JSK + " skin) resting across an upside-down silver ice bucket on beige carpet, ice cubes scattered, khaki capri hems visible.",
  "The feet shift slightly on the cold bucket and the toes flinch; the ice cubes glisten.", "k"),
 ("PARK", "b02_two", "L02 Same trip, same parks,", [CSJ, CSS],
  "Wide shot on " + PARK + "in the morning: " + JEN + " on the LEFT and " + SARAH + " on the RIGHT walk side by side toward the camera, whole bodies and all four shoes visible.",
  "They walk side by side toward the camera at an easy pace, chatting.", "v"),
 ("PARK", "b02_heat", "L02 same weight, same Florida heat.", [CSJ, CSS],
  "High wide shot over a crowded sunny walkway of " + PARK + "a blazing sun with a lens flare, heat shimmer rising off the pale concrete, visitors fanning themselves; in the middle, small in the frame, Jen in her straw hat and turquoise top (LEFT) and Sarah in her white visor and coral tee (RIGHT) walk side by side.",
  "Heat shimmer ripples over the concrete; visitors walk and fan themselves; the two women keep walking.", "v"),
 ("DOOR", "b03_pair", "L03 The only difference", [PROP, GP],
  "Low shot at floor level in " + DOOR + ": two pairs of feet stand side by side on the threshold, toes toward the camera. On the LEFT " + JSK + " legs with khaki capri hems in " + HOKA + ". On the RIGHT " + SSK + " legs with denim capri hems in " + OURS + ". Same size, same light.",
  "Both pairs of feet shift their weight, then take one step forward together over the threshold.", "k"),
 ("ROOM", "b04_lace", "L04 That morning, Jen laced up", [CSJ, CSS],
  "Medium-wide shot in " + ROOM + " in morning light: " + JEN + " sits on the edge of the LEFT bed bending over, tying the laces of her running shoes tight; in the background on the RIGHT bed " + SARAH.replace(", wearing " + OURS, ", in white socks") + " holds her grey-and-pink knit shoes in her lap.",
  "Jen pulls her laces tight with effort; Sarah in the background lifts one shoe to put it on.", "v"),
 ("ROOM", "b04_tie", "L04 her Hoka Bondi,", [PROP, "@K_b04_lace"],
  "Same room and light as the reference picture; the camera is now close and low. Close-up of two " + JSK + " hands tugging the white laces tight on one Hoka Bondi running shoe (white mesh with light-blue accents, the word HOKA in blue capitals on the side) on her foot on the beige carpet. Only Jen's hands, leg and shoe; no other person in the picture.",
  "The hands pull the laces tight and tie a firm double knot; the shoe stays the same.", "k"),
 ("ROOM", "b04_slip", "L04 and Sarah put on", [GP, "@K_b04_lace"],
  "Same room and light as the reference picture; the camera is now close and low. Close-up from the side: ONE " + OURS + " on the beige carpet; an " + SSK + " foot in a white sock is halfway in, the heel still above the collar, while an " + SSK + " hand holds the pull tab at the back between finger and thumb; denim capri hem visible. Exactly one shoe in the picture.",
  "The hand pulls the heel tab and the heel slides smoothly into the shoe until the foot is fully in; the hand lets go.", "k"),
 ("ROOM", "b04_stand", "L04 ComfortWear Ortho Stretch shoes.", [CSS, CSJ, "@K_b04_lace"],
  "Same room and light as the reference picture. Medium shot: " + SARAH + " stands up from the RIGHT bed in her shoes, smiling, bouncing lightly on her toes; Jen sits on the LEFT bed, softly out of focus.",
  "Sarah rises from the bed and bounces lightly on her toes with a big grin.", "v"),
 ("QUEUE", "b05_queue", "L05 Standing in long lines", [CSJ, CSS],
  "Wide shot of " + QUEUE + JEN + " on the LEFT and " + SARAH + " on the RIGHT stand next to each other in the line, whole bodies visible, fanning themselves with folded paper park maps, squinting in the sun.",
  "The line shuffles forward one small step; the two women fan themselves in the heat.", "v"),
 ("QUEUE", "b05_feet", "L05 both of their feet", [PROP, GP, "@K_b05_queue"],
  "Same queue and light as the reference picture; the camera is now at ground level. Low close-up of two pairs of feet standing still on hot pale concrete beside a silver queue rail: on the LEFT " + JSK + " ankles, a little puffy, in " + HOKA + "; on the RIGHT " + SSK + " ankles in " + OURS + ". Heat shimmer above the concrete. One single continuous picture from one camera, not two panels.",
  "Both pairs of feet shift their weight from foot to foot; heat shimmer ripples over the concrete.", "k"),
 ("QUEUE", "b06_jen", "L06 Jen's narrow toe box", [CSJ, "@K_b05_queue"],
  "Same queue and light as the reference picture. Medium shot of " + JEN + " standing in the line, wincing, looking down at her feet and lifting one foot slightly off the ground.",
  "She winces, lifts one foot off the ground and flexes it, then sets it down carefully.", "v"),
 ("QUEUE", "b06_cut", "L06 squeezing her bunions", [PROP],
  CUT.replace("an extreme", "An extreme") + " on hot pale concrete: a white-and-blue Hoka Bondi running shoe with the blue HOKA word on the uncut part of the side; inside, " + JSK + " toes are squeezed tightly together in the narrow toe box, the big-toe joint bunion swollen red and pressing hard against the side wall.",
  "Seen through the window, the toes squirm and press against the narrow sides and the red bunion pushes against the wall; the shoe stays whole.", "k"),
 ("QUEUE", "b07_top", "L07 Sarah's shoe has", [GP, CSS],
  "Top-down view looking straight down at two feet in " + OURS + " standing on pale concrete, denim capri knees at the top edge; the knit toe boxes look roomy and rounded.",
  "The stretch knit over the toe boxes flexes gently and rises a little as the toes move inside; the feet stay planted.", "k"),
 ("QUEUE", "b07_cut", "L07 so her toes", [GP],
  CUT.replace("an extreme", "An extreme") + " on hot pale concrete: " + OURS + "; inside, " + SSK + " toes lie relaxed and spread naturally with room on every side in the wide toe box.",
  "Seen through the window, the toes spread and wiggle freely inside the roomy toe box; the shoe stays whole.", "k"),
 ("STREET", "b08_watch", "L08 By 15,000 steps", [CSJ],
  "Close-up in " + STREET + "ONE " + JSK + " forearm and hand (Jen's, turquoise sleeveless top edge at the frame side) raised in front of the camera, wearing a simple black smartwatch whose screen reads \"15,420 steps\" and \"2:15 PM\"; no face in the picture; cobblestones and shopfronts blurred behind.",
  "She lifts her wrist and glances at the watch, the screen glows; her other hand keeps fanning.", "v4"),
 ("STREET", "b08_pov", "L08 on concrete and cobblestone,", [PROP, GP],
  "Low shot close to the ground following two pairs of feet walking side by side away from smooth concrete onto bumpy cobblestones in " + STREET + "on the LEFT " + JSK + " legs in " + HOKA + ", on the RIGHT " + SSK + " legs in " + OURS + ".",
  "Both pairs of feet walk forward over the cobblestones; the camera follows smoothly at ground level.", "v"),
 ("STREET", "b08_jen", "L08 Jen's body weight", [CSJ],
  "Medium-wide side view in " + STREET + JEN + " trudges heavily along the cobblestones, shoulders sagging, sweating, one hand on her hip, whole body and shoes visible.",
  "She walks slowly with heavy, tired steps from left to right, her shoulders sagging.", "v"),
 ("STREET", "b09_flat", "L09 Jen's Hokas went", [PROP],
  CUT.replace("an extreme", "An extreme") + " on cobblestones: a white-and-blue Hoka Bondi running shoe with the blue HOKA word on the uncut part of the side, and its very thick tall white foam midsole under a smooth simple cartoon " + JSK + " foot (plain skin, no bones, no muscles, no anatomy visible).",
  "The foot presses down with full body weight and the thick white foam midsole squashes down flatter and flatter until it is thin and packed flat, and stays flat. Locked-off camera.", "k"),
 ("STREET", "b09_arch", "L09 leaving her arches", [CSJ],
  "Medium close-up in " + STREET + JEN + " has stopped on the cobblestones, one foot lifted a little, bending to press her hand on the middle of that shoe under her arch, grimacing in pain; the shoe and its HOKA word clearly visible.",
  "She presses her hand under the arch of her foot through the shoe and winces, then sets the foot down gingerly.", "v"),
 ("STREET", "b10_insole", "L10 ComfortWear's firm anatomical arch", [GP],
  CUT.replace("an extreme", "An extreme") + " on cobblestones: " + OURS + "; through the window we see a thick contoured pink anatomical insole lying on top of the white sole, with a clearly raised firm hump under the middle of the foot, and a smooth simple cartoon " + SSK + " foot resting on it with the arch fully supported; no bones visible.",
  "The foot presses down with full weight; the raised arch of the insole holds firm and stays up under the arch of the foot.", "k"),
 ("STREET", "b10_step", "L10 so Sarah's arches", [CSS, GP],
  "Medium-wide side view in " + STREET + SARAH + " walks upright and steady along the cobblestones, smiling, whole body and both shoes visible.",
  "She walks confidently from left to right over the cobblestones with firm, steady steps, smiling.", "v"),
 ("WALK", "b11_walk", "L11 Then came the", [CSJ, CSS],
  "Wide shot on " + WALK + "seen from behind: " + SARAH + " on the RIGHT walks ahead toward the distant tram, " + JEN + " on the LEFT lags a few steps behind, limping slightly; long shadows.",
  "They walk away toward the tram; Sarah walks easily, Jen slows and limps further behind.", "v"),
 ("WALK", "b11_heel", "L11 Jen's crushed foam", [PROP],
  CUT.replace("an extreme", "An extreme") + " on concrete in golden light: the heel end of a white-and-blue Hoka Bondi running shoe whose white foam is crushed flat and thin; a " + JSK + " heel sits right above the concrete.",
  "The heel strikes down hard on the thin flat foam and the whole shoe jolts against the concrete.", "k"),
 ("WALK", "b11_knee", "L11 took the full impact", [CSJ, "@K_b11_walk"],
  "Same walkway and light as the reference picture. Medium shot of " + JEN + " stopped on the walkway, bending, one hand on her knee and the other pressing her lower back, wincing.",
  "She bends and rubs her knee, then straightens with a wince and presses her lower back.", "v"),
 ("WALK", "b11_sit", "L11 Halfway there, Jen", [CSJ, CSS, "@K_b11_walk"],
  "Same walkway and light as the reference picture. Medium-wide shot: " + JEN + " lowers herself onto a bench at the LEFT side of the walkway, exhausted; a few steps ahead on the RIGHT " + SARAH + " turns back toward her with concern.",
  "Jen sits down heavily on the bench and lets out a breath; Sarah turns back toward her.", "v"),
 ("WALK", "b12_cush", "L12 Sarah's cushioned heel", [GP],
  CUT.replace("an extreme", "An extreme") + " on concrete in golden light: the heel end of " + OURS + "; inside, a thick soft cushion under the " + SSK + " heel.",
  "The heel lands and the cushion under it compresses softly and springs back; the shoe stays whole.", "k"),
 ("WALK", "b12_roll", "L12 and the rocker sole", [GP, CSS],
  "Low side close-up on the walkway in golden light of ONE foot in " + OURS + " mid-step on the concrete, denim capri hem visible, the curved rocker sole clearly shown.",
  "The shoe rolls smoothly forward on its curved rocker sole from the heel through to the toe and pushes off.", "k"),
 ("WALK", "b12_stride", "L12 so walking felt", [CSS, "@K_b11_walk"],
  "Same walkway and light as the reference picture. Medium-wide shot of " + SARAH + " walking easily toward the camera, smiling, arms swinging, whole body visible.",
  "She walks toward the camera with an easy, relaxed stride, smiling.", "v"),
 ("PARK", "b13_bench", "L13 By noon on", [CSJ],
  "Wide shot on " + PARK + "at midday: " + JEN + " sits slumped on a green park bench on the LEFT, waving weakly with one hand toward the right; crowds walk past her.",
  "She waves weakly as if waving a friend on, then drops her hand; people walk past.", "v"),
 ("ROOM", "b13_text", "L13 By dinner, she", [CSJ],
  "Medium shot in " + ROOM + " in the evening, lamp on. " + JENX.replace(", barefoot", ", in white socks") + " sits on the LEFT bed typing on her phone (screen facing away), a sad, resigned face; an open turquoise suitcase beside her.",
  "She types on the phone, sighs and lowers it to her lap.", "v"),
 ("PARK", "b14_day3", "L14 And Sarah was", [CSS],
  "Medium-wide shot on " + PARK + "in the daytime: " + SARAH + " walks happily toward the camera holding a pink cotton candy, whole body visible.",
  "She walks toward the camera with a bouncy stride and takes a bite of cotton candy, smiling.", "v"),
 ("PLAZA", "b14_last", "L14 right until the", [CSS, "@K_b01_fire"],
  "Same plaza as the reference picture. Medium-wide shot of " + SARAH + " in the crowd, facing the camera, clapping as a huge golden finale firework fills the sky behind her.",
  "A giant golden firework bursts and rains down sparkles; she claps and cheers.", "v"),
 ("RESORT", "b15_box", "L15 Give your feet", [CSJ, CSS, NB],
  "Medium-wide shot at " + RESORT + ": " + SARAH + " on the RIGHT holds out an open plain white shoebox (no logo) to " + JEN + " on the LEFT; inside the box lies a pair of " + NAVY + ". Jen smiles, touched.",
  "Sarah hands the box over and Jen takes it with a warm smile and looks inside.", "v"),
 ("STUDIO", "b16_tag", "L16 ComfortWear's running 60%", [GP],
  "Product shot on " + STUDIO + ": a pair of " + OURS + " stands in the middle at true size; a red gift tag on a string reading \"60% OFF\" leans against the front shoe.",
  "The string lights twinkle softly and the tag sways slightly; the shoes do not change.", "k", '"60% OFF" on the tag'),
 ("STUDIO", "b16_ship", "L16 with free shipping,", [GP],
  "Product shot on " + STUDIO + ": an open kraft cardboard shipping box with tissue paper and a pair of " + OURS + " inside; a white label on the box front reads \"FREE SHIPPING\".",
  "The string lights twinkle and the tissue paper rustles slightly; nothing else moves.", "k", '"FREE SHIPPING" on the label'),
 ("STUDIO", "b16_seal", "L16 backed by a", [GP],
  "Product shot on " + STUDIO + ": a cream certificate with a gold seal and the words \"30-DAY MONEY-BACK GUARANTEE\" lies flat and square to the camera beside one " + OURS + ".",
  "The string lights twinkle and the gold seal glints; nothing else moves.", "k", '"30-DAY MONEY-BACK GUARANTEE" on the certificate'),
 ("STUDIO", "b16_card", "L16 and they're HSA/FSA", [GP],
  "Product shot on " + STUDIO + ": a blue benefits card with the words \"HSA / FSA ELIGIBLE\" and no numbers lies flat and square to the camera beside one " + OURS + ".",
  "The string lights twinkle and the card catches a soft glint; nothing else moves.", "k", '"HSA / FSA ELIGIBLE" on the card'),
 ("PARK", "b17_both", "L17 Grab a pair", [CSJ, CSS, NB],
  "Wide shot on " + PARK + "in the morning: " + JEN.replace(HOKA, NAVY) + " on the LEFT and " + SARAH + " on the RIGHT walk arm in arm toward the camera, laughing, whole bodies and all four shoes visible.",
  "They walk arm in arm toward the camera with light, happy steps, laughing.", "v"),
 ("STUDIO", "end", "END card", [GP],
  "Clean product shot on " + STUDIO + ": a pair of " + OURS + " stands in the lower-middle of the frame at true size, the upper third of the picture is plain soft blurred background.",
  "The string lights twinkle and soft palm-leaf shadows sway slowly behind; the shoes do not change.", "k"),
]
CHAIN = {} and {"b09_flat": ("K_b09_flat", "K_b09_flat2", "The foot presses down with full body weight and the thick white foam midsole slowly squashes flatter and flatter until it is thin and packed flat, and stays flat. Locked-off camera.")}
EXTRA_KF = [] and [("K_b09_flat2", ["@K_b09_flat"], "Exactly the same picture as the reference image, same shoe, same foot, same framing and background, with one big change: the whole white foam midsole is now crushed paper-thin and pancake-flat, only a thin sliver of foam left between the foot and the ground, bulging out sideways, and the foot sits much lower.")]
SID = [s[1] for s in S]; assert len(SID) == len(set(SID))
DUR = {"v": 6, "v4": 4, "k": 4}
if __name__ == "__main__":
    P = Path(__file__).resolve().parent.parent; G = P / "gen"; kf, vid = [], []
    for s in S:
        st, sid, line, refs, k, m, mdl = s[:7]; txt = s[7] if len(s) > 7 else None
        hoka = "HOKA" in k
        tail = ("The only lettering anywhere is " + txt + ", spelled exactly, sharp and legible; no other text. ") if txt else \
               ("The only lettering anywhere is the word HOKA on the running shoes; no other text, no captions, no watermarks. " if hoka else
                ('The only lettering is "15,420 steps" and "2:15 PM" on the watch screen; no other text. ' if sid == "b08_watch" else NOTEXT))
        kf.append({"id": "K_" + sid, "prompt": ST0 + tail + k, "refs": refs})
        if sid in CHAIN: a, b, mm = CHAIN[sid]; vid.append({"id": "V_" + sid, "model": "kling-3.0", "first": a, "last": b, "dur": 5, "prompt": mm + MT})
        else: vid.append({"id": "V_" + sid, "model": "veo-3.1-lite" if mdl.startswith("v") else "kling-3.0", "first": "K_" + sid, "dur": DUR[mdl], "prompt": m + MT})
    for i, r, p in EXTRA_KF: kf.append({"id": i, "prompt": ST0 + "The only lettering anywhere is the word HOKA on the shoe; no other text. " + p, "refs": r})
    json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    rows = ["# COM508 script table (gate 2)\n", "Persona (StefanBrain): Persona 6 'The Plus-Size / Heavy-Weight Woman' x Persona 2 'The High-Step Vacationer'.\n",
            "| Line (words over the shot) | What the viewer must SEE | Where | Shoes | Shot id |", "|---|---|---|---|---|"]
    for s in S:
        sh = ("Hoka (Jen)" if "Hoka" in s[4] or "HOKA" in s[4] else "") + (" / " if ("Hoka" in s[4] or "HOKA" in s[4]) and ("Grey Pink" in s[4]) else "") + ("Grey Pink (Sarah)" if "Grey Pink" in s[4] else "") + (" navy (Jen)" if "navy" in s[4] else "")
        rows.append(f"| {s[2]} | {s[4][:230]} | {s[0]} | {sh} | {s[1]} |")
    (P / "edit" / "script_table.md").write_text("\n".join(rows) + "\n")
    print(len(S), "shots;", sum(1 for v in vid if v["model"] == "kling-3.0"), "kling;", sum(1 for v in vid if v["model"] != "kling-3.0"), "veo; masters:", [x["id"] for x in kf if not any(r.startswith("@") for r in x["refs"])].__len__())
