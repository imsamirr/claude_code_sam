"""COM472 v2 scene direction (Claude). 100 % Pixar, first-person story (Evelyn, 53, ICU nurse). Hospital world only; no scene shared with COM471/COM473.
One 8 s clip per entry, two beats each. Subject in the upper two-thirds (subtitles at ~72 %)."""
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized characters, soft subsurface shading, cinematic lighting with rim light, "
      "shallow depth of field. One continuous full-frame picture from top to bottom (no bands, no borders, no split). The key action sits in the upper two-thirds; the ground or floor simply continues naturally to the bottom edge. No text, no letters, no numbers, no logos, no watermarks. ")
MT = " Pixar-style 3D animation, keep characters, outfits and shoes exactly as in the first frame, smooth cinematic motion, no on-screen text, no subtitles, ambient sound only."
E = "Evelyn (from the character sheet: 53-year-old nurse, dark hair with gray strands in a low bun, navy scrubs, stethoscope)"
MARIA = "Maria (from the character sheet: 27-year-old nurse, ponytail, teal scrubs)"
CH = "the charge nurse (from the character sheet: woman of 45, short auburn hair, burgundy scrubs, clipboard, brisk and stern)"
DOL = "Dolores (from the character sheet: 64-year-old nurse, silver bob, pink floral scrub top, warm crinkled eyes, upright and lively)"
RUN = "a chunky maximal-cushion running shoe with an exaggerated extra-thick soft white foam midsole (pastel colours, no logo)"
CLOG = "a heavy stiff black nursing clog with a thick wooden-looking sole (no logo)"
OURS = ("the exact shoe from the product photo reference (ComfortWear Ortho: black stretch-knit slip-on sneaker with a dotted knit pattern, bungee toggle laces, thick white curved sole with a wavy side profile), "
        "kept faithful in shape and colour, rendered in the same 3D style")
CS, CS2, SHOE = "../../pixar3/gen/cs472.png", "../gen2/cs472_cast.png", "../../../../brands/comfortwear/reference/shoe_black_white.png"
CLIPS = [
 ("h1a", [CS, CS2], "Wide hospital ICU corridor: a red emergency light flashes above an open patient-room door, nurses rush toward it; in the foreground " + E + " starts toward the room with a visible limp, in puffy pastel running sneakers.",
  "The red light pulses; two nurses run past; Evelyn hurries after them, limping, one hand on the wall rail."),
 ("h1b", [CS, CS2], "ICU corridor with a red emergency light glowing on the wall. In the foreground on the left, " + CH + " stands with her free hand raised palm-out in a clear stop gesture toward " + E + ", who has stopped mid-step facing her, shoulders dropping, face falling. Behind them " + MARIA + " runs toward the open patient room.",
  "The charge nurse shakes her head at Evelyn and waves Maria through; Maria sprints past; Evelyn stops, mouth slightly open, and lowers her eyes."),
 ("h2", [CS], "Wide busy nurses' station on a long shift, a round wall clock above, monitors glowing: " + E + " stands at the counter mid-shift, one hand pressed to her lower back, shifting her weight off one foot, tired; other nurses hurry around her.",
  "Nurses hurry past in both directions; Evelyn shifts from foot to foot, rubs her back and glances up at the clock."),
 ("h3", [CS], "Night, a concrete hospital parking garage, wide: a single small car under a ceiling light, interior light on; inside, " + E + " in navy scrubs sits in the driver's seat crying over her phone. Rows of empty spaces.",
  "Slow push-in toward the windshield; she wipes her eyes with the back of her hand and looks at the phone."),
 ("b2a", [CS], "ICU corridor: " + E + " stands alone and still in the middle of the hallway, seen from the side, as the patient-room door swings shut in front of her; red light reflecting on the floor; her shoulders drop.",
  "The door closes; the red light keeps pulsing; Evelyn slowly lowers her hand and looks at her feet."),
 ("b2b", [CS], "Flashback in warm golden light: a younger Evelyn in her thirties (same face, all-dark hair in a bun, navy scrubs) sprinting first through swinging ICU double doors, two colleagues running behind her, heroic and fast.",
  "She bursts through the doors at a run, focused and quick, the colleagues following; the doors swing behind them."),
 ("b3a", [CS], "Hospital supply room, shelves of boxes: " + E + " hides behind a shelf, leaning on the wall with one foot lifted off the floor, eyes squeezed shut in pain, a hand over her mouth so nobody hears.",
  "She lifts her sore foot, rolls the ankle and winces silently, then quickly straightens up as a shadow passes the door."),
 ("b3b", [], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) in a soft running shoe standing on a thin shiny vinyl floor tile over a thick grey concrete slab: the foam under the heel is squashed thin, the heel bone glows red with shock lines rising, the concrete is massive and hard below. The foot large in the upper two-thirds, dark hospital-floor background.",
  "The foot shifts its weight down: the foam squashes flatter and red shock lines rise from the concrete into the heel; slow push-in."),
 ("b3c", [CS], "Close-up at floor level in a hospital break room: " + E + "'s swollen foot bulging against the tight upper of a pastel running sneaker, laces straining, ankle puffy; navy scrub hem above. The shoe is in the upper half of the frame.",
  "The swollen foot presses against the tight shoe, the laces strain and creak; she loosens them with a sigh and the foot bulges out."),
 ("b3d", [CS], "Night, inside a car driving through a rainy city: low angle from the footwell showing " + E + "'s bare foot on the pedal, her sneakers lying on the passenger-side floor; streetlights sweep across.",
  "Streetlights pass rhythmically; her bare foot presses the pedal gently; the empty sneakers slide a little on the floor."),
 ("b4a", [CS, CS2], "Hospital break room: three nurses in different coloured scrubs at a table each proudly hold something up toward " + E + ": one " + CLOG + ", one " + RUN + ", one a pair of orthotic insoles and compression socks. Evelyn listens with a tired half-smile.",
  "Each nurse lifts her item in turn, nodding confidently; Evelyn nods politely and takes the chunky running shoe."),
 ("b4b", [CS], "Inside an open staff locker: a messy pile of worn-out shoes: " + CLOG + ", two " + RUN + " whose thick foam is visibly crushed flat on the heel side, loose insoles and rolled compression socks. " + E + "'s hand tosses one more flattened running shoe onto the pile.",
  "The flattened running shoe lands on the pile and its squashed heel foam wobbles limply; the locker door swings."),
 ("b5a", [CS], "Night, inside the parked car in the garage: " + E + " in the driver's seat lit by the phone, tears on her cheeks, typing with her thumbs; steering wheel and dashboard glow. Her face in the upper half of the frame.",
  "She types slowly, stops, sniffs and wipes a tear; her thumb hovers over the screen."),
 ("b6a", [CS, CS2], "Hospital locker room: " + DOL + " walks in carrying a cardboard box of her belongings with a small potted plant and a goodbye balloon tied to it, and notices " + E + " sitting on the bench with her head in her hands.",
  "Dolores stops, sets the box down and sits beside Evelyn, putting a hand on her shoulder; the balloon bobs."),
 ("b6b", [CS, CS2, SHOE], "Locker room bench: " + DOL + " has slipped off one shoe and hands it to " + E + ", who takes it in both hands and looks at it closely. The shoe is " + OURS + ". Dolores points at it with a knowing smile.",
  "Evelyn turns the shoe over in her hands, presses her thumb into the arch area which stays firm, and looks up surprised; Dolores nods."),
 ("b6c", [SHOE], "Side-by-side comparison on a locker-room bench, two hands pressing down from above: on the left " + RUN + " folding and squashing flat like a marshmallow under the hand; on the right " + OURS + " keeping its shape firmly under the other hand. Clear, simple, both shoes in the upper two-thirds.",
  "Both hands press down at the same time: the left chunky shoe collapses and folds flat, the right black shoe holds its shape; the hands lift and the left one stays squashed."),
 ("b6d", [SHOE], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside " + OURS + " standing still on a hospital vinyl floor: a firm teal arch-support layer under the arch holds its curve, the arch is lifted and calm blue, the heel rests on cushioning with no shock lines. The foot large in the upper two-thirds.",
  "Weight settles onto the foot and the teal arch support holds without bending; a calm blue glow spreads along the arch; slow push-in."),
 ("b6e", [SHOE], "Macro close-up of the front of " + OURS + " on a slightly swollen foot: the black stretch-knit upper gently expanding around the foot, slightly see-through like an x-ray so relaxed toes with room are visible inside. Hospital floor below.",
  "The knit upper stretches softly as the foot swells a little and relaxes; the toes spread and wiggle with room."),
 ("b7a", [CS, SHOE], "Break-room couch: " + E + " holds her phone in one hand and a plain teal health-savings card in the other; on the phone screen a clean checkout page showing " + OURS + " (no text). She is smiling for the first time.",
  "She looks from the card to the phone, taps the screen with her thumb, and a green checkmark with a little confetti burst pops above the phone."),
 ("b7b", [CS2, SHOE], "Hospital hallway: a female doctor in a white coat and a male podiatrist in teal scrubs holding a foot model both give a thumbs-up toward a pair of " + OURS + " that the doctor holds up.",
  "Both nod approvingly and give a thumbs-up; the doctor tilts the shoe to show the sole profile."),
 ("b7c", [SHOE], "Wide joyful shot of a huge hospital atrium filled to the balconies with smiling nurses and women in scrubs of every colour, every one wearing " + OURS + ", waving up at the camera.",
  "The crowd waves and cheers, a few lift a foot to show their shoes; the camera rises past the balconies."),
 ("b8a", [CS, SHOE], "Morning light through hospital windows: " + E + " strides down the corridor pushing a medication cart, upright and smiling, wearing " + OURS + "; full body in the upper two-thirds.",
  "She walks briskly with real heel-to-toe steps pushing the cart, greets someone with a nod; the camera tracks backward."),
 ("b8b", [CS, CS2, SHOE], "Late at night at the nurses' station, dark windows, wall clock: a young nurse slumps exhausted against the counter while " + E + ", wearing " + OURS + ", walks past briskly with a chart, still energetic.",
  "The young nurse leans heavily on the counter and yawns; Evelyn walks past at an easy pace and gives her an encouraging pat."),
 ("b8c", [CS, SHOE], "Night, hospital parking garage: " + E + " walks upright and easy straight toward her car, bag on her shoulder, twirling her keys, wearing " + OURS + "; no limp. Low angle that keeps her whole body in the upper two-thirds.",
  "She walks to the car with a steady, even stride, twirls the keys and unlocks the car with a little bounce."),
 ("b9a", [CS, CS2, SHOE], "ICU corridor, red emergency light flashing above a room door: " + E + ", wearing " + OURS + ", runs first through the doorway, well ahead of two other nurses.",
  "Evelyn sprints and reaches the door first, pushing it open; the others follow behind her."),
 ("b9b", [CS, CS2, SHOE], "Medium shot at the nurses' station: " + CH + " gives " + E + " a small impressed nod and the hint of a smile; Evelyn, slightly out of breath, smiles back proudly. Evelyn wears " + OURS + " (black, clearly visible on her feet).",
  "The charge nurse raises her eyebrows, nods slowly with respect; Evelyn straightens up and smiles."),
 ("b9c", [CS], "Evening at home on a sofa, warm lamp: over-the-shoulder close-up of a phone in " + E + "'s hand; on the screen a simple white document page icon with a big red trash-can button under it (no text, no face); her thumb is about to press the button. The phone in the upper half of the frame.",
  "Her thumb presses the trash-can button, the draft crumples into a little paper ball and vanishes; she exhales and smiles."),
 ("b10a", [CS, SHOE], E + " stands in a hospital corridor decorated with holiday garlands and warm lights, facing the camera and speaking warmly to the viewer. In one raised hand she dangles ONE worn-out pastel pink-and-mint chunky running shoe whose thick foam sole is crushed flat. On her feet she wears " + OURS + ". Only one shoe in her hand.",
  "She talks to the camera, shakes her head at the crushed running shoe and drops it into a bin, then points down at her black shoes and smiles."),
 ("b10b", [SHOE], "Hero product shot: an open gift box with a red ribbon on the nurses' station counter, inside it a pair of " + OURS + "; holiday garland, warm string lights and soft bokeh; a stethoscope beside the box. The box in the upper half of the frame, clean space below.",
  "The ribbon slides open and the lid lifts; the shoes catch a warm sparkle; slow push-in."),
]
SHEET = ("Pixar-quality 3D animated feature film character model sheet, appealing stylized proportions, clean neutral light-gray studio background. No text, no labels, no logos. Three characters, each full-body front view plus one head close-up, same art style as the reference sheet: "
         "(1) the charge nurse: woman of 45, short auburn hair, burgundy scrubs, clipboard, brisk and stern; (2) Dolores: 64-year-old nurse, silver bob, pink floral scrub top and navy scrub pants, warm crinkled eyes, upright and lively, wearing black knit slip-on sneakers with thick white soles; "
         "(3) a female doctor in a white coat, 50, dark skin, short curly hair, kind smile.")
