# Background playbook (started 2026-11-18)

Why this exists: in 2026-W47-fri and 2026-W47-tue about half the ads sat on a plain white / light-grey / pastel
studio field. The cause was our own prompt prefix ("white or very light backgrounds") plus inspiration taken only
from the `atria_pull.py wellness` growth list, which is dominated by flat product tiles. "Never a dark shoe on a dark
background" means the area AROUND THE SHOE must be light or mid-tone; it does not mean the whole ad must be white.

## Where backgrounds come from (every run)
1. **Atria MCP `search_library_ads`** (not only the API pulls), image, active, US, en, `collapse_variants`,
   `order=most_impressions`, industries Apparel / Health & Medical / Beauty / Fitness:
   - proven: `min_days_running=60`;
   - rising: `launched_after=<today-45d>`, `min_days_running=10`, `impression_trend=rising`;
   - seasonal: `theme=[holiday_festival, seasonal, post_it_notes, UGC]`, `min_days_running=7`.
2. **Atria MCP `search_ad_templates`** (hand-picked set), industry Apparel, themes lifestyle / seasonal_holiday /
   ugc_testimonial / problem_solution.
3. Contact-sheet all results, read every page, add new families below with the source ad (advertiser, days, rank).

## Families (source in Atria, how we use it, colorway pairing)
| # | Family | Atria evidence (2026-11-18) | Our use | Shoe colors that work |
|---|---|---|---|---|
| 1 | Real place that carries the mood (no product focus in the scene) | Sara Garret misty river path 136d #1/179; Deb Rustad cornfield sunset 46d; Flawless After 40 lake 21d | grey fall morning path, Lisbon street at dusk, park bench after a shift, hospital parking lot at sunrise | light/mid shoes; all-black only on pale stone |
| 2 | Real storefront / landmark context | NOBS at Target 70d | hand holding the shoe in front of a hospital entrance or an airport gate (no logos, no castles) | any |
| 3 | Seasonal: fall leaves, warm amber | Ledisa fall 50% #1/246; smileactives "Fall Event" 14d rising | shoe on porch steps / wood table with maple leaves, warm bokeh | black/purple, black/white, red, navy on light wood |
| 4 | Seasonal: holiday | Summary red ornaments 11d rising; Tatcha / Josie Maran holiday sets | shoe under a tree, shoes as ornaments, gift box with tissue, first-frost window | light shoes on deep red; dark shoes on white snow/tissue |
| 5 | Textured prop surface + handwriting | Dr. Clarke wood table + price stickers 19d; Avalaine warehouse box + sticky note 166d | oak table with sticky notes, cork board with pins, cardboard box in a warehouse, locker shelf | any (light props) |
| 6 | The "graveyard" of what she tried | Nancy Anderson trash can 149d #1/106 | trash can / donation bag full of insoles, creams, ice packs, worn sneakers, our shoe in hand | any |
| 7 | Saturated color field + photo/polaroid | Medtronic cobalt polaroid 19d rising; OKOA cobalt text 42d; Sourse plum 20d; FEM+ pink | cobalt / plum / tomato / butter-yellow field with a tilted real photo and the shoe | red, light grey, grey/pink, white-blue on cobalt or plum; NEVER navy/all-black on dark fields |
| 8 | Grayscale photo + one color | Atria template New Balance (seasonal/urgency) | black-and-white photo of scrubs or a park day where only our shoe is in full color | purple, turquoise, red (color pops) |
| 9 | Elements / action | Atria template boots in water; Vitaclean shower 30d | shoe stepping through a puddle on a wet path, rain on cobblestones, wet hospital floor sign | light/mid shoes; all-black only with bright wet reflections |
| 10 | Real interior at a time of day | Flawless/UGC sets | 5am bedroom floor in first light, hotel bathroom tile, break-room table at 3am | any |
| 11 | Bold illustrated / hand-drawn frame | Primal Storm hand-drawn 10d | marker doodles around a real shoe photo on kraft paper | any |
| 12 | Plain studio field (white/grey/pastel) | many | ONLY for our proven layouts (dear_nurses_callouts, sale three colors) | any |

## Rule (brand.json `program.background_rule_2026_11_18`)
Every concept sets `"background"` (family number + one-line description) and `"background_source"` (Atria ad).
Per batch: family 12 (plain studio) on at most 15% of concepts; no family on more than 20%; at least 3 seasonal
(families 3-4) from November to December; QA rejects a render whose background turned into a plain studio wall
when the concept asked for a scene.

## 2026-11-20 Atria MCP backgrounds (W48-fri)
Source: Atria MCP `search_library_ads` (proven 60d+, rising since 2026-10-06, seasonal/holiday/post-it/UGC, Black Friday,
Thanksgiving) + `search_ad_templates`; 238 candidates contact-sheeted (`research/sheets/atria_mcp_w48fri_*.jpg`); 34 picks saved
as `reference/benchmarks/rv420_*.jpg`. New families:

| # | Family | Atria evidence (2026-11-20) | Our use | Shoe colors that work |
|---|---|---|---|---|
| 13 | Printed paper on a real table (newspaper, shopping list, coupon) | Konjoun newspaper "Early Black Friday" 12d rising; Anabar checked grocery list 22d | BF offer as a newspaper headline next to coffee; Thanksgiving / packing list with our shoe ticked | any (light wood or kitchen table) |
| 14 | Natural woven texture (burlap, linen, folded knit stack) | ShopRite Thanksgiving burlap 10d; We are Amma folded knit stack 78d | burlap Thanksgiving offer; stack of fall-colored knits behind the shoe (knit = our material) | black/purple, red, navy on light burlap; light shoes on the darker knit rows |
| 16 | Boutique display riser / shop shelf | Bella Belts BF tiered riser 14d | all colorways on a 4-tier riser, BF ribbon bands | light and mid shoes on black tiers; no all-black |
| 17 | Holographic / iridescent foil | Noobru Black Friday foil 17d | BF early-access / announcement with the shoe on foil | white, grey, black/purple (foil is light) |
| 18 | Outdoor signage in a real place (yard sign) | Dr. Richard Calloway lawn sign 84d proven | a contrarian statement on a yard sign; the shoe on the porch step | any |
| 19 | Clinical room (exam room, PT gym, nurses' station) | Carol Bennett podiatrist exam room 31d; Kirsty Phillips nurses' station 61d; David Parker PT clinic 11d | unnamed podiatrist character examining a foot (bunions); nurse station at 3am | black/white, white/blue, black/purple (nurse colors) |
| 20 | Travel gear flatlay (open bag, suitcase) | Basic Jane weekender bag 10d rising | open carry-on with sweater, passport, our pair packed | any light/mid |
| 21 | Dynamic splash / exploding materials | Q Collection golden splash 35d rising | the shoe center with knit fibers, cushioning and leaves flying around it | light/mid shoes on warm gold |

Also refreshed with new sources: family 3 (My Derma Dream maple-leaf border 29d; Proper Wild harvest basket 8d rising),
family 4 (Plant Therapy string lights on orange 22d; TULA snow drift 9d rising; Rumpl gift handoff 7d; MacKenzie-Childs
plaid gift box UGC 9d), family 1 (Judy Callihan suburban street 73d; Earthing sunlit lawn 19d), family 11 (vintage oil
painting, Tiffany Mccomb 62d; pop-art comic, Mane Strong 16d).

## 2026-11-24 Atria MCP backgrounds (W48-tue)
Source: Atria MCP `search_library_ads` (rising 45d health/apparel/beauty; holiday/seasonal/post-it/UGC since Nov 1; proven 60d+), 60 candidates, sheets `research/sheets/atria_mcp_w48tue_*.jpg`; refs saved as `reference/benchmarks/rv424_*.jpg`. New uses inside existing families (no new family numbers):
- 9 Elements: wet park path with puddle ripples at dusk (Caldera + Lab water ripple, 20d rising) -> T48_01.
- 4 Seasonal holiday: twinkle-lit holiday market with friends in fair-isle sweaters (Lilly Pulitzer 8d); Christmas tree with the shoe hung as an ornament (Din Tai Fung 6d rising); pine + holly on a warehouse table under an ornate label (Sorviq rank 26); candy-stripe circle with pine sprigs (PupBox 10d).
- 10 Real interior: parked-car selfie after a shift (Enhanced Labs 11d rising); holiday-party kitchen candid (Flawless After 40 27d rising); mudroom bench (FEM+ rank 10).
- 1 Real place: windshield view of a snowy holiday highway from the passenger seat (Vsock rank 18); European rooftops under blue sky behind an iOS dialog (Holistic Goddess rank 42); blue sky with clouds (CloudSole rank 19).
- 7 Color field: light aqua gradient behind giant type (OrthoFlexx rank 2); coral-peach gradient with white doodles (Wholesome Story 38d rising); blue-grey behind a white test card (The Glow 10d rising).
- 14 Woven texture: chunky cable-knit blanket close-up (Braxley 12d rising). 5 Textured prop: diner counter (Nerve Brand rank 27), oak entryway bench (Lifepro rank 8), hotel hallway (Cellumove rank 20).
- 12 Plain studio: T48_06 (warm light grey), T48_18 (white) = 2 of 20 (10%).

## 2026-11-27 Atria MCP backgrounds (W49-fri)
Source: Atria MCP `inspo_ad_search` (proven 60d+ health/apparel/beauty/home; rising launched after 2026-10-13, 10d+, trend rising;
holiday/seasonal/post-it/UGC launched since 2026-11-01, 2 pages; proven 60d+ query "shoes feet comfort walking") + `inspo_template_search`
(Apparel recommended; seasonal_holiday newest). 136 candidates in `research/data/atria_mcp_w49fri.csv`, sheets
`research/sheets/atria_mcp_w49fri_1..7.jpg`; 30 picks saved as `reference/benchmarks/rv1127_*.jpg`. New families:

| # | Family | Atria evidence (2026-11-27) | Our use | Shoe colors that work |
|---|---|---|---|---|
| 22 | Greeting-card inset frame (solid card on a contrasting border) | Abercrombie & Fitch red card on green border 4d | holiday "card" with italic serif offer, the pair on the card's lower third | white, grey, light pink on deep red; black/white on cream card |
| 23 | Snowflake color field (giant white snowflake graphic + dots on icy pastel) | Balega legs-in-socks on pale blue snowflake 4d; b.tan sky blue snowflakes + script 14d | legs in our shoes entering from a corner, offer type opposite | any dark/mid (field is light) |
| 24 | Night fireworks sky / New Year | Atria template NYE fireworks cruise (seasonal_holiday) with tilted yellow banners | New Year "walk more in 2027" offer; shoe on a lit balcony ledge, tilted ticket-style banners | white, red, grey only (dark field) |
| 25 | Monochrome set (prop pedestal + disc/shadow in the field color) | Slumber Cloud yellow pedestal + sun disc 213d; Atria template terracotta shadow-play ring | shoe on a same-color plinth (butter yellow, terracotta, sage), hard window shadow | contrast colorway vs field (black/purple on butter, white on terracotta) |
| 26 | Checkerboard / patterned set with props + die-cut stickers | Herschel red-white checker with bags and starburst stickers 8d | all colorways placed on a red/cream checker floor with gift boxes, tilted sticker badges | light/mid shoes; no all-black on red squares |
| 27 | Landscape horizon fading into product space | Atria template NS40 snowy mountains above, product center, icon row below | snowy mountain / Alps horizon top third, the pair center, 4 feature icons on the fade | any (fade to mid grey-brown) |
| 28 | Vertical color panel + photo split | Atria template red left third with stacked products, photo right two thirds | red or navy panel left with headline and stacked pairs, nurse/travel photo right | light shoes on the panel |
| 29 | Phone gallery UGC grid with a native dialog | The Original MakeUp Eraser 3x3 camera-roll grid + iOS "New Album" dialog 23d | 9 customer photos (shifts, trips, holidays) with an iOS dialog naming the album | any |

Also refreshed with new sources: family 4 holiday (Aura navy field framed by red/gold ornaments + gold streamers 2d rising; philosophy
product in pine branches with warm bokeh 10d; Blurb ribbon-wrapped gift on deep blue under a cream header band 8d; Beachwaver pink alpine
snow scene 3d rising), family 1 real place (Tushbaby snowy suburban street 24d; Vionic dry-grass field lounging 23d; JustFab city
crosswalk stride 68d; Mott & Bow / Traveler rear-view jeans crop template; Marriott friends on a boat bench template; palm sky behind a raised
wrist template), family 14 woven (Petbarn dog wrapped in a knit throw, winter template), family 5 prop (Ryan Westbrook car covered in green
sticky notes in a parking garage 86d; personalized trading card held in a sunlit kitchen template), family 7 color field (The Cloudies
green-to-orange gradient + hand-drawn arrows 607d; Brooke Burke neon lime 107d; Timeless sky gradient over white stat band 419d), family 10
interior (Atria template dining room with giant red word behind the subject), family 13 printed paper (Papabear Naturals cream torn-paper
poster 369d), family 3 fall (GO Flooring maple-leaf border with swatch tiles 6d), family 12 studio (Ridge light grey with black bottom bar
template).

## 2026-12-01 Atria MCP backgrounds (W49-tue)
Source: Atria MCP `inspo_ad_search` x8 (rising 45d Health / Apparel / Beauty; proven 60d+; holiday + seasonal since 2026-11-10; post-it/UGC/meme/interface since 2026-11-01; women-targeted rising) + `inspo_template_search` x3. 203 candidates in `research/data/atria_mcp_w49tue.csv`, 27 picks saved as `reference/benchmarks/rv1201_*.jpg`, sheets `sheets/atria_mcp_w49tue_1..3.jpg`. New families:

| # | Family | Atria evidence (2026-12-01) | Our use | Shoe colors that work |
|---|---|---|---|---|
| 24 | Home entryway bench (mirror, small tree, candle) with a tabletop chalkboard | Grönanda winter boots 12d | four colorways lined up, the chalkboard carries the offer (T49_20) | any (light bench and wall) |
| 25 | Overhead kitchen table with handwritten price notes | Dr. Sarah Clarke copper bottles 8d; Primal Remedies before/after notes 13d | ring of generic sneakers with price notes, ours in the middle (T49_03) | red, turquoise, purple (pale wood) |
| 26 | Wood-framed chalkboard above a pale shelf | Sproutly chalk diagram 181d | chalk mechanism lesson, shoe on the light ledge (T49_08) | light grey, white-soled colors |
| 27 | Candid counter/desk scene with a red-marker circle | Southern Ready Families 1d | hotel desk the night before a park day, note on the shoes (T49_09) | any on light wood |
| 28 | Scrapbook paper with taped snapshots | Hims template | two vacation snapshots, last trip vs this trip (T49_02) | navy, red |
| 29 | Hand-carried pair over a seasonal street | Patara 16d | pair held over wet Christmas-market cobblestones (T49_10) | red, turquoise (bright against grey stone) |
| 30 | Pastel gift-box studio with a kraft gift tag | Juicy Couture 20d rising | self-gift tag on the shoes (T49_19) | dark colors on pale blue |

W49-tue batch count: plain studio 3 (T49_06, T49_16, T49_18), seasonal 5 (T49_10, T49_11, T49_17, T49_19, T49_20), no family over 4.
