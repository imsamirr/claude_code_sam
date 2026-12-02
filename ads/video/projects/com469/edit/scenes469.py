"""COM469 "I lived in France for 2 years" scene direction (Claude). The reference (Atria m1166990789313159) is a Pixar-style narrated story,
so this ad is 100 % Pixar-style 3D: no live footage. First-person story (Anne, 62, American) in ONE world: a small French town.
Types: v = acting scene with faces, Veo 3.1 Lite 8 s staged as two beats (A 0-3.8 s, B 4-7.8 s) so one clip gives two shots;
       w = no-face shot (feet, hands, cutaways), Wan 2.6 Flash 5 s; s = inanimate still (product, diagram) with an engine push-in.
Our shoe is never on screen before Sylvie shows it (P4): until then Sylvie is framed from the knees up.
Every named pain is shown on that body part (heel, arch, toes). Every scene is unique; hooks share clips only across hook versions."""
import json
ST = ("Pixar-quality 3D animated feature film still, vertical 9:16, appealing stylized characters, soft subsurface shading, warm cinematic lighting with rim light, "
      "shallow depth of field. One continuous full-frame picture from top to bottom (no bands, no borders, no split). The key action sits in the upper two-thirds; the ground or floor simply continues naturally to the bottom edge. No text, no letters, no numbers, no logos, no watermarks. ")
MT = " Pixar-style 3D animation, keep characters, outfits and shoes exactly as in the first frame, smooth natural motion, no on-screen text, no subtitles, quiet ambient sound only, no speech, no voices."
A = "Anne (from the character sheet: 62-year-old American woman, soft silver-grey chin-length bob, round tortoiseshell glasses, navy cardigan over a cream blouse, beige ankle trousers, tan crossbody bag)"
SY = "Sylvie (from the character sheet: slim, upright 68-year-old French woman, white hair in a neat low chignon, red-and-white striped Breton top, small red neck scarf, navy wide trousers, wicker market basket)"
KNEES = " Sylvie is framed from the knees up: her feet and shoes are NOT in the picture."
EM = "her daughter Emily (from the family sheet: 35, auburn ponytail, forest-green sweater, jeans)"
CA = "her sister Carol (from the family sheet: 60, short curly blonde hair, lilac cardigan, pearl necklace)"
BEN = "her grandson Ben (from the family sheet: 6, messy brown hair, striped t-shirt, paper party hat)"
FOAM = "chunky maximal-cushion running sneakers with an exaggerated extra-thick soft white foam sole (light grey and peach upper, no logo)"
OURS = ("the exact shoe from the product photo reference (ComfortWear Ortho: navy-blue stretch-knit slip-on sneaker with a pattern of small bright-blue squares on the side, black bungee toggle laces, "
        "thick white curved sole with a black tread), kept faithful in shape and colour, rendered in the same 3D style")
TOWN = "a small French town of pale limestone houses with pastel-blue wooden shutters, grey slate roofs, a church steeple and cobblestone streets"
CS, CS2, CS3, SHOE = "cs469_anne.png", "cs469_sylvie.png", "cs469_family.png", "../../../../brands/comfortwear/reference/shoe_navy_blue.png"

SHEETS = [
 ("cs469_anne", [], "Pixar-quality 3D animated feature film character model sheet, appealing stylized proportions, soft subsurface skin shading, expressive eyes, clean neutral light-gray studio background, soft 3-point lighting. No text, no labels, no logos, no watermarks. "
  "Character: Anne, a warm, relatable 62-year-old American woman, medium build, soft silver-grey chin-length bob, round tortoiseshell glasses, hazel eyes, laugh lines, rosy cheeks. Outfit: navy cardigan over a cream blouse, beige ankle trousers, tan leather crossbody bag, "
  + FOAM + ". Layout: full-body front view, three-quarter view, side view, and a row of four head close-ups: warm smile, wincing in pain, wry raised eyebrow, delighted laugh."),
 ("cs469_sylvie", [CS, SHOE], "Pixar-quality 3D animated feature film character model sheet, appealing stylized proportions, soft subsurface skin shading, clean neutral light-gray studio background. No text, no labels, no logos. Same art style as the reference sheet. "
  "Character: Sylvie, a slim, upright, elegant 68-year-old French woman, white hair in a neat low chignon, bright grey-blue eyes, laugh lines, red-and-white striped Breton top, small red neck scarf, navy wide trousers, wicker market basket on her arm, wearing " + OURS
  + ". Layout: full-body front view, three-quarter view, side view walking briskly, and three head close-ups: knowing smile, head-back laugh, kind concern."),
 ("cs469_family", [CS], "Pixar-quality 3D animated feature film character model sheet, appealing stylized proportions, soft subsurface skin shading, clean neutral light-gray studio background. No text, no labels, no logos. Same art style as the reference sheet. "
  "Three characters standing side by side, full-body front views, each with one head close-up above: Emily, a 35-year-old American woman with an auburn ponytail, forest-green sweater and jeans, astonished happy expression; "
  "Carol, a 60-year-old American woman with short curly blonde hair, lilac cardigan, pearl necklace, curious smile; Ben, a 6-year-old boy with messy brown hair, striped t-shirt and a paper party hat, big grin."),
]

CLIPS = [
 # ---------------- hooks
 ("h1a", "v", [CS], "High view from the small iron balcony of a stone house over " + TOWN + ", rolling green fields beyond, morning sun. " + A + " stands at the balcony rail in the upper half of the frame holding a coffee cup, red geraniums in pots, a cobbled lane with tiny market awnings far below.",
  "First she sips her coffee and looks out over the rooftops, breathing in happily. Then she turns her head toward the camera with a warm, knowing smile. Slow push-in."),
 ("h1c", "w", [CS, SHOE], "Bright airport arrivals hall seen from behind: " + A + " walks away from the camera toward glass sliding doors pulling a small suitcase, seen from the back, full body; she wears " + OURS + ". Other travellers blurred.",
  "She walks briskly away from the camera with easy, even steps, the suitcase rolling beside her; the glass doors slide open."),
 ("h1b", "v", [CS, CS3, SHOE], "Entry hall of a cosy American family home, front door open behind, a suitcase on the floor, a few balloons. " + A + " has just come in and wears " + OURS + ". " + EM.capitalize() + " stands in front of her holding both her hands, looking down at Anne's feet in astonishment.",
  "First Emily hugs her mother, steps back and looks down at her mother's feet, pointing at them with a wide-eyed, amazed face. Then Anne laughs, shakes her head 'no' and lifts one foot a little to show her shoe."),
 ("h2a", "v", [CS], "A steep cobblestone lane in " + TOWN + " on a sunny day. " + A + " walks up the lane toward the camera pulling a suitcase, looking around delighted; she wears " + FOAM + ". The big rounded cobblestones fill the lower part of the frame.",
  "First she walks toward the camera pulling the suitcase, smiling up at the houses. Then the camera tilts down to her feet: the chunky foam sneakers wobble on the rounded cobblestones, the soft soles squash and her ankles roll a little with each step."),
 ("h2c", "w", [CS], "Close-up on the stone steps of a village fountain in a French town: a woman's lower legs in beige ankle trousers, one of her " + FOAM + " pulled off and lying on the cobblestones; her hands hold her bare foot and rub the heel, and the heel glows an angry red. Her face is out of frame.",
  "Her thumbs rub the sore heel; the red glow on the heel pulses like a throb; the foot flinches."),
 ("h3a", "v", [CS], "A bright American bedroom: an open suitcase on the bed with a striped shirt, a small Eiffel Tower souvenir and a beret beside it. " + A + " stands at the bed in the upper half of the frame holding one of two pairs of " + FOAM + "; the second pair, a classic mesh running shoe with a thick heel (blue and white, no logo), sits on the bed.",
  "First she folds the striped shirt into the suitcase next to the little Eiffel Tower, excited. Then she picks up the chunky sneaker, squeezes its squishy sole with her thumb, nods happily and packs both pairs of sneakers into the suitcase."),
 # ---------------- P1
 ("p1a", "v", [CS], "The little main square of " + TOWN + ", plane trees and a fountain. " + A + " arrives pulling a suitcase toward a narrow stone house with a pastel-blue door, a laptop bag on her shoulder, a key in her hand; she wears " + FOAM + ".",
  "First she crosses the square with her suitcase, looking up at the house with a happy sigh. Then she unlocks the pastel-blue door, pushes it open and steps inside with her laptop bag."),
 ("p1b", "v", [CS], "Morning on the square of " + TOWN + ": " + A + " stands by the fountain holding a paper bag with a baguette, watching people go by; elderly local women with baskets pass in soft focus. She wears " + FOAM + ".",
  "First she watches the women walking past, her head turning to follow them, curious. Then her smile fades; she looks down at her own chunky sneakers and her shoulders drop."),
 ("p1c", "v", [], "A lively morning street market in " + TOWN + ": striped awnings, crates of vegetables and oranges, flowers. Three French women in their late sixties and seventies with wicker baskets stride briskly along the stalls with upright posture, chatting; they wear plain leather flat shoes.",
  "First the three older women stride briskly past the stalls, light on their feet. Then one of them lifts a heavy crate of oranges with ease and laughs with the vendor."),
 ("p1d", "v", [], "A very steep cobblestone lane with stone steps in " + TOWN + ": a white-haired French grandmother of about 75 in a floral dress and a grey cardigan, a grocery bag in each hand, marches steadily uphill with a straight back; she wears plain brown leather flats. Further down the lane a young male tourist with a backpack is bent over, out of breath.",
  "First the grandmother climbs the steep lane with steady, strong steps, bags swinging. Then she passes the panting young tourist with a cheerful nod and keeps climbing while he stares after her."),
 ("p1e", "v", [CS2], "Medium shot from the waist up, halfway up a steep cobblestone hill street in " + TOWN + ", houses with pastel-blue shutters on both sides rising behind her: " + SY + " is turned toward the camera with a bright, friendly smile, one hand raised in a wave. The bottom edge of the picture is at her waist: her legs, feet and shoes are NOT in the picture.",
  "First she waves at the camera and smiles warmly. Then she turns and strides briskly up the steep street, basket on her arm, light and quick; the camera follows her from the waist up."),
 ("p1f", "v", [CS], "A long outdoor stone staircase between old houses in " + TOWN + " with a black iron handrail. " + A + " comes down it sideways, gripping the handrail with both hands, wincing; she wears " + FOAM + ". A church clock tower rises behind.",
  "First she lowers herself one step at a time, clutching the rail with both hands and wincing at each step. Then she reaches the bottom and limps slowly away, one hand on the stone wall."),
 ("p1g", "w", [], "Close-up on a village bench: a woman's bare foot rests on her knee, the sole toward the camera, her two hands cradling it; the heel and the arch of the foot glow dark purple-red like bruises. A chunky foam sneaker lies on the bench beside her. Her face is out of frame; beige trousers.",
  "The purple-red glow on the heel and the arch pulses slowly like a throbbing bruise; her thumb presses the arch gently and the foot flinches."),
 ("p1e1", "v", [CS2], None, "She stands in place facing the camera the whole time, waving and smiling warmly, then gives a small friendly nod and keeps smiling. She does not turn away and does not walk."),   # Sylvie's introduction: same keyframe as p1e (K_p1e), she must face us for her own line
 # ---------------- P2
 ("p2b2", "s", [SHOE], "Stylized Pixar-style 3D animated film look (not a photograph). Close-up in the entry hall of an old French house, the front door open to very bright warm sunlight behind: a long, otherwise completely EMPTY wooden shoe rack with exactly ONE single pair of low slip-on knit sneakers with thick curved soles standing on it (the shape of the shoe in the product photo reference), seen ONLY as a pure dark backlit silhouette against the bright doorway: no colours, no pattern and no logo visible on the shoes. A wicker basket hangs on a hook above. No people. No other shoes anywhere in the picture.", None),
 ("p4l2", "w", [SHOE], None, "The shoe takes three slow, steady walking steps across the wet cobblestones, heel then toe, without slipping; the shoe keeps its navy knit with bright-blue squares and its thick white sole the whole time; small splashes of rain."),   # second take of p4l on the same keyframe (the first lost the white sole)
 ("p2a", "v", [CS], "A wooden bench under a plane tree on the square of " + TOWN + ": " + A + " sits with her chin on her hand, watching two elderly local couples stroll past in the background. She wears " + FOAM + ".",
  "First she watches them walk by and gives a small resigned shrug to herself. Then she turns to the camera with a wry raised eyebrow and an open palm, as if saying 'right?'."),
 ("p2b", "v", [CS2], "The tidy entry hall of an old French house, the front door open to bright sunlight: a long wooden shoe rack stands completely empty except for ONE single pair of sneakers, seen only as a dark backlit silhouette against the bright doorway. " + SY + " stands beside the door tying her red scarf." + KNEES,
  "First Sylvie ties her scarf and picks up her wicker basket from a hook, humming. Then the camera pushes in on the single pair of shoes on the empty rack, still a dark silhouette against the light, as her hand reaches down toward them."),
 ("p2c", "s", [CS], "A small rented bedroom in a French house: " + A + " sits on the edge of the bed with her head in her hand, and the wooden floor in front of her is covered with a messy pile: five pairs of chunky foam running sneakers, open shoe boxes, loose insoles, a stretch band, an ice pack and long crumpled receipts.", None),
 ("p2d", "w", [], "Close-up of a woman's hands holding a brand-new chunky maximal-cushion running sneaker (light grey and peach, no logo) over a bed: her thumb presses deep into the extra-thick, plump white foam sole, which looks soft as a marshmallow.",
  "The thumb presses into the plump foam sole and the foam springs back softly, twice; the hands turn the shoe a little."),
 ("p2e", "w", [], "Close-up at ground level on cobblestones: a worn-out chunky running sneaker (light grey and peach, no logo) whose thick white foam sole is now crushed flat, creased and wrinkled like a pancake; a woman's hand presses the heel of the sole with a thumb.",
  "The thumb presses the flattened foam and it stays squashed and wrinkled with no bounce; the hand lets go and the sole stays flat."),
 ("p2f", "v", [CS], "A podiatrist's office with a foot skeleton model on the desk: a male podiatrist in a white coat hands " + A + " a pair of hard, glossy, translucent-blue rigid plastic orthotic insoles; a card payment terminal sits on the desk between them. Anne looks doubtful.",
  "First the podiatrist hands her the rigid blue insoles and she reluctantly taps her card on the payment terminal. Then she knocks on one hard plastic insole with her knuckle, it does not bend, and she grimaces."),
 ("p2g", "w", [], "A physical therapy room seen from behind and low: a woman in beige trousers and grey socks does calf raises on a blue foam balance pad, holding a wooden rail with one hand; coloured stretch bands hang on the wall; a therapist's hands in teal sleeves steady her ankle. No faces in the picture.",
  "She rises slowly onto her toes and lowers again, twice, her calves trembling a little; the therapist's hands steady her ankle."),
 ("p2h", "w", [], "Early morning in a bedroom, low angle at floor level: two bare feet hang down from the edge of a bed just above a hardwood floor, toes curled, hesitating; the heels glow a faint red. Soft dawn light, a rumpled blanket above.",
  "The feet hover and hesitate, toes curling; then they touch the hardwood floor very gingerly, flinch, and the red glow in the heels flares."),
 # ---------------- P3
 ("p3a", "v", [CS, CS2], "A café terrace on the square of " + TOWN + ": " + A + " and " + SY + " sit across a small round marble table with two coffees, a long white tablecloth hides the table legs and everything under the table. Afternoon sun, wicker chairs, the fountain behind.",
  "First the two friends chat over coffee and Sylvie stirs her cup, smiling. Then Anne puts her cup down, leans in toward Sylvie and opens both hands as she asks her a question."),
 ("p3b", "v", [CS, CS2], "Café terrace in " + TOWN + ", over-the-shoulder shot from behind Sylvie's white chignon and striped shoulder: " + A + " sits across the small table facing us, mid-question, baffled.",
  "First Anne sweeps her hand toward the hard cobblestones all around them, shaking her head in disbelief. Then she counts on her fingers, one, two, three, and drops her hands and shoulders with a sigh."),
 ("p3c", "w", [], "Under a café table on cobblestones, low angle: a woman's feet in " + FOAM + " and beige trousers; she has slipped one heel out of its shoe and the bare heel glows red. A white tablecloth hangs down behind and hides everything else. No other feet in the picture.",
  "She slips her heel out of the chunky shoe and rubs it against her other ankle; the red glow on the heel pulses."),
 ("p3d", "v", [CS2], "Close-up of " + SY + " at the café table in " + TOWN + ", coffee cup in front of her, the square in soft focus behind; she is framed from the chest up, laughing warmly.",
  "First she throws her head back and laughs warmly, then leans forward on her elbows. Then she wags one finger kindly and raps her knuckles twice on the solid marble tabletop."),
 ("p3e", "v", [CS], "Flashback, a bright American shoe store with walls of sneakers: " + A + " stands on the carpet trying on brand-new " + FOAM + ", an open shoe box and tissue paper beside her, a young salesman kneeling nearby.",
  "First she bounces gently on the squishy soles with a delighted face and gives the salesman a thumbs-up. Then she hugs the shoe box to her chest and closes her eyes with a blissful sigh."),
 ("p3f", "v", [CS, CS2], "Café terrace in " + TOWN + ": a small round table covered by a long white tablecloth that reaches all the way down to the cobblestones. On the left " + A + " sits full body in a wicker chair, her feet in " + FOAM + " clearly visible on the cobblestones. On the right, behind the table, " + SY + " leans over the table and points down at Anne's chunky sneakers with a knowing smile; only Sylvie's upper body is visible above the table, her legs, feet and shoes are completely hidden behind the long tablecloth.",
  "First Sylvie points down at Anne's chunky sneakers and shakes her head with a knowing smile. Then she sits up, lays her hand on Anne's hand and speaks reassuringly; Anne's eyes widen and she breaks into a relieved smile."),
 # ---------------- P4 mechanism + reveal
 ("p4a", "w", [], "Side view on a stone windowsill: one chunky maximal-cushion running sneaker (light grey and peach, no logo) with an exaggerated extra-thick, jelly-soft white foam sole; a woman's finger pokes the side of the foam.",
  "The finger pokes the thick foam and the whole sole wobbles like jelly, twice."),
 ("p4b", "s", [], "Top-down diagram-like shot on a wooden café table: a bare foot outline with naturally spread toes drawn in chalk, and lying on top of it a sneaker with a narrow, pointed front (grey, no logo) that is clearly narrower than the toes of the outline; the toes of the chalk foot stick out on both sides of the narrow shoe front. No people, no hands, no faces: only the table top, the chalk drawing and the shoe.", None),
 ("p4c", "w", [], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside a thick-foam sneaker walking on rounded cobblestones: the thick soft foam under the foot is drawn in pale yellow and is being crushed thinner. Soft blurred village street behind, the foot large in the upper two-thirds.",
  "The foot takes slow steps in place and with every step the pale-yellow foam under it is squashed thinner and thinner until it is paper-thin and flat."),
 ("p4d", "w", [], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside a sneaker whose foam sole is crushed completely flat, standing on a cobblestone: the arch of the foot sags down and glows orange, and the heel bone glows red with small shock lines shooting upward from the stone. Dark blurred street behind, the foot large in the upper two-thirds.",
  "First the arch of the foot sags lower and throbs orange. Then the heel comes down hard on the stone and a red shockwave shoots up into the heel bone."),
 ("p4e", "s", [], "Top-down x-ray style view of ONE single foot inside a narrow pointed sneaker (grey, slightly transparent): the five toes are crammed tightly together into the pointed front, overlapping, and the big-toe joint glows red where it presses against the side of the shoe. Plain warm background.", None),
 ("p4f", "v", [CS, CS2, SHOE], "Café terrace in " + TOWN + ": " + SY + " holds her phone up toward " + A + " across the small table; the phone screen, large and clear in the upper half of the frame, shows a clean photo of " + OURS + " on a white background (no text). Anne leans in to look.",
  "First Sylvie pulls the phone from her basket and holds it up, tapping the screen proudly. Then Anne leans closer, adjusts her glasses and studies the shoe on the screen, intrigued."),
 ("p4g", "s", [SHOE], "Hero product shot: a pair of " + OURS + " standing on a small round marble café table in warm afternoon sun, one shoe in side profile and one in three-quarter view, two coffee cups pushed aside, a blurred French village square behind. No people. The shoes sit in the upper half of the frame.", None),
 ("p4h", "w", [SHOE], "Close-up of an older woman's hands over a café table holding " + OURS + " in one hand and, in the other, its removable insole: a thick contoured insole with a clearly raised, sculpted arch. Her thumb presses on the raised arch.",
  "The thumb presses hard on the raised arch of the insole and the arch keeps its shape and pushes back; the hand turns the insole to show its contoured side profile."),
 ("p4i", "s", [SHOE], "Stylized 3D side-view cutaway of ONE single foot (one foot only, seen from the side, toes pointing right) inside " + OURS + " standing on a rounded cobblestone: a firm teal arch-support layer under the arch keeps its curved shape, the arch of the foot is lifted and glows calm blue, the heel is cushioned and there are no shock lines. Soft blurred village street behind, the foot large in the upper two-thirds.", None),
 ("p4j", "w", [SHOE], "Top-down close-up of a foot wearing " + OURS + " on a cobblestone: the navy stretch-knit front is slightly see-through like an x-ray so all five toes are visible inside, spread wide apart with room on both sides.",
  "The toes inside the roomy front spread apart and wiggle freely; then a finger presses the knit at the side of the big toe and the soft fabric stretches and springs back."),
 ("p4l", "w", [SHOE], "Rainy evening in a French town, low angle at street level: wet, shiny cobblestones reflecting warm lamp light; a foot in " + OURS + " steps down firmly, beige trouser leg above, raindrops splashing. The shoe is in the upper half of the frame.",
  "The shoe takes three steady walking steps across the wet cobblestones, heel then toe, without slipping; small splashes of rain."),
 # ---------------- P5 trial over time
 ("p5a", "w", [CS, SHOE], "Night, a dim cosy bedroom lit by a lamp, over-the-shoulder close-up from behind Anne (her silver-grey chin-length bob is visible at the edge of the frame, her face is not) of a phone held in her hands (navy cardigan sleeves): the screen shows a clean product page with a photo of " + OURS + " (no text). The phone is in the upper half of the frame.",
  "Her thumb taps a button under the shoe on the screen and a small burst of confetti pops on the screen."),
 ("p5b", "w", [SHOE], "Morning at the pastel-blue front door of a stone house in a French town, low angle on the doormat: a woman's feet in beige trousers slipping into a pair of " + OURS + "; cobblestones beyond the doorstep.",
  "One foot slides easily into the shoe, then the other; she steps out of the door onto the cobblestones and walks off."),
 ("p5c", "v", [CS, SHOE], "The same long outdoor stone staircase with a black iron handrail in " + TOWN + ", church clock tower behind: " + A + " walks down the middle of the steps without touching the rail, a baguette under one arm and a basket in her other hand, smiling; she wears " + OURS + ".",
  "First she trots down the stone steps lightly without holding the rail. Then she reaches the bottom and strides away across the cobblestones with a spring in her step, swinging her basket."),
 ("p5d", "w", [CS, SHOE], "Late afternoon golden light at the street market in a French town, seen from behind: " + A + " strolls away from the camera along the stalls with a full basket, seen from the back, full body; she wears " + OURS + ". Striped awnings, crates of fruit.",
  "She strolls along the market stalls with easy, light steps, seen from behind, and stops to pick up a peach."),
 ("p5e", "v", [CS, CS2, SHOE], "A sunny cobblestone lane in " + TOWN + " at midday: " + SY + " has just caught up with " + A + " and holds her arm; both women are full body in the frame and both wear " + OURS + ". Sylvie looks at how Anne walks, delighted.",
  "First Sylvie hurries up behind Anne and catches her arm, and they walk side by side. Then Sylvie steps back, points at Anne's walk with a delighted, surprised face, and Anne does a little happy twirl."),
 # ---------------- P6 homecoming
 ("p6a", "v", [CS, CS3, SHOE], "A New England house with a porch on a leafy Boston street, balloons tied to the porch rail. " + A + " walks up the garden path toward the porch pulling a suitcase and carrying a wrapped gift, seen from the side; she wears " + OURS + ". " + BEN.capitalize() + " stands in the open front door.",
  "First Anne walks up the garden path with her suitcase and the wrapped gift. Then Ben runs out of the door and across the porch and hugs her around the waist; she laughs."),
 ("p6b", "v", [CS, CS3, SHOE], "A living room decorated for a child's birthday, streamers and a cake on the table in the background. " + EM.capitalize() + " grabs the hand of " + A + " with both of hers and stares at her, astonished; Anne wears " + OURS + ". Both full body, the two women in the upper two-thirds.",
  "First Emily grabs her mother's hand and looks her up and down, wide-eyed. Then Emily points down at her mother's feet with an open mouth, and Anne laughs and shakes her head."),
 ("p6c", "v", [CS, CS3, SHOE], "A family kitchen during a party, a tray of cupcakes on the counter, the fridge covered with children's drawings. " + CA.capitalize() + " has pulled " + A + " aside by the elbow and leans in close, whispering behind her hand; Anne stands holding a plate, wearing " + OURS + ".",
  "First the woman in the lilac cardigan leans close to the woman in the navy cardigan, nods and raises her eyebrows. Then she points down at the other woman's feet, and the woman in the navy cardigan rocks up onto her toes and smiles. Calm, gentle scene."),
 ("p6d", "v", [CS, SHOE], "A hallway closet in an American home with the door open: the closet is stuffed with chunky foam running sneakers and shoe boxes with price tags hanging from them. " + A + " stands in front of it with a cardboard box at her feet, wearing " + OURS + ".",
  "First she opens the closet and a pile of chunky sneakers tumbles out; she shrugs at the camera with a smile. Then she sweeps the chunky sneakers into the cardboard box, dusts off her hands and lifts one foot to show the navy shoe she is wearing."),
 # ---------------- P7 proof
 ("p7a", "v", [SHOE], "Wide joyful high-angle shot of a huge crowd of smiling women of different ages filling the square and streets of a sunny French town all the way to the horizon, every one of them wearing " + OURS + " in assorted colours, waving up at the camera.",
  "The crowd waves and cheers, some women lift a foot to show their shoes; the camera slowly rises to reveal the crowd stretching far away."),
 ("p7b", "v", [SHOE], "A bright, friendly podiatry clinic with a foot skeleton model on the desk: a female podiatrist in a white coat sits facing a mature woman patient whose bare foot rests on a padded stool; the podiatrist holds up " + OURS + " in one hand and gives a warm thumbs-up with the other.",
  "First the podiatrist holds up the shoe and gives a warm thumbs-up. Then she gently examines the patient's tired foot with both hands and slides the navy shoe onto it."),
 ("p7c", "w", [SHOE], "Close-up on a desk: a woman's hand holds a plain teal payment card with a white medical cross on it (no text) next to a laptop whose screen shows a photo of " + OURS + " (no text).",
  "The hand lifts the teal card and taps it against the edge of the laptop; a small green check mark pops up on the screen."),
 ("p7d", "s", [], "A cosy desk in winter light: a white piggy bank with a red medical cross on its side wearing a tiny Santa hat, next to an hourglass whose sand has almost run out; pine twigs, warm string lights and soft snow at the window behind. No text.", None),
 # ---------------- P8 offer
 ("p8a", "v", [CS, SHOE], "Dusk on a shopping street in " + TOWN + " decorated for the holidays with garlands, wreaths and warm string lights, light snow falling. " + A + " in a camel winter coat and a red scarf walks toward the camera carrying gift bags with ribbons, wearing " + OURS + ", glowing with joy.",
  "First she strolls toward the camera with easy steps, looking up at the lights. Then she stops at a glowing shop window, smiles and lifts one foot to admire her navy shoe."),
 ("p8b", "w", [SHOE], "A doorstep with a holiday wreath on a pastel-blue door: a cardboard parcel tied with a red ribbon sits on the doormat in light snow; a woman's hands in a camel coat lift the lid and inside lies a pair of " + OURS + " in tissue paper.",
  "The hands untie the red ribbon, lift the lid of the parcel and fold back the tissue paper to reveal the navy shoes."),
 ("p8c", "v", [CS, SHOE], "A cosy living room with a decorated Christmas tree: " + A + " stands on the rug trying on " + OURS + ", an open shoe box with tissue paper on the sofa beside her.",
  "First she walks a few steps across the rug testing the shoes, looks down at them and gives a thumbs-up. Then she sits on the sofa, relaxed, pats the open shoe box beside her and shrugs with an easy smile."),
 ("p8e", "w", [CS, CS2, SHOE], "Golden sunset on a steep cobblestone hill street in a French town with pastel-blue shutters, seen from behind: " + A + " and " + SY + " walk away from the camera up the hill arm in arm, seen from the back, full body, both wearing " + OURS + ".",
  "The two friends walk up the cobbled hill arm in arm with light, easy steps, seen from behind; Sylvie's basket swings."),
 ("p8d", "s", [SHOE], "Hero product shot for an end card: an open gift box with a red ribbon on a wooden table, inside it a pair of " + OURS + "; pine branches, warm string lights and soft bokeh around. No people. The top third of the frame is calm, dark, softly blurred background; the box and shoes sit in the lower two-thirds.", None),
]

def jobs():
    sheets = [{"id": i, "kind": "image", "model": "nano-banana-pro", "aspect": "16:9", "res": "2K", "prompt": p, "refs": r} for i, r, p in SHEETS]
    kf = [{"id": f"K_{i}", "kind": "image", "model": "nano-banana-2", "res": "2K" if t == "s" else "1K", "prompt": ST + k, "refs": r} for i, t, r, k, m in CLIPS if k]
    KF = {"p1e1": "p1e", "p4l2": "p4l"}                                   # second takes animate an existing keyframe
    vid = []
    for i, t, r, k, m in CLIPS:
        if t == "v": vid.append({"id": f"V_{i}", "kind": "video", "model": "veo3_lite", "duration": 8, "resolution": "720p", "first": f"@K_{KF.get(i, i)}", "prompt": m + MT})
        if t == "w": vid.append({"id": f"V_{i}", "kind": "video", "model": "wan/2-6-flash-image-to-video", "first": f"@K_{KF.get(i, i)}", "prompt": m + MT,
                                 "input": {"image_urls": ["@first"], "resolution": "720p", "duration": "5", "audio": False, "multi_shots": False}})
    return sheets, kf, vid

if __name__ == "__main__":
    from pathlib import Path
    G = Path(__file__).resolve().parent.parent / "gen2"; G.mkdir(exist_ok=True)
    for name, j in zip(("jobs_sheets.json", "jobs_kf.json", "jobs_vid.json"), jobs()): json.dump(j, open(G / name, "w"), indent=1)
    n = {t: sum(1 for c in CLIPS if c[1] == t) for t in "vws"}
    est = 3 * 18 + sum(12 if c[1] == "s" else 8 for c in CLIPS if c[3]) + 30 * n["v"] + 20 * n["w"]
    print(n, len(CLIPS), "scenes; estimated credits", est)
