# COM472 H1 (the original): breakdown for the Spanish version COM579

Source: the live English ad named on the brief (Samir's comment 2026-12-18: "COM472 H1, the live English ad (TOFV1_RE1, Meta ad ID 120251182880920335)"), pulled from the Atria link in that comment. 720x1280, 30 fps, 130.29 s, no repeated frames in the hook (mpdecimate 178 of 180).
Studied on 1 fps sheets of the whole ad, the hook at 5 fps, the ending at 6 fps, Whisper medium for the voice, OCR on every 3rd frame for the text.

## Quality bar
- A fast expert test ad: 69 shots in 120 s (median about 1.5 s), every shot literal to the line being said (the named shoe, the flattened insole, the five women), hard cuts, a few flash transitions at the hour stamps.
- One presenter (woman in navy scrubs and scrub cap, glasses, middle-aged) is on screen only in the first 5.4 s, as a cut-out bottom right over four backgrounds; she speaks the hook to camera. The rest is b-roll, AI scenes and UGC under her voice-over.
- Text: one caption system for the whole ad, plus a two-line title in the first 2.2 s, a big "60% OFF" + "FREE SHIPPING" ribbon on the last product shot and a Christmas Sale end card.
Three things our cut must also do: (1) keep every shot, in order, cut on the same words; (2) captions as labels of the same look in the same place, changing phrase by phrase with the voice; (3) the presenter's mouth follows the words in the hook.

## Voice
Woman, middle-aged, energetic, fast: about 190 wpm (336 words in 122.3 s incl. pauses). Median pitch 207 Hz (hook), 203 Hz (body), 10th percentile 150 Hz, range 14 semitones, spectral centroid ~1,230 Hz (Demucs vocals stem, `edit/voicetest.py`). One voice for the whole ad. Voice ends at 122.3 s; music alone to 130.3 s.

## Music
One bed under the whole ad, about 7 dB under the voice (vocals -18.0 dB RMS, bed -25.0 dB), rising to about -17.5 dB on the end card. Kept as the Demucs no_vocals stem.

## On-screen text
- Title, 0.00-2.17 s: two white boxes, line 1 black capitals "IF YOU'RE A BIGGER WOMAN" (box x 46-674, y 556-620 at 720 wide), line 2 red capitals "THIS ONE'S FOR YOU" (x 130-590, y 606-660); heavy sans (Open Sans ExtraBold matches).
- Captions, 2.17-117.9 s: 92 states. Black lower-case text on a white rounded label, TikTok Sans ExtraBold 52 px at 720 wide (78 px at 1080; matched letter by letter, overlap 0.78 against the next best 0.74), one label per line, side padding ~17 px, one-line label 79 px high (y 926-1005), two lines 129 px (y 901-1030), corner radius ~10 px, centred on x 360. Usual place y 965 (centre); eight states sit higher (y ~350, ~440, ~640, ~855) where the subject is low. They pop on and off with the phrase, no animation.
- Brand spellings in the captions: "Sk*chers" (twice); Hoka, New Balance, Brooks, Orthofeet ("Ortho feet"), ComfortWear spelled normally.
- 117.6-120.17 s: "60% OFF" (black heavy numerals, white outline, pops in) and a red "FREE SHIPPING" ribbon sliding in from the top right, over the hand flexing the sole.
- 120.17-130.29 s: end card "CHRISTMAS SALE", red ticket "60% OFF / HSA/FSA Eligible", three shoes, seal "30 DAYS MONEY BACK GUARANTEE", badge "FREE SHIPPING FOR ALL ORDERS", "SALE" ribbon, Christmas decoration; fades and zooms in over ~0.5 s.
- Text printed in the footage (left as footage): HOKA / BROOKS / "MAFATE 5" on the shoes, the whiteboard ("GREATER BALANCE SUPPORT", "HIGHER STABILITY", "ROCKER SOLE"), the $79.99 shelf tag, the scale display, the "FROM OUR LAB TO YOUR FEET" box, "ComfortWear" on the boxes.
- Logos: the original already blurs the S on the Skechers shoe (9.43-10.77 s) and a strip at 6.9-8.4 s; the Skechers box logo behind the hands in the same shot is readable ("SKEC") and is blurred in our cut. Every other logo stays sharp.

## Speaking mouths
Only the presenter, 0.00-5.40 s. The UGC women in the b-roll move their mouths in a few shots (47-53 s, 71-73 s, 94-95 s) but none of them is speaking the voice-over.

## Cut list (shot starts, s)
0.00, 2.17, 3.47, 4.50, 5.40, 6.90, 8.40, 9.43, 10.77, 11.57, 13.10, 14.03, 15.43, 18.37, 20.30, 22.60, 24.13, 25.27, 26.43, 28.30, 29.07, 30.53, 32.30, 33.33, 34.73, 35.93, 37.27, 41.07, 44.57, 47.40, 49.10, 50.63, 54.27, 56.57, 57.23, 57.77, 58.27, 60.53, 63.20, 65.73, 69.33, 71.10, 72.73, 74.03, 75.20, 76.57, 77.53, 79.30, 80.50, 82.20, 83.70, 85.27, 86.87, 89.37, 90.60, 92.77, 94.27, 95.97, 96.77, 97.80, 98.87, 99.87, 101.50, 103.20, 105.90, 112.73, 114.60, 116.87, 120.17

## Voice, sentence by sentence
- 0.00-2.16 If you're a bigger woman, this one's for you.
- 2.26-5.30 We test real shoes on heavy women, not runners.
- 5.52-8.20 We tested Hoka Bondi, New Balance 990,
- 8.56-10.82 Brooke's Adrenaline, Skechers Memory Foam,
- 10.90-11.58 and Orthofeet.
- 11.62-13.08 All failed under our weight.
- 13.18-15.34 Hoka's cushioning compressed within weeks.
- 15.54-18.12 New Balance were too narrow and squeezed my toes.
- 18.32-20.30 Brooke's sole ripped off by midday.
- 20.40-22.72 Skechers and Orthofeet Memory Foam insoles
- 22.72-24.06 flattened out in an hour.
- 24.18-26.34 These shoes are designed for lightweight runners,
- 26.64-28.22 not 250 pounds women.
- 28.22-30.46 The foam goes flat under heavier bodies,
- 30.64-33.28 so your heel takes every step on hard concrete.
- 33.38-35.92 And the narrow toe boxes are not made for women
- 35.92-37.28 with wifey that swell up.
- 37.32-40.00 So we made a shoe specifically for heavier women
- 40.00-40.96 and ran a test.
- 41.12-44.52 Five women over 250 pounds, all dealing with foot pain,
- 44.74-47.32 wore comfort wear OrthoStretch through full work days.
- 47.50-49.72 These women had spent hundreds trying to find
- 49.72-50.56 a shoe that works.
- 50.70-52.66 And honey, they were deeply skeptical.
- 52.82-53.56 Here's what happened.
- 53.88-54.24 Hour one.
- 54.34-56.54 These feel stable and supportive, Brenda said,
- 56.54-58.26 but so did my hokas at first.
- 58.42-58.98 Hour four.
- 59.06-59.62 Still firm.
- 59.74-60.50 Feet aren't aching.
- 60.58-63.20 By hour eight, all five finished pain-free.
- 63.34-65.64 Comfort wear held firm the entire day.
- 65.78-68.70 A month later, all confirmed the shoes hadn't collapsed
- 68.70-69.30 under their weight.
- 69.38-71.02 They're still wearing them every day.
- 71.12-72.68 Here's what made comfort wear different.
- 72.94-75.08 Podiatrist recommended arch support insole
- 75.08-77.50 holds its shape all day under heavy pressure,
- 77.62-79.24 keeping your body properly aligned.
- 79.52-81.30 Cushioned rocker sole takes the pounding
- 81.30-83.68 from the concrete so your knees and back don't.
- 83.80-86.04 Wide stretch-knit toe box gives your toes
- 86.04-87.76 room to spread as your feet swell,
- 88.06-89.30 creating a stable base.
- 89.60-91.44 Slip-resistant tread keeps you steady
- 91.44-92.62 on slick wet floors.
- 92.82-94.94 And a lightweight design means less strain
- 94.94-95.86 with every step.
- 96.06-97.70 I wore hokas for two years.
- 97.86-99.78 Every pair flattened in three months.
- 99.90-101.44 I'm four months into comfort wear
- 101.44-103.16 and they still feel like day one.
- 103.26-104.80 Didn't know shoes like this existed
- 104.80-105.82 for women our size.
- 106.02-108.14 All five asked to keep their test pairs
- 108.14-109.22 and ordered backups.
- 109.44-112.60 Over 500,000 heavier women have made the switch.
- 112.74-115.42 Try comfort wear shoes risk-free for 30 days
- 115.42-116.76 with our money-back guarantee.
- 116.94-120.04 Right now, you can get 60% off plus free shipping.
- 120.26-122.28 Click below before the holiday sale ends.

## Caption states (id, frames, time, words, label box at 720 wide)
- 0: 0-64 (0.00-2.17 s) IF YOU'RE A BIGGER WOMAN / THIS ONE'S FOR YOU [46, 556, 674, 658]
- 1: 65-103 (2.17-3.47 s) We test real shoes [108, 926, 612, 1005]
- 2: 104-134 (3.47-4.50 s) on heavy women [126, 926, 594, 1005]
- 3: 135-161 (4.50-5.40 s) not runners [195, 926, 525, 1005]
- 4: 162-178 (5.40-5.97 s) we tested [218, 926, 502, 1006]
- 5: 179-206 (5.97-6.90 s) Hoka Bondi [197, 925, 522, 1005]
- 6: 207-251 (6.90-8.40 s) New Balance 990 [122, 926, 598, 1005]
- 7: 252-282 (8.40-9.43 s) Brooks Adrenaline [110, 926, 610, 1005]
- 8: 283-322 (9.43-10.77 s) Sk*chers memory / Foam [106, 901, 611, 1031]
- 9: 323-346 (10.77-11.57 s) and Orthofeet [165, 926, 555, 1005]
- 10: 347-392 (11.57-13.10 s) all failed under our / weight [93, 901, 626, 1030]
- 11: 393-420 (13.10-14.03 s) Hoka's cushioning [110, 926, 609, 1006]
- 12: 421-462 (14.03-15.43 s) compressed within / weeks [94, 900, 624, 1031]
- 13: 463-504 (15.43-16.83 s) New Balance were / too narrow [99, 901, 621, 1030]
- 14: 507-550 (16.90-18.37 s) and squeezed my / toes [114, 900, 605, 1030]
- 15: 551-608 (18.37-20.30 s) Brooks sole ripped off / by midday [63, 901, 657, 1030]
- 16: 609-646 (20.30-21.57 s) Sk*chers and Ortho / feet [83, 901, 635, 1030]
- 17: 647-677 (21.57-22.60 s) memory foam insoles [69, 926, 651, 1005]
- 18: 678-723 (22.60-24.13 s) flattened out in an / hour [99, 900, 621, 1030]
- 19: 724-757 (24.13-25.27 s) these shoes are / designed [136, 901, 584, 1030]
- 20: 758-792 (25.27-26.43 s) for lightweight / runners [145, 901, 575, 1030]
- 21: 793-848 (26.43-28.30 s) not 250 pounds / women [137, 900, 580, 1030]
- 22: 849-917 (28.30-30.60 s) the foam goes flat / under heavier bodies [74, 289, 646, 418]
- 23: 918-968 (30.60-32.30 s) so your heel takes / every step [103, 901, 617, 1030]
- 24: 969-999 (32.30-33.33 s) on hard concrete [127, 926, 593, 1005]
- 25: 1000-1041 (33.33-34.73 s) and the narrow toe / boxes [90, 901, 630, 1030]
- 26: 1042-1077 (34.73-35.93 s) are not made for / women [123, 901, 597, 1030]
- 27: 1078-1117 (35.93-37.27 s) with wide feet that / swell up [91, 900, 629, 1030]
- 28: 1118-1174 (37.27-39.17 s) so we made a shoe / specifically [92, 900, 624, 1031]
- 29: 1175-1202 (39.17-40.10 s) for heavier women [102, 926, 618, 1006]
- 30: 1203-1231 (40.10-41.07 s) and ran a test [166, 926, 554, 1006]
- 31: 1232-1298 (41.07-43.30 s) five women over / 250lbs [131, 901, 589, 1030]
- 32: 1299-1336 (43.30-44.57 s) all dealing with foot / pain [80, 901, 640, 1030]
- 33: 1337-1388 (44.57-46.30 s) wore ComfortWear / Ortho Stretch [99, 900, 621, 1030]
- 34: 1389-1419 (46.30-47.33 s) through full work / days [112, 900, 608, 1030]
- 35: 1422-1472 (47.40-49.10 s) these women had / spent hundreds [109, 901, 606, 1030]
- 36: 1473-1518 (49.10-50.63 s) trying to find a shoe / that works [78, 901, 641, 1030]
- 37: 1519-1536 (50.63-51.23 s) and honey [211, 926, 509, 1005]
- 38: 1537-1582 (51.23-52.77 s) they were deeply / skeptical [116, 901, 604, 1030]
- 39: 1583-1606 (52.77-53.57 s) here's what / happened [187, 901, 533, 1030]
- 40: 1608-1626 (53.60-54.23 s) hour 1 [262, 926, 458, 1005]
- 41: 1628-1678 (54.27-55.97 s) this feels stable and / supportive [79, 901, 637, 1030]
- 42: 1679-1695 (55.97-56.53 s) Brenda said [194, 926, 527, 1005]
- 43: 1698-1746 (56.60-58.23 s) but so did my hokas / at first [80, 329, 640, 458]
- 44: 1748-1767 (58.27-58.93 s) hour 4 [262, 926, 458, 1005]
- 45: 1770-1791 (59.00-59.73 s) still firm [238, 926, 482, 1005]
- 46: 1792-1815 (59.73-60.53 s) feet aren't aching [118, 926, 602, 1005]
- 47: 1818-1839 (60.60-61.33 s) by hour 8 [223, 926, 497, 1005]
- 48: 1842-1894 (61.40-63.17 s) all five finished pain / free [78, 901, 639, 1030]
- 49: 1896-1971 (63.20-65.73 s) ComfortWear held / firm the entire day [101, 901, 619, 1030]
- 50: 1972-1997 (65.73-66.60 s) a month later [171, 926, 549, 1005]
- 51: 1998-2020 (66.60-67.37 s) all confirmed [177, 926, 543, 1005]
- 52: 2021-2058 (67.37-68.63 s) the shoes hadn't / collapsed [124, 901, 594, 1030]
- 53: 2059-2079 (68.63-69.33 s) under their weight [104, 926, 616, 1005]
- 54: 2080-2130 (69.33-71.03 s) they're still wearing / them every day [80, 901, 638, 1030]
- 55: 2133-2170 (71.10-72.37 s) here's what made / ComfortWear [108, 901, 610, 1031]
- 56: 2171-2181 (72.37-72.73 s) different [233, 926, 487, 1005]
- 57: 2182-2220 (72.73-74.03 s) podiatrist / recommended [161, 901, 559, 1030]
- 58: 2221-2255 (74.03-75.20 s) Arch Support insole [93, 926, 628, 1005]
- 59: 2256-2296 (75.20-76.57 s) holds its shape all / day [106, 901, 613, 1030]
- 60: 2297-2325 (76.57-77.53 s) under heavy pressure [66, 926, 654, 1005]
- 61: 2326-2378 (77.53-79.30 s) keeping your body / properly aligned [99, 901, 620, 1030]
- 62: 2379-2414 (79.30-80.50 s) cushioned rocker sole [64, 926, 655, 1005]
- 63: 2415-2465 (80.50-82.20 s) takes the pounding / from the concrete [89, 901, 629, 1030]
- 64: 2466-2510 (82.20-83.70 s) so your knees and / back don't [104, 900, 613, 1030]
- 65: 2511-2557 (83.70-85.27 s) wide stretch knit toe / box [70, 372, 649, 510]
- 66: 2559-2606 (85.30-86.90 s) gives your toes room / to spread [67, 380, 653, 510]
- 67: 2607-2634 (86.90-87.83 s) as your feet swell [118, 927, 602, 1005]
- 68: 2635-2679 (87.83-89.33 s) creating a stable base [62, 927, 658, 1005]
- 69: 2681-2717 (89.37-90.60 s) slip resistant tread [103, 926, 617, 1005]
- 70: 2718-2781 (90.60-92.73 s) keeps you steady on / slick wet floors [75, 901, 643, 1030]
- 71: 2783-2827 (92.77-94.27 s) and a lightweight / design means [111, 901, 607, 1030]
- 72: 2829-2877 (94.30-95.93 s) less strain with every / step [62, 901, 657, 1030]
- 73: 2879-2902 (95.97-96.77 s) I wore hokas [176, 926, 543, 1005]
- 74: 2903-2933 (96.77-97.80 s) for 2 years [208, 926, 512, 1005]
- 75: 2934-2965 (97.80-98.87 s) every pair flattened [91, 926, 629, 1005]
- 76: 2967-2995 (98.90-99.87 s) in 3 months [193, 926, 528, 1005]
- 77: 2996-3044 (99.87-101.50 s) I'm 4 months into / ComfortWear [107, 574, 610, 705]
- 78: 3045-3077 (101.50-102.60 s) and they still feel like [55, 593, 652, 682]
- 79: 3078-3095 (102.60-103.20 s) day 1 [275, 601, 445, 679]
- 80: 3096-3144 (103.20-104.83 s) didn't know shoes / like this existed [104, 901, 614, 1030]
- 81: 3145-3176 (104.83-105.90 s) for women our size [98, 926, 622, 1005]
- 82: 3177-3245 (105.90-108.20 s) all five asked to keep / their test pairs [65, 901, 653, 1030]
- 83: 3246-3279 (108.20-109.33 s) and ordered backups [75, 926, 645, 1005]
- 84: 3281-3322 (109.37-110.77 s) over 500,000 [174, 819, 545, 900]
- 85: 3323-3347 (110.77-111.60 s) heavier women [147, 819, 573, 899]
- 86: 3348-3381 (111.60-112.73 s) have made the switch [52, 819, 657, 898]
- 87: 3384-3418 (112.80-113.97 s) try ComfortWear / shoes [121, 901, 599, 1030]
- 88: 3419-3437 (113.97-114.60 s) risk free [239, 926, 481, 1005]
- 89: 3438-3462 (114.60-115.43 s) for 30 days [201, 926, 519, 1005]
- 90: 3465-3505 (115.50-116.87 s) with our money back / guarantee [67, 901, 652, 1030]
- 91: 3506-3522 (116.87-117.43 s) right now [221, 926, 499, 1005]
- 92: 3523-3537 (117.43-117.93 s) you can [245, 926, 474, 1005]
