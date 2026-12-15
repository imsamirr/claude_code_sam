"""COM507 scene direction (Claude). "Two nurses, same 12-hour shift" as a stop-motion claymation cartoon, the look of the brief's reference
(Hollow Socks, Atria m1001297932604734: plasticine figures on miniature sets, full-frame alternating singles, cutaway-through-the-shoe inserts).
User, 2026-12-09: "Here it needs to also be animation/cartoon style". 100 % generated, original characters:
Sarah (teal scrubs, All Black ComfortWear) and Lisa (lilac scrubs, Hoka Bondi running shoes; Grey Pink ComfortWear only in the last scene).
Sides are fixed in every two-shot: Lisa LEFT, Sarah RIGHT (the brief's split: left Lisa, right Sarah).
Sets: UNIT (nurses' station + corridor, anchor), BREAK (breakroom, anchor), LOCK (locker room, morning), LOT (parking lot, dusk),
BED (Lisa's bedroom, 5:30 am), DOOR (hospital entrance), STUDIO (pack shots, offer).
Row: (set, id, script line, refs, keyframe prompt, motion prompt, cam)   cam: L locked-off, P push-in, T track
python edit/scenes507.py -> gen/jobs_sheet.json, gen/jobs_kf.json, gen/jobs_vid.json, edit/script_table.md"""
import json
from pathlib import Path
ST0 = ("Stop-motion claymation film still, vertical 9:16: hand-sculpted plasticine characters with soft matte clay texture and faint fingerprint marks, on a detailed handmade miniature set, "
       "soft studio lighting, shallow depth of field, charming Aardman-like craft feel but original character designs. One continuous full-frame picture (no borders, no split screen, no panels). "
       "The subject sits in the middle of the frame with clear space above and below. ")
NOTEXT = "No text, no letters, no captions, no watermarks. "
MT = " Stop-motion claymation animation, keep characters, outfits, shoes and set exactly as in the first frame, natural gentle motion, nothing new appears, no on-screen text, no subtitles, quiet ambient sound only, no speech, no voices."
CAM = {"L": " Locked-off camera, no camera movement.", "P": " Very slow gentle push-in.", "T": " The camera follows smoothly."}
CSS, CSL, PROP = "gen/cs_sarah.png", "gen/cs_lisa.png", "gen/prop_shoes.png"
AB, GP = "../../../brands/comfortwear/reference/shoe_all_black.png", "../../../brands/comfortwear/reference/shoe_grey_pink.png"
OURS = ("the exact shoe from the product reference (an all-black stretch-knit sock-style slip-on sneaker with a snug knit collar, black elastic bungee laces with a small black toggle, "
        "a pull tab at the heel, and a thick black curved rocker midsole with a wavy sculpted side profile), kept faithful in shape, sculpted in clay with a visible knit texture")
OURSG = ("the exact shoe from the product reference (a light-grey stretch-knit sock-style slip-on sneaker with a pink collar lining, grey bungee laces with a small black toggle, "
         "a grid of small pink squares on the side panel, a pull tab at the heel, and a thick white curved rocker midsole with a light-grey outsole), sculpted in clay")
HOKA = ("Hoka Bondi running shoes (white mesh upper with light-blue accents, traditional white laces, a very thick oversized white foam midsole, and the word HOKA in blue capital letters on the side of the shoe)")
SF = "a clay woman in her early forties with warm brown skin, dark curly hair in a high bun and a calm friendly face, teal hospital scrubs, a stethoscope around her neck and a badge reel clipped at her chest"
LF = "a clay woman in her late thirties with fair skin, freckles and a strawberry-blonde ponytail, lilac hospital scrubs, a stethoscope around her neck and a badge reel clipped at her chest"
SARAH = "Sarah (from the Sarah character sheet: " + SF + ", and on her feet " + OURS + ")"
SARAHC = "Sarah (from the Sarah character sheet: " + SF + ")"
LISA = "Lisa (from the Lisa character sheet: " + LF + ", and on her feet " + HOKA + ")"
LISAC = "Lisa (from the Lisa character sheet: " + LF + ")"
LISAS = "Lisa (from the Lisa character sheet: " + LF + ", in white ankle socks with no shoes on)"
UNIT = ("a miniature hospital medical-surgical unit: a curved pale-wood nurses' station desk with two computer monitors and a desk lamp, a round wall clock above it, pale-green walls, "
        "a long corridor with a shiny cream linoleum floor, patient-room doors with small call lights above them, and handrails along the wall")
BREAK = ("a small miniature hospital staff breakroom: a green vinyl sofa on the left wall, a small round table with two vinyl chairs, a kitchenette counter with a coffee maker and a microwave, "
         "a round wall clock, a cork board, and a cream linoleum floor")
LOCK = "a miniature hospital staff locker room early in the morning: a wooden bench in front of a row of grey metal lockers, a window showing a dark-blue dawn sky, warm ceiling lamp light, a rubber floor mat"
LOT = "a miniature hospital staff parking lot at dusk: orange-pink sunset sky, the hospital building with lit windows behind, tall lamp posts glowing, a small blue hatchback car parked on the right"
BED = "a small cosy miniature bedroom before sunrise: a bed with a pale-yellow quilt, a bedside table with a glowing lamp and a digital alarm clock, a window with dark-blue early-morning sky"
DOOR = "the miniature front entrance of a hospital in bright early-morning sunlight: glass sliding doors, a canopy, potted shrubs, clean paving"
STUDIO = "a plain warm light-grey miniature studio tabletop with a soft backdrop"
CUT = ("an extreme close-up side view at floor level on shiny cream hospital linoleum of ONE clay foot in a shoe; the side wall of the shoe is cut away like a clean window so the inside is visible in cross-section")

S = [
 # ---------------- HOOK 1: the outcome split (winner first, like the reference) ----------------
 ("UNIT", "h1_done", "H1 One of these nurses finished her 12-hour shift,", [CSS, AB],
  "Medium-wide shot at the nurses' station in " + UNIT + ". " + SARAH + " stands behind the end of the desk, whole body visible, stretching both arms up in a relieved happy end-of-shift stretch with a big smile. The wall clock shows a quarter to seven. Evening light.",
  "She finishes her stretch, drops her arms, picks up her tote bag from the desk and slings it on her shoulder with a satisfied smile.", "L"),
 ("DOOR", "h1_out", "H1 12-hour shift,", [CSS, AB],
  "Wide shot outside the glass sliding doors of a miniature hospital at dusk, warm sunset light, lit windows. " + SARAH + " walks out through the doors toward the camera with an easy upright stride, tote bag on her shoulder, smiling, whole body and both shoes visible.",
  "She walks out of the doors toward the camera with a light, easy stride and gives a small wave back over her shoulder.", "L"),
 ("BED", "h1_call", "H1 the other had to call in sick the next morning", [CSL],
  "Medium shot in " + BED + ". " + LISAS + " sits slumped on the edge of the bed holding a mobile phone to her ear with her right hand, forearm visible, her face tired and defeated. Her white-and-blue running shoes lie tipped over on the floor beside the bed. The alarm clock glows.",
  "She talks weakly into the phone, shakes her head slowly, and her shoulders sink; she glances down at her feet.", "L"),
 ("BED", "h1_foot", "H1 due to severe foot pain.", [CSL, "@K_h1_call"],
  "Same bedroom, same light, same outfit as the reference picture; the camera is now close and low. Close-up of Lisa's socked foot resting on her other knee while her left hand grips the heel and arch of that foot; her lilac scrub trousers and the edge of the bed are visible, her wincing face soft in the background.",
  "Her hand squeezes and rubs the heel of her foot; she winces and her toes curl.", "L"),
 # ---------------- HOOK 2: same shift, one could walk ----------------
 ("UNIT", "h2_two", "H2 Two nurses worked the exact same 12-hour shift", [CSL, CSS],
  "Wide shot down the corridor of " + UNIT + ". " + LISA + " on the LEFT and " + SARAH + " on the RIGHT walk side by side toward the camera, each carrying a clipboard, whole bodies and all four shoes visible on the shiny floor.",
  "The two nurses walk side by side toward the camera at a brisk working pace; Sarah on the right walks upright and easy, Lisa on the left walks a little stiffly.", "L"),
 ("UNIT", "h2_floor", "H2 on hard hospital floors,", [PROP, "@K_h2_two"],
  "Same corridor and light as the reference picture; the camera is now at floor level. Low close-up of two pairs of feet walking side by side on the shiny hard cream linoleum: on the LEFT lilac scrub trousers and " + HOKA + ", on the RIGHT teal scrub trousers and " + OURS + ". The floor reflects them.",
  "Both pairs of feet take steady steps along the hard shiny floor toward the camera.", "L"),
 ("BED", "h2_bed", "H2 but only one of them could walk the next morning.", [CSL],
  "Medium-wide shot in " + BED + ". " + LISAS + " is half-standing beside the bed, one hand pressing on the bedside table for support, trying to put weight on her feet, her face wincing. Her white-and-blue running shoes lie on the floor by the bed.",
  "She tries to stand and take a step, winces sharply, and sinks back down to sit on the edge of the bed, rubbing her thigh in frustration.", "L"),
 ("DOOR", "h2_in", "H2 could walk the next morning.", [CSS, AB],
  "Wide shot at " + DOOR + ". " + SARAH + " strides briskly toward the glass doors from the left, coffee cup in hand, upright and energetic, whole body and both black shoes visible, seen from the side.",
  "She walks briskly and lightly across the frame toward the doors, sipping her coffee, and the glass doors slide open for her.", "L"),
 # ---------------- HOOK 3: audience call-out ----------------
 ("UNIT", "h3_busy", "H3 If you're a nurse working 12-hour shifts", [CSS],
  "Wide shot of a busy corridor in " + UNIT + ". Four clay nurses in different coloured scrubs hurry in both directions; in the centre " + SARAHC + " pushes a medication cart toward the camera. Whole bodies visible, a call light glows above a door.",
  "The nurses hurry past in both directions; Sarah pushes the cart steadily toward the camera, glancing at a door as she passes.", "L"),
 ("UNIT", "h3_tile", "H3 on hard hospital tile,", [],
  "Very low close-up at floor level along a hospital corridor: a long stretch of hard shiny cream floor tiles with crisp reflections of ceiling lights, and three pairs of clay nurses' feet in plain white clogs and sneakers stepping across it in the middle distance.",
  "The feet walk quickly across the hard tile from left to right; reflections move on the floor.", "L"),
 ("LOCK", "h3_shoes", "H3 the shoes on your feet decide", [PROP],
  "Close-up on a wooden bench in a hospital locker room, grey lockers behind: two pairs of shoes sit side by side on the bench at the same size, toes toward the camera. On the LEFT a pair of " + HOKA + "; on the RIGHT a pair of " + OURS + ". A clay hand with a teal sleeve reaches in from the right toward the black pair.",
  "The hand picks up the black pair of shoes by the heel tabs and lifts them out of frame; the white running shoes stay on the bench.", "L"),
 ("UNIT", "h3_twelve", "H3 whether you make it to hour twelve", [CSS, AB],
  "Medium shot in " + UNIT + ". " + SARAH + " walks past the nurses' station with a tablet under her arm, upright and smiling, the round wall clock behind her showing a quarter to seven; whole body and both shoes visible.",
  "She walks past the station with a light step, taps the desk twice cheerfully as she passes, and keeps going.", "L"),
 ("BED", "h3_sick", "H3 or have to call in sick.", [CSL],
  "Close medium shot in " + BED + ". " + LISAC + " lies propped on pillows under the pale-yellow quilt, holding a mobile phone to her ear with one hand, forearm visible, eyes closed in a tired grimace.",
  "She speaks a few tired words into the phone, sighs, and lets her head fall back on the pillow.", "L"),
 # ---------------- BODY ----------------
 ("UNIT", "b01_doors", "L01 Look inside, it's 6:45 pm, hour 12,", [],
  "View from just inside a pair of open double doors looking into " + UNIT + ". In the centre, the round wall clock above the nurses' station clearly shows a quarter to seven. Two clay nurses are small in the background. Warm evening light.",
  "The camera glides forward through the doors toward the nurses' station; the second hand of the wall clock ticks.", "P"),
 ("UNIT", "b01_chart", "L01 and Sarah's charting her last note at the nurses' station.", [CSS, AB],
  "Medium shot at the nurses' station in " + UNIT + ". " + SARAH + " stands comfortably at the end of the desk typing on a computer keyboard, relaxed and smiling, whole body visible from the side including both black shoes planted on the floor.",
  "She types the last note with a few keystrokes, presses the final key with a little flourish and smiles, shifting her weight comfortably from one foot to the other.", "L"),
 ("BREAK", "b02_room", "L02 Her coworker Lisa spent every break since noon sitting in the breakroom", [CSL],
  "Wide shot through the open door into " + BREAK + ". " + LISAS + " sits slumped on the green sofa with one socked foot pulled up on her knee, her white-and-blue running shoes kicked off and lying on the floor in front of the sofa. Her face is tired.",
  "She slumps deeper into the sofa and slowly rubs the sole of her socked foot with both hands, exhaling.", "L"),
 ("BREAK", "b02_off", "L02 with her shoes off.", [CSL, "@K_b02_room"],
  "Same breakroom, same light, same outfit as the reference picture; the camera is now low and close. Close-up of the two white-and-blue " + HOKA + " lying tipped over on the linoleum in front of the green sofa, and behind them Lisa's two socked feet, one being rubbed by her hand.",
  "Her hand kneads the arch of her socked foot; her toes flex stiffly; the shoes lie still on the floor.", "L"),
 ("UNIT", "b03_same", "L03 Same unit, same 12-hour shifts,", [CSL, CSS],
  "Wide shot at the nurses' station in " + UNIT + " in bright daytime light. " + LISA + " on the LEFT and " + SARAH + " on the RIGHT stand side by side at the desk, each taking a patient chart from a rack, whole bodies and all four shoes visible.",
  "Both nurses take a chart from the rack at the same time, turn, and walk off down the corridor together.", "L"),
 ("UNIT", "b03_floor", "L03 same hard hospital floors.", [],
  "High wide shot looking straight down a long empty miniature hospital corridor: a hard glossy cream linoleum floor stretching far away with reflections of ceiling lights, handrails and doors on both sides; two tiny clay nurses, one in lilac and one in teal, walk away side by side in the distance.",
  "The two small nurses walk away down the long hard shiny corridor.", "L"),
 ("UNIT", "b04_pair", "L04 The only thing different was the shoe they were both wearing.", [PROP],
  "Close-up at floor level on hard cream hospital linoleum: two pairs of feet stand side by side facing the camera. On the LEFT, lilac scrub trouser hems and a pair of " + HOKA + ". On the RIGHT, teal scrub trouser hems and a pair of " + OURS + ". Same size, same light.",
  "The left feet shift uncomfortably and rock onto their outer edges; the right feet stand relaxed and still, then one black shoe taps the floor once.", "L"),
 ("LOCK", "b05_lace", "L05 That morning, Lisa laced up her Hoka running shoes,", [CSL, CSS],
  "Wide shot in " + LOCK + ". On the LEFT end of the bench " + LISA + " sits bent forward tying the white laces of her left running shoe with both hands. On the RIGHT end of the bench " + SARAHC + " sits in socks, a pair of all-black knit sneakers on the mat in front of her. Whole bodies visible.",
  "Lisa pulls her laces tight and ties a bow with both hands; Sarah beside her stretches her arms and reaches down toward her black shoes.", "L"),
 ("LOCK", "b05_hoka", "L05 her Hoka running shoes,", [PROP, "@K_b05_lace"],
  "Same locker room and light as the reference picture; the camera is now close and low. Close-up from the side of Lisa's foot in one of her " + HOKA + ", the blue HOKA word on the side of the shoe large and readable, her two clay hands pulling the white laces tight; lilac trouser hem visible.",
  "The two hands pull the laces tight and finish the bow; the thick foam sole presses slightly into the mat.", "L"),
 ("LOCK", "b05_slip", "L05 and Sarah slipped on her podiatrist-recommended ComfortWear shoes.", [CSS, AB, "@K_b05_lace"],
  "Same locker room and light as the reference picture; the camera is now close on the right end of the bench. Close-up from the side: Sarah's socked foot is half inside one of " + OURS + " on the rubber mat while her right hand holds the pull tab at the heel between finger and thumb; teal trouser hem and her forearm visible.",
  "Her hand pulls the heel tab and her foot slides smoothly all the way into the black shoe; she lets go and presses the foot flat on the mat.", "L"),
 ("LOCK", "b05_stand", "L05 ComfortWear shoes.", [CSS, AB, "@K_b05_lace"],
  "Same locker room and light as the reference picture. Medium shot of " + SARAH + " standing up in front of the bench, looking down at her two black shoes with a pleased smile, whole body visible, lockers behind.",
  "She rocks from heel to toe once in her black shoes, nods, and smiles.", "L"),
 ("UNIT", "b06_cart", "L06 On morning rounds, Lisa's feet swelled,", [CSL],
  "Medium-wide shot in the corridor of " + UNIT + " in morning light. " + LISA + " pushes a heavy medication cart from left to right, leaning on it, her face wincing, whole body and both white running shoes visible.",
  "She pushes the cart forward with effort, wincing, and shifts her weight off one foot as she walks.", "L"),
 ("UNIT", "b06_toes", "L06 and her Hokas squeezed her toes against the sides.", [PROP],
  CUT + ": a white-and-blue thick-soled Hoka Bondi running shoe with the blue word HOKA on its heel, and inside its narrow pointed toe box the clay toes are swollen, pink-red and squashed tightly together against the sides. Lilac trouser hem above.",
  "Inside the cutaway the swollen toes press and squirm against the narrow sides of the toe box with no room to move.", "L"),
 ("UNIT", "b07_top", "L07 Sarah's shoe has a roomy toe box and a stretch-knit upper", [AB],
  "Top-down view looking straight down at two feet in " + OURS + " standing on cream hospital linoleum, teal scrub trouser hems and knees at the bottom edge of the frame; the rounded wide toe boxes point up the frame and the knit texture is clear.",
  "She rocks gently and flexes the front of both feet inside the shoes; the stretchy black knit over the front of each shoe ripples and gives. Both shoes stay completely closed and whole.", "L"),
 ("UNIT", "b07_room", "L07 that gives her toes room to spread.", [AB],
  CUT + ": an all-black knit ComfortWear sneaker with a thick black rocker sole, and inside its wide rounded toe box five relaxed clay toes lie side by side with clear space between them. Teal trouser hem above.",
  "Inside the cutaway the five toes spread apart and wiggle freely with room on every side.", "L"),
 ("UNIT", "b08_rush", "L08 Rushing between patient rooms, both nurses walked thousands of steps.", [CSL, CSS],
  "Wide shot of the corridor in " + UNIT + " with three patient-room doors. " + LISA + " hurries out of a doorway on the LEFT carrying an IV bag while " + SARAH + " hurries toward a door on the RIGHT carrying a blanket; whole bodies visible, call lights glowing above two doors.",
  "Both nurses rush in opposite directions between the patient-room doors, Lisa to the left and Sarah to the right.", "L"),
 ("UNIT", "b08_steps", "L08 walked thousands of steps.", [PROP],
  "Low tracking close-up at floor level in a hospital corridor: a pair of feet in " + OURS + " with teal trouser hems mid-stride in the foreground on the RIGHT, and a pair of feet in " + HOKA + " with lilac trouser hems mid-stride a little behind on the LEFT, both hurrying across hard cream linoleum.",
  "Both pairs of feet take many quick steps across the floor, the camera travelling with them.", "T"),
 ("UNIT", "b09_flat", "L09 Lisa's Hokas went flat under her body weight by hour 6.", [PROP],
  CUT + ": a white-and-blue Hoka Bondi running shoe with the blue word HOKA on its side; its very thick white foam midsole is drawn in cross-section as soft spongy foam, tall and puffy. The clay heel rests on top of the foam. Lilac trouser hem above.",
  "The foot presses down with full body weight and the thick white foam midsole squashes down flatter and flatter until it is a thin packed-flat layer, and it stays flat.", "L"),
 ("UNIT", "b09_lean", "L09 by hour 6.", [CSL],
  "Medium shot in the corridor of " + UNIT + ". " + LISA + " has stopped and leans one hand on the wall handrail, lifting her left foot slightly off the floor, looking down at it with a pained frown; the round wall clock behind her shows one o'clock. Whole body visible.",
  "She leans on the handrail, lifts her sore foot and circles the ankle, wincing, then gingerly sets it down.", "L"),
 ("STUDIO", "b10_insole", "L10 Sarah's arch support insole keeps her arch lifted through the entire 12 hours,", [],
  "Large close-up side view on " + STUDIO + " of ONE contoured black-and-blue foam arch-support insole filling most of the frame width, with a clearly raised sculpted arch in the middle; a single bare clay foot seen from the side is lowering onto it, the arch of the foot directly above the raised arch of the insole.",
  "The foot settles onto the insole and presses down with weight; the raised arch of the insole holds firm and keeps the arch of the foot lifted, it does not flatten.", "P"),
 ("UNIT", "b10_walk", "L10 so her feet stayed supported.", [CSS, AB],
  "Medium-wide shot in the corridor of " + UNIT + ". " + SARAH + " walks from left to right carrying a tray with small paper cups, upright and steady with an easy smile, whole body and both black shoes visible.",
  "She walks steadily across the frame with a smooth even stride, balancing the tray easily.", "T"),
 ("UNIT", "b11_hours", "L11 Then came four more hours on hard hospital linoleum.", [CSL, CSS],
  "Wide shot of the corridor in " + UNIT + " in late-afternoon light, the round wall clock showing three o'clock, three call lights glowing above patient doors. " + LISA + " on the LEFT trudges away from the camera while " + SARAH + " on the RIGHT walks toward a glowing call light; whole bodies visible on the long hard floor.",
  "Call lights blink above the doors; Sarah walks briskly to a door on the right while Lisa trudges slowly down the left side of the corridor.", "L"),
 ("UNIT", "b12_limp", "L12 Lisa's collapsed foam sent every step straight into her heels.", [CSL],
  "Medium-wide shot in the corridor of " + UNIT + ". " + LISA + " hurries from right to left with a clear limp, one hand on the wall handrail, grimacing with each step, whole body and both white running shoes visible.",
  "She hurries along with a limp, wincing each time a heel lands, steadying herself on the handrail.", "T"),
 ("UNIT", "b12_heel", "L12 straight into her heels.", [PROP],
  CUT + ": the heel end of a white-and-blue Hoka Bondi running shoe with the blue word HOKA on its side; its foam midsole is packed completely flat and thin under the heel, so the clay heel sits almost directly on the hard floor. Lilac trouser hem above.",
  "The heel lifts and lands hard on the flat packed foam again and again; the foam does not give and the heel jolts with every landing.", "L"),
 ("UNIT", "b13_cush", "L13 Sarah's shoe is built with a cushioned heel,", [AB],
  CUT + ": the heel end of an all-black knit ComfortWear sneaker with its thick black rocker midsole; under the clay heel sits a thick soft cushion pad drawn in cross-section in light blue. Teal trouser hem above.",
  "The heel lands and the light-blue cushion pad compresses softly and springs back, then again with the next step, gently absorbing each landing.", "L"),
 ("UNIT", "b13_soft", "L13 which softens every step on hard tile,", [AB],
  "Low close-up at floor level in a miniature hospital corridor, seen from the side: two feet in " + OURS + " under teal scrub trouser hems walking from left to right on hard shiny cream tile, one heel just landing; the black shoes fill the middle of the frame.",
  "The two feet in black shoes take smooth, soft, even steps from left to right across the tile; the camera travels with them.", "T"),
 ("UNIT", "b14_stride", "L13 and her heels stayed comfortable.", [CSS, AB],
  "Low medium shot in the corridor of " + UNIT + ". " + SARAH + " walks toward the camera with a smooth easy stride, smiling, a tablet in one hand; her whole body is visible and both black shoes are clear on the shiny tile.",
  "She walks toward the camera with a smooth, relaxed, confident stride.", "L"),
 ("BREAK", "b15_noon", "L14 By noon, Lisa was kicking her shoes off.", [CSL],
  "Medium-wide shot in " + BREAK + ", the wall clock showing twelve o'clock. " + LISA + " drops heavily onto a vinyl chair at the small round table, already pushing one white running shoe off her heel with the toe of the other foot, face exhausted. Whole body visible.",
  "She kicks one running shoe off and then the other under the table, and slumps back in the chair with relief.", "L"),
 ("LOT", "b15_car", "L14 By 6 pm, she was struggling to get to her car.", [CSL],
  "Wide shot in " + LOT + ". " + LISA + " limps slowly from the left toward the small blue car, bag on her shoulder, shoulders hunched, one hand reaching out toward the car roof for support; whole body and both white running shoes visible.",
  "She limps the last few steps to the car, wincing, and leans one hand on the car roof to take the weight off her feet.", "L"),
 ("BED", "b16_call", "L15 And the next morning, Lisa called in sick due to her foot pain.", [CSL],
  "Medium shot in " + BED + ", the alarm clock glowing. " + LISAS + " sits on the edge of the bed in the lamp light with a mobile phone at her ear in her left hand, forearm visible, her right hand resting on her raised foot, her face defeated. Her white-and-blue running shoes lie on the floor.",
  "She speaks apologetically into the phone, nods sadly, lowers the phone and looks down at her foot.", "L"),
 ("BED", "b16_pf", "L15 Doctors call it Plantar Fasciitis.", [CSL, "@K_b16_call"],
  "Same bedroom, same light, same outfit as the reference picture; the camera is now close. Close-up from the side of Lisa's bare-socked foot held in both of her hands, her thumbs pressing along the sole from the heel to the arch; lilac trouser hem and the edge of the quilt visible.",
  "Her thumbs press slowly along the sole from heel to arch; the foot flinches and she eases off.", "L"),
 ("DOOR", "b16_clock", "L15 While Sarah clocked in ready to go for her next 12-hour shift.", [CSS, AB],
  "Medium shot just inside the glass entrance of a miniature hospital in bright morning sun. " + SARAH + " holds her badge up to a wall-mounted badge reader with a small green light, smiling and fresh, coffee cup in her other hand, whole body and both black shoes visible.",
  "She taps her badge on the reader, the small light blinks green, and she walks on into the hospital with a spring in her step.", "L"),
 ("UNIT", "b16_go", "L15 ready to go for her next 12-hour shift.", [AB],
  "Low close-up at floor level in a hospital corridor in bright morning light: a pair of feet in " + OURS + " with teal trouser hems walking briskly away from the camera down the shiny cream floor.",
  "The feet in black shoes walk briskly and lightly away down the corridor.", "L"),
 ("BREAK", "b17_hold", "L16 Give your feet the right shoe for the holidays.", [CSS, AB],
  "Medium shot in " + BREAK + " decorated for the holidays with a small green garland and warm string lights along the cork board. " + SARAHC + " stands smiling at the camera holding up one of " + OURS + " in her right hand at chest height, the shoe seen from the side.",
  "She lifts the black shoe a little higher beside her face, turns it slightly to show its side, and smiles warmly.", "L"),
 ("STUDIO", "b17_line", "L16 ComfortWear is 60% off sitewide", [AB, GP],
  "Product shot on " + STUDIO + " with a few small pine sprigs and warm string lights behind: two ComfortWear shoes stand side by side seen from the side, " + OURS + " on the left and " + OURSG + " on the right, each about a third of the frame wide. A red gift tag on a string lies in front of them.",
  "A clay hand sets the red gift tag upright in front of the two shoes; the string lights twinkle softly.", "L",
  'a red paper gift tag with bold white letters reading exactly "60% OFF"'),
 ("STUDIO", "b17_ship", "L16 with free shipping until December 31st.", [AB],
  "Product shot on " + STUDIO + " with small pine sprigs and warm string lights behind: an open kraft cardboard shipping box with one of " + OURS + " resting inside on tissue paper, the shoe clearly visible above the rim, and beside the box a small desk tear-off calendar.",
  "A clay hand lowers the lid half onto the box and pats it; the string lights twinkle softly and the calendar page flutters slightly.", "L",
  'a kraft box with a white label reading exactly "FREE SHIPPING" in bold dark letters, and a small desk calendar whose page reads exactly "DEC 31"'),
 ("STUDIO", "b18_seal", "L17 Every pair comes with a 30-day money-back guarantee,", [AB],
  "Product shot on " + STUDIO + ": one of " + OURS + " seen from the side, and leaning against it a cream certificate card with a gold rosette seal. Warm light, small pine sprig.",
  "A clay hand slides the certificate card a little closer to the shoe and pats it; the gold seal catches the light.", "L",
  'a cream certificate card reading exactly "30-DAY MONEY-BACK GUARANTEE" in bold dark letters'),
 ("STUDIO", "b18_card", "L17 and they're HSA and FSA eligible.", [AB],
  "Product shot on " + STUDIO + ": one of " + OURS + " seen from the side, and in front of it a clay hand with a teal sleeve holds a blue plastic benefits card square to the camera. Warm light.",
  "The hand tilts the blue card slightly toward the camera and holds it steady next to the shoe.", "L",
  'a blue benefits card reading exactly "HSA / FSA" in bold white letters, with no numbers'),
 ("BREAK", "b18_gift", "L17 So grab a pair for your coworker too.", [CSL, CSS],
  "Medium-wide shot in " + BREAK + " decorated with a small green garland and warm string lights. " + LISAC + " sits on the green sofa on the LEFT, and " + SARAH + " stands on the RIGHT handing her a kraft shoe box tied with a red ribbon; Lisa looks up surprised and touched. Whole bodies visible.",
  "Sarah hands the ribboned box to Lisa, who takes it with both hands, lifts the lid a little and breaks into a big grateful smile.", "L"),
 ("UNIT", "b18_both", "L17 Tap the link below.", [CSL, CSS, GP],
  "Wide shot down the corridor of " + UNIT + " in bright morning light. " + LISAC + " on the LEFT, now wearing on her feet " + OURSG + ", and " + SARAH + " on the RIGHT walk side by side toward the camera, both upright, relaxed and laughing together; whole bodies and all four shoes visible.",
  "The two nurses walk side by side toward the camera with easy confident strides, laughing together.", "L"),
 ("STUDIO", "end", "END card", [AB, GP],
  "Clean product shot on " + STUDIO + " with warm string lights softly out of focus behind: " + OURS + " on the left and " + OURSG + " on the right standing side by side seen from the side in the middle of the frame, with empty space above them.",
  "The string lights twinkle softly; the two shoes stand still.", "P"),
]

# ---- storyboard pass 1 (gate 5): keyframes re-written after the first look (what was wrong is in edit/takes.md)
KFIX = {
 "h3_tile": ("Low shot at floor level in a miniature hospital corridor with a hard shiny cream tile floor: exactly two clay nurses walk side by side away from the camera, seen from behind from the waist down, one in blue scrub trousers and one in pink scrub trousers, both in plain white clogs; their legs and feet are complete and the floor reflects them. Nothing else in the corridor.", []),
 "h3_shoes": ("Close-up filling the whole vertical frame from top to bottom: a wooden bench in a hospital locker room with grey metal lockers behind it and a rubber mat below it. Two pairs of shoes sit side by side on the bench, toes toward the camera, same size: on the LEFT a pair of " + HOKA + "; on the RIGHT a pair of " + OURS + ". A clay hand with a teal sleeve reaches in from the right toward the black pair. No black bars, the scene fills the entire frame.", [PROP]),
 "b05_slip": ("Close-up from the side in a hospital locker room, grey lockers softly behind, rubber mat on the floor: one clay foot in a grey sock is half inside ONE all-black knit slip-on sneaker (" + OURS + ") standing on the mat, while a clay hand holds the pull tab at the heel of that shoe between finger and thumb; teal scrub trouser hem and forearm visible. There is exactly one shoe in the picture and no other shoes anywhere.", [AB]),
 "b06_toes": (CUT + ": a white-and-blue thick-soled Hoka Bondi running shoe with the blue word HOKA on its side, and through a neat oval window cut in the side of its narrow toe box the clay toes are visible, swollen, pink-red and squashed tightly together against the sides. Lilac scrub trouser hem above. No hands, no laces being pulled, nothing else in the picture except the floor and a soft corridor background.", [PROP]),
 "b07_top": ("First-person view looking straight down at my own two feet standing on cream hospital linoleum: two legs in teal scrub trousers come down from the bottom edge of the frame and end in a pair of " + OURS + " seen from above, with ankles visibly inside the shoes, the wide rounded toe boxes pointing up the frame, knit texture clear. No hands.", [AB]),
 "b07_room": (CUT + ": an all-black knit ComfortWear sneaker with a thick black rocker sole, fully closed like a sneaker, and through exactly ONE neat oval window cut in the side of its wide rounded toe box (the rest of the knit upper is whole and closed, with no other holes) five relaxed clay toes are visible lying side by side with clear space between them. Teal scrub trouser hem above. Nothing else in the picture except the floor and a soft corridor background.", [AB]),
 "b08_steps": ("Low close-up at floor level in a miniature hospital corridor, one continuous picture: exactly two pairs of walking feet seen from the side on hard cream linoleum. In the foreground on the RIGHT, two feet in all-black knit ComfortWear sneakers under teal scrub trouser hems, mid-stride. Behind them on the LEFT, two feet in white-and-blue Hoka Bondi running shoes under lilac scrub trouser hems, mid-stride. Four shoes in total.", [PROP]),
 "b10_insole": ("Large close-up side view on " + STUDIO + " of ONE contoured black foam arch-support insole with a blue underside filling most of the frame width, with a clearly raised sculpted arch in the middle; a single bare clay foot with a teal scrub trouser hem at the ankle, seen from the side, is lowering onto it, the arch of the foot directly above the raised arch of the insole.", []),
}

# ---- clip pass 1 (gate 6): re-rolls after the frame-by-frame scan (edit/takes.md)
SKIN = "warm brown-skinned"
KFIX.update({
 "b07_room": (KFIX["b07_room"][0].replace("five relaxed clay toes", "five relaxed " + SKIN + " clay toes"), [AB]),
 "b10_insole": (KFIX["b10_insole"][0].replace("a single bare clay foot", "a single bare " + SKIN + " clay foot").replace("Large close-up side view on", "Plain soft light-grey backdrop with nothing behind. Large close-up side view on"), []),
 "b12_heel": (CUT + ": the heel end of the exact Hoka Bondi running shoe from the prop sheet (clean hand-sculpted clay, white with light-blue accents, the word HOKA in clear blue capital letters on its side with an open letter O), and through a neat window cut in the side of its midsole the foam under the heel is visible packed completely flat and thin, so the clay heel sits almost directly on the hard floor. Lilac scrub trouser hem above. Clean clay look, no dirt.", [PROP]),
 "b17_ship": ("Product shot on " + STUDIO + " with a plain soft backdrop, small pine sprigs and warm string lights behind: an open kraft cardboard shipping box with one of " + OURS + " resting inside on tissue paper, the shoe clearly visible above the rim, and beside the box a small desk tear-off calendar. No hands, no people, no wall signs.", [AB]),
 "b09_flat2": ("Exactly the same picture as the reference image, same shoe, same foot, same framing and background, with one change: the thick white foam midsole under the foot is now squashed completely flat and thin, less than half its former height, bulging slightly at the sides, and the foot sits lower, close to the floor.", ["@K_b09_flat"]),
})
MFIX = {
 "b07_room": "Seen through the window, the toes relax and gently spread a little apart, staying inside the shoe. The shoe stays flat on the floor, closed and whole; nothing comes out of the shoe.",
 "b08_rush": "Lisa on the left walks quickly toward the left edge of the frame with real steps; Sarah on the right walks quickly to the door on the right. The doors and the corridor do not change.",
 "b11_hours": "Sarah on the right walks briskly forward along the corridor with real steps; Lisa on the left trudges slowly and tiredly forward along the left side. The wall clock and the doors do not change.",
 "b15_noon": "Sitting at the table, she pushes one running shoe off her heel with the toe of her other foot and lets it drop to the floor, showing a white sock, then slumps back in the chair with relief. The wall clock does not change.",
 "b17_ship": "The warm string lights twinkle softly, the tissue paper in the box rustles slightly and the calendar page flutters a little. Nothing else moves; no hands appear.",
 "b10_insole": "The foot settles onto the insole and presses down with weight; the raised arch of the insole holds firm under the arch of the foot and does not flatten.",
}
CHAIN = [("b09_flat", "b09_flat", "b09_flat2", "The foot presses down with full body weight and the thick white foam midsole slowly squashes down flatter and flatter until it is thin and packed flat, and stays flat. Locked-off camera. Stop-motion claymation.")]

# ---- clip pass 1, first half of the ad (edit/takes.md)
KFIX.update({
 "b03_floor": ("High wide shot looking down the long corridor of " + UNIT + ": a hard glossy cream linoleum floor stretching far away with reflections of the ceiling lights, pale-green walls, handrails and doors on both sides, nothing else in the corridor. In the distance, seen from behind, " + LISAC + " on the LEFT and " + SARAHC + " on the RIGHT walk away side by side, small in the frame, bare-headed, not touching.", [CSL, CSS]),
 "b05_slip": ("Stop-motion clay close-up from the side in a hospital locker room, grey lockers softly behind, rubber mat on the floor: ONE all-black knit slip-on sneaker (" + OURS + ") stands on the mat; a " + SKIN + " clay foot in a grey sock is only halfway into it, the toes inside the shoe and the whole heel still clearly above and outside the shoe's collar, while a " + SKIN + " clay hand holds the pull tab at the back of the shoe between finger and thumb; teal scrub trouser hem and forearm visible. Exactly one shoe in the picture.", [AB, CSS]),
})
MFIX.update({
 "h1_out": "She walks out of the doors toward the camera with a light, easy stride. The building, the sign and her shoes do not change.",
 "h2_floor": "Both pairs of feet take steady walking steps along the hard shiny floor toward the camera. Only the legs and feet are in frame the whole time; nothing else appears.",
 "h2_in": "She walks briskly and lightly from left to right across the frame toward the glass doors with real steps, coffee cup in hand. The building does not change.",
 "b01_doors": "The camera glides slowly forward through the open doorway toward the nurses' station. The doors stay open, the wall clock does not change, nothing else moves.",
 "b03_floor": "The two small nurses walk away down the long corridor side by side with real steps. Nothing else changes.",
 "b05_slip": "The hand pulls the heel tab and the heel slides down smoothly into the black shoe until the foot is fully in; the hand lets go and the foot presses flat on the mat.",
 "b06_toes": "Seen through the window, the swollen toes press and squirm tightly against the sides, staying inside the shoe. The shoe stays whole and closed; nothing comes out of it.",
})

# ---- clip pass 2
KFIX["b16_go"] = ("Medium-wide shot from behind in the corridor of " + UNIT + " in bright morning light: " + SARAH + " seen from behind, whole body from head to shoes, walking away from the camera down the shiny cream floor with a brisk upright stride, coffee cup in one hand. She is the only person in the corridor.", [CSS, AB])
MFIX["b16_go"] = "Sarah walks briskly away from the camera down the corridor with real steps. She stays the same person in teal scrubs; nobody else appears."
KFIX["b09_flat2"] = ("Exactly the same picture as the reference image, same shoe, same foot, same framing and background, with one big change: the whole white foam midsole of the shoe is now crushed paper-thin and pancake-flat against the floor, only a thin sliver of foam left between the foot and the floor, bulging out sideways, and the foot and the shoe's upper sit much lower, almost touching the floor.", ["@K_b09_flat"])

# ---- v2 (user note on H2 at 0:05, 2026-12-15: "Theres a glitch in this scene"): the legs were cut-off rectangles floating in the corridor with an arm dangling in the corner
KFIX["h2_floor"] = ("Low-angle shot from floor level in the corridor of " + UNIT + ", one continuous picture: two nurses walk side by side toward the camera, framed from the knees down, their legs complete and solid and continuing naturally up out of the top edge of the frame. On the LEFT, lilac scrub trousers and " + HOKA + "; on the RIGHT, teal scrub trousers and " + OURS + ". All four feet are on the hard shiny cream floor, mid-step, with reflections. No arms, no hands, no upper bodies anywhere in the frame.", [PROP, "@K_h2_two"])
MFIX["h2_floor"] = "Both pairs of feet take steady, real walking steps toward the camera along the hard shiny floor. The framing stays on the legs from the knees down the whole time; no arms, hands or upper bodies come into the frame."
KLING = {"h1_out", "h2_floor", "h2_in", "b01_doors", "b03_floor", "b07_top", "b16_go", "b08_rush", "b11_hours", "b15_noon", "b17_ship", "h1_foot", "b02_off", "b05_hoka", "b05_slip", "b06_toes", "b07_room", "b09_flat", "b10_insole", "b12_heel", "b13_cush", "b16_pf", "h3_sick"}   # close shots: Kling 3.0 holds a close shoe / face where Veo deforms or refuses
SID = [s[1] for s in S]; assert len(SID) == len(set(SID))
SHEETS = [
 {"id": "cs_sarah", "kind": "image", "model": "nano-banana-pro", "res": "2K", "aspect": "16:9", "refs": [AB],
  "prompt": "Stop-motion claymation character model sheet on a plain light-grey background, hand-sculpted plasticine with soft matte clay texture and faint fingerprint marks, original character design. One character shown four times: full body from the front, full body three-quarter view, full body from the side, and one head close-up with a warm smile. "
            "The character: " + SF + ", and on her feet " + OURS + ". Capable, calm, friendly. No text, no labels, no logos."},
 {"id": "cs_lisa", "kind": "image", "model": "nano-banana-pro", "res": "2K", "aspect": "16:9", "refs": [],
  "prompt": "Stop-motion claymation character model sheet on a plain light-grey background, hand-sculpted plasticine with soft matte clay texture and faint fingerprint marks, original character design. One character shown four times: full body from the front, full body three-quarter view, full body from the side, and one head close-up with a tired half-smile. "
            "The character: " + LF + ", and on her feet " + HOKA + ". Kind, hard-working, tired. The only lettering is the word HOKA on the side of each shoe; no other text, no labels."},
 {"id": "prop_shoes", "kind": "image", "model": "nano-banana-pro", "res": "2K", "aspect": "9:16", "refs": [AB],
  "prompt": "Stop-motion claymation prop sheet, vertical 9:16, plain light-grey background, hand-sculpted plasticine with a soft matte clay texture. Two shoes of the same size, each seen from the side. TOP half: one of " + HOKA + ". BOTTOM half: one of " + OURS + ". The only lettering is the word HOKA on the side of the top shoe; no other text, no labels."},
]
if __name__ == "__main__":
    P = Path(__file__).resolve().parent.parent; G = P / "gen"; G.mkdir(exist_ok=True); kf, vid = [], []
    for s in S:
        st, sid, line, refs, k, m, cam = s[:7]; txt = s[7] if len(s) > 7 else None
        if sid in KFIX: k, refs = KFIX[sid]
        if sid in MFIX: m = MFIX[sid]
        hoka = "HOKA" in k or "Hoka" in k
        tail = ("The only lettering anywhere in the picture is " + txt + ", spelled exactly, sharp and legible; no other text, no watermarks. ") if txt else \
               ("The only lettering anywhere in the picture is the word HOKA on the running shoes; no other text, no captions, no watermarks. " if hoka else NOTEXT)
        kf.append({"id": "K_" + sid, "kind": "image", "model": "nano-banana-2", "res": "2K" if st == "STUDIO" or sid in KLING else "1K", "prompt": ST0 + tail + k, "refs": refs})
        if sid in KLING:
            vid.append({"id": "V_" + sid, "kind": "video", "model": "kling-3.0/video", "first": "@K_" + sid, "prompt": m + CAM[cam] + " Stop-motion claymation, everything stays exactly as in the first frame apart from the described motion.",
                        "input": {"image_urls": ["@first"], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False}})
        else: vid.append({"id": "V_" + sid, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + sid, "prompt": m + CAM[cam] + MT})
    kf.append({"id": "K_b09_flat2", "kind": "image", "model": "nano-banana-2", "res": "2K", "prompt": KFIX["b09_flat2"][0], "refs": KFIX["b09_flat2"][1]})
    vid = [v for v in vid if v["id"] not in {"V_" + c[0] for c in CHAIN}]
    json.dump([{"id": "V_" + c, "first": "K_" + a_, "last": "K_" + b_, "prompt": m_} for c, a_, b_, m_ in CHAIN], open(G / "jobs_chain.json", "w"), indent=1)
    json.dump(SHEETS, open(G / "jobs_sheet.json", "w"), indent=1); json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    rows = ["# COM507 script table (gate 2)\n", "| Line (words over the shot) | What the viewer must SEE | Where | Shot id |", "|---|---|---|---|"]
    for s in S: rows.append(f"| {s[2]} | {s[4].split('. ', 1)[-1][:260] if s[4].startswith(('Medium', 'Wide', 'Close', 'Low', 'Top', 'High', 'View', 'Very', 'Large', 'Product', 'Clean', 'Same')) else s[4][:260]} | {s[0]} | {s[1]} |")
    (P / "edit" / "script_table.md").write_text("\n".join(rows) + "\n")
    print(len(S), "scenes;", sum(1 for x in SID if x in KLING), "kling;", "masters first:", ",".join("K_" + s[1] for s in S if not any(r.startswith("@") for r in s[3])))
