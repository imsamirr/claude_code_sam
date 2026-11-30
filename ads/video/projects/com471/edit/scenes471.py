"""COM471 v2 scene direction (Claude). 100 % Pixar, first-person story (Margaret, 61). One 8 s clip per entry, staged as two beats (A 0-3.8 s, B 4-7.8 s)
so each clip gives two shots. Every scene is unique to this ad. Subject sits in the upper two-thirds (subtitles live at ~72 % height).
kf = keyframe prompt (Nano Banana 2, 2K, with the character sheet / product photo as references); mo = motion prompt (Veo 3.1 Lite, 1080p)."""
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized characters, soft subsurface shading, cinematic lighting with rim light, "
      "shallow depth of field. One continuous full-frame picture from top to bottom (no bands, no borders, no split). The key action sits in the upper two-thirds; the ground or floor simply continues naturally to the bottom edge. No text, no letters, no logos, no watermarks. ")
MT = " Pixar-style 3D animation, keep characters, outfits and shoes exactly as in the first frame, smooth cinematic motion, no on-screen text, no subtitles, ambient sound only."
M = "Margaret (from the character sheet: 61, silver-streaked blonde bob, olive linen shirt, cream trousers, tan crossbody bag)"
D = "her husband David (from the character sheet: 63, silver hair, wire glasses, sky-blue polo, khaki shorts, camera around his neck)"
R = "Ruth (from the character sheet: 72, short white pixie hair, bright coral windbreaker, navy capri pants, small backpack, purple knit slip-on sneakers with thick white soles, sprightly and upright)"
HOKA = "a chunky maximal-cushion running shoe with an exaggerated extra-thick soft white foam midsole (pastel pink upper, no logo)"
ONC = "a running shoe whose sole is a row of hollow cloud-like pods with holes through them (light grey and white upper, no logo)"
OURS = ("the exact shoe from the product photo reference (ComfortWear Ortho: purple stretch-knit slip-on sneaker, bungee toggle laces, thick white curved sole with a wavy side profile), "
        "kept faithful in shape and colour, rendered in the same 3D style")
CS, CS2, SHOE = "../../pixar3/gen/cs471.png", "../gen2/cs471_ruth.png", "../../../../brands/comfortwear/reference/shoe_purple.png"
CLIPS = [
 # --- hooks
 ("h1a", [CS], "Wide shot in front of the Colosseum in Rome on a sunny morning, the Colosseum large and unmistakable behind. A tour group walks ahead; " + M + " limps several steps behind them in chunky pastel-pink cloud sneakers, one hand reaching toward " + D + ", who has stopped and turned back to her with a kind, worried face.",
  "She limps two slow steps and stops, wincing; David walks back toward her; tourists stream past; slow push-in."),
 ("h1b", [CS], "Medium two-shot in front of the Colosseum arches: " + D + " gently holds " + M + "'s shoulder and speaks kindly to her; her smile is fading, eyes glistening. The Colosseum fills the background.",
  "David speaks softly and gives a small apologetic smile; Margaret's face falls and she looks down at her feet, blinking back tears; slow push-in on her face."),
 ("h2", [CS], "Wide sunny European plaza with a fountain and pastel buildings: " + M + " and " + D + ", a couple in their sixties, walk happily toward camera pulling small suitcases, looking around in wonder; cobblestones under their feet.",
  "The couple walk toward camera smiling and pointing at the sights, suitcase wheels bumping over the cobblestones; gentle backward tracking camera."),
 ("h3", [CS], "Night, small Roman hotel room, warm lamp, window with a view of a lit church dome: " + M + " sits alone on the edge of the bed in the upper part of the frame, shoulders slumped, crying quietly while looking at her phone; her pink sneakers kicked off on the floor.",
  "She wipes a tear, scrolls her phone with her thumb and her shoulders shake once; curtains move gently; slow push-in."),
 # --- beat 2: why it hurt
 ("b2a", [CS], "In front of the Colosseum: " + M + " stands alone in the foreground, seen from behind and slightly to the side, watching " + D + " and the tour group walk away toward the arches; she holds her crossbody strap, small and left behind.",
  "David turns once and waves, then walks on with the group; Margaret lifts a hand halfway and lowers it, then looks down; slow pull-back."),
 ("b2b", [CS], "Flashback, warm cozy kitchen at home: " + M + " drops coins into a big glass jar full of coins and bills with a little Italian-flag ribbon tied around it; an open travel brochure with a picture of Rome and a small red toy Vespa sit beside it; " + D + " smiles next to her.",
  "She drops in a few coins, pats the jar proudly, then she and David lean over the brochure together and she points at the picture, dreaming; warm light."),
 # --- beat 3: what she packed
 ("b3a", [CS], "Home bedroom: on the bed in the upper part of the frame sits an open suitcase and, side by side in the foreground, two new sneakers: " + HOKA + " and " + ONC + ". " + M + " stands behind them with her hands on her hips, proud.",
  "She picks up the thick-foam shoe and squeezes its soft sole happily, then holds up the pod-soled shoe beside it and nods, and places both into the suitcase."),
 # --- beat 4: cobblestones
 ("b4a", [CS], "Extreme low-angle close-up at street level on big, uneven, rounded Roman cobblestones: a foot in " + ONC + " stepping down, cream trouser leg above; ochre buildings blurred behind. The shoe is in the upper half of the frame.",
  "The shoe takes two real walking steps, heel then toe; on each step the hollow cloud pods squash completely flat against the stones and the ankle wobbles."),
 ("b4b", [], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside a thick-foam sneaker standing on a rounded cobblestone: the soft foam under the heel is crushed paper-thin and flat, the stone presses up into it, the heel bone glows red with small shock lines shooting upward, and the arch of the same foot sags and glows orange. Dark street background, the foot large in the upper two-thirds.",
  "The foot presses down in a step: the foam flattens further, a red shockwave pulses from the stone up into the heel bone, and the sagging arch throbs orange; slow push-in."),
 ("b4c", [CS], M + " sits on the rim of a Roman fountain at noon, shoes off beside her, holding one bare foot; cartoon orange flames flicker from both of her heels like little fires. Her face shows pain. Cobblestones and the pink flattened sneakers below.",
  "The little flames on her heels flicker and flare; she blows on her heel and fans it with her hand, wincing; the flattened sneakers lie beside her."),
 # --- beat 5: low point
 ("b5a", [CS], "Night, Roman hotel room, wide: " + M + " sits on the bed in a robe with both feet in a silver ice bucket on the floor, phone in her hand, lamp glow; a lit church dome through the window.",
  "She shifts her feet in the ice and winces, then looks back at her phone and her face slowly sinks."),
 ("b5b", [CS], "Over-the-shoulder close-up of a phone held in " + M + "'s hand in a dim hotel room: on the screen a photo of " + D + " smiling alone in front of the Trevi Fountain. The phone is in the upper half of the frame.",
  "Her thumb swipes to another photo of David alone at the fountain, then another; a teardrop lands on the screen."),
 # --- beat 6: Ruth
 ("b6a", [CS, CS2], "Sunny hotel breakfast terrace overlooking Roman rooftops: " + R + " strides energetically past the tables with a coffee, while " + M + " sits at a table with her sore feet up on a chair, looking at Ruth in amazement.",
  "Ruth walks briskly past with a spring in her step; Margaret watches, then leans forward and asks her a question, pointing at Ruth's feet."),
 ("b6b", [CS, CS2], "Terrace: " + R + " bends and points down at " + M + "'s flattened pink cloud sneakers on the floor (their soles visibly squashed flat), shaking her head with a knowing smile; Margaret looks down at them.",
  "Ruth points at the squashed sneakers and wags a finger; Margaret lifts one flattened shoe and its sole flops, limp."),
 ("b6c", [CS2, SHOE], "Close-up on the terrace floor: " + R + " lifts her foot to show her shoe, " + OURS + ", turned in three-quarter view, large in the upper half of the frame; her coral jacket and navy capri in soft focus.",
  "Ruth turns her foot left and right to show the shoe, then plants it firmly on the stone floor and rocks from heel to toe."),
 ("b6d", [SHOE], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside " + OURS + " standing on a rounded cobblestone: a firm teal arch-support layer under the arch keeps its curved shape, the arch of the foot is lifted and calm blue, the heel is cushioned and there are no shock lines. Dark street background, the foot large in the upper two-thirds.",
  "The foot presses down in a step and the teal arch support holds its shape without flattening; a soft blue ripple spreads and fades; the heel stays calm; slow push-in."),
 ("b6e", [SHOE], "Macro close-up of the front of " + OURS + " on a foot: the purple stretch-knit upper is slightly see-through like an x-ray so the toes are visible inside with plenty of room, and a small bunion bump at the big-toe joint sits under soft stretched knit with a gentle glow, no pressure.",
  "The toes wiggle freely inside the roomy front; a finger presses the knit over the bunion and the fabric stretches softly and springs back."),
 # --- beat 7: ordering
 ("b7a", [CS, SHOE], "Home living room: " + M + " sits on the sofa with a laptop on her knees in the upper half of the frame; on the laptop screen a clean product page showing " + OURS + " (no text). A suitcase still by the door.",
  "She scrolls, smiles and clicks decisively; a small confetti burst pops from the screen."),
 ("b7b", [SHOE], "Bright friendly clinic: a female doctor in a white coat and a male podiatrist in teal scrubs stand side by side, the doctor holding up " + OURS + " and both giving a warm thumbs-up; a foot skeleton model on the desk.",
  "The doctor slowly turns the shoe to show its side profile while the podiatrist keeps his thumb up and smiles; quiet clinic room tone."),
 ("b7c", [SHOE], "Wide joyful aerial shot of a huge crowd of smiling women of different ages filling a sunny town square to the horizon, every one of them wearing " + OURS + " in assorted colours, waving up at the camera.",
  "The crowd waves and cheers, some lift a foot to show their shoes; the camera rises to reveal the crowd stretching far away."),
 # --- beat 8: trial
 ("b8a", [CS, SHOE], "Leafy suburban street in morning light: " + M + " in a light jacket power-walks toward camera with a big smile, wearing " + OURS + "; full body visible in the upper two-thirds.",
  "She walks briskly with real heel-to-toe steps, arms swinging, breathing easily; then the camera lowers to her feet stepping firmly."),
 ("b8b", [CS, SHOE], "Florence at golden hour: the red dome of the cathedral above the rooftops; " + M + " (now in a navy-and-white striped top) and " + D + " walk hand in hand up a cobblestone street; she wears " + OURS + " and leads half a step ahead.",
  "They climb the cobbled street together, Margaret a step ahead and smiling back at David; pigeons scatter."),
 ("b8c", [SHOE], "Low-angle close-up at street level on uneven cobblestones in warm light: a foot in " + OURS + " stepping, cream trouser leg above; the shoe in the upper half of the frame.",
  "The shoe takes three real walking steps, heel strike then toe-off, planted and stable on the uneven stones; the sole keeps its shape."),
 # --- beat 9: payoff
 ("b9a", [CS, SHOE], "Florence street by a small café: " + D + " is bent over with a hand on his knee, out of breath, pointing at the café tables; " + M + " (striped top, wearing " + OURS + ") stands tall beside him laughing, hands on her hips.",
  "David puffs and points pleadingly at the café; Margaret laughs, pats his back and tugs him along by the hand."),
 ("b9b", [CS], "A phone held up at arm's length taking a selfie: on its screen " + M + " and " + D + " cheek to cheek, both beaming, an old stone bridge over a river behind them at sunset. The phone is in the upper half of the frame.",
  "They squeeze together and grin, the phone flashes; the picture slides aside to show more photos, Margaret smiling next to David in every one."),
 # --- beat 10: lesson + offer
 ("b10a", [CS, SHOE], M + " (navy-and-white striped top) stands in a sunny piazza facing the camera, speaking warmly to the viewer. In her raised hand she dangles ONE old pastel-PINK chunky cloud sneaker with a squashed, flattened sole (the pink shoe from her first trip, not purple). On her feet she wears " + OURS + ". A metal bin stands beside her.",
  "She talks to the camera, shakes her head at the old pink sneaker and drops the pink sneaker into the bin, then lifts one foot to show the purple shoe she is wearing and smiles."),
 ("b10b", [CS, SHOE], "A festive European shopping street decorated with holiday garlands, warm string lights and wreaths: " + M + " in a winter coat and scarf walks toward camera carrying gift bags with ribbons, wearing " + OURS + ", glowing with joy.",
  "She strolls toward camera with real, easy steps, looking at the lights; snowflakes drift."),
 ("b10c", [SHOE], "Hero product shot: an open gift box with a red ribbon on a wooden table, inside it a pair of " + OURS + "; pine branches, warm string lights and soft bokeh around. No people, no faces, product only. The box sits in the upper half of the frame, the wooden table continuing below.",
  "The ribbon falls open and the lid lifts; the shoes catch a warm sparkle of light; slow push-in."),
]
