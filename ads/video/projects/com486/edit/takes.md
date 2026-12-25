# COM486 takes log (gate 6)

Every clip was scanned before it went into the cut: the 35 Veo clips on 12-frame sheets by two independent checkers against a per-clip brief (line, what must show, motion, seconds needed; `build/clip_brief.md`), the 17 lip-sync clips by the editor on 12-frame sheets plus lower-half close-ups. Counted per frame: hands and mittens, limbs, wardrobe, shoes, lettering, strangers, cuts and freezes.

## Lip-sync clips (Kling AI Avatar standard, 720p, keyframe + the exact stretch of the picked voice take)
| clip | result | note |
|---|---|---|
| h1_read | accept | monitor question pinned (edit/monitor_pin.py); slow push toward the monitor in the edit |
| h1_care | accept with crop | the model burned a line of garbled subtitle text at about 78 % of the height for the whole clip; framed above it (z 1.36, top-anchored) |
| h2_over | RE-ROLL, then accept | take 1: the keyframe had two Archies (a second head in the foreground that turned round at 1.8 s). New keyframe from the office reference picture, one Archie beside the monitor |
| h2_point, h3_lean, b05_three, b06_sale, b09_grab, d01_two, d04_sixty, g01_why, k01_gifts, l01_box, l03_refund, l04_tap | accept | on model, tape measure on in every front shot, exactly two mittens, props unchanged |
| d03_colors | RE-ROLL, then accept | take 1: keyframe without his beanie, a third shoe flashing at 2 s, a mitten over his mouth for 3 s. New keyframe (beanie named in capitals, one shoe in each mitten, face clear) |
| k02_live | accept with crop | the same burned-in garbled text from about 6.6 s to 10 s; framed above it (z 1.36 and 1.62, top-anchored) |

## Veo 3.1 Lite clips (8 s)
| clip | result | window used (s) | note |
|---|---|---|---|
| b01_hop | accept | 0.5– | |
| b02_toebox | RE-ROLL, then accept | 0.3– | take 1: a third mitten entered at 0.6 s |
| b03_arch | accept (window) | 1.2–4.8 | insole bends after 6.7 s |
| b04_knit, b07_shelf, d02_pair, e03_floor, f01_tired, i02_wet, j04_free, h05_aisle | accept | from the checker's best window | |
| b08_gift | accept (window, crop) | 0.3–4.2 | sleeves widen at the bottom edge after 1.5 s: cropped (z 1.12, top-anchored) |
| c01_sit | accept (window) | 0.3–6.2 | feet splay after 6.3 s |
| c02_swell | RE-ROLL, then accept | 0.2– | take 1: bare toes through the shoe from 3.4 s, flats turned into sandals |
| c03_squeeze | accept (window, 0.80x) | 3.6–6.1 | toes through the shoes outside this window |
| c04_kick | RE-ROLL, then accept | 0.2–5.9 | take 1: a shoe flew out of frame, the other changed model |
| e01_board | accept (window) | 0.2–6.8 | |
| e02_nurse | accept (window, crop) | 1.3–4.6 | the cart rolls by itself behind her: framed waist-up (z 1.3) so the cart is out of the picture |
| f02_feet | accept (window) | 0.1–3.8 | ghost toe cap at 3.9 s |
| f03_archie | RE-ROLL, then accept (window) | 4.4–6.35 (0.77x; the shot starts 0.75 s later and f02 runs longer) | take 1: a tape-measure reel appeared on Archie's chest. Take 2 was refused by Veo ("might violate our policies", no charge); take 3: his mouth opens with red, off-model lips on and off until 4.2 s (found on the master sheet); clean from 4.4 s |
| g02_foam | accept (window) | 0.3–5.5 | a bare forearm shows at the frame edge after 5.7 s |
| g03_firm | accept (window) | 0.2–4.4 | |
| g04_tall | accept (window) | 0.3–4.6 | |
| h01_toes | RE-ROLL, then accept | 0.5– | take 1: photoreal skin, a foot lifting high toward the camera. New keyframe (first-person top view); still close to photoreal in the skin, listed in the delivery |
| h02_compare | accept (window) | 1.5–5.2 | |
| h03_evening | accept (window) | 0.2–5.2 | legs leave the footstool after 5.5 s |
| h04_caf | accept (window, 0.87x) | 0.0–1.75 | background figures appear from 1.8 s |
| h06_kitchen | accept (window) | 2.2–4.8 | |
| i01_tread | accept (window, 0.79x) | 0.1–2.3 | a third mitten from 2.4 s |
| i03_laces | RE-ROLL, then accept (window, 0.80x) | 0.1–2.8 | take 1: letters on the doormat, logo marks on a sock, shoe morph. New keyframe (plain mat, plain sock, cartoon hand) |
| i04_pull | RE-ROLL, then accept (window, 0.82x) | 0.1–4.2 | take 1: the shoe was simply on the foot at 1 s, no pull |
| j01_walk | accept (window) | 0.3–5.0 | |
| j02_travel | accept (window) | 0.2–2.3 | departure boards with text-like rows after 2.5 s |
| j03_heels | accept (window) | 4.4– | she squats and hops at 2.5–4.2 s |
| l02_month | accept (window) | 0.3–3.95 | torso twists at 4–5 s |

Keyframe re-rolls before any motion was paid for: h1_read x2 (invented "ARCHIE & CO." box labels; a three-panel strip), h1_care and b01_hop (standing where he had been sitting; a floating piece of tape), h3_lean x2 (no monitor and logo boxes; grey studio), b05_three (the shoe on Archie's feet: replaced by the style-test keyframe), g02_foam (insole upright, not pressed), j03_heels (split picture), k02_live (a second puppet in the background), g04_tall (re-run by mistake, 8 credits).

## After the master scan (two independent 3 fps scans of the Hook 1 master, 534 frames)
| clip | found | fix |
|---|---|---|
| d02_pair | both pairs fused and warped inside the gift boxes | RE-ROLL from a new keyframe: two whole shoes standing side by side, the burgundy one with a ribbon and a blank tag; clean 0.3– |
| d04_sixty | Archie's raised mitten had separate fingers | framed off the hand (z 1.42, right-anchored); no credits left for a re-sync |
| c03_squeeze | the mom's round-toe flats became pointed pumps | shot dropped; its line is carried by a closer framing of c02 (same shoes, continuous take, 0.85x) |
| f03_archie | red, off-model lips on Archie on and off until 4.2 s | window moved to 4.4–6.35 |
| i04_pull | sock toe through the shoe at 2.6–3.4 s | first window 0.1–2.5 (the pull); then from 5.0 s framed on her upper body (z 1.7), because a third shoe stands on the floor in that part of the clip (found on the final shot sheet) |
| i02_wet, l02_month, j01_walk, j02_travel, h06_kitchen | caption on the shoes | caption raised to y 1290 on those shots |
| L07 caption | "podiatrist-recommended arch" ran edge to edge | the word breaks at its hyphen (text376.cap486) |
Left in and listed in the delivery: the burgundy and black-purple shoes are not identical from close-up to close-up (collar height, lace layout, sole profile); the mom's sleeve is cable-knit in the lace close-up; she wears a scarf on the boardwalk; the teacher's belt shows in two of her five shots; blank stickers with tiny marks on some background boxes. No credits were left under the 3,000 cap to re-roll these.
