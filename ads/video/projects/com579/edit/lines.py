"""The brief's Spanish VO, word for word (Notion brief COM579), one row per original sentence with the English span (s) in COM472 H1.
say(k) = what is sent to the voice (numbers in words, Hoka spelled for eleven_v3); the caption text is always TXT[k]."""
ROWS = [
 # key, en_start, en_end, Spanish (brief)
 ("H1a", 0.00, 2.16, "Si eres una mujer de talla grande, esto es para ti."),
 ("H1b", 2.26, 5.30, "Probamos tenis reales en cuerpos reales, no en corredoras."),
 ("P1a", 5.52, 11.58, "Probamos Hoka Bondi, New Balance 990, Brooks Adrenaline, Skechers Memory Foam y Orthofeet."),
 ("P1b", 11.62, 13.08, "Todos fallaron bajo nuestro peso."),
 ("P1c", 13.18, 15.34, "La espuma de Hoka se aplastó en semanas."),
 ("P1d", 15.54, 18.12, "Los New Balance eran muy angostos y me apretaban los dedos."),
 ("P1e", 18.32, 20.30, "La suela de Brooks se despegó al mediodía."),
 ("P1f", 20.40, 24.06, "Y las plantillas de espuma de Skechers y Orthofeet se aplanaron en una hora."),
 ("P2a", 24.18, 28.22, "Estos tenis están hechos para corredoras livianas, no para mujeres de 250 libras."),
 ("P2b", 28.22, 33.28, "La espuma se aplasta cuando el cuerpo pesa más, así que tu talón aguanta cada paso en concreto duro."),
 ("P2c", 33.38, 37.28, "Y la punta angosta no sirve para pies anchos que se hinchan."),
 ("P3a", 37.32, 40.96, "Así que hicimos unos tenis especiales para mujeres con más peso y los pusimos a prueba."),
 ("P3b", 41.12, 47.32, "Cinco mujeres de más de 250 libras, todas con dolor de pies, usaron Comfortwear durante días completos de trabajo."),
 ("P3c", 47.50, 52.66, "Ya habían gastado cientos de dólares buscando unos que funcionaran y, créeme, no confiaban para nada."),
 ("P3d", 52.82, 53.56, "Esto fue lo que pasó."),
 ("P4a", 53.88, 58.26, "Hora 1: Se sienten estables y con buen soporte, pero mis Hokas también al principio."),
 ("P4b", 58.42, 60.50, "Hora 4: Siguen firmes, no duelen los pies."),
 ("P4c", 60.58, 63.20, "Hora 8: Las cinco terminaron sin dolor."),
 ("P4d", 63.34, 65.64, "Comfortwear aguantó firme todo el día."),
 ("P4e", 65.78, 69.30, "Un mes después, confirmaron que no se hundieron bajo su peso."),
 ("P4f", 69.38, 71.02, "Los siguen usando todos los días."),
 ("P5a", 71.12, 72.68, "Esto es lo que hace diferente a Comfortwear."),
 ("P5b", 72.94, 79.24, "Su plantilla con soporte de arco recomendado por podólogos mantiene su forma todo el día bajo mucho peso y mantiene tu cuerpo alineado."),
 ("P5c", 79.52, 83.68, "La suela curva acolchada absorbe el golpe del concreto para que no lo sufran tus rodillas ni tu espalda."),
 ("P5d", 83.80, 89.30, "La punta ancha de tela elástica le da espacio a tus dedos cuando tus pies se hinchan, dándote una base estable."),
 ("P5e", 89.60, 92.62, "La suela antideslizante te mantiene firme en pisos mojados."),
 ("P5f", 92.82, 95.86, "Y su diseño liviano reduce el esfuerzo en cada paso."),
 ("P6a", 96.06, 99.78, "Usé Hokas por dos años y cada par se aplastaba en tres meses."),
 ("P6b", 99.90, 103.16, "Llevo cuatro meses con Comfortwear y se sienten como el primer día."),
 ("P6c", 103.26, 105.82, "No sabía que existían tenis así para mujeres de nuestra talla."),
 ("P6d", 106.02, 109.22, "Las cinco pidieron quedarse con su par y ordenaron otro de repuesto."),
 ("P7a", 109.44, 112.60, "Más de 500,000 mujeres de talla grande ya hicieron el cambio."),
 ("P7b", 112.74, 116.76, "Prueba Comfortwear sin riesgo por 30 días con nuestra garantía de reembolso."),
 ("P7c", 116.94, 120.04, "Ahora mismo tienen hasta 40% de descuento, por menos de $60 y con envío gratis."),
 ("P7d", 120.26, 122.28, "Haz clic abajo para pedir los tuyos."),
]
HOOKS = {
 "H2a": "Si pesas más de 200 libras, esos tenis de más de $150 no aguantan tu peso.",
 "H2b": "Y lo comprobamos.",
 "H3a": "¿Eres mujer de talla grande y al final del día ya no aguantas los pies?",
 "H3b": "No eres tú, son tus tenis.",
}
TXT = {k: t for k, _, _, t in ROWS}; TXT.update(HOOKS)
SPAN = {k: (a, b) for k, a, b, _ in ROWS}
ORDER = [k for k, *_ in ROWS] + list(HOOKS)
REP = [("Hokas", "Hóhkas"), ("Hoka", "Hóhka"), ("990", "nueve noventa"), ("250", "doscientas cincuenta"), ("200", "doscientas"), ("$150", "ciento cincuenta dólares"),
       ("500,000", "quinientas mil"), ("40%", "cuarenta por ciento"), ("$60", "sesenta dólares"), ("30 días", "treinta días"),
       ("Hora 1:", "Hora uno:"), ("Hora 4:", "Hora cuatro."), ("Hora 8:", "Hora ocho."), ("Hora uno:", "Hora uno."), ("se hinchan", "se inchan")]
def say(k):
    t = TXT[k]
    for a, b in REP: t = t.replace(a, b)
    return t
if __name__ == "__main__":
    import re
    for k in ORDER:
        n = len(TXT[k].split()); a, b = SPAN.get(k, (0, 0))
        print(k, n, "w", f"{b-a:.2f}s" if b else "", f"{n/(b-a)*60:.0f} wpm needed" if b else "", "|", say(k))
    print("total words", sum(len(TXT[k].split()) for k, *_ in ROWS))
