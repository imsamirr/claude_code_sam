"""COM467 scene direction (Claude). "While every other retired woman": a 3D-animated neighbour story told in one woman's voice-over.
Reference: Orthofit "Frank" (Atria m1141395942109227): Pixar-style CG, 46 shots, median 3.05 s, hard cuts, captions only, no end card.
User on the brief, 2026-12-22: "Should be ONLY women in this script. Make sure you make it VERY ssimilar to the reference. In terms of quality."
-> every person on screen, background included, is a woman; the look, shot types and pacing follow the reference; our shots are our own.
Words: StefanBrain (chat_74b283949e714999b5374b531defde04), edit/vo_script.json.
Characters keep one outfit each (reference: olive hoodie = Frank, navy hoodie = narrator):
  narrator, 62: ash-blonde-grey bob, round glasses, dusty-teal fleece, charcoal joggers; worn pale-grey foam sneakers, then Burgundy ComfortWear.
  Brenda, 68: silver pixie cut, coral-pink quarter-zip, navy capris; ComfortWear Navy Blue (Grey Pink once, on the "different color" line).
  Brenda four years ago: shoulder-length silver hair, lilac cardigan, beige trousers, white foam sneakers.
  podiatrist: woman of 45, dark low bun, white coat over a teal blouse. No name.
Row: (set, id, line, refs, keyframe prompt, motion prompt, model[, lettering])   model: v = Veo 3.1 Lite 8 s, k = Kling 3.0 pro 5 s
python edit/scenes467.py -> gen/jobs_kf.json, gen/jobs_vid.json, edit/script_table.md"""
import json
from pathlib import Path
ST0 = ("Still from an original 3D animated family film, vertical 9:16, polished stylized CG with film-quality lighting and shallow depth of field, warm saturated colours, "
       "characters exactly as on their character sheets. One full-frame picture, no split screen, no borders. Every person anywhere in the picture, background included, is a woman. ")
NOTEXT = "No text, no letters, no signs with words, no logos, no captions, no watermarks. "
MT = " 3D animated film. Keep the characters, faces, outfits, shoes and set exactly as in the first frame; natural motion with feet touching the ground; nothing new appears; no on-screen text; no speech, no voices."
KNIT = "stretch-knit sock-style upper with a heel pull tab, a grid of small squares on the side, bungee laces with a round toggle, a thick white curved midsole with a wavy side profile and a dark lug outsole"
NAVY = "the navy knit shoes from the navy product reference photo (navy knit, bright-blue squares on the side, bright-blue collar lining, black bungee laces; " + KNIT + ")"
BUR = "the burgundy knit shoes from the burgundy product reference photo (burgundy-red knit, black bungee laces; " + KNIT + ")"
GPK = "the light-grey knit shoes from the grey-pink product reference photo (light-grey knit, pink squares on the side, pink collar lining, grey bungee laces; " + KNIT + ", light-grey outsole)"
NF = "a plump woman of 62 with a chin-length wavy ash-blonde-grey bob and round tortoiseshell glasses, dusty-teal zip fleece jacket over a cream t-shirt, charcoal jogger pants"
NAR = "the narrator (narrator sheet: " + NF + ", worn pale-grey soft-foam sneakers with no logo)"
NAR2 = "the narrator (narrator sheet: " + NF + ", wearing " + BUR + ")"
BF = "a tall, fit, upright woman of 68 with a short silver pixie haircut, bright blue eyes and pearl stud earrings, coral-pink quarter-zip athletic top, navy capri leggings, a slim black fitness watch"
BRE = "Brenda (Brenda sheet: " + BF + ", wearing " + NAVY + ")"
BREP = ("Brenda four years younger (past-Brenda sheet: shoulder-length silver-grey hair, bright blue eyes, pearl stud earrings, lilac knit cardigan over a white blouse, beige trousers, "
        "bulky white soft-foam sneakers with no logo)")
POD = "the podiatrist (podiatrist sheet: a friendly woman of 45 with warm brown skin and dark hair in a low bun, white doctor's coat over a teal blouse, a stethoscope)"
STREET = ("a quiet American suburban street in early-morning golden light: craftsman houses with front porches, trimmed green lawns, mailboxes, tall leafy trees, "
          "a clean pale concrete sidewalk running beside the road. ")
NPORCH = ("the front of the narrator's pale-yellow craftsman house in morning light: a white-railed porch with a wooden porch bench and a hanging fern, three porch steps, "
          "a short concrete driveway and path down to the sidewalk, a green lawn. ")
BHOUSE = "the front of Brenda's blue-grey house with white trim and a red front door, window boxes full of pink hydrangeas, a neat lawn, morning golden light. "
PARK = ("FLASHBACK look, soft faded peach-tinted light: a tree-lined park path with wooden benches and lawns, a few women strolling far in the background. ")
DOC = "FLASHBACK look, soft faded peach-tinted light: a plain family doctor's office with a desk, a computer, a wall cabinet and two chairs. "
HALL = "FLASHBACK look, soft faded peach-tinted light: the entry hallway of a cosy home with a wooden shoe bench, coat hooks and a few opened shoe boxes with tissue paper on the floor. "
PODR = ("FLASHBACK look, soft faded peach-tinted light: a warm podiatry exam room with a beige reclining exam chair, a rolling stool, shelves, framed anatomical drawings of feet on the wall, "
        "a white plastic foot-skeleton model on the counter. ")
LIVING = "the narrator's cosy living room in afternoon light: a beige sofa, an armchair, a patterned rug on a wooden floor, a big window with leafy plants. "
WARE = "a bright, tidy shoe warehouse aisle with tall shelves of plain cardboard shoe boxes, decorated with green pine garlands, red bows and warm string lights. "
CSN, CSN2, CSB, CSBP, CSP, PROP, NB, BU, GP = "cs_nar", "cs_nar2", "cs_brenda", "cs_brenda_past", "cs_pod", "prop_rivals", "NB", "BU", "GP"

S = [
 # ---------------- HOOK 1: the reference's cold contrast (shuffling group, then the upright neighbour) ----------------
 ("STREET", "h1_shuffle", "H1 While every other retired woman on my street is starting to slow down and shuffle,", [],
  "Medium-wide shot from a slightly high angle on " + STREET + "Four elderly retired women in their late seventies fill the middle of the frame, large, close to the camera, standing close together on the sidewalk, hunched forward, each leaning on a wooden cane, "
  "in cardigans, plaid skirts and slacks, comfortable flat shoes, grey and white hair, shuffling slowly toward the camera with small tired steps. Whole bodies and feet visible; the group takes up most of the width of the frame. Nobody else in the picture.",
  "The four elderly women shuffle forward very slowly with tiny steps, leaning on their canes, one rubs her lower back; leaves drift.", "v"),
 ("BHOUSE", "h1_porch", "H1 my 68-year-old neighbor walks like she's on a mission.", [CSB, NB],
  "Medium low-angle shot at " + BHOUSE + BRE + " steps off her front porch, chest up, shoulders back, looking ahead with a determined smile, a water bottle in one hand, mid-stride. Seen from the knees up, her face in the upper third.",
  "She strides forward off the porch with a brisk, purposeful walk, arms pumping, chin up; the camera eases back with her.", "v"),
 ("STREET", "h1_stride", "H1 No cane, no limping,", [CSB, NB],
  "Wide side-on tracking shot on " + STREET + BRE + " power-walks along the sidewalk from left to right past a house, long confident strides, arms swinging, whole body and both shoes visible, mid-frame.",
  "She power-walks briskly along the sidewalk with long even strides, arms swinging; the camera tracks beside her.", "v"),
 ("STREET", "h1_steady", "H1 completely steady on her feet.", [CSB, NB],
  "Medium-wide front shot on " + STREET + BRE + " walks straight toward the camera down the middle of the sidewalk, upright and balanced, smiling, whole body and both shoes visible, her shoes clearly in view in the middle of the frame.",
  "She walks steadily toward the camera with even, balanced steps and a relaxed smile.", "v"),
 # ---------------- HOOK 2: the narrator's own pain, then the neighbour breezing past ----------------
 ("NPORCH", "h2_heel", "H2 I almost quit my morning walks over heel pain and bunions.", [CSN],
  "Medium shot on the porch of " + NPORCH + NAR + " sits on the wooden porch bench with one sneaker off and resting beside her, her sock foot up on her other knee, "
  "pressing both thumbs into her heel with a pained wince. Her face and her foot both clearly in frame.",
  "She rubs her sore heel with her thumbs, winces, lets out a breath and shakes her head.", "v"),
 ("NPORCH", "h2_pass", "H2 Watching my 68-year-old neighbor breeze past my porch at 7 AM", [CSN, CSB, NB],
  "Over-the-shoulder shot from the porch of " + NPORCH + "In the foreground, from behind and out of focus, the narrator's shoulder and ash-blonde-grey bob (teal fleece) on the porch bench. "
  "Beyond the porch rail, sharp, " + BRE + " power-walks along the sidewalk past the house, whole body visible, waving one hand cheerfully.",
  "Brenda power-walks briskly across the frame along the sidewalk, waving and smiling; the narrator's head turns to follow her.", "v"),
 ("NPORCH", "h2_wonder", "H2 made me wonder what she knew.", [CSN],
  "Medium close-up on the porch of " + NPORCH + NAR + " leans on the white porch rail holding a coffee mug, looking off to the side down the street with a curious, puzzled expression, one eyebrow raised. Waist up.",
  "She watches something move away down the street, tilts her head, frowns thoughtfully and lifts her mug slightly.", "v"),
 # ---------------- HOOK 3: the miles, then her feet, then what she was NOT wearing ----------------
 ("STREET", "h3_miles", "H3 Every morning at 7 AM, my 68-year-old neighbor knocks out three to four miles", [CSB, NB],
  "Wide shot at sunrise on " + STREET + "Low sun behind the trees, long shadows. " + BRE + " power-walks along a long straight sidewalk that stretches far into the distance, seen three-quarter from the front, whole body and shoes visible.",
  "She power-walks along the long sidewalk at a fast steady pace, arms pumping; sunlight flickers through the trees.", "v"),
 ("STREET", "h3_watch", "H3 without breaking a sweat.", [CSB, NB],
  "Medium shot on " + STREET + BRE + " walking briskly, glances down at the fitness watch on her raised wrist with a pleased, easy smile, not tired at all. Waist up.",
  "Still walking, she checks her watch, smiles, lowers her arm and keeps going at the same easy pace.", "v"),
 ("STREET", "h3_feet", "H3 And when I looked down at her feet,", [NB, CSB],
  "Low close shot at sidewalk level on " + STREET + "Only a woman's lower legs in navy capri leggings and her two feet, walking left to right on the sidewalk; the legs run out of the top edge of the frame. "
  "On her feet " + NAVY + ", large and sharp in the middle of the frame, side view, one heel just landing.",
  "The two feet walk forward with real steps, heel landing then rolling to the toe; the camera tracks beside them at ground level.", "v"),
 ("STREET", "h3_rivals", "H3 she wasn't wearing the popular Hokas or Nikes.", [PROP],
  "Low close shot at sidewalk level on " + STREET + "Two women's lower legs walking side by side toward the right, legs running out of the top edge of the frame. "
  "The nearer woman wears Hoka Bondi running shoes exactly like the top shoe of the prop sheet (white mesh, light-blue accents, very thick white foam midsole, the word HOKA in blue on the side). "
  "The farther woman wears black Nike Air Max 270 sneakers exactly like the bottom shoe of the prop sheet (black mesh, white swoosh, a clear Air bubble in the heel). Both pairs sharp, mid-frame.",
  "The two pairs of feet walk along the sidewalk with real steps; the camera tracks beside them at ground level.", "v", "the word HOKA on the white running shoes"),
 # ---------------- BODY, scene 1: the street (Brenda, and me watching) ----------------
 ("BHOUSE", "b01_brenda", "L01 Let's call her Brenda, retired a few years back,", [CSB, NB],
  "Medium shot at " + BHOUSE + BRE + " stands at a window box watering the pink hydrangeas with a silver watering can, smiling warmly, seen from the knees up on the LEFT half of the frame; "
  "open sky and the house wall on the right half beside her head.",
  "She tips the watering can and waters the flowers, glances up and smiles.", "v"),
 ("STREET", "b02_walk", "L02 and she still walks three to four miles every single morning without looking tired or unsteady.", [CSB, NB],
  "Wide tracking shot from the front on " + STREET + BRE + " walks briskly along the sidewalk toward the camera, fresh and energetic, whole body and shoes visible; "
  "far behind her two women neighbours chat by a mailbox.",
  "She walks briskly toward the camera with a light, steady stride, arms swinging; the camera moves back ahead of her; the neighbours behind chat.", "v"),
 ("STREET", "b03_limp", "L03 First time I actually talked to her, I was struggling through my own morning walk, trying to baby my heel pain.", [CSN],
  "Wide shot on " + STREET + NAR + " walks slowly along the sidewalk toward the camera with a careful limp, putting her weight on the toes of her right foot to spare the heel, "
  "one hand out for balance, wincing. Whole body and her worn grey sneakers visible.",
  "She limps forward slowly, stepping gingerly on the toes of her right foot to keep weight off the heel, winces and pauses for a breath.", "v"),
 ("STREET", "b04_pass", "L04 She had zero business moving that easily at 68.", [CSN, CSB, NB],
  "Wide shot on " + STREET + "On the sidewalk, " + NAR + " stands on the left, stopped mid-limp, turning her head to watch. " + BRE + " strides past her on the right, moving away up the sidewalk with an easy, springy walk, "
  "glancing back with a friendly smile. Both whole bodies visible.",
  "Brenda strides briskly past and away up the sidewalk with an easy springy walk; the narrator stays where she is and turns her head to watch her go.", "v"),
 ("STREET", "b05_think", "L05 I remember thinking, what is this woman doing that I'm not?", [CSN],
  "Medium close-up on " + STREET + NAR + " stands on the sidewalk looking off up the street, puzzled and a little envious, brow furrowed, one hand on her hip. Chest up, face in the upper third.",
  "She watches up the street, shakes her head slowly in disbelief and frowns.", "v"),
 ("NPORCH", "b06_ots", "L06 Every morning, 7 AM, same sneakers, brisk 45-minute loop.", [CSN, CSB, NB],
  "Over-the-shoulder shot at dawn from the porch of " + NPORCH + "Soft blue-pink dawn light, street lamps still glowing. In the foreground, from behind and out of focus, the narrator's shoulder and ash-blonde-grey bob (teal fleece), a coffee mug in her hand. "
  "Across the street, sharp, " + BRE + " comes down the path of her blue-grey house with the red door and turns onto the sidewalk, whole body visible.",
  "Across the street Brenda walks down her path and sets off briskly along the sidewalk; the narrator in the foreground lifts her mug.", "v"),
 ("STREET", "b07_navy", "L07 I figured it was just one pair she got attached to.", [NB, CSB],
  "Low close shot at sidewalk level on " + STREET + "Only a woman's lower legs in navy capri leggings and her two feet walking toward the right; the legs run out of the top edge of the frame. "
  "On her feet " + NAVY + ", large and sharp in the middle of the frame, three-quarter front view.",
  "The feet walk forward with real, even steps on the sidewalk; the camera glides beside them at ground level.", "v"),
 ("NPORCH", "b08_notice", "L08 Then I noticed something.", [CSN],
  "Medium shot on the porch of " + NPORCH + NAR + " sits on the porch bench and leans forward, peering over her glasses toward the street with sudden interest, coffee mug lowered. Waist up.",
  "She leans forward, lowers her glasses a little with one finger and peers toward the street.", "v"),
 ("STREET", "b09_pink", "L09 She had the exact same pair on, in a different color.", [CSB, GP],
  "Low-angle medium-wide shot on " + STREET + "Brenda (Brenda sheet: " + BF + ") walks briskly past the camera, whole body visible, and on her feet this time " + GPK + ", large and sharp in the lower-middle of the frame. "
  "Her shoes are light grey with pink, NOT navy.",
  "She walks briskly past with even steps, her light-grey and pink shoes landing heel then toe.", "v"),
 ("NPORCH", "b10_real", "L10 That's when I realized she was onto something.", [CSN],
  "Medium close-up, camera on the porch beside her at " + NPORCH + NAR + " stands at her white porch rail, large in the frame from the chest up, face in the upper third, eyebrows raised, a slow knowing look, one finger lifted as if the penny just dropped. Nobody else in the picture.",
  "Her eyebrows go up, she nods slowly and taps her finger in the air as she works it out.", "v"),
 ("STREET", "b11_caught", "L11 Right then, she caught me staring at her sneakers.", [CSB, NB],
  "Medium shot on " + STREET + BRE + " has stopped on the sidewalk and turned toward the camera, one hand on her hip, the other pointing down at her own navy shoes, with an amused, knowing grin. Knees up.",
  "She turns toward the camera, grins, points down at her shoes and beckons with a wave of her hand.", "v"),
 ("NPORCH", "b12_over", "L12 She chuckled as I slowly walked over.", [CSN, CSB, NB],
  "Wide shot at " + NPORCH + "On the sidewalk at the right, " + BRE + " waits with her hands on her hips, laughing warmly. " + NAR + " walks slowly down the concrete path from her porch toward her, a little stiff, smiling shyly. Both whole bodies visible.",
  "The narrator walks slowly and a little stiffly down the path toward Brenda, who laughs and waves her over.", "v"),
 # ---------------- scene 2: the walk and talk ----------------
 ("STREET", "b13_talk", "L13 She said, let me tell you my secret. I know what you're thinking. 68 years old,", [CSN, CSB, NB],
  "Medium two-shot from the front on " + STREET + "Walking side by side toward the camera on the sidewalk: " + BRE + " on the LEFT, turned toward her friend and gesturing with an open hand, smiling; "
  + NAR + " on the RIGHT, listening closely. Both seen from the knees up.",
  "They walk side by side toward the camera at an easy pace; Brenda gestures with her open hand as she chats and the narrator listens and nods; the camera moves back ahead of them.", "v"),
 ("STREET", "b13_knees", "L13 why aren't my knees and feet giving out? Aren't you supposed to slow down with age?", [CSB, NB, CSN],
  "Medium-wide shot on " + STREET + BRE + " has paused on the sidewalk and lifts one knee high, patting it with her hand, laughing, perfectly balanced on one leg, whole body and shoes visible; "
  "beside her at the right edge " + NAR + " watches, amused.",
  "Brenda lifts her knee, pats it twice, sets her foot down and shrugs with a laugh; the narrator chuckles.", "v"),
 ("STREET", "b14_shake", "L14 She shook her head and said, I was in the exact same boat four years ago.", [CSB],
  "Medium close-up on " + STREET + BRE + " walking, seen from the chest up, shaking her head with a gentle, serious expression, eyes lowered as she remembers.",
  "She walks slowly, shakes her head gently and looks down, remembering.", "v"),
 # ---------------- scene 3: four years ago (flashback) ----------------
 ("PARK", "b15_heel", "L15 My heels would throb on walks,", [CSBP],
  "Wide shot. " + PARK + BREP + " has stopped in the middle of the path, standing on one leg and holding the other foot up behind her, one hand reaching back to grip her heel, face tight with pain. Whole body visible.",
  "She hobbles one step, stops, lifts her foot behind her and squeezes her heel with her hand, grimacing.", "v"),
 ("PARK", "b16_bunion", "L16 my bunions stayed red and angry,", [CSBP],
  "Medium shot. " + PARK + BREP + " sits on a wooden park bench with one white sneaker off and set on the bench beside her, her bare foot resting on her other knee; "
  "the joint at the base of her big toe is swollen into a red, sore bump, and she touches it carefully with her fingertips, wincing. Her face and the foot both clearly visible.",
  "She touches the red bump at the base of her big toe with her fingertips, flinches and sighs.", "v"),
 ("PARK", "b17_mile", "L17 and I couldn't finish a mile without my feet on fire.", [CSBP],
  "Wide shot. " + PARK + BREP + " has given up mid-walk beside a bench: bent forward with both hands on her knees, shifting from foot to foot, exhausted and in pain; a woman jogger passes far behind. Whole body visible.",
  "She shifts her weight painfully from one foot to the other, then lowers herself onto the bench and lifts both feet off the ground.", "v"),
 ("DOC", "b18_doc", "L18 Doctors just told me, well, you're getting older, buy softer shoes.", [CSBP],
  "Medium two-shot. " + DOC + "A woman doctor of about 60 with short grey hair and a white coat sits at the desk, shrugging with open palms and a polite smile. Facing her on a chair, " + BREP + " slumps, discouraged. Both seen from the knees up.",
  "The doctor shrugs with open palms and turns back to her computer; Brenda's shoulders sink and she looks down at her feet.", "v"),
 ("HALL", "b19_three", "L19 So I tried thick foam sneakers from Hokas, Skechers, and Nikes,", [PROP],
  "Close shot. " + HALL + "Nobody else in the picture. On top of the wooden shoe bench, exactly three single sneakers stand side by side in ONE row from left to right, side view, exactly like the three shoes of the prop sheet, large in the middle of the frame, nothing else on the bench and no other shoes anywhere: "
  "on the left a Hoka Bondi (white mesh, light-blue accents, very thick white foam midsole, the word HOKA in blue on the side), in the middle a grey knit slip-on walking shoe with a low white pod sole and NO logo and NO letter anywhere on it, "
  "on the right a black Nike Air Max 270 (white swoosh, clear Air bubble in the heel). A woman's hand in a lilac cardigan sleeve, with the forearm in frame, is setting the Nike down.",
  "The woman's hand sets the black sneaker down at the end of the row and pulls away; the three shoes stay still.", "v", "the word HOKA on the white running shoe"),
 ("HALL", "b20_worse", "L20 and my feet only hurt worse.", [CSBP, PROP],
  "Medium shot. " + HALL + "She is alone; nobody else in the picture. " + BREP + " sits slumped on the wooden shoe bench in her socks, the Hoka Bondi running shoes (white mesh, light-blue accents, very thick white foam midsole) kicked off on the floor in front of her, "
  "rubbing the sole of one foot with both hands, eyes shut in pain. Whole body visible.",
  "She kneads the sole of her foot with both hands, winces and lets her head drop back.", "v", "the word HOKA on the white running shoes"),
 ("PODR", "b21_pod", "L21 That's when I saw a podiatrist.", [CSBP, CSP],
  "Wide establishing shot. " + PODR + BREP + " sits on the reclining exam chair with her legs up, in her socks. " + POD + " walks in from the right with a warm smile and a tablet under her arm. Both whole bodies visible.",
  "The podiatrist walks up to the exam chair with a warm smile and sits down on the rolling stool at Brenda's feet. Nothing else changes.", "k"),
 ("PODR", "b22_look", "L22 One quick look at my feet and she knew why right away.", [CSP, CSBP],
  "Medium shot. " + PODR + POD + " sits on the rolling stool at the foot of the exam chair, holding Brenda's bare foot gently in both hands and studying it, then looking up with a calm, certain nod. "
  "Brenda (past-Brenda sheet, lilac cardigan) is visible on the chair behind, watching anxiously. The podiatrist's face and the foot both in frame.",
  "The podiatrist turns the foot gently in her hands, studies it, then looks up and nods knowingly.", "v"),
 ("PODR", "b23_foam", "L23 She explained that soft foam flattens out under your weight,", [CSP],
  "Close shot. " + PODR + POD + ", seen from the chest up at the left, holds up one bulky white soft-foam sneaker with no logo, side-on in the middle of the frame, "
  "and presses her thumb deep into its thick white foam midsole, which caves in under her thumb. Her forearms are in frame.",
  "She squeezes the thick foam midsole hard between thumb and fingers and it squashes flat like a sponge; she holds it squashed and looks up.", "v"),
 ("PODR", "b24_model", "L24 so your arch drops, your heel takes every hard hit,", [CSP],
  "Close shot of the counter. " + PODR + "A white plastic foot-skeleton model stands on the counter, side view, large in the middle of the frame, its arch clearly raised. "
  "The podiatrist's two hands in white coat sleeves, forearms in frame: one hand rests on top of the model's arch, the other points at the heel bone.",
  "Her hand presses down on the top of the model and the arch sinks flat onto the counter; then her other finger taps the heel bone twice.", "v"),
 ("PODR", "b25_narrow", "L25 and a narrow toe box squeezes your bunions.", [CSP],
  "Close shot of the exam-room counter top, soft faded peach-tinted light, nobody visible except two hands. One bulky white soft-foam sneaker with a narrow, pointed front and no logo lies on the plain counter, seen from above at a steep angle, toe pointing up, large in the middle of the frame. "
  "The podiatrist's two hands, forearms in white coat sleeves in frame, pinch the narrow front of the shoe from both sides. Plain counter surface around it, no room, no people.",
  "Her hands squeeze the narrow front of the shoe together from both sides twice, showing how tight it is.", "v"),
 ("PODR", "b26_reveal", "L26 That's why she recommended the ComfortWear Ortho Stretch Cushion Shoe.", [CSP, NB],
  "Over-the-shoulder medium shot. " + PODR + "In the foreground at the left edge, from behind and out of focus, Brenda's shoulder-length silver hair and lilac cardigan shoulder. Facing her, sharp, " + POD +
  " sits on the stool, smiling, and holds up in one hand a single shoe: exactly " + NAVY + ", side view, large and sharp in the middle of the frame at chest height.",
  "The podiatrist slowly turns the navy shoe in her hand to show its side and gives a small confident nod. The shoe keeps its exact shape, colours and details. Nothing else changes.", "k"),
 ("PODR", "b27_hand", "L27 She told me it's what she suggests to patients on their feet,", [CSP, CSBP, NB],
  "Medium two-shot. " + PODR + POD + " on the stool at the right hands a single shoe, exactly " + NAVY + ", to " + BREP + ", who sits up on the exam chair at the left and takes it in both hands, looking at it with cautious hope. Both seen from the knees up.",
  "The podiatrist places the navy shoe into Brenda's hands; Brenda turns it over and presses the knit front with her thumb, then looks up hopefully.", "v"),
 ("PODR", "b28_insole", "L28 because the built-in arch support holds its shape all day,", [NB, CSP],
  "Close shot over the exam-room counter. " + PODR + "The podiatrist's two hands, forearms in white coat sleeves in frame, hold one shoe, exactly " + NAVY + ", tilted toward the camera so we look down into its opening; "
  "with the other hand she has lifted the shoe's thick contoured insole half out: a grey moulded insole with a clearly raised arch and a deep heel cup, large in the middle of the frame.",
  "Her thumb presses down on the raised arch of the insole and it springs straight back, holding its shape; she presses once more and it holds.", "v"),
 # ---------------- scene 4: back on the street, then home ----------------
 ("STREET", "b29_heel", "L29 the cushioned heel absorbs the pavement shock,", [NB, CSB],
  "Low close side shot at sidewalk level on " + STREET + "Only a woman's lower legs in navy capri leggings walking toward the right, the legs running out of the top edge of the frame. On her feet " + NAVY +
  "; the leading foot is just landing on its heel on the concrete, the thick white heel of the sole large and sharp in the middle of the frame.",
  "The feet walk with real steps; each heel lands on the concrete and the thick white heel cushions it softly, then the foot rolls forward.", "v"),
 ("STREET", "b30_toes", "L30 and the wide stretch-knit toe box lets your toes spread out flat instead of rubbing.", [NB],
  "Top-down close shot on a pale concrete sidewalk in morning light. Seen from directly above, a woman's two feet in navy capri leggings stand side by side wearing " + NAVY +
  ", toes pointing to the top of the frame, the wide rounded knit fronts large in the middle of the frame, laces and toggles visible.",
  "Under the soft knit, the fronts of both shoes move gently as the feet inside settle and relax; then one foot lifts slightly and sets down flat.", "v"),
 ("NPORCH", "b31_home", "L31 As soon as Brenda told me that, I went home", [CSN],
  "Wide shot at " + NPORCH + "The porch and its bench are empty; nobody else in the picture. Seen three-quarter from behind, " + NAR + " hurries up the concrete path toward her porch steps as fast as her sore heel allows, one arm swinging. Whole body visible.",
  "She hurries up the path and climbs the porch steps toward her front door, a little stiff but eager.", "v"),
 ("LIVING", "b31_order", "L31 and ordered my own pair in Burgundy that exact afternoon.", [CSN, BU],
  "Over-the-shoulder shot in " + LIVING + "She is alone in the room; nobody else in the picture. From behind her shoulder, the narrator (ash-blonde-grey bob, teal fleece) sits on the sofa holding a tablet with both hands, forearms in frame. "
  "The tablet screen, sharp in the middle of the frame, shows only a large photo of one burgundy shoe, exactly " + BUR + ", on a white background, with a plain green button shape under it and no words.",
  "Her finger taps the green button on the tablet and a small green tick mark appears; she nods.", "v"),
 ("NPORCH", "b32_puton", "L32 Within a few days on my morning walks,", [CSN2, BU],
  "Medium-wide shot on the porch of " + NPORCH + NAR2 + " sits on the porch bench pulling the second burgundy shoe onto her foot by its heel tab, the other already on, an open shoe box beside her. Whole body visible, the shoes mid-frame.",
  "She pulls the burgundy shoe on by the heel tab, sets her foot down, wiggles it and stands up from the bench.", "v"),
 ("STREET", "b32_walk", "L32 that sharp sting in my heel started to calm down,", [CSN2, BU],
  "Wide shot from the front on " + STREET + NAR2 + " walks along the sidewalk toward the camera with an even, comfortable step and a surprised, relieved little smile, looking down at her own feet. Whole body and burgundy shoes visible.",
  "She walks toward the camera with even, comfortable steps, glances down at her feet and smiles with relief.", "v"),
 ("NPORCH", "b33_front", "L33 the wide front never pressed against my bunion,", [CSN2, BU],
  "Medium shot on the porch steps of " + NPORCH + NAR2 + " sits on the top porch step with one leg stretched out, leaning forward and pressing her thumb against the side of the roomy knit front of her burgundy shoe at the big-toe joint, smiling, relaxed. "
  "Her face and the shoe both in frame, the shoe in the middle of the frame.",
  "She presses the side of the soft knit front with her thumb, lets go, rocks her foot and smiles.", "v"),
 ("STREET", "b34_pov", "L34 and for the first time in years, my toes had room to spread out flat with every step.", [BU],
  "Nobody else in the picture, only the feet and bare concrete. First-person view looking straight down from above at her own feet on a pale concrete sidewalk in morning light, the sidewalk filling the whole frame, no horizon, no background: two feet in charcoal jogger cuffs wearing " + BUR +
  ", toes pointing to the top of the frame, mid-step, one foot ahead of the other, the wide rounded knit fronts large in the middle of the frame.",
  "Seen from above, the feet take slow steps forward one after the other on the sidewalk, each landing flat and relaxed.", "v"),
 ("NPORCH", "b35_drive", "L35 No pinching, no throbbing, and no limping back up my driveway.", [CSN2, BU],
  "Wide shot from the front at " + NPORCH + NAR2 + " strides up her concrete driveway toward the camera with a spring in her step, arms swinging, beaming, the house and porch behind her. Whole body and burgundy shoes visible.",
  "She strides up the driveway toward the camera with a light springy step, swings her arms and grins.", "v"),
 ("BHOUSE", "b36_meet", "L36 Now I'm out there walking right alongside Brenda every morning,", [CSN2, CSB, BU, NB],
  "Wide shot at " + BHOUSE + "On the sidewalk in front of the house, " + BRE + " on the LEFT finishes a hamstring stretch and straightens up as " + NAR2 + " arrives on the RIGHT, waving good morning. Both whole bodies and both pairs of shoes visible: navy on Brenda, burgundy on the narrator.",
  "The narrator walks up and waves; Brenda straightens, greets her with a quick friendly pat on the arm, and the two set off walking side by side.", "v"),
 ("STREET", "b37_two", "L37 knocking out our three-mile loop with a big smile and plenty of energy left over.", [CSN2, CSB, BU, NB],
  "Wide shot from the front on " + STREET + "Walking briskly side by side toward the camera: " + BRE + " on the LEFT and " + NAR2 + " on the RIGHT, both laughing, arms swinging in step. Whole bodies and both pairs of shoes visible: navy on Brenda, burgundy on the narrator.",
  "They power-walk side by side toward the camera in step, laughing, arms swinging; the camera moves back ahead of them.", "v"),
 # ---------------- the offer, acted as scenes (reference: warehouse, shop, parcel, refund, tap) ----------------
 ("WARE", "b38_ware", "L38 Right now, ComfortWear is running their holiday sale", [],
  "Wide shot down " + WARE + "A cheerful woman warehouse worker of about 40 in a red apron and a ponytail pushes a trolley stacked with plain cardboard shoe boxes down the aisle toward the camera. Whole body visible.",
  "She pushes the trolley of boxes down the aisle toward the camera, smiling; the string lights twinkle.", "v"),
 ("WARE", "b38_tag", "L38 where you can get the Ortho Stretch Cushion Shoe for 60% off sitewide,", [BU, NB],
  "Close shot of a wooden packing table in " + WARE + "Two shoes stand side by side on the table, side view, large in the middle of the frame: one exactly " + BUR + " and one exactly " + NAVY +
  ". Between them stands a big red gift-tag-shaped sale tag with a gold string. Pine sprigs and a red ribbon lie on the table. A woman's hand in a red apron sleeve, forearm in frame, steadies the tag.",
  "The woman's hand straightens the red sale tag and gives it a little tap; the string lights behind twinkle; the shoes stay still.", "v", 'the sale tag, which reads "60% OFF" in large white letters'),
 ("NPORCH", "b38_ship", "L38 plus free shipping.", [],
  "Medium-wide shot at " + NPORCH + "A green holiday wreath with a red bow hangs on the front door. A smiling woman courier of about 30 in a forest-green uniform and cap climbs the porch steps carrying a plain cardboard parcel in both arms. Whole body visible.",
  "The courier climbs the porch steps with the parcel and sets it down gently by the front door.", "v"),
 ("NPORCH", "b39_box", "L39 Every pair comes with a 30-day money-back guarantee,", [CSN2, BU],
  "Medium shot on the porch of " + NPORCH + "A green holiday wreath on the door behind. " + NAR2 + " sits on the porch bench with an open shoe box on her lap, tilted toward the camera: inside, one burgundy knit shoe, and on the inside of the raised lid a large round gold certificate seal with a ribbon. "
  "She smiles down at it. The box is in the middle of the frame.",
  "She tilts the open box toward the camera and runs her fingers over the gold seal on the lid, smiling.", "v", 'the gold seal, which reads "30-DAY MONEY-BACK GUARANTEE"'),
 ("PARK2", "b40_park", "L40 so you can take them on your morning walks,", [CSN2, CSB, BU, NB],
  "Wide shot from behind in a sunny tree-lined park in crisp morning light, a winding path, benches, a pond. Walking away from the camera side by side along the path: " + BRE + " on the LEFT and " + NAR2 + " on the RIGHT. Whole bodies visible from behind, navy shoes on Brenda, burgundy on the narrator.",
  "They walk away along the park path side by side at a brisk easy pace, chatting; leaves drift down.", "v"),
 ("NPORCH", "b41_refund", "L41 and if you don't love how your feet feel, you get a full refund within 30 days.", [CSN2],
  "Medium two-shot at the front door of " + NPORCH + "A green holiday wreath on the door. " + NAR2 + " stands in her doorway on the left handing a closed plain shoe box to a smiling woman courier of about 30 in a forest-green uniform and cap on the right, who takes it with one hand and gives a thumbs-up with the other. Both seen from the knees up.",
  "The narrator hands the closed box to the courier, who takes it, gives a thumbs-up and nods; the narrator smiles, at ease.", "v"),
 ("NPORCH", "b42_tap", "L42 Tap the link below to get 60% off with free shipping.", [CSN2, CSB, BU, NB],
  "Medium-wide front shot on the porch steps of " + NPORCH + "A green holiday wreath on the door behind. Sitting side by side on the top porch step, facing the camera: " + BRE + " on the LEFT and " + NAR2 + " on the RIGHT, both smiling at the camera; "
  "the narrator points straight down with her index finger. Whole bodies and both pairs of shoes visible in the middle of the frame: navy on Brenda, burgundy on the narrator.",
  "The narrator points straight down twice with her finger, smiling at the camera; Brenda nods and gives a thumbs-up.", "v"),
]
# ---------------- v2 (user's Frame.io notes on v1, 2026-12-24; feedback/2026-12-24_COM467_frame-notes.md) ----------------
HANDS = "Exactly two hands in the whole picture, both hers, each with its forearm in a white coat sleeve coming in from the frame edge; warm brown skin. No third hand, no other arm. "
HOKA1 = "a Hoka Bondi running shoe exactly like the top shoe of the prop sheet (white mesh, light-blue accents, very thick white foam midsole, the word HOKA in blue on the side)"
V2 = {
 # note 2: "The doctor should take out the insole from the Hoka shoes and show that its completely flat"
 "b23_foam": ([CSP, PROP], "Medium close shot. " + PODR + "Nobody else in the picture. " + POD + ", wearing her white doctor's coat, seen from the waist up, holds " + HOKA1 + " in her left hand, side-on in the middle of the frame, "
   "and with her right hand is pulling its insole half out of the shoe's opening: a thin, worn, pale-grey foam insole that is completely flat like a sheet of cardboard, with no arch shape at all. She looks at it with a knowing, concerned expression.",
   "She pulls the thin flat insole all the way out of the Hoka shoe and holds it up side-on beside the shoe: it is completely flat. The shoe and her white coat stay exactly the same.", "v", "the word HOKA on the running shoe"),
 # note 3: "Why is there 3 hands here?"  (and the same flat insole carries the next line)
 "b24_model": ([PROP], "Close shot of the exam-room counter top, soft faded peach-tinted light. " + HANDS + "Her left hand holds the thin, worn, pale-grey foam insole side-on a little above the counter, large in the middle of the frame: it is completely flat from heel to toe, no raised arch. "
   "Her right index finger points at the heel end of the insole. Behind it on the counter stands " + HOKA1 + ". No people, no faces, no skeleton model.",
   "Her left hand lowers the flat insole onto the counter and it lies perfectly flat; her right index finger taps the heel end of the insole twice. Exactly two hands the whole time; the shoe stays still.", "v", "the word HOKA on the running shoe"),
 "b25_narrow": ([PROP], "Close shot of the exam-room counter top, soft faded peach-tinted light. " + HANDS + "On the counter, seen from above at a three-quarter angle with its toe toward the camera, stands " + HOKA1 +
   ", large in the middle of the frame; her two hands pinch the narrow, tapered front of the shoe between thumbs and fingers from both sides. No people, no faces.",
   "Her two hands squeeze the narrow front of the shoe together from both sides twice, showing how tight it is. Exactly two hands the whole time; the shoe keeps its shape and logo.", "v", "the word HOKA on the running shoe"),
 # v2 own check: the podiatrist's hands must match the new close-ups (warm brown skin, two hands)
 "b28_insole": ([NB], "Close shot over the exam-room counter, soft faded peach-tinted light. " + HANDS + "Her hands hold one shoe, exactly " + NAVY + ", tilted toward the camera so we look down into its opening; "
   "one hand has lifted the shoe's thick contoured insole half out: a grey moulded insole with a clearly raised arch and a deep heel cup, large in the middle of the frame. No people, no faces.",
   "Her thumb presses down on the raised arch of the insole and it springs straight back, holding its shape; she presses once more and it holds. Exactly two hands the whole time.", "v", None),
 # note 4: "Doctors lab coat dissapeared"
 "b27_hand": ([CSP, CSBP, NB], "Medium two-shot. " + PODR + "Nobody else in the picture. " + POD + ", WEARING HER LONG WHITE DOCTOR'S COAT over the teal blouse exactly as on her sheet, sits on the stool at the right and hands a single shoe, exactly " + NAVY + ", to " + BREP +
   ", who sits up on the exam chair at the left and takes it in both hands, looking at it with cautious hope. Both seen from the knees up.",
   "The podiatrist in her white coat places the navy shoe into Brenda's hands; Brenda turns it over and looks up hopefully. The white coat stays on the whole time; nobody else appears.", "k", None),
 # note 5: "put our website page here on her ipad" -> flat green screen, the live page capture is pinned on in the edit
 "b31_order": ([CSN], "Over-the-shoulder shot in " + LIVING + "She is alone in the room; nobody else in the picture. From behind her right shoulder, the narrator (ash-blonde-grey bob, teal fleece) sits on the sofa holding a tablet upright in portrait with her left hand, "
   "forearm in frame, the tablet large in the middle of the frame and facing the camera squarely. The whole tablet screen is one flat, pure, bright chroma-key green (#00FF00) rectangle with nothing on it, inside a thin black bezel. Her right hand rests on her knee, away from the screen.",
   "She holds the tablet almost perfectly still, looking at it, and nods slightly. The screen stays flat pure green the whole time; her hands do not cover the screen. Locked-off camera, one continuous shot, no cut, no zoom.", "k", None),
 # note 6 (H3): "The leg at the top right is sort of blending with trees"
 "h3_rivals": ([PROP], "Low close shot at sidewalk level on a wide, open suburban street in early-morning golden light: pale concrete sidewalk, the empty road and far-away low houses behind, and plain open sky filling the top half of the frame. No trees, bushes or foliage anywhere near or behind the legs. "
   "Two women's lower legs walking side by side toward the right, legs running out of the top edge of the frame, every leg cleanly outlined against the plain sky and road. "
   "The nearer woman wears Hoka Bondi running shoes exactly like the top shoe of the prop sheet (white mesh, light-blue accents, very thick white foam midsole, the word HOKA in blue on the side). "
   "The farther woman wears black Nike Air Max 270 sneakers exactly like the bottom shoe of the prop sheet (black mesh, white swoosh, a clear Air bubble in the heel). Both pairs sharp, mid-frame.",
   "The two pairs of feet walk along the sidewalk with real steps; the camera tracks beside them at ground level. The background stays open sky and road, nothing overlaps the legs.", "v", "the word HOKA on the white running shoes"),
}
S = [((s[0], s[1], s[2], V2[s[1]][0], V2[s[1]][1], V2[s[1]][2], V2[s[1]][3]) + ((V2[s[1]][4],) if V2[s[1]][4] else ())) if s[1] in V2 else s for s in S]
SID = [s[1] for s in S]; assert len(SID) == len(set(SID))
REF = {"cs_nar": "gen/cs_nar.png", "cs_nar2": "gen/cs_nar2.png", "cs_brenda": "gen/cs_brenda.png", "cs_brenda_past": "gen/cs_brenda_past.png", "cs_pod": "gen/cs_pod.png", "prop_rivals": "gen/prop_rivals.png",
       "NB": "../../../brands/comfortwear/reference/shoe_navy_blue.png", "BU": "../../../brands/comfortwear/reference/shoe_red_burgundy.png", "GP": "../../../brands/comfortwear/reference/shoe_grey_pink.png"}
RES2K = {"b23_foam", "b24_model", "b25_narrow", "h3_feet", "b07_navy", "b09_pink", "b26_reveal", "b28_insole", "b29_heel", "b30_toes", "b33_front", "b34_pov", "b38_tag", "b39_box", "b19_three", "h3_rivals"}
if __name__ == "__main__":
    P = Path(__file__).resolve().parent.parent; G = P / "gen"; kf, vid = [], []
    for s in S:
        st, sid, line, refs, k, m, mdl = s[:7]; txt = s[7] if len(s) > 7 else None
        tail = ("The only lettering anywhere is " + txt + ", spelled exactly, sharp and legible; no other text, no captions, no watermarks. ") if txt else NOTEXT
        kf.append({"id": "K_" + sid, "kind": "image", "model": "nano-banana-2", "res": "2K" if sid in RES2K else "1K", "prompt": ST0 + tail + k, "refs": [REF[r] for r in refs]})
        if mdl == "k": vid.append({"id": "V_" + sid, "kind": "video", "first": "@K_" + sid, "prompt": m + MT, "model": "kling-3.0/video", "input": {"image_urls": ["@first"], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False}})
        else: vid.append({"id": "V_" + sid, "kind": "video", "first": "@K_" + sid, "prompt": m + MT, "model": "veo3_lite", "duration": 8, "resolution": "720p"})
    json.dump(kf, open(G / "jobs_kf.json", "w"), indent=1); json.dump(vid, open(G / "jobs_vid.json", "w"), indent=1)
    rows = ["# COM467 script table (gate 2)\n", "Persona (brief): Senior 65+, a retired woman who walks every morning (heel pain, bunions). Words: StefanBrain.\n",
            "| Line (words over the shot) | What the viewer must SEE (who, doing what) | Where | Shoes on whose feet | What this proves about the line | Shot id |", "|---|---|---|---|---|---|"]
    for s in S:
        k = s[4]; sh = "; ".join(x for x in [("Navy (Brenda)" if "navy knit shoes" in k else ""), ("Burgundy (narrator)" if "burgundy knit shoes" in k else ""), ("Grey Pink (Brenda)" if "light-grey knit shoes" in k else ""),
                                              ("worn grey foam (narrator)" if "worn pale-grey" in k else ""), ("white foam (Brenda, past)" if "bulky white soft-foam" in k else ""), ("Hoka" if "Hoka" in k else ""), ("Nike Air Max" if "Nike" in k else "")] if x) or "none"
        rows.append(f"| {s[2]} | {k[:260]} | {s[0]} | {sh} | {s[5]} | {s[1]} |")
    (P / "edit" / "script_table.md").write_text("\n".join(rows) + "\n")
    print(len(S), "shots; 2K keyframes", len(RES2K), "; est credits kf", sum(12 if x["res"] == "2K" else 8 for x in kf), "vid", 30 * len(vid))
