"""COM473V2 scene direction (Claude). Writes gen/jobs_kf.json (keyframes) and gen/jobs_vid.json (clips).
Models per animation_kie.md v2 item 7: keyframes Nano Banana 2 1K (8 cr); face shots Veo 3.1 Lite 720p (30); no-face shots wan/2-6-flash 5 s (20); the rest are stills / pose pairs."""
import json
CS = "gen/cs_cast.png"; SHOE = "../../../brands/comfortwear/reference/shoe_black_white.png"   # paths relative to the project folder (run from there)
B = "../../../brands/comfortwear/reference/"
STYLE = ("Authentic 1930s black-and-white rubber-hose cartoon film frame, vertical 9:16, hand-inked line art with soft grey ink-wash shading, pie-cut eyes, noodle rubber-hose limbs, "
         "fine film grain and a soft dark vignette at the edges. Strictly monochrome greyscale. One continuous full-frame picture from top to bottom (no bands, no borders, no split panels). "
         "The key action sits in the upper two-thirds; the floor simply continues to the bottom edge. No text, no letters, no numbers, no logos, no watermarks, no famous or existing cartoon characters, no mouse ears. ")
C = "Nurse Clara (exactly as on the character sheet: cheerful plump nurse in her fifties, wavy grey bob, white folded nurse cap with a dark stripe, short dark shoulder cape, white dress and apron)"
R = "Dr. Ray (exactly as on the character sheet: slim older podiatrist, bald crown with white side tufts, round spectacles, white moustache, reflector head mirror, long white coat, waistcoat and bow tie)"
OURS = ("the exact shoe from the product photo reference (ComfortWear: black stretch-knit slip-on sneaker with a grid of small white dots on the side, elastic bungee toggle laces, heel pull tab, "
        "thick white curved rocker sole with a wavy side profile and black tread)")
FOAM = "puffy pale marshmallow-like running sneakers with an extra-thick soft squishy foam sole (no logo)"
K = [  # id, refs, prompt
 ("h1a", [CS], "Long 1930s hospital corridor with a checkered tile floor, doors and a wall clock showing noon: " + C + " hobbles wearily toward us, bent over and clutching one aching heel with her hand, wincing; tiny cartoon flames flicker from both heels; she wears " + FOAM + "."),
 ("h1b", [], "Same style, a 1960s hospital ward corridor stretching far into the distance: a different nurse, a tall slim young woman with a 1960s beehive hairdo, a small round nurse cap and a plain short-sleeved uniform dress, strides briskly and happily with a tray, wearing sturdy white leather lace-up oxford work shoes with a firm low heel; little motion lines and a winding dotted trail of footprints behind her showing miles walked."),
 ("hx", [CS], "A small theatre stage with heavy curtains and a spotlight: " + R + " stands beside a chalkboard easel with a simple chalk drawing of a shoe on it, holding a long wooden pointer and smiling at us like a kindly teacher; a wooden toy block and an apple on a tiny school desk in front."),
 ("h2a", [CS], "Hospital nurse station early morning, a wall clock showing seven o'clock, sunrise through the window: " + C + " floats happily a little above the floor, each foot in " + FOAM + " resting on a small fluffy cloud, arms out, delighted."),
 ("h2b", [CS, "gen/K_h2a.png"], "Same scene, same framing and same room as the second reference image, but now the wall clock shows two o'clock and the window is bright afternoon: the two little clouds under her feet have popped flat like deflated balloons, " + C + " has dropped hard onto the tile floor, knees bent, heels slamming down with impact stars at the heels, face shocked and pained; her " + FOAM + " are squashed flat."),
 ("h3a", [CS], "A doctor's office with an eye chart shape without letters and a foot skeleton model: " + R + " holds up a spiked track running shoe by its laces at arm's length, shaking his head and wagging a finger disapprovingly; beside him on the desk a stopwatch and a little running-track trophy."),
 ("h3b", [], "A hospital locker room: a cheerful line of four different cartoon nurses in vintage caps march past an open rubbish bin, each tossing a pair of " + FOAM + " over her shoulder into the bin, which is piled high with squishy sneakers."),
 ("b1a", [], "A 1970s city street: three happy joggers with headbands, moustaches or big curly hair, short shorts and striped tube socks bounce down the pavement, springing high on giant fluffy marshmallow-soled running shoes; a disco-era shop front and a lamp post behind."),
 ("b1b", [], "Inside a busy cartoon shoe factory: big gears, pistons and a stamping press punch out an endless stream of identical soft squishy foam shoe soles onto a conveyor belt that runs toward us; puffs of steam; soles piled in heaps. No people."),
 ("b2a", [CS], "A city bus stop: a row of four working women waiting in line seen full length, a waitress with a tray, a teacher with books, a shop clerk, and " + C + " at the end; every one of them wears the same " + FOAM + "."),
 ("b2b", [CS], "Hospital ward with a hard shiny linoleum floor, beeping heart monitors on stands and a big wall clock whose hands are spinning in a blur: " + C + " stands holding a clipboard, tired, her " + FOAM + " wobbling and squashing sideways under her on the hard floor like jelly."),
 ("b3a", [], "A 1960s hospital equipment room: the tall slim young 1960s nurse with a beehive hairdo and small round cap proudly rests one foot on a big old-fashioned weighing scale, showing off her sturdy white leather lace-up oxford work shoe; the shoe is stiff and solid, a little sparkle on it; she taps it with a knuckle."),
 ("b3b", [], "A dark wood-panelled boardroom: three fat laughing shoe-company tycoons in top hats and pinstripe suits with cigars sit around a table; one squeezes a giant icing-bag syringe pumping foamy white goo into a cheap shoe-shaped mould; bags with a coin symbol on the table."),
 ("b4a", [CS], "The theatre stage with curtains: " + R + " taps his long pointer on a big easel diagram showing ONE single bare foot seen from the side standing on a thick soft mattress, the foot sinking into it."),
 ("b4b", [], "Extreme close view on a table top: a giant cartoon thumb coming down from above presses into the thick soft foam sole of a pale running sneaker lying on its side; the foam squashes almost flat under the thumb like a squeezed kitchen sponge. No face."),
 ("b4c", [CS], "A shoe shop with shelves of boxes: " + C + " sits on the fitting bench trying on " + FOAM + ", eyes closed in bliss, hugging a pillow, little z z shapes replaced by tiny floating feathers around her feet."),
 ("b5a", [], "Anatomy cutaway cartoon: ONE single foot, seen from the side, inside a see-through pale foam sneaker standing on hard tiles; the foam sole under it is squashed completely flat; the arch of the foot has caved downward and a sad little arch-shaped bridge character inside the foot is collapsing; a small clock in the corner."),
 ("b5b", [], "Anatomy cutaway cartoon: ONE single foot, seen from the side, on hard hospital tiles: the heel bone, drawn as a small worried character, slams onto the hard floor; tiny alarm bells ring beside the heel; jagged cartoon sparks and lightning zigzags shoot along the band under the foot from heel toward the toes."),
 ("b6a", [CS, SHOE], "The theatre stage with curtains and a bright spotlight, a sunburst of rays behind: " + R + " beams and presents, with both hands like a magician, a round pedestal on which stands " + OURS + ", seen from the side."),
 ("b6b", [SHOE], "Anatomy cutaway cartoon: ONE single foot, seen from the side, inside " + OURS + " drawn as a cross-section: under the arch sits a firm curved arch-support insole shaped like a strong little stone bridge with a proud smiling face, holding the arch of the foot up; a giant thumb pressing down from above cannot squash it."),
 ("b6c", [SHOE], "Low side view at floor level in a hospital corridor: a nurse's legs from the knee down in dark stockings, mid-step, wearing " + OURS + "; the thick curved rocker sole rolls smoothly from heel to toe; soft bouncy spring coils drawn inside the heel absorbing the step. No face."),
 ("b7a", [CS, SHOE], "The hospital nurse station with a counter, a potted plant and a telephone: " + C + " dances a joyful tap dance past the counter, one knee up, arms swinging, big smile, musical notes floating around her; on her feet " + OURS + "; two nurses behind the counter clap along."),
 ("b7b", [SHOE], "Close low view of a shiny hospital floor: a nurse's feet and ankles in dark stockings gliding in a light dance step, wearing " + OURS + "; little sparkles and musical notes around the shoes. No face."),
 ("b7c", [CS, SHOE], "Hospital corridor at night, a big wall clock showing twelve o'clock, moon in the window: " + C + " strides toward us fresh and springy with a clipboard, wearing " + OURS + ", while two exhausted younger nurses slumped on a bench stare at her in amazement."),
 ("b8a", [], "Surreal cartoon close-up: a pointed narrow running sneaker drawn as a carpenter's vice with a screw handle, clamping five unhappy little toe characters with squished faces tightly together into a narrow wedge; sweat drops fly."),
 ("b8b", [], "Anatomy cartoon: ONE single bare foot seen from the side on a stool beside a pointed running sneaker that is now too small; the foot is puffed up and swollen like a balloon; next to it a big old-fashioned thermometer with the level risen to the top and steam puffs."),
 ("b9a", [SHOE], "Close front three-quarter view of " + OURS + " on a foot: the wide rounded stretch-knit front is drawn see-through, and inside five happy little toe characters spread out with room, stretching their arms and smiling; the knit stretches gently like a sock."),
 ("b9b", [SHOE], "Close low view of a wet shiny hospital floor with a small puddle and a mop bucket: " + OURS + " plants firmly on the wet tile, the black tread gripping with little grip marks; a hand pulls the heel pull tab with one finger. No face."),
 ("b10a", [CS, SHOE], "A bright clinic room: " + R + " and a second doctor, a cheerful woman doctor with a stethoscope and hair in a bun, both give a big thumbs-up; between them " + C + " proudly lifts one foot to show " + OURS + "."),
 ("b11a", [CS, SHOE], "The hospital lobby decorated for the holidays with a small Christmas tree, garlands and paper snowflakes: " + C + ", wearing " + OURS + ", holds up a very large blank gift tag on a ribbon in both hands above her head, grinning. The gift tag is completely blank."),
 ("b11b", [SHOE], "A table top with holiday holly: a big blank round rosette seal with ribbons, a blank bank-style card, and a wrapped gift box with a bow, arranged around " + OURS + ". All surfaces blank."),
 ("b12a", [CS, SHOE], "The theatre stage with curtains, spotlight and holiday garlands: " + C + ", wearing " + OURS + ", dances happily facing us and points straight down toward the bottom of the frame with both index fingers, winking."),
]

K2 = [  # added after the song came back at 3:40 (full script): six more scenes so no scene has to stretch
 ("h2c", [CS], "A hospital corridor at dawn: a stern but kindly matron nurse rings a big hand bell high in the air, and a row of three different cartoon nurses in vintage caps snap to attention in a line, eyes wide; " + C + " is the nearest of the three; all three wear " + FOAM + "."),
 ("b1c", [], "A cartoon map-like landscape of a whole country seen from above with a winding road from the left coast to the right coast, little waves on both shores: a long parade of dozens of pairs of puffy marshmallow foam running sneakers marches along the road by themselves, no people, stretching to the horizon."),
 ("b6n", [CS], "A big smiling cartoon sun with a friendly face rises over the hospital roof with bold sunbeams; in front, " + C + " throws both arms up cheering, and " + R + " tips an imaginary hat beside her."),
 ("b8l", [CS], "A hospital locker room with a row of tall metal lockers and a bench: " + C + " has just pulled open her locker door and a heap of pointed narrow running sneakers with thick foam soles tumbles out over her feet; she looks down at them, hands on her cheeks in surprise."),
 ("b10c", [CS, SHOE], "A cheerful line of four working women standing side by side seen full length, a waitress with a tray, a teacher with books, a shop clerk in an apron, and " + C + " waving; every one of them wears " + OURS + "."),
 ("b11c", [], "A hospital reception desk decorated with holly, a small Christmas tree and paper snowflakes; on the wall hangs one very large tear-off wall calendar whose big top page is completely blank white, with a ribbon bow pinned to its corner; a wrapped gift below it. The calendar page is blank. An empty room: no people, no animals, no characters of any kind."),
]
K += K2

K3 = [
 ("b5c", [CS], "Low side view at floor level on hard hospital tiles: a nurse's lower leg in a white stocking and a pale running sneaker whose foam sole is squashed paper-thin; the heel comes down hard on the tile with a big jagged impact star and little shock lines. No face."),
 ("b7d", [SHOE], "Low view of a shiny hospital floor: a kick-line of four pairs of nurses' legs in dark stockings seen from the knee down, all kicking the same leg up in a row like a chorus line, every foot wearing " + OURS + "; musical notes above. No faces."),
]
K += K3
KC = [  # colour frames (the only colour in the film = the product), 2K because they are used as stills
 ("b10b", [B + f for f in ("shoe_black_purple.png", "shoe_all_black.png", "shoe_black_white.png", "shoe_navy_blue.png", "shoe_red_burgundy.png", "shoe_black_mint.png", "shoe_purple.png", "shoe_light_grey.png")] ,
  "1930s black-and-white rubber-hose cartoon film frame, vertical 9:16, hand-inked line art, soft grey wash, film grain, vignette. A theatre stage with grey curtains and a spotlight on a three-tier wooden display shelf holding nine slip-on knit sneakers, three per shelf, each seen from the side. The world is monochrome grey but the nine shoes are in FULL COLOUR, each matching one of the product photo references exactly in shape (stretch-knit slip-on, bungee toggle laces, thick white curved rocker sole): black with purple, all black, black with white dots, white with blue, burgundy red, black with mint, purple, light grey, grey with pink. A cartoon white-gloved presenter's arm gestures at the shelf from the side. No text, no letters, no logos."),
 ("end", [SHOE, B + "shoe_red_burgundy.png"], "1930s black-and-white rubber-hose cartoon film frame, vertical 9:16, hand-inked line art, soft grey wash, film grain. The top third of the picture is an empty plain dark curtain. In the lower half, on a round stage pedestal under a spotlight, a pair of the shoe from the first product photo reference in FULL COLOUR (black stretch-knit slip-on with white dots, bungee toggle laces, thick white rocker sole), with holiday holly, a red ribbon bow and small wrapped gifts in muted red and green around the pedestal. No text, no letters, no logos."),
]
jobs = [{"id": "K_" + i, "kind": "image", "model": "nano-banana-2", "res": "1K", "prompt": STYLE + p, "refs": refs} for i, refs, p in K]
jobs += [{"id": "K_" + i, "kind": "image", "model": "nano-banana-2", "res": "2K", "prompt": p, "refs": refs} for i, refs, p in KC]
json.dump(jobs, open("gen/jobs_kf.json", "w"), indent=1); print(len(jobs), "keyframes")

# ---- clips. F = face / acting shots on Veo 3.1 Lite 720p 8 s (two staged beats); W = no-face shots on wan 2.6 flash 5 s 720p.
VS = (" 1930s black-and-white rubber-hose cartoon animation, bouncy rhythmic motion as if bobbing to a swing tune, strictly monochrome greyscale, keep the characters, outfits and shoes exactly as in the first frame, "
      "fixed camera, no on-screen text, no subtitles, quiet ambient sound only, no speech, no voices.")
F = [
 ("h1a", "The nurse hobbles slowly toward the camera down the corridor, wincing, clutching her heel, the little flames on her heels flickering; then she stops, lifts the sore foot and hops on the other, fanning the heel with her hand."),
 ("hx", "The doctor bobs happily on the spot, then taps the chalk drawing of the shoe twice with his pointer and nods to us; then he wags the pointer in the air like a teacher and smiles wide."),
 ("h3a", "The doctor dangles the spiked track shoe and shakes his head from side to side, wagging his finger; then he drops the shoe into a waste basket beside the desk and dusts off his hands."),
 ("b1a", "The three joggers bounce along the pavement in place, springing up and down high on their giant fluffy marshmallow shoes, arms pumping in rhythm; a few more joggers bounce past behind them."),
 ("b2b", "The nurse stands with her clipboard as her squishy shoes wobble and squash sideways under her like jelly; the clock hands spin fast; she sags lower and lower, wiping her brow, knees buckling."),
 ("b3a", "The tall nurse taps her sturdy white lace-up shoe on the scale twice, the shoe stays solid; then she knocks on the shoe with her knuckle, gives a proud nod and puts her hands on her hips."),
 ("b3b", "The three tycoons laugh with shaking bellies, puffing cigars; the middle one squeezes the big icing bag and foamy goo squirts into the shoe mould and overflows; coins bounce on the table."),
 ("b4a", "The doctor taps his pointer on the drawing of the foot on the mattress; the drawn foot sinks slowly deeper into the mattress; he turns to us, shrugs and shakes his head."),
 ("b6a", "A spotlight sweeps onto the pedestal; the doctor gestures grandly at the black-and-white sneaker like a magician, sparkles twinkle around it; then he gives a big thumbs-up and bounces on his toes, beaming."),
 ("b7a", "The nurse tap-dances joyfully past the counter, kicking her feet and swinging her arms, musical notes floating up; the two nurses behind the counter clap in rhythm."),
 ("b7c", "The nurse strides forward fresh and springy, waving her clipboard; the two exhausted nurses on the bench turn their heads to follow her, jaws dropping; she gives them a wink."),
 ("b8l", "The locker door swings open and the heap of pointed running sneakers keeps tumbling out onto the floor around the nurse's feet; she looks down, then looks at us and shrugs with both palms up."),
 ("b12a", "The nurse dances a happy two-step on the stage and points straight down with both index fingers again and again in rhythm, winking and grinning."),
]
W = [
 ("b1b", "The stamping press pumps up and down and gears turn; squishy foam shoe soles pop out one after another and ride the conveyor belt toward us; steam puffs."),
 ("b4b", "The giant thumb presses down slowly into the soft foam sole and the foam squashes flat like a sponge; the thumb lifts and the foam stays flat."),
 ("b5b", "The heel bone slams down onto the hard floor again and again; the little bells shake and ring; jagged sparks flash along the underside of the foot from heel to toes."),
 ("b6b", "The giant thumb pushes down on the shoe again and again but the little stone-bridge arch inside stands firm and proud, flexing; the foot stays lifted on the arch."),
 ("b6c", "The shoes take slow rolling steps in place on the floor, heel to toe."),
 ("b7b", "The shoes tap and shuffle gently on the shiny floor; the sparkles twinkle."),
 ("b8a", "The vice handle turns and the pointed shoe squeezes tighter; the five little toe characters squirm and grimace, squashed together, sweat drops flying."),
 ("b9a", "The five little toe characters inside the wide knit front wiggle, stretch their arms and wave happily; the knit front stretches gently outward and relaxes."),
 ("b7d", "The row of legs dances a chorus-line kick step in perfect rhythm, kicking left then right, musical notes bouncing above."),
 ("b9b", "The shoe steps onto the wet tile and grips firmly without sliding, little grip marks flashing; the hand tugs the heel pull tab up twice."),
]
vj = [{"id": "V_" + i, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + i, "prompt": p + VS} for i, p in F]
vj += [{"id": "V_" + i, "kind": "video", "model": "wan/2-6-flash-image-to-video", "first": "@K_" + i, "prompt": p + VS.replace(" quiet ambient sound only, no speech, no voices.", ""),
        "input": {"image_urls": ["@first"], "duration": "5", "resolution": "720p", "audio": False, "multi_shots": False}} for i, p in W]
json.dump(vj, open("gen/jobs_vid.json", "w"), indent=1); print(len(vj), "clips")

# Second animation pass (user, 2026-12-02: cartoon ads may go up to 2,000 credits for a clear quality gain): the hook scenes and four body scenes that were held stills now move.
F += [
 ("h1b", "The tall nurse strides briskly down the long corridor toward us with her tray, head bobbing, sturdy lace-up shoes stepping firmly; the dotted trail of footprints grows behind her; she gives a cheerful nod."),
 ("h2c", "The matron swings the big hand bell back and forth, ringing it; the three nurses snap to attention, eyes wide, then all look toward us."),
 ("h2a", "The nurse floats and bobs gently up and down on the two little fluffy clouds under her squishy sneakers, arms out, smiling blissfully; the clock ticks."),
 ("h2b", "The nurse wobbles on the hard floor, knees bending, heels thumping down again with little impact stars; she grabs the desk with one hand and winces."),
 ("h3b", "The line of nurses marches past the bin in rhythm, each tossing a pair of puffy foam sneakers over her shoulder into the overflowing bin; sneakers fly through the air."),
 ("b6n", "The smiling sun rises higher and beams, rays pulsing; the nurse jumps for joy with both arms up and the doctor tips his head mirror like a hat and bounces on his toes."),
 ("b4c", "The nurse on the fitting bench hugs the pillow and sways blissfully with eyes closed, sinking her feet into the squishy sneakers; little feathers drift down around her feet."),
 ("b2a", "The four working women at the bus stop bob gently in rhythm; they all look down at their puffy foam sneakers, lift one foot each to show them, and nod to each other."),
 ("b10c", "The four working women sway side to side in rhythm, smiling; each lifts one foot to show off her black-and-white slip-on sneaker; the nurse waves at us."),
]
vj = [{"id": "V_" + i, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + i, "prompt": p + VS} for i, p in F]
vj += [{"id": "V_" + i, "kind": "video", "model": "wan/2-6-flash-image-to-video", "first": "@K_" + i, "prompt": p + VS.replace(" quiet ambient sound only, no speech, no voices.", ""),
        "input": {"image_urls": ["@first"], "duration": "5", "resolution": "720p", "audio": False, "multi_shots": False}} for i, p in W]
json.dump(vj, open("gen/jobs_vid.json", "w"), indent=1); print(len(vj), "clips")

# Hook coverage (study 2026-12-02, animation_kie.md "Hook scene and transitions": 2-3 set-ups in the first 5 s, first cut by 3.3 s, every cut changes size or subject, inserts of the named thing).
SAME = "Same scene, same room, same light and same outfits as the reference image; the camera is now close on "
K4 = [
 ("h1c", ["gen/K_h1a.png"], SAME + "the nurse's two feet and ankles on the checkered corridor floor, seen low from the side: puffy pale marshmallow foam sneakers squashed flat, bright little cartoon flames burning on both heels, smoke wisps. Only the feet and lower legs are in frame."),
 ("h1d", ["gen/K_h1b.png"], SAME + "the 1960s nurse's two feet striding along the corridor floor, seen low from the side: sturdy white leather lace-up oxford work shoes with a firm low heel, solid and neat, mid-step, the dotted footprint trail behind. Only the feet and lower legs are in frame."),
 ("h2d", ["gen/K_h2a.png"], SAME + "the nurse's two feet floating just above the tile floor: puffy pale marshmallow foam sneakers resting on two small fluffy clouds, little sparkles. Only the feet and lower legs are in frame."),
 ("h2e", ["gen/K_h2b.png"], SAME + "the nurse's two feet on the hard tile floor: the foam sneakers squashed completely flat, heels slamming down with jagged impact stars, the two little clouds lying popped and deflated beside them. Only the feet and lower legs are in frame. ONE single picture filling the whole frame, drawn once: no second panel, no repeated copy of the feet below, plain tile floor in the lower half."),
 ("h3c", [CS], "A busy hospital ward with a row of beds and a wall clock: " + C + " rushes across the ward carrying a heavy stack of charts and a tray, leaning forward, sweat drops flying, wearing " + FOAM + "; motion lines behind her."),
 ("h3d", ["gen/K_h3a.png"], SAME + "the doctor's hand holding the spiked track running shoe up by its laces, the shoe dangling and swinging, metal spikes on its sole clearly visible, the little running-track trophy behind it. Only the hand and the shoe are in frame."),
]
jobs = [{"id": "K_" + i, "kind": "image", "model": "nano-banana-2", "res": "1K", "prompt": STYLE + p, "refs": refs} for i, refs, p in K4]
json.dump(json.load(open("gen/jobs_kf.json")) + jobs, open("gen/jobs_kf.json", "w"), indent=1); print(len(jobs), "hook coverage keyframes added")
F4 = [
 ("h1c", "The two feet shuffle painfully in place, the flames on the heels flicker and flare, the squashed foam soles wobble. Locked-off camera, no camera movement."),
 ("h1d", "The two sturdy lace-up shoes stride briskly in place with firm, even steps, heel to toe. Locked-off camera, no camera movement."),
 ("h2d", "The two feet bob gently up and down on the little clouds, the clouds puff softly. Locked-off camera, no camera movement."),
 ("h2e", "The heels thump down onto the tile again and again, impact stars flashing, the flat sneakers squashing. Locked-off camera, no camera movement."),
 ("h3c", "The nurse hurries across the ward in place, legs spinning, the stack of charts wobbling, sweat drops flying; the clock hands turn. Locked-off camera, no camera movement."),
 ("h3d", "The spiked track shoe swings slowly from side to side on its laces like a pendulum. Locked-off camera, no camera movement."),
]
vj = json.load(open("gen/jobs_vid.json")) + [{"id": "V_" + i, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + i, "prompt": p + VS} for i, p in F4]
json.dump(vj, open("gen/jobs_vid.json", "w"), indent=1)

# ================= v3 (Loom review 2026-12-03): no stills, no freezes, scenes that show their line, shoe close-ups framed above the caption, real-looking offer props.
HI = " The shoe sits in the upper half of the frame, entirely above the middle of the picture; the lower third of the frame is plain floor."
RIVAL = ("a max-cushion running shoe in the familiar style of today's thick-soled rocker running shoes (very tall oversized soft foam midsole that curves up at the toe and heel, light mesh upper, no logo)")
K5 = [  # id, model, refs, prompt
 ("b1d", "nano-banana-2", ["gen/K_b1a.png"], SAME + "the joggers' feet bouncing along the pavement, seen low from the side: giant fluffy marshmallow-soled running shoes with very thick soft foam soles squashing and springing, striped tube socks. Only feet and lower legs are in frame." + HI.replace("The shoe sits", "The shoes sit")),
 ("b3c", "nano-banana-2", ["gen/K_b3a.png"], SAME + "the platform of the weighing scale: the nurse's sturdy white leather lace-up oxford work shoe with a firm low heel stands on it, solid and stiff, and her hand knocks on its side with her knuckles; a tiny 'solid' sparkle. Only the shoe, ankle and hand are in frame." + HI),
 ("b3b2", "nano-banana-2", ["gen/K_b3b.png"], "Same three laughing shoe-company tycoons in top hats and pinstripe suits, same dark wood-panelled boardroom as the reference image. On the table in front of them stands a row of metal moulds shaped like shoe soles. The middle tycoon proudly holds up a thick white foam running-shoe midsole, clearly the shape of a shoe sole with a wavy side wall, bending it between his fingers to show how soft it is; the left tycoon pours liquid from a jug into a sole-shaped mould; tall stacks of identical thick foam shoe soles and bags with a coin symbol stand beside them. No spray, no icing bag, no splashes."),
 ("b3d", "nano-banana-2", [CS], "Long hospital corridor, a big wall clock showing ten o'clock: " + C + " trudges toward us exhausted, shoulders slumped, one hand on the wall rail, wiping her brow; her " + FOAM + " are squashed flat and thin under her."),
 ("b4d", "nano-banana-2", [], "Anatomy cutaway cartoon: ONE single foot, seen from the side, inside a see-through pale running sneaker; its very thick soft foam sole is drawn like a quilted mattress with a tiny pillow under the heel, and the foot is sinking deep into it; little 'z z' sleep marks float from the sole. Plain hospital tile under the shoe." + HI),
 ("b4b2", "nano-banana-2", [], "Close view on a table top, side view: " + RIVAL + " stands upright, its thick foam sole still tall and puffy; a giant bare cartoon hand with a plain skin-toned thumb (no glove, no dots, no face on the hand) hovers just above the heel of the shoe, thumb pointing down, about to press; a round wall clock behind. No face." + HI),
 ("b5d", "nano-banana-2", ["gen/K_b4b2.png"], "Low side view at floor level on hard hospital tiles: a nurse's lower leg in a white stocking, mid-step, wearing the same " + RIVAL + " as in the reference image, but its once-thick foam sole is now squashed completely flat, thin as a sheet of cardboard; the flat sole bends and flaps like a piece of corrugated cardboard; a ghost outline shows how thick the sole used to be. No face." + HI),
 ("b5f", "nano-banana-2", ["gen/K_b5d.png"], "Same floor, same shoe and same leg as the reference image, seen from behind and to the side at floor level: the heel of the flat-soled running shoe comes down hard on the tile, a jagged impact star and shock lines under the heel, the paper-thin sole giving no cushion at all. No face." + HI),
 ("b6d", "nano-banana-2", ["gen/K_b6a.png", SHOE], SAME + "the round pedestal under the spotlight: on it stands " + OURS + ", seen from the side, large, with sparkles around it and sunburst rays behind." + HI),
 ("b6b2", "nano-banana-2", ["gen/K_b6b.png", SHOE], "Same drawing as the first reference image (cross-section of the black-and-white sneaker with the firm little stone-bridge arch character holding the arch of the foot up, a giant thumb pressing from above), redrawn so that the whole shoe is higher in the picture." + HI),
 ("b6e", "nano-banana-2", [CS, SHOE], "Hospital corridor, side view, full figure: " + C + " walks briskly from left to right, upright and smiling, wearing " + OURS + "; the thick curved rocker soles roll heel to toe with small spring coils drawn under the heels; little sparkle marks beside her knees and her lower back show they feel light."),
 ("b7b2", "nano-banana-2", ["gen/K_b7b.png", SHOE], "Same drawing as the first reference image (a nurse's feet in the black-and-white sneakers dancing on a shiny hospital floor with sparkles and musical notes), redrawn so that both shoes are higher in the picture." + HI.replace("The shoe sits", "The shoes sit")),
 ("b9c", "nano-banana-2", [SHOE], "View from directly above, looking straight down at ONE foot wearing " + OURS + " on a tiled floor: the wide, rounded stretch-knit toe box fills the picture, drawn see-through, with all five toes lying side by side inside with clear space between them; a dotted outline shows the generous width." + HI),
 ("b9a2", "nano-banana-2", ["gen/K_b9a.png", SHOE], "Same drawing as the first reference image (close front three-quarter view of the black-and-white sneaker on a foot, the wide stretch-knit front see-through with five happy little toe characters spread out inside), redrawn so that the whole shoe is higher in the picture." + HI),
 ("b9d", "nano-banana-2", [SHOE], "Close side view of ONE foot wearing " + OURS + " on a stool: the foot inside is a little puffy and swollen, and the black stretch-knit upper is gently stretching outward around it like a soft sock, with small curved stretch arrows on the knit; the shoe looks relaxed, not tight." + HI),
 ("b9e", "nano-banana-2", [CS, SHOE], "Hospital corridor with a shiny wet floor: a large puddle of water spreads across the tiles, a mop and bucket stand at the side; " + C + " walks straight toward us through the middle of the puddle, upright, confident and smiling, carrying a tray, wearing " + OURS + "; small splashes at her feet, the black tread gripping the wet tile."),
 ("b9f", "nano-banana-2", [CS, SHOE], "Hospital locker room, a wooden bench in front of a row of lockers: " + C + " sits on the bench with one leg raised, slipping her foot into " + OURS + " and pulling it on with one finger hooked through the heel pull tab; the other shoe is already on her other foot; no laces to tie. The shoe she is pulling on is large and clear in the upper middle of the picture."),
 ("b10a2", "nano-banana-2", [CS, SHOE], "A bright clinic room: " + R + " on the right and a second doctor on the left, a cheerful woman doctor with a stethoscope and hair in a bun, both give a big thumbs-up; between them " + C + " proudly lifts one foot to show " + OURS + ". No speech bubbles, no words."),
 ("b12b", "nano-banana-2", ["gen/K_b12a.png", SHOE], SAME + "the nurse's two feet on the stage floor in the spotlight, wearing " + OURS + ", tapping in a happy dance step. Only the feet and lower legs are in frame." + HI.replace("The shoe sits", "The shoes sit")),
]
ST = STYLE.replace("No text, no letters, no numbers, no logos, no watermarks, ", "No logos, no watermarks, no other words anywhere, ")
KT = [  # props with words: Nano Banana Pro draws the lettering
 ("b11a2", [CS, SHOE], "The hospital lobby decorated for the holidays with a small Christmas tree, garlands and paper snowflakes: " + C + ", wearing " + OURS + ", holds up a very large gift tag on a ribbon in both hands above her head, grinning. On the tag, in big bold black hand-lettered capitals, the words \"60% OFF\" and under them, smaller, \"+ FREE SHIPPING\". The lettering is crisp and correctly spelled."),
 ("b11c2", [CS], "A hospital nurse station decorated with holly, a small Christmas tree and paper snowflakes: " + C + " stands beside a very large tear-off wall calendar and points up at it with a big smile. The calendar page shows, in bold black capitals, \"DEC\" and under it a very large \"31\". A ribbon bow is pinned to the calendar corner. The calendar is in the upper half of the picture."),
 ("b11d", [CS], "The theatre stage with curtains and a spotlight: " + R + " proudly holds up, squarely toward us with both hands, a large cartoon award scroll with a decorative border and a round ribbon rosette in its corner. On the scroll, in bold black hand-lettered capitals on three lines, \"30-DAY\" \"MONEY-BACK\" \"GUARANTEE\". The lettering is crisp and correctly spelled. The scroll is in the upper half of the picture."),
 ("b11e", [CS], "The hospital lobby with holiday garlands: " + C + " holds up, squarely toward us with both hands at chest height, one very large cartoon health-benefits card drawn in the same hand-inked style: a rounded rectangle with a small square chip shape, a curved decorative wave band, a small medical cross emblem, and in bold hand-lettered capitals the words \"HSA / FSA\" and under them \"ELIGIBLE\". Nothing else is written on it. The card is flat, facing us straight on, and sits in the upper half of the picture."),
]
jobs5 = [{"id": "K_" + i, "kind": "image", "model": m, "res": "1K", "prompt": STYLE + p, "refs": refs} for i, m, refs, p in K5]
jobs5 += [{"id": "K_" + i, "kind": "image", "model": "nano-banana-pro", "res": "2K", "prompt": ST + p, "refs": refs} for i, refs, p in KT]
json.dump(json.load(open("gen/jobs_kf.json")) + jobs5, open("gen/jobs_kf.json", "w"), indent=1); print(len(jobs5), "v3 keyframes")

# v3 clips: all Veo 3.1 Lite 8 s (no cap; Wan clips were 5 s and morphed), each the action its line names. Locked-off camera.
LK = " Locked-off camera, no camera movement, no cuts."
F5 = [
 ("b1d", "The joggers' feet bounce along the pavement in rhythm, the thick marshmallow foam soles squashing flat and springing back with little dust puffs on every step."),
 ("b1c", "The long parade of puffy foam running sneakers marches along the winding road from coast to coast by itself, every pair stepping in rhythm, the line moving steadily forward without stopping."),
 ("b1b2", "The stamping press pumps up and down and the gears turn; thick soft foam shoe soles pop out one after another and ride the conveyor belt toward us; a mechanical arm squeezes one sole and it squashes softly."),
 ("b3c", "The hand knocks on the side of the sturdy lace-up shoe with its knuckles, three times; the shoe stays perfectly solid and does not dent; then the foot taps the scale twice."),
 ("b3b2", "The tycoons laugh with shaking bellies; the middle one bends the thick foam shoe sole back and forth to show how soft it is; the left one keeps pouring into the sole-shaped mould; coins bounce."),
 ("b3d", "The exhausted nurse trudges slowly toward us along the corridor, shoulders slumped, dragging her flattened foam sneakers, wiping her brow; the clock hand ticks at ten."),
 ("b4d", "The foot sinks slowly deeper and deeper into the thick mattress-like foam sole, the quilted foam bulging around it; the little sleep marks drift up."),
 ("b4b2", "The giant thumb presses down on the heel of the running shoe again and again in rhythm; with every press the thick foam sole squashes lower and stays lower, until it is nearly flat; the clock hands turn."),
 ("b5d", "The foot takes slow steps in place on the hard tiles; the paper-flat sole bends and flaps like a sheet of cardboard on every step, giving no bounce at all."),
 ("b5a", "Inside the see-through shoe the arch of the foot sags down flat and the little arch-bridge character buckles and collapses; the foam under it is squashed flat."),
 ("b5f", "The heel of the flat-soled running shoe strikes the hard tile again and again as the foot walks in place; a jagged impact star flashes under the heel on every step."),
 ("b5b2", "The heel bone thumps onto the hard floor again and again; the little bells shake and ring; jagged sparks run along the band under the foot from the heel to the toes with every thump."),
 ("b6d", "The black-and-white sneaker on the pedestal turns slowly a little to the left and back, sparkles twinkling around it, the sunburst rays pulsing gently behind."),
 ("b6b2", "The giant thumb presses down on the shoe again and again in rhythm, but the little stone-bridge arch inside stands firm and proud and the arch of the foot stays lifted every time."),
 ("b6e", "The nurse walks briskly in place from left to right with a light, springy step, the curved rocker soles rolling heel to toe and the little springs under her heels bouncing; she smiles and swings her arms."),
 ("b7b2", "The two black-and-white sneakers dance a light swing step on the shiny floor, tapping and shuffling in rhythm, sparkles and musical notes drifting up."),
 ("b7d2", "The row of legs dances a chorus-line kick step in perfect rhythm, kicking left then right, all the black-and-white sneakers moving together, musical notes bouncing above."),
 ("b8a2", "The vice handle turns and the pointed running shoe squeezes tighter and tighter; the five little toe characters squirm and grimace, squashed together into a narrow wedge, sweat drops flying."),
 ("b8b", "The bare foot on the stool swells up bigger and rounder like a balloon being pumped, while the level in the big thermometer climbs to the top and steam puffs out; the too-small pointed sneaker lies beside it."),
 ("b9c", "Seen from directly above, the five toes inside the wide toe box wiggle and spread apart freely with room on both sides; the knit front flexes gently."),
 ("b9a2", "The five little toe characters inside the wide knit front wiggle, stretch their arms and wave happily; the knit front flexes gently."),
 ("b9d", "The foot inside the shoe puffs up slowly, and the black stretch-knit upper expands gently outward with it like a soft sock, then relaxes a little; the small stretch arrows pulse outward."),
 ("b9e", "The nurse walks straight toward us through the big puddle with steady, confident steps, never slipping, water splashing lightly at her black-and-white sneakers; she smiles and keeps her tray level."),
 ("b9f", "The nurse hooks one finger through the heel pull tab and pulls the black-and-white sneaker onto her foot in one easy motion, wiggles the foot, then sets it down beside the other and gives a happy nod."),
 ("b10a2", "The two doctors nod and pump their thumbs-up in rhythm; the nurse in the middle turns her raised foot left and right to show off the black-and-white sneaker, beaming."),
 ("b10b", "A spotlight sweeps slowly across the three shelves of colourful sneakers; the white-gloved presenter's arm gestures along the shelves from top to bottom; the shoes stay exactly as they are, in full colour."),
 ("b11a2", "The nurse holds the big gift tag high and bounces happily on her toes, swaying the tag gently from side to side; snowflake decorations swing. The words on the tag stay exactly as they are, sharp and unchanged."),
 ("b11c2", "The nurse points up at the big calendar and taps the air twice, nodding to us; the ribbon bow on the calendar flutters; the garland sways. The letters and number on the calendar stay exactly as they are, sharp and unchanged."),
 ("b11d", "The doctor holds the scroll up steadily toward us and nods proudly, tapping its edge with one finger; the ribbon rosette flutters. The words on the scroll stay exactly as they are, sharp and unchanged."),
 ("b11e", "The nurse holds the big card steadily toward us with both hands and nods with a warm smile, rocking very slightly on her feet; the garlands sway. The words on the card stay exactly as they are, sharp and unchanged."),
 ("b12b", "The two black-and-white sneakers tap and shuffle a happy dance step on the stage floor in the spotlight, heel and toe, in rhythm."),
]
vj5 = [{"id": "V_" + i, "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_" + (i[:-1] if i in ("b1b2", "b5b2", "b7d2", "b8a2") else i),
        "prompt": p + LK + VS.replace(" fixed camera,", "") if i != "b10b" else "A spotlight sweeps slowly across the shelves; the presenter's arm gestures along them from top to bottom; the nine shoes stay still, in full colour. Locked-off camera. Vintage cartoon animation, quiet ambient sound only, no speech, no voices."} for i, p in F5]
json.dump(json.load(open("gen/jobs_vid.json")) + vj5, open("gen/jobs_vid.json", "w"), indent=1); print(len(vj5), "v3 clips")

# b10b redo: Veo refused the shelf keyframe twice ("third-party content"); the white-gloved presenter arm is the likely cause. Clara presents the shelf instead.
kb = {"id": "K_b10b2", "kind": "image", "model": "nano-banana-pro", "res": "2K", "refs": [CS] + [B + f for f in ("shoe_black_purple.png", "shoe_all_black.png", "shoe_black_white.png", "shoe_navy_blue.png", "shoe_red_burgundy.png", "shoe_black_mint.png", "shoe_purple.png")],
      "prompt": "1930s black-and-white rubber-hose cartoon film frame, vertical 9:16, hand-inked line art, soft grey wash, film grain, vignette. A theatre stage with grey curtains and a spotlight on a three-tier wooden display shelf holding nine slip-on knit sneakers, three per shelf, each seen from the side. The world and the people are monochrome grey, but the nine shoes are in FULL COLOUR, each a stretch-knit slip-on with bungee toggle laces and a thick white curved rocker sole like the product photos: black with purple, all black, black with white dots, white with blue, burgundy red, black with mint, purple, light grey, grey with pink. Beside the shelf on the right stands " + C + ", in greyscale, presenting the shelf with one open bare hand and smiling. The shelf is in the upper two-thirds of the picture. No text, no letters, no logos, no gloves."}
json.dump(json.load(open("gen/jobs_kf.json")) + [kb], open("gen/jobs_kf.json", "w"), indent=1)
vv = json.load(open("gen/jobs_vid.json"))
vv = [j for j in vv if j["id"] != "V_b5f"] + [
  {"id": "V_b5f", "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_b5f", "prompt": "The shoe steps in place on the tile, heel first, again and again; a star flashes under the heel on each step. Locked-off camera. Black-and-white vintage cartoon animation, quiet ambient sound only, no speech, no voices."},
  {"id": "V_b10b2", "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_b10b2", "prompt": "The nurse sweeps her open hand along the three shelves from top to bottom and nods to us, bobbing gently; the spotlight shimmers; the nine shoes stay still and keep their colours. Locked-off camera. Vintage cartoon animation, quiet ambient sound only, no speech, no voices."}]
json.dump(vv, open("gen/jobs_vid.json", "w"), indent=1)

# b7e: the kick-line clip (legs only) animated as headless bent bodies; replaced by Clara and two nurses dancing, full figures.
ke = {"id": "K_b7e", "kind": "image", "model": "nano-banana-2", "res": "1K", "refs": [CS, SHOE], "prompt": STYLE + "The hospital nurse station: " + C + " in the middle and two younger nurses in vintage caps on either side, arm in arm, dance a happy side-step together toward us, all three full figure from head to toe, all three wearing " + OURS + "; musical notes above them."}
json.dump(json.load(open("gen/jobs_kf.json")) + [ke], open("gen/jobs_kf.json", "w"), indent=1)
json.dump(json.load(open("gen/jobs_vid.json")) + [{"id": "V_b7e", "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_b7e",
  "prompt": "The three nurses dance a happy side-step in rhythm, arm in arm, stepping left and right and kicking lightly, smiling; musical notes bounce above them." + LK + VS.replace(" fixed camera,", "")}], open("gen/jobs_vid.json", "w"), indent=1)

# b8m: insert for "the running sneakers in your locker" (the locker clip is 8 s; the line plus the pause after "Step four!" is 9 s).
km = {"id": "K_b8m", "kind": "image", "model": "nano-banana-2", "res": "1K", "refs": ["gen/K_b8l.png"], "prompt": STYLE + SAME + "the heap of pointed, narrow running sneakers with thick foam soles lying on the locker-room floor in front of the open locker, a few more tumbling out of it; each sneaker tapers to a sharp narrow toe. No people in frame."}
json.dump(json.load(open("gen/jobs_kf.json")) + [km], open("gen/jobs_kf.json", "w"), indent=1)
json.dump(json.load(open("gen/jobs_vid.json")) + [{"id": "V_b8m", "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": "@K_b8m",
  "prompt": "More pointed running sneakers tumble out of the open locker one after another and land on the heap, which wobbles and settles." + LK + VS.replace(" fixed camera,", "")}], open("gen/jobs_vid.json", "w"), indent=1)
