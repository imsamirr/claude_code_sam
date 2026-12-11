"""Kie.ai jobs for the 5 product infographics (text-free visuals; words are laid on later from StefanBrain's copy)."""
import json
ns = {}
exec(open('../advertorials/gen4/make_jobs.py').read().split('J = []')[0], ns)
PHOTO, PRODUCT, REFS = ns['PHOTO'], ns['PRODUCT'], ns['REFS']
NOTXT = "No added text, captions, labels, numbers or watermarks anywhere (only the printed product text). "
STUDIO = "Clean premium e-commerce product photo, soft even studio light, pure white seamless background, crisp focus, high detail. "
OPEN = ("The card is shown opened like a book: its green fabric front cover folded back on a stitched hinge, revealing the inner "
        "light beige adhesive catch sheet framed by the green serged edge. ")
J = []
def j(name, prompt, ar='1:1', refs=REFS):
    J.append({'name': name, 'refs': refs, 'aspect_ratio': ar, 'prompt': prompt})

# g1 product + benefits
j('g1-prod', STUDIO + "The NaturalAway box standing upright, front facing camera, slightly turned; in front of it two NaturalAway cards lie "
  "stacked flat, the top one front side up and angled; a small sprig of fresh green leaves at the lower left. Lots of white space around. "
  + NOTXT + PRODUCT, '3:4')
# g2 three steps (portrait arches)
j('g2-s1', "Close-up at floor level: an adult hand slides one NaturalAway card, front side up, under the base of an upholstered beige bed "
  "frame onto a light wooden floor; the card is small, about the size of the palm. Warm soft daylight, cosy neutral bedroom. " + PHOTO + NOTXT + PRODUCT, '3:4')
j('g2-s2', "A neatly made bed with soft blush-pink bedding and grey-green cushions in a calm bedroom at dusk with a warm bedside lamp; under the bed "
  "on the rug lies one small NaturalAway card, with soft thin glowing cyan concentric rings spreading out from it across the rug. " + PHOTO + NOTXT + PRODUCT, '3:4')
j('g2-s3', "Close-up in a dim bedroom: two hands hold one NaturalAway card opened like a book; " + OPEN + "the inner sheet is speckled with many tiny "
  "dark brown-black specks and dust; the other hand holds a smartphone with its flashlight on, lighting the sheet. Background softly blurred. "
  + PHOTO + NOTXT + PRODUCT, '3:4')
# g3 mechanism panels (4:3) + macro insets (1:1)
j('g3-p1', "Clean 3D product render on a very light grey background: one NaturalAway card standing upright, front facing camera, centred; several "
  "pale beige dust mites (eight legs, realistic, enlarged) walk across the floor toward it from both sides, faint soft cyan rings radiate from the card. "
  + NOTXT + PRODUCT, '4:3')
j('g3-p2', "Clean 3D product render on a very light grey background: one NaturalAway card standing upright, front facing camera, centred, a few "
  "small pale dust mites clinging to its lower edge. " + NOTXT + PRODUCT, '4:3')
j('g3-p3', "Clean 3D product render on a very light grey background: one NaturalAway card standing upright, showing its inner adhesive catch sheet "
  "(light beige, framed by the green serged edge) scattered with small grey-brown specks, dust and a few tiny mite bodies. " + NOTXT + PRODUCT, '4:3')
j('g3-p4', "Clean 3D product render on a very light grey background: one NaturalAway card standing upright, showing its inner adhesive catch sheet "
  "(light beige, framed by the green serged edge) covered with many clearly visible dark black-brown specks. " + NOTXT + PRODUCT, '4:3')
for n, t in [('g3-m1', "a pale dust mite walking on woven green fabric fibres"),
             ('g3-m2', "two pale dust mites stuck on a glossy clear adhesive surface with tiny glue strands"),
             ('g3-m3', "tiny grey-brown dust particles, mite bodies and droppings stuck in a beige adhesive sheet"),
             ('g3-m4', "many small round dark black specks on a beige adhesive sheet")]:
    j(n, f"Macro microscope-style photograph, extreme close-up: {t}. Sharp, high detail, soft light. " + NOTXT, '1:1', [])
# g4 placement: card hero + room photos
j('g4-card', "Clean 3D product render: one NaturalAway card floating upright, front facing camera, perfectly centred, soft shadow, on a plain "
  "warm cream background (#FBF6EC). " + NOTXT + PRODUCT, '1:1')
for n, t in [('g4-mattress', "a neatly made white bed with a thick white mattress and white pillows in a bright bedroom"),
             ('g4-pillows', "two plump white pillows on a bed with an upholstered headboard"),
             ('g4-sofa', "a cosy beige fabric sofa with cushions in a bright living room, plant beside it"),
             ('g4-petbed', "a fluffy apricot dog lying happily in a round grey plush pet bed"),
             ('g4-kidsbed', "a child's single bed with light blue bedding, a teddy bear on it, shelves with toys"),
             ('g4-guest', "a tidy guest bedroom with a made bed, grey-green throw and a framed picture"),
             ('g4-armchair', "a soft upholstered armchair with a cushion and a throw blanket by a window")]:
    j(n, f"Bright, airy interior photo: {t}. No people. Natural daylight, soft neutral colours. " + PHOTO + NOTXT, '1:1', [])
# g5 comparison column photos
j('g5-wash', "Product still life on a warm light background: a plain white laundry detergent bottle with no label text and a canister vacuum "
  "cleaner with its floor nozzle. Soft studio light. " + NOTXT, '1:1', [])
j('g5-spray', "Product still life on a warm light background: a clear plastic trigger spray bottle with no label text, a soft cushion behind. "
  "Soft studio light. " + NOTXT, '1:1', [])
j('g5-purifier', "Product still life on a warm light background: a plain white tower air purifier with no logo, a small plant beside it. "
  "Soft studio light. " + NOTXT, '1:1', [])
json.dump(J, open('jobs.json', 'w'), indent=1)
print(len(J))
