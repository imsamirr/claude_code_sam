"""Round 4: new images that match TrueClean's shots (described in text) with our product. Only OUR product photos are
passed as references, so no TrueClean image is copied. python3 make_jobs.py > jobs.json"""
import json
RAW = 'https://raw.githubusercontent.com/imsamirr/claude_code_sam/3ebc19bd2715d655bfe1cad0a5412f7f822a3fa0/landing-pages/naturalaway/images/'
REFS = [RAW + 'na-g1.jpg', RAW + 'na-t2.jpg']
PHOTO = ("Photorealistic, sharp, well exposed, high detail, like a modern smartphone photo taken by a real customer; natural skin "
         "texture, natural colours, no film grain, no blur, no glossy ad look. ")
PRODUCT = ("Product: copy OUR NaturalAway product from the two references exactly. The card is a thin, slightly padded soft fabric "
           "pad with rounded corners, a zig-zag serged edge in green thread and small yellow stitch tabs at top and bottom; deep forest "
           "green (#08673B); front: white leaf icon and 'NaturalAway', a yellow circle icon of a dust mite with a slash, a small yellow "
           "ribbon label 'NON-TOXIC DUST MITE CATCHER'; back: white dotted mesh framed by the green edge. The box is deep forest green "
           "with a sunflower-yellow band at the top, white leaf icon and 'NaturalAway', the title 'Non-Toxic Dust Mite Catcher', "
           "'For beds, sofas & pet beds', a small picture of the card and a yellow '4 Cards' pill. Real-world size: the card is about "
           "7 x 10 cm (a bit smaller than a smartphone; held up it is about as long as the person's palm plus half the fingers); the "
           "box is about 1.5 times as tall as a card and slightly wider. Keep all product text crisp and spelled exactly; no other brand. ")
NOTXT = "No captions, labels, arrows with words or watermarks anywhere. "
J = []
def job(name, ar, scene, product=True, photo=True):
    J.append({'name': name, 'refs': REFS if product else [], 'aspect_ratio': ar,
              'prompt': scene + ' ' + (PHOTO if photo else '') + (PRODUCT if product else '') + NOTXT})

job('hero-a', '1:1', "One square photo split into two equal halves by a thin straight vertical white line. Left half: a woman about 50 "
    "with shoulder-length light-brown hair and a grey long-sleeve top sits up in bed under a grey-and-white striped duvet in dim warm "
    "lamp light, eyes squeezed shut, blowing her nose into a white tissue held with both hands; tissue box and a white mug on the "
    "nightstand at the lower left. Right half: the same woman, same top, bright soft morning window light, sitting up in white bedding, "
    "one arm stretched high above her head, eyes half closed, a calm satisfied smile; a small green plant at the lower left. Both halves "
    "framed from the waist up.", product=False)
job('hero-b', '1:1', "One square photo split into two equal halves by a thin straight vertical white line. Left half: a Black woman about "
    "45 with short natural curly hair and a grey long-sleeve top sits up in bed under a grey duvet in dim warm lamp light, eyes closed, "
    "blowing her nose into a white tissue; tissue box and mug on the nightstand. Right half: the same woman, same top, bright morning "
    "light, sitting up in white bedding with both fists raised high in a joyful stretch, big smile; small plant on the nightstand.", product=False)
job('cause-a', '1:1', "Macro cutaway cross-section through a mattress, scientific-illustration photo style: at the top a soft white quilted "
    "cover lit in cool blue, below it a porous grey-blue foam layer with round air holes, in the middle a deep layer of tangled pale fibres "
    "crowded with clusters of tiny round dark-blue dust mites and debris lit by a warm golden glow from within, and at the bottom a foam "
    "layer with large smooth arch-shaped cavities. Blue-teal palette with golden highlights, very detailed, shallow depth of field.",
    product=False, photo=False)
job('cause-b', '1:1', "Extreme macro close-up of the white looped yarn fibres of a mattress or pillow fabric, the loops covered with tiny dark "
    "round dust mites, droppings and specks; bright soft misty white light from above, shallow depth of field fading to a pale haze at "
    "the top. Cool white and blue-grey palette.", product=False, photo=False)
job('failed', '1:1', "A worn-out woman about 50 with shoulder-length brown hair, wearing a teal long-sleeve top and grey pyjama trousers, "
    "sits on the edge of her bed with her cheek resting on her hand, eyes half closed, exhausted. Around her, everything that did not "
    "work: a new mattress protector still in its plastic packaging leaning against the bed at the left; on the nightstand a lamp, a "
    "tissue box and many unbranded pill bottles and nasal sprays; on the wooden floor crumpled tissues, a small bin, a white air "
    "purifier, a stick vacuum lying on its side, tissue boxes and medicine bottles. Warm evening lamp light. No readable brand names.", product=False)
job('mech', '1:1', "Night-time bedroom, camera low at floor level looking at the side of a bed: a beige quilted mattress edge fills the "
    "upper half, its side dotted with many tiny brown dust mites; on the dark wooden floor right under the mattress edge lies one "
    "NaturalAway card face up, its edge glowing with a warm golden light; curved glowing cyan streams flow down from the mattress side "
    "into the card, carrying tiny mites and golden sparkles onto it. A bedside lamp glows softly in the blurred dark background. "
    "Cinematic photoreal render.", photo=False)
UGC = {
 'ugc1': "A smiling woman in her late 30s with long straight brown hair and an oatmeal sweater sits in a bright living room (window at the "
         "left, framed prints and a sofa behind) and holds the NaturalAway box up in her right hand on the left of the frame and two "
         "cards fanned (one green front, one mesh back) in her left hand on the right of the frame, both at chest height, looking at the camera.",
 'ugc2': "Top-down photo on rumpled white bed sheets: a hand at the left lifts the open lid flap of the NaturalAway box lying at the lower "
         "left, three cards are scattered on the sheet to the right (two green fronts at the top and middle, one white mesh back at the bottom right).",
 'ugc3': "A smiling woman in her 60s with short curly grey hair and a white long-sleeve top sits on the edge of her bed and holds two cards side "
         "by side at chest height with both hands; the NaturalAway box stands upright on the wooden nightstand to the right, next to a "
         "lamp and a small round alarm clock.",
 'ugc4': "Close selfie of a mom in her 30s with brown hair in a messy bun and a beige sweater, holding one card up next to her cheek and "
         "smiling softly; the NaturalAway box stands on the bed at the lower left; behind her, a little girl in a lilac top plays with "
         "stuffed animals on a bed in a bright kids' room.",
 'ugc5': "A man in his early 40s with short brown hair and a grey henley stands behind a granite kitchen counter, holding the open NaturalAway "
         "box in his right hand on the left of the frame and looking down at one card in his left hand; stainless steel fridge and "
         "wooden cabinets behind him.",
 'ugc6': "A smiling East Asian woman in her 60s with short dark hair and a pale yellow top holds the NaturalAway box up in her right hand and "
         "two cards (one green front, one mesh back) in her left hand, in a living room with a sofa and a bookshelf behind her.",
 't1': "A smiling woman in her 70s with short white hair and glasses, in a pink floral blouse, sits in a dark grey recliner and holds two "
       "cards fanned in her right hand and the NaturalAway box upright in her left hand; cosy living room, window and framed landscape behind.",
 't2': "A woman in her late 50s with shoulder-length dark brown hair and a light blue sweatshirt sits on her bed, holding one card up at "
       "shoulder height in her right hand, the NaturalAway box resting on her lap; bedside lamp and pillows behind her; gentle smile.",
 't3': "A smiling man about 70 with white hair, a white beard and glasses, in a navy button-up shirt, holds the NaturalAway box in his right "
       "hand and two cards (front and mesh back) in his left hand, in a den with bookshelves behind him.",
 't4': "A smiling woman in her 80s with short curly light hair and a light blue top sits on her bed holding one card at chest height; the "
       "NaturalAway box stands on the nightstand beside her on a lace doily next to a digital alarm clock.",
 't5': "A woman about 60 with shoulder-length light brown hair and glasses, in a striped beige sweater, sits on her bed with a floral "
       "quilt and looks down as she pulls a card out of the open NaturalAway box.",
 't6': "A man in his 50s with grey hair and stubble, in a navy sweater, sits on his bed looking at one card held up in his right hand with "
       "a surprised, impressed expression; the NaturalAway box in the foreground at the lower left.",
}
for n, s in UGC.items():
    job(n, '1:1', s)
job('r1', '1:1', "Bright clean product illustration-photo: the corner of a thick white quilted mattress topper is lifted, revealing a white "
    "fibre interior with tiny mites; underneath on a light oak surface lies one NaturalAway card face up, with soft glowing cyan "
    "concentric rings around it and many thin glowing white strands rising from the card up into the fibres, mites being drawn down along them.", photo=False)
job('r2', '1:1', "Close-up in a dim bedroom: fingers hold up the cream-coloured inner catch sheet of the card (a rounded rectangle about the "
    "size of a playing card, with a thin white felt border and small yellow tabs at top and bottom) right in front of the bright LED "
    "flashlight of a smartphone held at the right edge; the light shines through the sheet and reveals a scattered cloud of tiny dark "
    "specks in the middle. Blurred unmade bed in the background.", product=False)
job('r3', '1:1', "A bare pale-grey quilted mattress with one white pillow against a wooden headboard in soft daylight; at the right edge a hand "
    "sprays a clear unbranded spray bottle and a big cloud of chemical mist drifts across the bed; a wooden nightstand at the right.", product=False)
job('r4', '1:1', "A boy about 6 with brown hair sleeps peacefully on his side on a white pillow under a fluffy white duvet in a bright airy "
    "bedroom, soft morning light from a window at the right with a potted plant, faint white wisps of clean air drifting across.", product=False)
job('r5', '1:1', "Bright bedroom close-up: the corner of a thick white mattress on a light oak bed frame; a hand comes in from the lower right "
    "and slides one NaturalAway card under the mattress corner (the card about as wide as the hand); the NaturalAway box stands upright on "
    "a white bedside table behind, next to a small plant.")
job('r6', '1:1', "Clean studio product photo on a pure white background: two NaturalAway cards standing upright slightly overlapped (green "
    "front in front, white mesh back behind) and one card lying flat in front; to the right a small circular badge drawn as a thin ring "
    "with tiny season icons (leaf, snowflake, flower, sun) around it and a large dark green '3' with the word 'months' in the centre. "
    "Only the text '3 months' and the printed product text may appear.", photo=False)
job('split1', '4:3', "Cutaway illustration-photo of a woman in her 60s with grey hair sleeping on her side in a dim bedroom with a warm lamp "
    "at the left: her pillow and the mattress beneath are shown cut open, packed with large brown dust mites and dust; a faint red "
    "airway outline glows over her nose and throat and dust particles drift toward her nose; mattress coil springs visible at the bottom.",
    product=False, photo=False)
job('split2', '4:3', "Cutaway illustration-photo of the same kind of scene: a woman in her 60s with grey hair sleeping peacefully on her side "
    "in a dim bedroom with a warm lamp at the left; her pillow and mattress are shown cut open and are clean, with one NaturalAway card "
    "inside the pillow and one inside the mattress layer, glowing cyan streams pulling the few remaining mites into the cards, and a "
    "cool blue stream of clean air flowing at her nose; coil springs at the bottom.", photo=False)
job('founder', '3:2', "A smiling woman in her 40s with long wavy blonde hair and a beige t-shirt sits at an outdoor patio table in a garden "
    "at golden hour, holding one card up in her right hand and the cream inner catch sheet (white felt border, yellow tabs) in her left "
    "hand; two NaturalAway boxes stand upright on the dark metal table at the lower left; green hedge and a dark wooden fence behind her.")
job('install', '1:1', "Bright close-up of a thick white quilted mattress on a bed, its side edge running diagonally across the frame; a hand "
    "at the lower right slides one NaturalAway card under the mattress edge (the card a little longer than the hand's fingers); two more "
    "cards lie flat side by side on top of the mattress near the white pillows at the upper left. Soft daylight, white and airy.")
job('guar', '3:2', "Studio still life on a warm off-white surface with soft daylight: the NaturalAway box standing upright at the left, one "
    "card standing just right of it, a mesh-back card behind, one card lying flat in front, and at the right a large embossed gold "
    "medal reading '90 DAY GUARANTEE'; a eucalyptus branch at the upper right. Only the text '90 DAY GUARANTEE' and the printed product "
    "text may appear.", photo=False)
print(json.dumps(J, indent=1))
