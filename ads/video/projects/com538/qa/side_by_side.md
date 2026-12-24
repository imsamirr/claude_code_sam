# COM538 v1: reference-match gate (reference m940561661936635 vs our H1)

Sheets: `qa/sbs_1_hook.jpg` ... `qa/sbs_6_close.jpg` (reference on top, ours below, 1 frame per 2 s). Our shots are our own; the rows compare editing quality, transitions and pacing.

| Section | Reference picture | Our picture | Transition and finish as good? | Literal to the VO noun? | Caption over the subject? |
|---|---|---|---|---|---|
| Hook (ref 0-12.5 s, ours 0-12.7 s) | expert, one take 10.6 s, then host | host, one take 12.7 s with jump-zooms at 3.2 / 6.9 / 11.0 s, then Dr. Paul | yes: same camera type (phone on tripod, medium shot, studio, boom mic), hard cut to the second speaker | n/a (presenter) | no (caption on the table, under hands and mic) |
| Problem (ref 12.5-47 s, ours 12.7-39.6 s) | expert, rival shoes each as its own model, fall, ankle, expert recap | Dr. Paul, Hoka out of its box, plus-size woman at the castle, walking on concrete, Dr. Paul "compression", runner, Hoka on a plus-size woman, park crowd, host, queue, host | yes: hard cuts on the phrase, UGC mixed with presenters, no grade jump | yes (thick running shoes = Hoka; plus-size woman; concrete; runner; standing in line = a park queue) | no |
| Mechanism (ref 47-91 s, ours 39.6-57.9 s) | heel close, lunge, spine animation, pain shots, foam close, list burst | Dr. Paul, Hoka heel under load, bare arch flattening, worn Hoka sole, Hoka front, heavy steps on asphalt, red ankles on pavement, Dr. Paul, hotel pool | yes | yes (foam = Hoka heel; arch = an arch; asphalt; hotel pool) | no after reframing (heel shot z 1.25, ankle shot z 1.25) |
| Criteria (ref 91-108 s, ours 57.9-88.3 s) | host, product on foot with overlay, product closes | host, Dr. Paul, our insole, hand pressing our arch, anatomy overlay in our shoe, knit upper, toes moving in the knit, swollen leg, sun umbrellas, sole held up, wet floor | yes; product shown unnamed before the reveal as the reference does | yes | no |
| Brand (ref 108-116 s, ours 88.3-107.9 s) | expert names the brand, 7 s on camera | host asks, Dr. Paul holds our navy shoe and names it (4.1 s + punch-in), packing, insole pulled out, heel, walking | yes; the reveal is an action (the shoe in his hand) | yes | no (shoe sits above the caption) |
| Close (ref 116-128 s, ours 107.9-147 s) | players, host, expert, woman holding the shoe; no end card | host objection, tired woman on a park bench, Dr. Paul, our shoe walking, sole press, flat insoles, Dr. Paul guarantee, walking, the bag in its box, end card | yes | yes | no; none over the end card |

Differences from the reference, each by a higher rule: captions 84 px not ~60 px (floor); caption band y 1470 not ~1267 (keeps shoes and hands clear); end card CW_Endcard_2 (user rule 2026-12-21); host speaks the hook (the brief's script).

## Numbers
| | median shot | b-roll share of body | cards | caption |
|---|---|---|---|---|
| Reference | 1.83 s (10 % under 1 s) | 55 % | 0 | ~60 px, y ~1267, white, no box |
| Ours H1 / H2 / H3 (from the EDL) | 1.90 / 1.87 / 1.83 s | 62 % | 0 (+ the user's end card) | 84 px, y 1470, white, no box |
| COM284_HO1 (top spender of the nearest style) | 1.67 s | 78 % | 0 | 83 px boxes, y ~1320 |
Median within +-25 % of the reference: yes (+4 %). Music: reference none, ours none.

## Soft-metrics gate (the reference does otherwise on a, b, d)
- (a) Frame 1 persona in motion in the angle's place: NO by format. The reference opens on a presenter talking; ours opens on the plus-size host talking. H2 and H3 reach the shoes / the park at 4.8 s / 2.0 s.
- (b) Expert keyed in a corner: not used (the reference has full-frame presenters only). Faces sit at 30-35 % of the height, heads, shoulders and hands inside the 4:5 crop.
- (c) First cut 2.0-2.8 s: H1 3.18 s (jump-zoom; the reference holds 10.6 s), H2 2.26 s, H3 2.02 s (cut to Main Street). Listed for the user: H1 is the reference-faithful hook, H2/H3 the faster ones.
- (d) Hook text: none (the reference has none); spoken words are captioned from 0 s.
- (e) Hook read <= 175 wpm: H1 175, H2 178, H3 176 (Whisper medium; H2 and H3 are 3 and 1 over). Body 169 wpm (<= 190).
- (f) Expert returns full frame at each turn: yes, Dr. Paul 8 times in the body, the host 6 times.
- (g) Brand after the teardown: named at 92.7 s of 147 s (63 %); shown unnamed from 67 s.

## Text gate
`qa/ocr_H1.txt` etc.: the only text on screen besides our captions is printed brand words on shoes and packaging (HOKA, ComfortWear, Brooks, On) and the end card.

## Generated-asset gate
19 kling/ai-avatar-pro clips: 1072x1920, 30 fps, 6.4-7.4 Mbps, jump scan clean (max frame difference 2.5-6.5, no frame over 4x the median and 8), no scene cuts. Pool clip (veo3_lite 1080x1920, 24 fps): no scene cut, jump scan clean, interpolated to 30 fps. Sources under 1080 wide: brewsandqueues (576), christinemillana4 OK (1080), stylewitheugenia not used; the 576 clip gets Lanczos + unsharp in the render.

# v2 (2026-12-24)
Sheets re-made by `edit/sbs.py` on COM538_H1_v2; hook sheets `build/v2_hooks_final.jpg`, body `build/v2_body.jpg` (viewed).
| | median shot | under 1 s | b-roll share of body | first cut | cuts in first 10 s | longest presenter hold |
|---|---|---|---|---|---|---|
| Reference | 1.83 s | 10 % | 55 % | 10.6 s | | |
| H1 v2 | 1.70 s | 2 % | 61 % | 3.60 s | 3 | 7.2 s |
| H2 v2 | 1.67 s | 2 % | 61 % | 1.50 s | 3 | 7.2 s |
| H3 v2 | 1.67 s | 2 % | 61 % | 1.92 s | 4 | 7.6 s |
Median within +-25 % of the reference: yes (-7 to -9 %). Presenters held static (no punch-ins); both singles come from one studio master. Hook reads (voice gate): H1 163, H2 155, H3 196 wpm (H3 allowed against the reference's 222). Text gate (OCR 2 fps, all three masters): brand words on shoes and bags, a Main Street marquee sign; nothing else. Loudness -15.3 LUFS x3, 1080x1920, 30 fps. Jump scan clean on 16 lip-sync clips; two clips had generated subtitles, patched (see README).
