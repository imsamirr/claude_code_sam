date: 2026-12-06
task: COM391 (Spanish version of COM320), v2
source: user, chat in the dispatcher thread (read in that thread's transcript, 16:40 UTC), after being told the provided Spanish has a 40 % offer line, a Black Friday hook and a last line cut off mid-word
quote: "Can you translate it yourself to 60% off and holiday sale. Ill let you use Stefanbrain to adjust it"
fix (StefanBrain, chat_be96c9b4c9c34ac7a47a0fc99def52af, run_341ef0c4e072442a8bdf6ce6b9fe729c; asked for the smallest change to the strategist's wording):
  - offer line: "Ahora mismo, ComfortWear tiene un 40 % de descuento, envío gratis y 30 días para probarlas." -> "Ahora mismo, por la venta navideña, ComfortWear tiene un 60 % de descuento, envío gratis y 30 días para probarlas."
  - hook 3: "...estás esperando al Black Friday para comprarte unos tenis..." -> "...estás esperando a la venta navideña para comprarte unos tenis..."
  - last line (cut off at "...empacar o"): -> "Después de todo lo que probamos, creemos que nunca vas a empacar otra cosa."
  - graphics follow the same offer in the original's design: sticker "40% OFF" -> "60%" with "DESCUENTO" under the percent sign; end card "TAKE ADVANTAGE OF DISCOUNTS" -> "APROVECHA LOS DESCUENTOS", "40% OFF SITEWIDE" -> "60% DE DESCUENTO EN TODO".
  - every other provided line is unchanged, including "No les dolían los pies. Cero dolor." (reported as a claims flag).
rule: When a provided Spanish line names an offer that is no longer current, or is cut off, StefanBrain adjusts that line with the smallest change to the provided wording; the delivery shows each one as provided -> as voiced. Graphics that carry the offer change with it. (Already in SKILL.md "Words", commit 9f8c2f6.)
editor's note: changing the number on a burned-in sticker means redrawing the figure (the "4" was painted out and a "6" drawn in the same heavy black with the white outline); it is the one place in v2 where a non-word part of a graphic differs from the original.
scope: spanish
