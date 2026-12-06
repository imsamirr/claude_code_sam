# COM391 v2 checks (spanish-ads skill, step 7) — H1; H2 and H3 share the body

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside the original's | 157 of 158 original cuts found at their mapped place in the Spanish cut (±2 frames); cuts in the Spanish cut that the original does not have: 0. Same shots, same order (the picture is the original file, frame for frame). 28 sentences have their picture slowed (list below); total length 3:53.63 -> 4:27.57 (+33.9 s). |
| 2 | Text elements, original beside Spanish | 208 caption labels, each at the original label's centre, height, font (Montserrat Bold 75 px), box style, line count and on/off frame. Boxes wider than the original's because the Spanish is longer: 177 of 280 (never narrower, so no English shows). Font reduced to fit the frame width: 18 labels (list below). Lower third, sticker and end card rebuilt on the original frames. Looked at: build/look/v2s_*.jpg (1 frame per 2 s) and build/look/chk2_*.jpg (original beside Spanish). |
| 3 | OCR of the finished cut for leftover English (qa_english.py, every 5th frame) | none. 4 hits, none a caption: the Comfort Wear logo on the end card and a plaque that is part of the original footage |
| 4 | Transcription of the Spanish voice against the provided words | 723 of 758 words matched by whisper (small). Differences (provided -> heard): "ocho nueve" -> "8 9"; "diez" -> "10"; "siete" -> "7"; "ciento treinta" -> "130"; "cuarenta y cinco" -> "45"; "cinco" -> "5"; "siguen" -> "sigan"; "ciento ochenta" -> "180"; "joka" -> "yoka"; "ciento sesenta y cinco" -> "165"; "joka" -> "yoka"; "siete" -> "7"; "ciento cuarenta" -> "140"; "parecen" -> "parece"; "siguen" -> "sigan"; "sketchers" -> "skechers"; "noventa" -> "90"; "viscoelastica" -> "biscoelastica"; "sesenta" -> "60"; "sigues" -> "sigue"; "sesenta por ciento" -> "60"; "envio gratis" -> "en biogratis"; "treinta" -> "30". Numbers come back as digits and brand names respelled; read the list for real slips. |
| 5 | Voice gender and tone | Male, like the original (ElevenLabs premade voice Roger, eleven_v3, language es). NOT confirmed by ear: I cannot listen. Whether it sounds like a native US-Latino speaker needs a person's ear. |
| 6 | Music and loudness | Same bed: the original's own music-and-effects stem at its original level, slowed only under the slowed sentences so it stays with the picture. Voice level set to the original voice's (-19.5 LUFS original voice stem, -19.5 LUFS Spanish voice). Whole mix -16.5 LUFS original, -16.5 LUFS Spanish. Not checked by ear. |
| 7 | Whole cut beside the original | Contact sheets of the whole Spanish cut read against the original's (build/ref/H1_sheet_*.jpg): same shots in the same order. Differences other than voice and text: the slowed sentences; two small blur patches on Skechers wordmark fragments at 2:09.9-2:11.6 (the user's Skechers rule; the original left them readable); the doctor's lips still form the English words on his three shots. |

## Slowed sentences (picture speed = 1/k)
| row | original span | k | seconds added |
|---|---|---|---|
| H1 | 0:00.00-0:02.87 | 1.03 | 0.09 |
| B01 | 0:02.87-0:07.33 | 1.06 | 0.28 |
| B02 | 0:07.33-0:16.10 | 1.12 | 1.08 |
| B03 | 0:16.10-0:20.33 | 1.34 | 1.43 |
| B04 | 0:20.33-0:24.00 | 1.15 | 0.56 |
| B05 | 0:24.00-0:28.40 | 1.58 | 2.56 |
| B06 | 0:28.40-0:34.07 | 1.06 | 0.32 |
| B07 | 0:34.07-0:39.50 | 1.46 | 2.50 |
| B08 | 0:39.50-0:46.20 | 1.00 | 0.01 |
| B09 | 0:46.20-0:54.97 | 1.11 | 0.92 |
| B11 | 1:02.97-1:10.47 | 1.29 | 2.17 |
| B12 | 1:10.47-1:15.27 | 1.86 | 4.11 |
| B14 | 1:23.13-1:26.43 | 1.32 | 1.07 |
| B16 | 1:37.50-1:41.60 | 1.24 | 0.99 |
| B17 | 1:41.60-1:49.93 | 1.33 | 2.79 |
| B18 | 1:49.93-1:55.80 | 1.10 | 0.56 |
| B19 | 1:55.80-2:01.10 | 1.13 | 0.69 |
| B20 | 2:01.10-2:07.57 | 1.20 | 1.32 |
| B21 | 2:07.57-2:15.17 | 1.12 | 0.89 |
| B24 | 2:34.40-2:40.73 | 1.26 | 1.64 |
| B25 | 2:40.73-2:46.87 | 1.03 | 0.18 |
| B26 | 2:46.87-2:54.47 | 1.09 | 0.66 |
| B27 | 2:54.47-3:01.70 | 1.21 | 1.54 |
| B28 | 3:01.70-3:09.03 | 1.26 | 1.90 |
| B29 | 3:09.03-3:16.27 | 1.05 | 0.38 |
| B31 | 3:19.80-3:30.23 | 1.01 | 0.15 |
| B32 | 3:30.23-3:35.97 | 1.35 | 2.03 |
| B33 | 3:35.97-3:43.23 | 1.16 | 1.14 |

## Labels with reduced font
| # | English | Spanish | px |
|---|---|---|---|
| 15 | the 7 most popular / shoes | los siete modelos de calzado más populares entre | 68 |
| 42 | The toe box is narrow | Son estrechas en la punta. Para | 62 |
| 43 | fine for a 45-minute run | correr 45 minutos, está bien. Para | 58 |
| 44 | brutal for a full day of / sightseeing | pasar todo el día recorriendo el parque, es otra historia | 67 |
| 45 | brutal for a full day of / sightseeing | pasar todo el día recorriendo el parque, es otra historia | 67 |
| 46 | brutal for a full day of / sightseeing | pasar todo el día recorriendo el parque, es otra historia | 67 |
| 76 | But here's how | Pero ahí está el truco con las | 67 |
| 77 | Hokas fool you | Hoka. La espuma se siente bien | 61 |
| 78 | Hokas fool you | Hoka. La espuma se siente bien | 61 |
| 79 | Going straight down | cuando el impacto va directo | 67 |
| 80 | like when you're running | hacia abajo, como al correr | 72 |
| 81 | on a flat road | sobre una superficie plana | 73 |
| 170 | And the arch support | Y el soporte del arco sigue | 74 |
| 171 | doesn't quit at 2pm | ahí después de las dos de la | 70 |
| 179 | our testers all said the / same thing | todos los que las probaron dijeron lo mismo | 73 |
| 193 | Right now | Ahora mismo, por la venta | 74 |
| 194 | ComfortWear is | navideña, ComfortWear tiene un | 59 |
| 195 | and you get 30 days | 60 % de descuento, envío gratis | 61 |

## English lip movement kept (picture untouched)
0:00-0:02.9 (H1 opening, small doctor bottom left), 0:16.2-0:20.5 and 2:28.8-2:34.5 in the original's time (doctor full screen).
