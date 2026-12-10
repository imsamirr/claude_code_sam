"""Kie jobs for the advertorial image redo (round 2). python3 make_jobs.py > jobs.json"""
import json
TC = 'https://truecleanhome.com/cdn/shop/files/'
SHA = '3ebc19bd2715d655bfe1cad0a5412f7f822a3fa0'
OURS = [f'https://raw.githubusercontent.com/imsamirr/claude_code_sam/{SHA}/landing-pages/naturalaway/images/{n}' for n in ('na-g1.jpg',)]
COMP = ("The first reference shows only the COMPOSITION, camera angle, framing, lighting and style to recreate; ignore its brand, "
        "colours, people's faces and every word on it; make a new image with new people and a new room. ")
REAL = (" Looks like a real, unedited photo taken on a phone by an ordinary person: natural skin texture with pores and fine lines, "
        "real messy hair, slightly imperfect framing, natural window or lamp light, mild grain, no beauty retouching, no glossy "
        "CGI look, no symmetrical perfect faces, not an ad shoot.")
PROD = ("The last reference is OUR product: copy the NaturalAway card and box design exactly (deep forest green #08673B, white leaf icon "
        "and 'NaturalAway', a yellow round icon of a dust mite with a slash, a small yellow ribbon label 'NON-TOXIC DUST MITE CATCHER', "
        "one tiny yellow stitch tab at the bottom centre; the back is white dotted mesh framed by the green edge). The card is a thin, "
        "slightly padded soft cotton fabric pad with rounded corners and a flat zig-zag serged edge in green thread. "
        "SCALE IS CRITICAL: the card is SMALL, exactly as small relative to hands, pillows, mattress and box as the card in the first "
        "reference: about 7 x 10 cm, smaller than a smartphone; an adult hand holding it covers a good part of it; the box is about "
        "1.6 times the card's height and about the size of an adult hand. Never draw the card larger than an adult hand or as big as "
        "the box. Never show the word TrueClean, sparkle logos or teal colour. ")
NOTEXT = " Do not add any headline, caption, label, number or extra words anywhere in the image."
J = []
def job(name, ref, ar, prompt, product=False):
    refs = [TC + ref] + (OURS if product else [])
    J.append({'name': name, 'refs': refs, 'aspect_ratio': ar, 'prompt': COMP + (PROD if product else '') + prompt})

# 1. heroes: realistic, wide and short
job('hero-a', 'cc2-001-stuffy-mornings.jpg', '16:9',
    "One wide photo split down the middle by a thin straight vertical white line. Left half: close-up of a woman in her early 50s "
    "in bed at dawn, warm dim lamp light, blowing her red nose into a tissue, puffy tired eyes, grey long-sleeve top, striped duvet, "
    "tissue box and mug on the nightstand. Right half: the same woman, same bed and top, bright soft morning window light, sitting up "
    "and stretching her arms above her head with a calm relaxed half-smile, eyes half closed. Framed from the chest up, she fills each half." + REAL + NOTEXT)
job('hero-b', 'cc-njt-bw-row-hero-image-url.jpg', '16:9',
    "One wide photo split down the middle by a thin straight vertical white line. Left half: close-up of a woman in her mid 40s sitting "
    "up in bed early in the morning, heavy-eyed and groggy, rubbing her eyes with one hand, hair messy, grey light through curtains, "
    "alarm clock and glass of water on the nightstand. Right half: the same woman in the same bed and same t-shirt, bright warm morning "
    "light, sitting up wide awake with a fresh, rested smile holding a mug. Framed from the chest up, she fills each half." + REAL + NOTEXT)
# 2. mattress cross-sections like TrueClean's macro image
job('cause-a', 'tc-ab-proof-mattress-cross-section.jpg', '16:9',
    "A wide macro cross-section cutaway through the inside of a mattress, like a scanning electron microscope image with soft colour: "
    "a porous grey-blue foam layer at the top with round air holes, a thick middle layer of tangled white fibres and webbing crowded "
    "with many fuzzy grey-blue dust mites of different sizes, mite droppings and skin flakes, warm amber glow coming through gaps in the "
    "fibres, a lower foam layer with large rounded cavities. Cool blue-grey palette with warm golden highlights, very detailed, "
    "scientific and slightly unsettling. No product, no people." + NOTEXT)
job('cause-b', 'tc-ab-proof-mattress-cross-section.jpg', '16:9',
    "A wide macro cross-section cutaway through a pillow and the top of a mattress, like a scanning electron microscope image with soft "
    "colour: quilted fabric cover at the top, beneath it dense white fibre filling and foam crowded with fuzzy grey-blue dust mites "
    "crawling between the fibres, dust, droppings and skin flakes, a few mites in sharp focus in the foreground, warm amber light glowing "
    "from deep inside. Cool blue-grey palette with golden highlights, very detailed. No product, no people." + NOTEXT)
# 3. mechanism: mites drawn down into the glowing card
job('mech', 'tc-ab-proof-main-lure-mechanism.jpg', '1:1',
    "Dark moody bedroom at night, low camera angle at floor level beside a bed. A NaturalAway card lies flat on the wooden floor just "
    "under the side edge of a beige quilted mattress, its edge glowing with warm golden light. Many tiny brown dust mites and specks "
    "on the mattress side, and curved glowing cyan arrows/streams flow down from the mattress into the card, carrying mites onto it. "
    "Lamp glowing softly in the background. Photoreal cinematic render." + NOTEXT, product=True)
# 4. six reasons
job('r1', 'tc-ab-proof-reason-lure-variation.jpg', '1:1',
    "Cutaway illustration-photo: the corner of a white pillow and quilted mattress cover lifted up, showing white fibres inside with "
    "tiny mites; under it a NaturalAway card lies on a light wooden surface with soft cyan rings radiating from it and thin glowing "
    "white strands rising from the card into the fibres, mites being pulled down along the strands. Bright, clean, soft daylight." + NOTEXT, product=True)
job('r2', 'tc-ab-proof-realistic-phone-proof.jpg', '1:1',
    "Close-up in a dim bedroom: one hand holds the small cream-coloured inner catch sheet of the card (about 7 x 10 cm, rounded "
    "corners, thin white felt border, a tiny yellow tab at top and bottom) up against the bright flashlight of a smartphone held "
    "in the other hand at the right edge; light shines through the sheet showing a scattered cluster of tiny dark specks. Unmade bed "
    "blurred in the background." + REAL + NOTEXT)
job('r3', 'tc-ab-proof-insecticide-air.jpg', '1:1',
    "A neatly made bed with a bare grey mattress topper in soft morning light, a hand at the right edge spraying a plain unbranded "
    "clear spray bottle so a big cloud of chemical mist hangs over the bed and pillow. Calm, realistic bedroom, muted colours." + REAL + NOTEXT)
job('r5', 'cc2-reason-5-10sec.jpg', '1:1',
    "Bright bedroom: close-up of the corner of a white mattress on a light wooden bed frame; a hand slides a NaturalAway card under "
    "the mattress corner; the NaturalAway box stands upright on the bedside table behind, next to a small plant. Soft daylight, "
    "clean and airy." + REAL + NOTEXT, product=True)
job('r6', 'tc-speed-20260906-cc2-reason-6-3months.jpg', '1:1',
    "Clean product photo on a pure white background: two NaturalAway cards standing slightly overlapping (one showing the green "
    "front, one behind showing the white dotted mesh back) and a third card lying flat in front. Top right: a small circular badge "
    "made of a thin ring with tiny season icons (leaf, sun, snowflake, flower) around it and the number '3' with the word 'months' in "
    "the centre in green. Soft shadow. Only the text '3 months' and the printed product text may appear.", product=True)
# 5. customer photo strip (like TrueClean's social strip)
UGC = [
    ('ugc1', 'cc2-social-1-woman-box.jpg', "A smiling brunette woman in her late 30s in her living room, holding the NaturalAway box up in one hand and one card in the other hand, front-facing selfie-style framing."),
    ('ugc2', 'tc-speed-20260906-cc2-social-4-unboxing-bed.jpg', "Top-down photo on rumpled white bed sheets: two hands opening the NaturalAway box, with three cards spread around it, one flipped to show the dotted mesh back."),
    ('ugc3', 'cc2-social-3-grandma-cards.jpg', "A smiling grandmother with glasses and short white hair in a floral blouse, sitting in an armchair at home, holding two cards fanned in one hand and the box in the other."),
    ('ugc4', 'cc2-social-5-mom-kid.jpg', "A mom and her young son sitting on a kid's bed with dinosaur bedding, the boy holding up one card and smiling, mom holding the box."),
    ('ugc5', 'cc2-social-2-man-kitchen.jpg', "A friendly man in his 50s with a grey beard standing in his kitchen, holding the NaturalAway box and one card, casual flannel shirt."),
    ('ugc6', 'tc-speed-20260906-cc2-social-7.jpg', "A woman in her 60s with a grey bob sitting on her sofa in a cosy living room, smiling and holding one card up next to her face, the box on her lap."),
]
for n, ref, s in UGC:
    job(n, ref, '1:1', s + REAL + NOTEXT, product=True)
# 6. install and guarantee
job('install', 'tc-ab-proof-install-dimensional.jpg', '4:3',
    "Bright close-up of a white quilted mattress edge on a bed: a hand slides one NaturalAway card under the edge of the mattress; "
    "two more cards lie flat on the white sheet near the pillows in the background. Soft daylight, clean." + REAL + NOTEXT, product=True)
job('guar', 'tc-ab-proof-guarantee-gold-badge.jpg', '16:9',
    "Clean product still life on a warm off-white surface with a soft blurred eucalyptus branch: the NaturalAway box standing upright "
    "on the left, two cards leaning beside it (one front, one dotted mesh back) and one lying flat in front, and on the right a big "
    "embossed gold wax-seal style medal with the text '90 DAY GUARANTEE'. Soft studio daylight. Only the text '90 DAY GUARANTEE' and the "
    "printed product text may appear.", product=True)
print(json.dumps(J, indent=1))
