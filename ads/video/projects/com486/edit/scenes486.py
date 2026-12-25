"""COM486 scene direction (Claude). The COM461 gift Q&A script as a knitted-mascot "claymation" ad.
Reference: Metabolae m2815942988802741 (knitted plush mascot to camera with lip-sync, office + warehouse, literal 3D cutaways, offer burst, no end card).
Words: StefanBrain (chat_548ad76c2bbb4e028a164855e0873825), edit/vo_script.json; on-screen words edit/onscreen_text.json. No audience-facing word is written here.
Cast: Archie (knitted shoe-fitter mascot, one outfit) carries the ad; mom, 68, plus-size (stiff brown flats at home, then Burgundy ComfortWear); teacher, 45, plus-size (flat white canvas sneakers, then Black Purple).
Row: (set, id, line, refs, keyframe prompt, motion prompt, model)   model: v = Veo 3.1 Lite 8 s, k = Kling 3.0 pro 5 s, a = lip-sync (Kling AI Avatar on the keyframe + the line's audio; motion prompt = acting)
python edit/scenes486.py -> gen/jobs_kf.json, gen/jobs_vid.json, edit/script_table.md"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style486 import *
R = "../../../brands/comfortwear/reference/"
REF = {"OF": "gen/K_h1_read.png", "A": "gen/cs_archie.png", "M": "gen/cs_mom.png", "M2": "gen/cs_mom2.png", "T": "gen/cs_teacher.png", "BP": R + "shoe_black_purple.png", "BU": R + "shoe_red_burgundy.png", "NB": R + "shoe_navy_blue.png"}
NOBODY = " Nobody else in the picture."
MITT = ("Archie's two cream knitted mitten hands (thumb, no separate fingers), each with its navy cable-knit sleeve and cream-striped cuff coming in from the bottom edge of the frame; exactly two mittens, no other hands, no face. ")
MOMF = "a warm, heavy-set plus-size woman of 68 with fair lightly tanned skin, short curly silver-white hair, small gold stud earrings, a dusty-rose knit cardigan over a cream blouse, loose navy ankle-length trousers"
MOM = "the mom (mom sheet: " + MOMF + ", stiff narrow dark-brown leather slip-on flats with no logo, her ankles and feet visibly puffy and swollen)"
MOM2 = "the mom (mom sheet: " + MOMF + ", wearing " + BU + " on both feet)"
TEAF = "a friendly plus-size woman of 45 with deep brown skin, shoulder-length dark curly hair under a yellow headband, a teal knee-length shirt dress with a thin brown belt, a mustard cardigan, a lanyard with a blank badge"
TEA = "the teacher (teacher sheet: " + TEAF + ", plain flat white canvas sneakers with thin flat soles and no logo)"
TEA2 = "the teacher (teacher sheet: " + TEAF + ", but now wearing " + BP + " on both feet)"
DESK = OFFICE + ARCHIE + " sits in a wooden swivel chair at the desk. A large desktop computer monitor stands on the desk; its whole screen is one flat, even, pure bright chroma-key green rectangle with nothing on it, completely unobstructed, nothing overlaps it. "
LIVING = "the mom's cosy living room in golden late-afternoon light: a floral armchair on a patterned rug over a wooden floor, a side table with a lamp and a framed photo, a window with lace curtains. "
CLASS = "a colourful elementary school classroom with nobody else in it: a clean whiteboard with a tray of markers, walls with plain coloured paper shapes (no writing), small empty desks and chairs, a shiny speckled grey linoleum floor, daylight from tall windows. "
KITCH = "the mom's bright kitchen with a hard cream tile floor, wooden cabinets, a stove with a steaming pot and a chopping board with vegetables, warm evening light. "
PARK = "a leafy park path in fresh early-morning golden light, wide lawns, a pale gravel path, open sky. "
STAND = WARE + "Behind the packing table stands a festive holiday display: a pyramid of kraft shoe boxes tied with red ribbons, a small decorated pine tree with warm lights, shipping cartons stacked at the sides. "

S = [
 # ------------- HOOKS (each hook has its own shots; the monitor question is pinned in the edit from edit/onscreen_text.json) -------------
 ("OFFICE", "h1_read", "H1 What shoes should I get my 68-year-old mom who loves to travel?", ["A"],
  "ONE single vertical image filling the whole tall frame (not a strip, not panels, not a storyboard). Medium close shot, camera locked off, in " + DESK + "The monitor is big, filling the left half of the frame from the middle up, angled to face the camera. Archie sits in his chair to its right, seen chest-up, his body turned toward the camera and his face in three-quarter view toward the camera so both eyes and his whole mouth are clearly visible, "
  "his eyes glancing sideways at the screen, his left mitten pointing at the screen without touching or overlapping it, mouth open mid-word, eyebrows raised with interest." + NOBODY,
  "Archie reads the question on the screen aloud, pointing at it, eyebrows lifting on the important words, small nods; camera locked off; the green screen stays flat and unobstructed.", "a"),
 ("OFFICE", "h1_care", "H1 She's carrying extra weight and her feet swell every single afternoon.", ["A"],
  "Close-up, slightly low angle, in " + OFFICE + ARCHIE + " sits in his wooden swivel chair, framed tightly from the chest up so his head and shoulders fill most of the frame, turned to face the camera directly, head tilted, eyebrows drawn up in the middle with real sympathy, mouth open mid-word, one mitten resting on his chest. "
  "The curved wooden back of the chair shows behind his shoulders; the blurred desk lamp and shelves of kraft boxes behind him; no monitor in this shot." + NOBODY,
  "Archie speaks straight to the camera with a caring, concerned face, shakes his head gently, then gives one slow understanding nod.", "a"),
 ("OFFICE", "h2_over", "H2 If your mom's feet look like balloons,", ["OF", "A"],
  "ONE single vertical image. The same office, desk, old cream desktop monitor with its flat pure chroma-key green screen and the same Archie as in the office reference picture, in " + OFFICE +
  "New camera angle: a close shot at desk height. The monitor fills the left half of the frame, its green screen facing the camera, flat, even and completely unobstructed. On the right half, " + ARCHIE + " sits in his chair, seen head and shoulders, large, "
  "facing the camera with wide eyes and high eyebrows, his cheeks puffed out, mouth open mid-word, one mitten raised beside his cheek. There is exactly ONE Archie in the picture: no second puppet, no back of another head in the foreground. No labels or logos on any box." + NOBODY,
  "Archie talks to the camera with wide eyes, puffing his cheeks out once like balloons; camera locked off; the green screen stays flat and unobstructed.", "a"),
 ("OFFICE", "h2_point", "H2 she needs better shoes.", ["A"],
  "Medium shot from the front in " + OFFICE + ARCHIE + " has swivelled his chair to face the camera, seen from the knees up, leaning forward, one mitten raised and pointing at the camera, a firm friendly look, mouth open mid-word. The desk and the side of the monitor (screen not visible) at the left edge." + NOBODY,
  "Archie leans in and wags his raised mitten at the camera on each word, firm but friendly, then nods once.", "a"),
 ("OFFICE", "h3_lean", "H3 Shopping for a woman in her 70s?", ["OF", "A"],
  "ONE single vertical image. The same office, the same wooden desk, the same old cream desktop monitor with its flat pure chroma-key green screen and the same Archie as in the office reference picture, in " + OFFICE +
  "New camera angle: the camera is closer and a little lower. " + ARCHIE + " has stood up from his chair and leans with both mittens on the desk top, far forward toward the camera, seen from the waist up, facing the camera with both eyes and his whole mouth visible, a curious bright face, one eyebrow up, mouth open mid-word. "
  "The monitor stands on the desk at the left of the frame beside him, its green screen facing the camera, flat, even and completely unobstructed; his mittens and body do not overlap the screen. No labels or logos on any box." + NOBODY,
  "Archie leans toward the camera and asks a question with one eyebrow raised, tilting his head, then glances at the screen and back; camera locked off; the green screen stays flat and unobstructed.", "a"),
 # ------------- L01 three non-negotiables -------------
 ("OFFICE", "b01_hop", "L01 I'd look for three non-negotiables:", ["A"],
  "Wide shot from behind the desk in " + OFFICE + ARCHIE + " seen whole, from behind and slightly to the side, has just hopped down from the wooden swivel chair and walks away from the camera toward the open doorway at the back, through which we see " + WARE +
  "He is mid-step, one mitten raised in a little wave, the yellow tape measure resting around his neck. His whole body and both felt boots visible, feet on the wooden floor." + NOBODY,
  "Archie walks with a bouncy waddle away from the camera through the doorway into the warm warehouse, real steps with his boots on the floor; the chair behind him turns slowly; camera follows a little.", "v"),
 ("WARE", "b02_toebox", "L01 a wide toe box,", ["A", "BP"],
  "Close top-down shot onto the wooden packing table in " + WARE + MITT + "One mitten holds " + BP + " steady on the table by its heel, seen from directly above with the toe pointing up the frame, the wide rounded knit front large in the middle of the frame; "
  "the other mitten points at the wide rounded front of the shoe from the side without covering it. Tissue paper and an open kraft box at the edge.",
  "Very little movement: the pointing mitten slowly moves a short way along the side of the wide rounded front of the shoe and back; the other mitten keeps holding the heel. The shoe stays perfectly still and unchanged. Only these two mittens exist: no third hand or arm ever enters the frame from any side.", "v"),
 ("WARE", "b03_arch", "L01 firm arch support that won't collapse under real weight,", ["A", "BP"],
  "Close shot over the wooden packing table in " + WARE + MITT + "One mitten holds " + BP + " tilted toward the camera so we look down into its opening; the other mitten has lifted the shoe's thick contoured insole half out: "
  "a grey moulded insole with a clearly raised arch and a deep heel cup, large in the middle of the frame, bigger than the shoe.",
  "The mitten presses down hard on the raised arch of the insole; the arch does not flatten and springs straight back, holding its shape; it presses once more and it holds. Exactly two mittens the whole time.", "v"),
 ("WARE", "b04_knit", "L01 and a soft stretch upper.", ["A", "BP"],
  "Close side-on shot at table height in " + WARE + BP + " stands on the wooden packing table, side view, toe to the left, filling most of the width of the frame, sharp, every knit stitch visible. " + MITT + "One mitten rests on the table behind the heel; the other strokes along the soft knit upper near the collar.",
  "The mitten strokes gently along the soft knit upper from the collar toward the toe and pats it; the knit stays smooth and in shape, no stretching, no rippling. Exactly two mittens the whole time.", "v"),
 ("WARE", "b05_three", "L01 ComfortWear's got all three.", ["A", "BP"],
  "Medium shot in " + WARE + ARCHIE + " stands behind the wooden packing table, seen from the knees up, facing the camera, holding up " + BP + " in both mittens at chest height, side-on to the camera with its toe to the left, sharp and large, about half the width of the frame, in the middle of the frame. "
  "He looks into the camera with a proud smile, mouth open mid-word. An open kraft shoe box with tissue paper on the table." + NOBODY,
  "Archie speaks proudly to the camera, lifting the shoe a little on the last word and nodding; the shoe stays unchanged in his mittens.", "a"),
 # ------------- L02 the sale -------------
 ("WARE", "b06_sale", "L02 And right now, ComfortWear's running their holiday sale, 60% off sitewide.", ["A"],
  "Medium shot, straight on, in " + WARE + ARCHIE + " stands in the middle of the warehouse aisle in front of tall shelves of kraft boxes, seen from the knees up, in the LOWER two-thirds of the frame with clear open space above his beanie (shelves and garlands, soft focus), "
  "both mittens thrown up and out with delight, a big open smile, mouth open mid-word, eyebrows high." + NOBODY,
  "Archie announces great news to the camera, bouncing on his boots, mittens up, beaming; camera locked off.", "a"),
 ("WARE", "b07_shelf", "L02 So if you've had your eye on a pair for yourself,", ["A", "BU"],
  "Wide side-on shot along an aisle of " + WARE + ARCHIE + " seen whole in profile on the right, mouth closed in a warm smile, reaching up with one mitten to a low wooden shelf of neatly stacked kraft shoe boxes; on the shelf at his eye level one box stands open showing a pair of " + BU +
  ". His boots on the concrete floor, whole body visible." + NOBODY,
  "Archie sweeps his mitten warmly along the row of stacked boxes toward the open box with the burgundy pair and pats the shelf beside it; string lights twinkle; nothing else changes.", "v"),
 ("WARE", "b08_gift", "L02 or you're buying a gift for someone whose feet hurt every day,", ["A", "BU"],
  "Close shot over the wooden packing table in " + WARE + "A kraft shoe box stands open on the table with a pair of " + BU + " nestled in white tissue paper, toes toward the camera, large in the middle of the frame; a red satin ribbon lies under the box with both ends free and a blank kraft gift tag beside it. " +
  MITT + "The mittens hold the two ribbon ends at the sides of the box.",
  "The two mittens lift the red ribbon ends up over the box and cross them, starting a bow; the shoes stay still in the tissue. Exactly two mittens the whole time.", "v"),
 ("WARE", "b09_grab", "L02 this is the time to grab them.", ["A"],
  "Close-up in " + WARE + ARCHIE + " seen head and shoulders, facing the camera, leaning in with an eager, encouraging smile, mouth open mid-word, one mitten up beside his face giving a little 'come on' wave; warm string lights blurred behind." + NOBODY,
  "Archie urges the camera on with an eager smile and a quick beckoning wave of his mitten, nodding.", "a"),
 # ------------- L03 the mom at 4:30 -------------
 ("LIVING", "c01_sit", "L03 When an older woman carries extra weight, standard shoes turn into a vice.", ["M"],
  "Wide shot in " + LIVING + MOM + " seen whole, is lowering herself heavily into the floral armchair, one hand on the armrest, the other on her knee, a tired, strained face. Her whole body and both tight brown shoes visible on the rug." + NOBODY,
  "She lowers herself slowly and heavily into the armchair with effort, lets out a breath and winces down at her feet.", "v"),
 ("LIVING", "c02_swell", "L03 By late afternoon, gravity and pressure cause her feet to swell.", ["M"],
  "Low close shot at rug level in " + LIVING + "The lower legs and feet of " + MOM + " as she sits in the floral armchair, legs running out of the top edge of the frame against the plain front of the armchair: both feet in the stiff narrow dark-brown flats, the puffy swollen tops of her feet and ankles bulging over the tight edges of the shoes. "
  "Golden window light falls across the rug. Her hand rests on her knee at the top of the frame." + NOBODY,
  "Very little movement: both feet stay planted on the rug in the closed brown shoes; she only shifts her weight slightly and her hand rubs her knee; the light on the rug slowly moves. The shoes stay closed leather flats the whole time, exactly as in the first frame.", "v"),
 ("LIVING", "c03_squeeze", "L03 Tight shoes squeeze her toes and crush her arches.", ["M"],
  "Top-down close shot in " + LIVING + "Seen from directly above, the two feet of " + MOM + " side by side on the patterned rug in the stiff narrow pointed dark-brown flats, toes pointing up the frame; the narrow pointed fronts pinch her feet, the leather bulging outward at the big-toe joints on both sides, puffy skin pressing over the shoe edges. Navy trouser hems at the bottom of the frame." + NOBODY,
  "The feet press and squirm inside the tight narrow shoes, the leather straining at the sides of the big-toe joints; one foot rolls outward in discomfort. No bare toes appear.", "v"),
 ("LIVING", "c04_kick", "L03 The first thing she does when she gets home is kick them off and rub her sore heels.", ["M"],
  "Medium-wide shot in " + LIVING + MOM + " sits in the floral armchair, seen whole, bending forward: she has just pushed one stiff brown flat off with her other foot, the empty shoe lying on its side on the rug, that foot now in a thin beige sock, lifted onto her other knee, both her hands reaching for its heel; "
  "the other foot still wears its brown shoe. Her face shows relief and soreness." + NOBODY,
  "She gently rubs the heel of her socked foot with both hands, slowly, eyes closing with a relieved sigh, shoulders dropping. The brown shoe on the rug and the brown shoe on her other foot stay exactly where they are and unchanged. Exactly two hands, always on her foot.", "v"),
 # ------------- L04 two pairs -------------
 ("WARE", "d01_two", "L04 That's why so many people use this sale to grab two pairs.", ["A", "BP", "BU"],
  "Medium shot in " + WARE + ARCHIE + " stands behind the wooden packing table, seen from the knees up, facing the camera, proudly holding up two shoes side by side at chest height, one in each mitten, both side-on with toes pointing outward: in his right mitten " + BP + ", in his left mitten " + BU +
  ". Both shoes sharp, the same size, large in the middle of the frame. Big smile, mouth open mid-word." + NOBODY,
  "Archie speaks enthusiastically to the camera, lifting first one shoe a little, then the other; both shoes stay unchanged in his mittens.", "a"),
 ("WARE", "d02_pair", "L04 One pair as a gift for her and a second pair for yourself,", ["A", "BP", "BU"],
  "Close shot at table height in " + WARE + "Two single shoes stand upright side by side on the wooden packing table, both in clean side view with toes to the left, the same size, sharp, large in the middle of the frame: on the left " + BU +
  " with a red satin ribbon tied in a bow around it and a blank kraft gift tag; on the right " + BP + ", plain. Each is one whole, undistorted shoe. " + MITT + "One mitten rests on the table beside each shoe, not covering them.",
  "Very little movement: one mitten gently touches the bow on the burgundy shoe, then the other mitten pats the table beside the black shoe. Both shoes stay perfectly still, whole and unchanged. Exactly two mittens the whole time.", "v"),
 ("WARE", "d03_colors", "L04 or two different colors so she's got one for walks and one for around the house.", ["A", "BP", "BU"],
  "Medium close shot from a slight side angle in " + WARE + ARCHIE + ", wearing his navy-blue ribbed knit BEANIE with the cream pom-pom on his head as always, stands at the end of the wooden packing table, seen from the waist up, turned three-quarters to the camera, "
  "holding one shoe in each mitten: " + BU + " raised high in one mitten beside his face, and " + BP + " in his other mitten at chest height. Exactly two shoes in the picture, one in each mitten, none on the table. His whole face is visible, nothing in front of his mouth; delighted face, mouth open mid-word." + NOBODY,
  "Archie talks to the camera, raising the burgundy shoe on one beat and then the black-purple shoe on the next, like weighing two lovely choices; his mittens never cover his face; his beanie stays on; exactly two shoes, both unchanged.", "a"),
 ("WARE", "d04_sixty", "L04 That's two pairs at 60% off.", ["A"],
  "Close-up, straight on, in " + WARE + ARCHIE + " seen head and shoulders facing the camera, one mitten raised beside his face showing 'two' with his thumb and mitten apart, eyebrows high, a wide amazed smile, mouth open mid-word; pine garland and warm lights blurred behind." + NOBODY,
  "Archie says it to the camera with amazed delight, eyebrows jumping, a little shake of the head as if he can hardly believe it, then a big nod.", "a"),
 # ------------- L05 nurses and teachers -------------
 ("CLASS", "e01_board", "L05 ComfortWear was originally designed for nurses and teachers,", ["T"],
  "Wide shot in " + CLASS + TEA + " stands at the whiteboard seen whole, turned three-quarters, one arm raised drawing a big sun with a marker, smiling toward the unseen class. Her whole body and both white canvas sneakers on the linoleum visible.",
  "She finishes drawing the sun on the whiteboard with big arm movements, turns toward the room and gestures to it with a smile; her feet stay on the floor.", "v"),
 ("HOSP", "e02_nurse", "L05 women who spend 8 to 10 hours on their feet", [],
  "Wide shot down a bright hospital corridor with a shiny pale linoleum floor, handrails and closed doors: a woman nurse of 50 with fair skin and a grey-blonde ponytail, in plain teal scrubs and plain white clogs with no logo, walks briskly toward the camera pushing a small supply cart, tired but determined, seen whole, feet on the floor." + NOBODY,
  "The nurse walks briskly toward the camera pushing the cart with real steps on the shiny floor, glancing at her watch.", "v"),
 ("CLASS", "e03_floor", "L05 on hard linoleum and concrete floors with almost no chance to sit down.", ["T"],
  "Low shot at floor level in " + CLASS + "In the foreground the hard shiny speckled linoleum floor fills the lower half of the frame; " + TEA + " walks across it between the small empty desks, seen whole from a low angle, carrying a stack of workbooks, an empty small chair pushed in at the desk beside her. Her white canvas sneakers mid-step on the hard floor.",
  "She walks across the hard floor between the desks with real steps, setting workbooks down on desks as she goes, never sitting; the camera slides low along the floor with her.", "v"),
 # ------------- L06 the teacher at two -------------
 ("CLASS", "f01_tired", "L06 Take an elementary school teacher carrying a bit of extra weight.", ["T"],
  "Medium shot in " + CLASS + TEA + " stands beside the whiteboard seen from the knees up, facing the camera side-on, one hand holding a marker against the board, the other hand pressed to the small of her back, shoulders dropped, a brave tired smile.",
  "She writes a wavy line on the board, pauses, presses her hand into the small of her back and shifts her weight from one hip to the other with a tired breath.", "v"),
 ("CLASS", "f02_feet", "L06 By two in the afternoon, her feet feel completely wrecked", ["T"],
  "Low close shot at floor level in " + CLASS + "The lower legs and feet of " + TEA + " standing at the foot of the whiteboard wall, legs running out of the top edge of the frame against the plain wall under the board: both feet in the flat white canvas sneakers on the hard speckled linoleum, "
  "one foot rolled onto its outer edge to take the weight off, the other heel lifted. The hem of her teal dress at the top edge.",
  "Her feet shift uncomfortably: she rolls one foot onto its edge, lifts the other heel, sets it down and rocks back onto her heels; feet stay on the floor.", "v"),
 ("CLASS", "f03_archie", "L06 from standing at the board and walking classroom halls.", ["T", "A"],
  "Wide shot from the back of " + CLASS + TEA + " walks slowly along the front of the room past the whiteboard toward the open classroom door on the right, seen whole, a little stiffly, one hand trailing along the board tray. "
  "In the near bottom-left corner of the frame, large and close to the camera, " + ARCHIE + " leans into the picture from the side, seen head and shoulders in three-quarter back view, watching her with soft understanding eyebrows, mouth closed.",
  "The teacher walks slowly along the whiteboard. The knitted puppet in the corner nods his head slowly twice and otherwise stays exactly as in the first frame.", "v"),
 # ------------- L07 foam versus arch support -------------
 ("WARE", "g01_why", "L07 That's why ComfortWear works so well.", ["A", "BP"],
  "Medium close shot in " + WARE + ARCHIE + " stands behind the wooden packing table, seen from the waist up, facing the camera, one mitten resting on " + BP + " that stands on the table beside him, side-on, sharp; on the table in front of him lie two insoles side by side: a thin flat pale-yellow soft foam insole and a thick grey contoured insole with a raised arch. "
  "He looks into the camera with a knowing smile, mouth open mid-word." + NOBODY,
  "Archie explains to the camera with a knowing smile, patting the shoe beside him once and nodding.", "a"),
 ("WARE", "g02_foam", "L07 Instead of squishy running foam that goes flat under her weight before lunch,", ["A"],
  "Close shot of the wooden packing table in " + WARE + "Large in the middle of the frame, ONE thin pale-yellow soft foam insole lies flat on the table top, seen from the side and slightly above. " + MITT +
  "One mitten presses straight down with its whole palm on the middle of the foam insole, which is squashed paper-thin and flat under the mitten; the other mitten rests on the table beside it. "
  "Behind the insole, smaller and soft, stands a generic chunky white running shoe with a very thick soft white foam sole and no logo. There is only one insole in the picture.",
  "The mitten presses down on the soft pale-yellow foam insole, lifts, and the foam stays squashed flat and thin with a dent that does not recover; the mitten presses again. Exactly two mittens the whole time.", "v"),
 ("WARE", "g03_firm", "L07 the podiatrist-recommended arch support stays firm all day,", ["A", "BP"],
  "Close shot of the wooden packing table in " + WARE + "Large in the middle of the frame lies a thick grey moulded ComfortWear insole with a clearly raised arch and a deep heel cup, seen from the side and slightly above; behind it, smaller and soft, stands " + BP + ". " + MITT +
  "One mitten presses down on the raised arch of the grey insole, which keeps its full raised shape under the mitten; the other mitten steadies the insole's heel.",
  "The mitten presses down hard on the raised arch of the grey insole and lifts: the arch keeps its full shape every time, firm and unchanged. Exactly two mittens the whole time.", "v"),
 ("CLASS", "g04_tall", "L07 taking pressure off her knees and lower back.", ["T", "BP"],
  "Medium-wide shot in " + CLASS + TEA2 + " stands tall and easy at the whiteboard, seen whole, shoulders back, both hands free and relaxed (no hand on her back), smiling as she points up at a drawing of a sun on the board. Her knees straight, her whole body and both black-purple shoes sharp on the linoleum.",
  "She stands upright and relaxed, points to the board, then steps easily sideways with real steps, light on her feet, smiling.", "v"),
 # ------------- L08 toe box and knit -------------
 ("LIVING", "h01_toes", "L08 The wide toe box gives her toes room to spread out naturally", ["BU"],
  "Stylized 3D-cartoon rendering like the rest of the film (NOT a photograph). Nobody else in the picture, only two feet and the rug. First-person view: a woman looks straight down at her own two feet standing side by side on a patterned rug in the mom's living room. "
  "Her navy trouser hems are at the BOTTOM edge of the frame, and the shoes point away from her toward the TOP of the frame: we see the tops of both shoes, the laces and toggles in the middle and the wide rounded knit toe ends nearest the top of the frame. She wears " + BU + " on both feet. The wide rounded fronts are large in the middle of the frame.",
  "Under the soft knit, the fronts of both shoes move gently as the feet inside settle and spread; both feet stay flat on the rug the whole time, only rocking a little. The shoes keep their shape.", "v"),
 ("LIVING", "h02_compare", "L08 instead of being crammed together.", ["BU"],
  "Top-down close shot of a patterned rug on a wooden floor in the mom's living room: two single shoes stand side by side seen from directly above, toes pointing up the frame, same size, same light: on the left one stiff narrow pointed dark-brown leather slip-on flat with no logo, on the right one " + BU +
  " with its wide rounded front, clearly much wider at the toes. A woman's hand with a dusty-rose cardigan sleeve, forearm coming in from the bottom edge, holds the brown flat by its heel. Exactly one hand." + NOBODY,
  "The hand taps the toe of the narrow brown shoe once, then slides it away out of the left side of the frame, leaving the wide burgundy shoe alone in the middle of the rug; the burgundy shoe stays still. Exactly one hand.", "v"),
 ("LIVING", "h03_evening", "L08 And the flexible knit upper stretches as her feet swell in the afternoon,", ["M2", "BU"],
  "Medium-wide shot in " + LIVING + MOM2 + " sits back comfortably in the floral armchair in the golden late-afternoon light, seen whole, a cup of tea in her hands, legs stretched out with her feet resting on a low footstool so both burgundy shoes are sharp and large in the lower middle of the frame, still on her feet. Relaxed, content smile." + NOBODY,
  "She sips her tea and gently rocks her feet side to side on the footstool, shoes on, perfectly comfortable; the knit keeps its shape, no stretching or rippling; the window light glows.", "v"),
 ("CAF", "h04_caf", "L08 whether she's on cafeteria duty,", ["T", "BP"],
  "Medium-wide shot in a bright school cafeteria with long empty tables, a serving counter with trays and a shiny floor: " + TEA2 + " walks along between the tables seen whole, carrying a stack of lunch trays, cheerful. Both black-purple shoes sharp on the floor." + NOBODY,
  "She walks along between the cafeteria tables with easy real steps, setting a tray down on a table as she passes, smiling.", "v"),
 ("SHOP", "h05_aisle", "L08 walking the grocery aisles,", ["M2", "BU"],
  "Medium-wide shot down a bright supermarket aisle with shelves of plain coloured boxes and jars without any writing and a shiny tile floor: " + MOM2 + " pushes a shopping cart with a few vegetables toward the camera, seen whole, upright and cheerful. Both burgundy shoes sharp on the tile, in the lower middle of the frame." + NOBODY,
  "She pushes the cart toward the camera with easy, steady real steps, glancing at a shelf with a smile.", "v"),
 ("KITCH", "h06_kitchen", "L08 or standing in the kitchen making dinner.", ["M2", "BU"],
  "Medium-wide shot in " + KITCH + MOM2 + " stands at the stove seen whole in three-quarter view, stirring the steaming pot with a wooden spoon, humming, relaxed, weight even on both feet. Both burgundy shoes sharp on the cream tile floor." + NOBODY,
  "She stirs the pot, tastes from the spoon with a pleased nod, and shifts easily from one foot to the other, comfortable; steam rises.", "v"),
 # ------------- L09 grip, collar, laces -------------
 ("WARE", "i01_tread", "L09 Plus, the outsole has slip-resistant grip,", ["A", "BP"],
  "Close shot in " + WARE + MITT + "The two mittens hold " + BP + " up to the camera with its sole facing us, filling the middle of the frame: the dark rubber lug outsole with its deep tread pattern sharp and clear, the white midsole edge around it.",
  "The mittens tilt the shoe slowly so light rakes across the deep tread of the outsole, then one mitten runs its thumb across the lugs. The shoe stays unchanged. Exactly two mittens the whole time.", "v"),
 ("WET", "i02_wet", "L09 giving her steady traction on wet sidewalks, tile, or supermarket floors.", ["M2", "BU"],
  "Medium-wide shot on a rain-wet city sidewalk after a shower, puddles reflecting a bright clearing sky, a plain wall behind: " + MOM2 + " walks toward the camera seen whole, holding a closed umbrella, stepping confidently through a shallow puddle. Both burgundy shoes sharp, in the lower middle of the frame, small splashes at her soles." + NOBODY,
  "She walks steadily toward the camera through the shallow puddles with sure, even real steps, little splashes at her shoes, never slipping, smiling up at the clearing sky.", "v"),
 ("HALL", "i03_laces", "L09 And the flexible stretch collar and no-tie bungee laces", ["BU"],
  "Stylized 3D-cartoon rendering like the rest of the film (smooth simplified cartoon skin and cloth, NOT a photograph, not photoreal). Close side shot in the entry hallway of the mom's home, a wooden bench and a plain brown coir doormat with no letters and no pattern on a wooden floor: one " + BU + " on a woman's foot in a thin plain beige sock resting on the doormat, navy trouser hem above it, no logo anywhere on the shoe or sock, the stretch collar, heel pull tab and the bungee laces with their round toggle sharp and large in the middle of the frame. "
  "A woman's hand with a dusty-rose cardigan sleeve, forearm coming in from the top edge, pinches the round lace toggle. Exactly one hand." + NOBODY,
  "The hand slides the round toggle down the bungee laces to snug them and lets go; the laces stay neat with no knot; the foot flexes once; the shoe, sock and collar stay exactly the same. Exactly one hand; no letters anywhere.", "v"),
 ("HALL", "i04_pull", "L09 mean she can pull them on with the heel tab without fighting tight knots.", ["M2", "BU"],
  "Medium shot in the entry hallway of the mom's home: " + MOM2 + " sits on a wooden hallway bench seen whole, one burgundy shoe already on her left foot; she holds the other " + BU + " by its heel pull tab with one hand and is sliding her right foot, in a thin beige sock, into its collar, leaning forward only a little, smiling. A coat rack and a front door behind." + NOBODY,
  "Slowly and clearly: her socked foot slides down into the shoe she holds while her hand pulls up on the heel tab; then she sets that foot on the floor beside the other. Each shoe stays one solid shoe; nothing overlaps or passes through. Exactly two hands.", "v"),
 # ------------- L10 her life back -------------
 ("PARK", "j01_walk", "L10 For morning walks, grocery runs,", ["M2", "BU", "NB"],
  "Wide shot on " + PARK + MOM2 + " walks briskly toward the camera in the middle of the path, seen whole, laughing, arms swinging. Beside her walk two women friends of about her age: on her right a slim woman with a grey bob in a lilac windbreaker and grey leggings wearing navy knit shoes exactly like the navy product reference photo; "
  "on her left a tall woman with dark skin and short white hair in a yellow fleece and plain white sneakers. All three whole, feet on the gravel, shoes in the lower middle of the frame. Nobody else in the picture.",
  "The three friends walk briskly toward the camera with real steps, chatting and laughing, the mom setting the pace in the middle.", "v"),
 ("AIR", "j02_travel", "L10 holiday travel,", ["M2", "BU"],
  "Medium-wide shot in a bright airport concourse with big windows, a plane outside, garlands and a decorated tree in the distance: " + MOM2 + " strides along pulling a small red rolling suitcase, seen whole, a boarding pass in her other hand, excited. Both burgundy shoes sharp on the polished floor, in the lower middle of the frame." + NOBODY,
  "She strides along the concourse pulling the red suitcase with quick real steps, looking up at the windows with an excited smile.", "v"),
 ("KITCH", "j03_heels", "L10 or just standing in the kitchen without burning heels,", ["M2", "BU"],
  "ONE single full-frame picture, not split, no inset, no second panel. Low-angle wide shot with the camera on the kitchen floor in " + KITCH + MOM2 + " stands at the kitchen counter a few steps away, seen whole from head to shoes in one continuous view, in side view, plating food onto two dishes, relaxed and upright; "
  "her two burgundy shoes planted flat on the cream tile in the lower third of the frame, her face visible at the top." + NOBODY,
  "She plates the food and rises lightly onto her toes and back down once, comfortable on the hard tile, smiling to herself.", "v"),
 ("PARK", "j04_free", "L10 ComfortWear gives her comfort and mobility back.", ["M2", "BU"],
  "Medium shot from a low front angle on " + PARK + MOM2 + " alone, striding toward the camera seen from the knees up, chin up, a wide free smile, arms swinging, morning sun behind her making a soft rim of light." + NOBODY,
  "She strides toward the camera with a confident, upright walk and a wide smile, then lifts her face to the sun; the camera eases back with her.", "v"),
 # ------------- L11 the offer -------------
 ("STAND", "k01_gifts", "L11 So whether you're treating yourself or picking out gifts for your mom, your sister, or your wife, don't wait.", ["A", "BU"],
  "Medium shot, straight on, in " + STAND + ARCHIE + " stands in front of the display behind the packing table, seen from the knees up, in the LOWER two-thirds of the frame with clear open space above his beanie, one mitten on a ribboned kraft box on the table, the other mitten open toward the camera, warm earnest face, mouth open mid-word. "
  "On the table beside the box stands one " + BU + ", side-on, sharp." + NOBODY,
  "Archie speaks warmly and earnestly to the camera, counting off on his free mitten three times, then shakes his head firmly and points at the camera.", "a"),
 ("STAND", "k02_live", "L11 ComfortWear's holiday sale is live right now, 60% off sitewide with free shipping, and they're HSA/FSA eligible.", ["A"],
  "Medium close shot, straight on, in " + STAND + ARCHIE + " alone, seen from the waist up, in the LOWER two-thirds of the frame with clear open space above his beanie, both mittens raised and spread wide in celebration, a huge smile, mouth open mid-word, the lit pine tree and ribboned boxes soft behind him. "
  "He is the only character: no other puppets, dolls, toys or people anywhere in the picture, background included.",
  "Archie announces the sale to the camera with big happy gestures, bouncing, then holds up one mitten as if adding one more good thing.", "a"),
 # ------------- L12 guarantee and close -------------
 ("STAND", "l01_box", "L12 Plus, you get a 30-day money-back guarantee.", ["A"],
  "Medium shot from a slight side angle in " + STAND + ARCHIE + " seen from the knees up in the upper two-thirds of the frame, hugging a kraft ComfortWear-sized shoe box tied with a wide red satin ribbon and bow against his chest with one arm, the other mitten raised reassuringly, a calm, trustworthy smile, mouth open mid-word. The box has no writing." + NOBODY,
  "Archie speaks reassuringly to the camera, patting the ribboned box twice and nodding.", "a"),
 ("PARK", "l02_month", "L12 Let her wear them every day for a full month on her longest walks.", ["M2", "BU"],
  "Wide shot on a long lakeside boardwalk at golden hour, calm water and open sky: " + MOM2 + " walks away along the boardwalk into the distance, seen whole in three-quarter back view, a light scarf fluttering, arms swinging, both burgundy shoes clear on the boards in the lower middle of the frame, the long path stretching far ahead of her." + NOBODY,
  "She walks steadily away along the long boardwalk with even real steps, looks back over her shoulder with a smile and keeps going; the water glitters.", "v"),
 ("STAND", "l03_refund", "L12 If she doesn't love how they feel, just send them back for a full refund.", ["A"],
  "Close-up, straight on, in " + STAND + ARCHIE + " seen head and shoulders in the upper half of the frame, facing the camera, shoulders in an easy shrug, both mittens turned palm-up at chest height, an open honest face with raised eyebrows, mouth open mid-word." + NOBODY,
  "Archie says it to the camera with an easy, honest shrug and open mittens, as if nothing could be simpler, then nods.", "a"),
 ("STAND", "l04_tap", "L12 Tap the link below to pick your colors and sizes before the holiday sale ends.", ["A"],
  "Medium shot, straight on, in " + STAND + ARCHIE + " seen from the knees up in the upper two-thirds of the frame, holding up a kraft shoe box tied with a wide red satin ribbon and bow in one mitten at shoulder height, his other mitten pointing straight down toward the bottom edge of the frame, a big inviting smile, mouth open mid-word. The box has no writing." + NOBODY,
  "Archie speaks brightly to the camera, lifting the ribboned box, and points down toward the bottom of the frame twice with his free mitten, nodding.", "a"),
]
SID = [s[1] for s in S]; assert len(SID) == len(set(SID))
RES2K = {"b02_toebox", "b03_arch", "b04_knit", "b05_three", "b08_gift", "d01_two", "d02_pair", "d03_colors", "g03_firm", "h01_toes", "h02_compare", "h03_evening", "i01_tread", "i03_laces", "i04_pull", "h1_read", "h2_over", "h3_lean"}
if __name__ == "__main__":
    P = Path(__file__).resolve().parent.parent; G = P / "gen"; kf, vid = [], []
    for st, sid, line, refs, k, m, mdl in S:
        style = ST3D if st in ("LIVING", "CLASS", "HOSP", "KITCH", "PARK", "CAF", "SHOP", "WET", "HALL", "AIR") else ST0
        kf.append({"id": "K_" + sid, "kind": "image", "model": "nano-banana-2", "res": "2K" if sid in RES2K else "1K", "prompt": style + NOTEXT + k, "refs": [REF[r] for r in refs]})
        mt = MT if style is ST0 else MT.replace("Stop-motion style animated film.", "3D animated film.") + " Natural motion with feet touching the ground."
        if mdl == "k": vid.append({"id": "V_" + sid, "kind": "video", "first": "@K_" + sid, "prompt": m + mt, "model": "kling-3.0/video", "input": {"image_urls": ["@first"], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False}})
        elif mdl == "v": vid.append({"id": "V_" + sid, "kind": "video", "first": "@K_" + sid, "prompt": m + mt, "model": "veo3_lite", "duration": 8, "resolution": "720p"})
    json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    json.dump({s[1]: {"line": s[2], "act": s[5]} for s in S if s[6] == "a"}, open(G / "sync_shots.json", "w"), indent=1)
    rows = ["# COM486 script table (gate 2)\n", "Persona (StefanBrain): gift buyers shopping for a plus-size mom of 65+ (\"Active Retiree 65+ & Daily Walker\" with \"Plus-Size / Overweight Woman\"), and older women buying for themselves. Words: StefanBrain, word for word.\n",
            "| Line (words over the shot) | What the viewer must SEE (who, doing what) | Where | Shoes on whose feet / in whose hands | What this proves about the line | Shot id | Made as |", "|---|---|---|---|---|---|---|"]
    for st, sid, line, refs, k, m, mdl in S:
        sh = "; ".join(x for x in [("Black Purple" if "BP" in refs else ""), ("Burgundy" if "BU" in refs else ""), ("Navy (friend)" if "NB" in refs else ""), ("stiff brown flats (mom)" if refs == ["M"] else ""), ("white canvas flats (teacher)" if refs == ["T"] or refs == ["T", "A"] else "")] if x) or "none"
        rows.append(f"| {line} | {k[:300].replace('|', '/')} | {st} | {sh} | {m.replace('|', '/')} | {sid} | {dict(a='lip-sync', v='Veo', k='Kling')[mdl]} |")
    (P / "edit" / "script_table.md").write_text("\n".join(rows) + "\n")
    n2 = sum(x["res"] == "2K" for x in kf); nv = sum(x["model"] == "veo3_lite" for x in vid)
    print(len(S), "shots;", sum(s[6] == "a" for s in S), "lip-sync;", "est credits: keyframes", 12 * n2 + 8 * (len(kf) - n2), "| veo", 35 * nv, "| kling", 101 * (len(vid) - nv))
