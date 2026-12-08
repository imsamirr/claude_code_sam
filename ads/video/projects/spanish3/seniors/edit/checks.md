# Seniors Spanish: checks (spanish-ads step 7), measured on SPANISH3_Seniors_ES_final.mp4

| # | Check | Result | Pass |
|---|---|---|---|
| 1 | Cut list beside the original | original 96 cuts / 4470 frames; Spanish 101 cuts / 4470 frames; 96 of the original cuts found at the same frame (±1); extra cut points [465, 836, 2668, 3876]. No span stretched: the picture is the original frame for frame. | yes |
| 2 | Text elements beside the original | side-by-side sheets build/qa/sheet_en_*.jpg / sheet_es_*.jpg; every caption keeps its English position, line count and timing (es_elements.json); resized: see render log | see sheets |
| 3 | OCR of the finished cut for leftover English (every 5th frame) | 7 hits, listed below | see list |
| 4 | Whisper transcription of each Spanish sentence vs StefanBrain's words | median word match 1.00; below 0.85: 8 (listed below; most are numbers and HSA/FSA read out as words) | see list |
| 5 | Voice gender and tone | same gender as the original; pitch and choice in edit/voice.md; **not confirmed by ear** | by measurement |
| 6 | Music and loudness | original -17.4 LUFS, Spanish -19.5 LUFS; original music+effects stem kept as is (-31.1 LUFS), Spanish voice set to the original voice stem's loudness (-17.5 LUFS) | CHECK |
| 7 | Whole cut beside the original | sheets as in 2; differences are only the voice and the text (graphics listed in the delivery) | see sheets |

Timing: 29 of 31 sentences sped up (atempo up to 1.15); the latest a Spanish sentence starts after its English one: 0.80 s; picture not slowed anywhere.

## Sentences whisper heard differently (check 4)

- SEN01 (0.78): heard "¿Qué zapatos compro para mi mamá de 68?"
- SEN04 (0.25): heard "Comfort where last DNA."
- SEN05 (0.83): heard "y Comfort Wear tiene venta navideña, 60 % de descuento en todo el sitio."
- SEN14 (0.67): heard "Dos pares con 60 % de descuento."
- SEN16 (0.73): heard "Mujeres que pasan de 8 a 10 horas de pie, sobrepisos duros del inolio y concreto, casi sin poder sentarse."
- SEN19 (0.73): heard "Por eso, ComfortWare funciona perfecto."
- SEN27 (0.80): heard "Venta navideña Comfort Wear, 60 % de descuento en todo el sitio."
- SEN29 (0.83): heard "que lo sucede diario un mes entero en sus caminatas más largas."

## OCR hits (check 3), grouped

Expected footage text: 71-72 s: classroom whiteboard writing (footage).

- 71.0-71.2 s (2x), y≈600: uort that Connect2
- 71.0-71.0 s (1x), y≈660: The dog rurs, The dog jumps
- 71.5-71.5 s (1x), y≈600: that Connect2]
- 71.5-71.5 s (1x), y≈660: The dog jumps
- 71.7-71.7 s (1x), y≈600: that Connect2
- 71.7-71.7 s (1x), y≈660: The dog Jumps
