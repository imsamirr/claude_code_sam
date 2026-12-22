# 2026-12-21 · DECWK2-VID1-ES / DECWK2-VID2-ES v1 · text must look exactly like the original

User, verbatim: "Can you make the borders for the text thinner? The text has a lot of white space in it. Can you watch the original video and ensure it is EXACTLY the same, but in spanish"

What they saw (full-size crops, `ads/video/projects/decwk2_es/qa/fb1_cmp_*.jpg`): the hook banners, stickers and pills had white boxes far bigger than the original's (widened and padded to hide the English underneath, and the Spanish ran longer than the English); captions were 84-86 px with a 5-6 px black outline against the original's ~58-60 px with ~3 px; the stickers said more than the original (holiday sale, free shipping).

What caused it: the dispatcher brief and house_style Precedence 2 ("Floors beat the original's look": caption ≥ 83 px, hook ≥ 78 px), and my renderer's choice to widen boxes to cover the English instead of shortening the Spanish.

Rule (now in spanish-ads SKILL.md step 6 and check 2; house_style Precedence 2 notes the exception): a Spanish version copies the original's text exactly: face (matched letter by letter), size (fitted to the English ink width), outline width, per-line boxes hugging the text with the original's padding, line breaks; the size floors don't apply; graphic text that runs longer than the English goes back to StefanBrain with the English line lengths and the original's content.

Fix in v2: Inter Tight Bold with tight tracking for banners, sticker and pills (63-67 px, measured), captions at 58 px (VID1, Poppins Bold Italic) and 60 px (VID2, Montserrat SemiBold) with a 3 px outline, StefanBrain rewrote the VID1 hook and both stickers to the English length (run 4).
