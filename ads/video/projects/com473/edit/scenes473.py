"""COM473 v2 scene direction (Claude). 100 % Pixar, first-person story (Clara, 49, plus-size mom; daughter Mia, 10). Generic theme-park world: no castle, no mouse ears,
no recognisable characters. No scene shared with COM471/COM472. One 8 s clip per entry, two beats each. Subject in the upper two-thirds (subtitles at ~72 %)."""
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized characters drawn with warmth and dignity, soft subsurface shading, cinematic lighting with rim light, "
      "shallow depth of field. One continuous full-frame picture from top to bottom (no bands, no borders, no split). The key action sits in the upper two-thirds; the ground or floor simply continues naturally to the bottom edge. No text, no letters, no numbers, no logos, no watermarks, no castle, no famous characters. ")
MT = " Pixar-style 3D animation, keep characters, outfits and shoes exactly as in the first frame, smooth cinematic motion, no on-screen text, no subtitles, ambient sound only."
C = "Clara (from the character sheet: 49, plus-size curvy mom, auburn curls, coral headband and straw sun visor, coral floral t-shirt, denim capris)"
MIA = "her daughter Mia (from the character sheet: 10, brown braided pigtails, yellow sundress)"
TOM = "her husband Tom (from the character sheet: 50, tall, sandy hair, green polo, cargo shorts, baseball cap)"
DEN = "her sister Denise (from the character sheet: 52, plus-size, fair skin and freckles like Clara, short auburn-brown curly hair, bright yellow top, white capris, big confident laugh)"
PUFF = "puffy pastel-pink marshmallow sneakers with an extra-thick soft foam sole (no logo)"
OURS = ("the exact shoe from the product photo reference (ComfortWear Ortho: light-grey stretch-knit slip-on sneaker with pink dotted knit pattern and pink lining, bungee toggle laces, thick white curved sole with a wavy side profile), "
        "kept faithful in shape and colour, rendered in the same 3D style")
CS, CS2, SHOE = "../../pixar3/gen/cs473.png", "../gen2/cs473_cast.png", "../../../../brands/comfortwear/reference/shoe_grey_pink.png"
CLIPS = [
 ("h1a", [CS, CS2], "Wide sunny theme park: the entrance arch of a roller-coaster queue with bunting, a wooden bench beside it, families lining up; " + C + " walks slowly and stiffly toward the line in " + PUFF + ", holding hands with " + MIA + "; " + TOM + " a step ahead.",
  "The family walks toward the queue; Clara slows down, wincing with each step; Mia looks up at her; the coaster roars past in the background."),
 ("h1b", [CS], "Medium close shot by the bench: " + MIA + " holds her mother's hand in both of hers and looks up kindly, whispering; " + C + " bends slightly toward her with a smile that is freezing on her face. The bench is visible behind them.",
  "Mia speaks softly and points at the bench with a sweet, encouraging nod; Clara's smile wobbles and her eyes fill."),
 ("h2", [CS, CS2], "Early morning at a colourful theme-park entrance gate with turnstiles, flags and a crowd of excited families: " + C + ", " + MIA + " and " + TOM + " arrive in the middle of the crowd, Mia jumping with excitement, Clara beaming.",
  "The crowd moves toward the gates; Mia bounces and tugs her mother's hand; Clara laughs and points ahead."),
 ("h3", [CS], "Night, a family hotel room with two beds and a soft lamp: " + MIA + " asleep in the far bed; " + C + " sits on the edge of the near bed in pajamas in the upper part of the frame, crying quietly as she scrolls her phone.",
  "Clara swipes through photos, covers her mouth and a tear rolls down; Mia stirs in her sleep; slow push-in."),
 ("b2a", [CS, CS2], C + " sits alone on the wooden bench by the queue entrance holding everyone's bags and a red star balloon, forcing a brave smile and waving as " + MIA + " and " + TOM + " walk away into the queue, waving back.",
  "Mia and Tom wave and disappear into the line; Clara keeps waving, then her hand lowers and her smile fades."),
 ("b2b", [CS], "Flashback, kitchen table late at night under a warm lamp: " + C + " in a robe with a thick trip-planning binder, brochures of rides, a calculator and a glass jar of coins and bills; on the fridge behind her a child's crayon drawing of a family at a theme park.",
  "She writes in the binder, drops a few coins in the jar and smiles tiredly at the drawing on the fridge."),
 ("b3a", [CS], "Blazing midday sun over a wide theme-park walkway of dark asphalt with visible heat shimmer: " + C + " trudges through the crowd, wiping her forehead, shoulders heavy, in " + PUFF + ".",
  "Heat shimmer rises from the asphalt; Clara takes slow heavy steps and wipes her brow; families pass her quickly."),
 ("b3b", [CS], "One single continuous picture: extreme low-angle close-up at ground level on hot dark asphalt, a foot in " + PUFF + " pressing down mid-step so the thick soft sole is squashed flat and bulging at the sides, denim capri hem above, heat shimmer, blurred colourful park crowd far behind. The shoe sits in the upper half of the frame, asphalt continuing to the bottom edge.",
  "The puffy shoe takes two real steps; on each one the thick soft sole squashes completely flat against the asphalt and bulges out at the sides."),
 ("b3c", [], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside a puffy thick-foam sneaker on hot dark asphalt: the foam under the heel is crushed flat like a pancake, small cartoon flames flicker under the heel bone, which glows red. The foot large in the upper two-thirds, warm dark background.",
  "The foot presses down, the foam flattens fully and the little flames under the heel flare up; slow push-in."),
 ("b3d", [], "Stylized 3D top-view x-ray of ONE single foot inside a narrow pointed sneaker outline: the swollen toes are squeezed tightly together, red and throbbing, pressing against the narrow walls of the shoe. Clear and simple, the foot large in the upper two-thirds, warm dark background.",
  "The toes swell a little more and press harder against the narrow walls, pulsing red; they try to wiggle and cannot."),
 ("b4a", [CS], "Bathroom at home: " + C + " in a t-shirt and leggings stands looking down at a bathroom scale on the floor, then at her " + PUFF + " beside it, with a sad, tired face; soft morning light.",
  "She looks down at the scale, sighs, then looks over at her shoes and her shoulders drop."),
 ("b4b", [CS], "Bright shoe store with a wall of chunky cloud-foam running shoes: a cheerful salesman piles ever-thicker puffy sneakers into " + C + "'s arms; she squeezes the thickest sole with a hopeful face.",
  "The salesman adds one more extra-puffy shoe to the pile; Clara squeezes its marshmallow sole, which squishes deeply, and she nods hopefully."),
 ("b5a", [CS], "Hotel bathroom at night: " + C + " sits on the edge of the bathtub with both feet soaking in the water, phone in her hand, tired; " + PUFF + " flattened on the floor mat.",
  "She swirls her feet in the water, exhales, and starts scrolling the phone; her face slowly sinks."),
 ("b5b", [CS, CS2], "Close-up of a phone screen held in a hand: a camera-roll grid of nine vacation photos, all of " + MIA + " and " + TOM + " on rides and laughing; Clara is in none of them. The phone in the upper half of the frame.",
  "The thumb scrolls the grid upward: more photos of Mia and Tom, never Clara; the thumb stops."),
 ("b5c", [CS], "Memory: " + C + " alone on a park bench surrounded by backpacks and a red star balloon tied to the armrest, watching a roller coaster full of cheering people pass overhead in the background.",
  "The coaster swoops past with happy screams; Clara follows it with her eyes and gives a small wave nobody sees."),
 ("b6a", [CS, CS2], "Morning on a hotel balcony: " + C + " holds up her phone on a video call; on the phone screen " + DEN + " laughing warmly. Palm trees behind.",
  "Denise on the screen throws her head back laughing and wags a finger; Clara listens, surprised, then leans in."),
 ("b6b", [CS2, SHOE], DEN + " at a theme-park entrance on another day, standing confidently with one foot forward to show her shoe: " + OURS + ". Full body in the upper two-thirds, bright morning.",
  "Denise taps her foot, turns it to show the shoe from the side, then strides off energetically into the park."),
 ("b6c", [], "Simple side-by-side test on a workbench: two identical puffy thick-foam sneakers. On the left one stands a tiny lightweight toy runner figure and the foam stays thick; on the right one rests a heavy iron weight and the foam is crushed flat like a pancake. Clear, both shoes in the upper two-thirds.",
  "The tiny runner bounces lightly on the left shoe and the foam springs back; the heavy weight sinks into the right shoe and its foam flattens and stays flat."),
 ("b6d", [SHOE], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside " + OURS + " on dark asphalt: a firm teal arch-support layer holds its curved shape under the arch, the arch is lifted and calm blue, the heel is cushioned, no flames. The foot large in the upper two-thirds.",
  "Weight presses down and the teal arch support keeps its shape; a calm blue glow spreads through the arch; slow push-in."),
 ("b6e", [SHOE], "Stylized 3D top-view x-ray of ONE single foot inside the wide rounded front of " + OURS + ": the toes lie relaxed with space around each one, calm blue. Next to it in the same frame, a hand gently stretching the soft grey knit upper over the top of a slightly swollen foot.",
  "The toes spread and wiggle freely with room; the hand pulls the knit, which stretches softly and settles back."),
 ("b7a", [CS, SHOE], "Living room at home: " + C + " on the sofa with a tablet showing a clean product page with " + OURS + " (no text); " + MIA + " peeks over the back of the sofa.",
  "Clara taps the tablet decisively; Mia gives a thumbs-up; a little confetti burst pops from the screen."),
 ("b7b", [SHOE], "Friendly clinic: a male podiatrist in teal scrubs beside a foot skeleton model and a female doctor in a white coat both give a thumbs-up, the podiatrist holding up " + OURS + ".",
  "Both nod and give a thumbs-up; the podiatrist turns the shoe to show its sole."),
 ("b7c", [SHOE], "Wide joyful shot of a sunny park lawn filled to the horizon with smiling women of every size and age, each wearing " + OURS + " in assorted colours, waving up at the camera.",
  "The crowd waves and cheers; some lift a foot to show their shoes; the camera rises."),
 ("b8a", [CS, SHOE], "Suburban sidewalk in evening light: " + C + " in leggings and a t-shirt walks briskly wearing " + OURS + ", " + MIA + " riding a scooter beside her, both laughing.",
  "Clara walks with real, quick heel-to-toe steps, keeping up with Mia's scooter; they laugh."),
 ("b8b", [CS, CS2, SHOE], "Dawn at a colourful theme-park entrance with open iron gates, flags and a ferris wheel behind (no castle, no towers): " + C + " (teal polo, white capris, wearing " + OURS + ") leads the family through the gates at a jog, holding " + MIA + "'s hand; " + TOM + " hurrying behind. One continuous picture, pavement continuing to the bottom edge.",
  "The gates open and Clara jogs through first, pulling Mia along, both laughing; Tom runs to keep up."),
 ("b8c", [CS, CS2, SHOE], "Night in the theme park, colourful fireworks bursting over a carousel and ferris wheel: " + C + " (teal polo, wearing " + OURS + ") stands in the crowd with " + MIA + " on her hip pointing at the sky, " + TOM + " beside them; nobody is sitting.",
  "Fireworks burst and light their faces; Mia points and cheers; Clara bounces her gently, standing strong."),
 ("b9a", [CS], "Night in the hotel bed: " + MIA + " in pajamas cuddles next to " + C + ", both looking at the phone Clara holds; Mia points at the screen with a huge smile.",
  "Mia swipes the phone, gasps happily and points; Clara hugs her tighter, eyes shining with happy tears."),
 ("b9b", [CS, CS2], "Close-up of a phone screen held in a hand: a camera-roll grid of nine vacation photos and " + C + " is in every single one, laughing on rides with " + MIA + ", hugging " + TOM + ", posing by the carousel. The phone in the upper half of the frame.",
  "The thumb scrolls the grid: Clara smiling in every photo; a small heart animation pops on one."),
 ("b10a", [CS, SHOE], C + " (teal polo, white capris) stands in the theme park at golden hour facing the camera and speaking warmly to the viewer. In one raised hand she dangles ONE flattened pastel-pink marshmallow sneaker whose thick sole is crushed flat. On her feet she wears " + OURS + " (grey with pink, clearly visible). A carousel behind, no castle.",
  "She talks to the camera, shakes her head at the flattened sneaker and drops it in a bin, then pops her foot forward to show her grey shoe and smiles."),
 ("b10b", [CS, SHOE], "A theme-park main street decorated for the holidays with garlands, wreaths and warm string lights at dusk: " + C + " and " + MIA + " walk away from camera hand in hand, Clara wearing " + OURS + ", swinging their arms.",
  "They walk down the festive street with easy steps, swinging hands; lights twinkle; light snow-like confetti drifts."),
 ("b10c", [SHOE], "Hero product shot: an open gift box with a red ribbon on a park bench, inside it a pair of " + OURS + "; holiday garland, warm string lights and soft bokeh behind. The box in the upper half of the frame, clean space below.",
  "The ribbon slides open and the lid lifts; the shoes catch a warm sparkle; slow push-in."),
]
SHEET = ("Pixar-quality 3D animated feature film character model sheet, appealing stylized proportions, clean neutral light-gray studio background. No text, no labels, no logos. Two characters, each full-body front view, three-quarter view and one head close-up, same art style as the reference sheet: "
         "(1) Tom: 50-year-old dad, tall, sandy hair, green polo, cargo shorts, baseball cap, gentle smile; (2) Denise: Clara's older sister with a clear family resemblance to the woman on the reference sheet (same fair skin, freckles and auburn-brown curls, cut short), a 52-year-old plus-size woman drawn with warmth and dignity, bright yellow top, white capris, big confident laugh, wearing light-grey knit slip-on sneakers with thick white soles.")
