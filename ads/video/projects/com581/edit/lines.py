"""COM581 words. The Spanish is Mica's, word for word (brief page COM581). SEG maps every burned-in caption state of COM494 H3
(reference/capstates.json, index k) to the Spanish words spoken over that picture. TAKES groups states into one voice take per sentence.
say() spells numbers, prices and brand words for the voice only (spanish-ads step 3); captions keep the brief's spelling."""
import re
SEG = {
 0: "El peor error que puedes cometer en Disney este Año Nuevo", 1: "es empacar tenis para correr.",
 2: "No vas a salir", 3: "a trotar.", 4: "Vas a estar atrapada en filas de dos horas", 5: "sobre concreto", 6: "por 12 horas seguidas.",
 7: "Probamos los tenis más populares", 8: "que la gente empaca", 9: "para ver cuáles aguantan de verdad.",
 10: "Primero,", 11: "los Nike Air Max,", 12: "alrededor de $130.", 13: "Parecen la opción obvia,", 14: "pero Nike los diseñó",
 15: "para pistas de correr y pisos de gimnasio,", 16: "no para el concreto de un parque.", 17: "La punta es angosta:",
 18: "perfecta para entrenar 45 minutos,", 19: "brutal para las multitudes de Año Nuevo.", 20: "Para la hora cinco,",
 21: "los dos probadores ya andaban buscando", 22: "una banca libre.", 23: "No sentían los pies cansados.", 24: "Los sentían molidos.",
 25: "Después, los On Cloud, $180.", 26: "Ligeros y bonitos", 27: "en el lobby del hotel,", 28: "pero mira esa punta.",
 29: "Se cierra en forma", 30: "de triángulo muy marcado.", 31: "En días largos de parque en Año Nuevo,", 32: "tus pies se hinchan.",
 33: "Para la hora del almuerzo,", 34: "después de dos filas eternas,", 35: "ya aprietan tanto que duelen,", 36: "y todavía te falta",
 37: "otro parque", 38: "antes de los fuegos artificiales.",
 39: "Luego probamos los Hoka,", 40: "alrededor de $165.", 41: "Las primeras dos horas", 42: "se sienten increíbles.",
 43: "Pero esa espuma tan gruesa", 44: "está hecha para absorber el impacto", 45: "hacia adelante.",
 46: "Sobre adoquines y pasillos llenos de gente,", 47: "el pie se te va", 48: "de lado,", 49: "y una espuma tan alta te da",
 50: "cero estabilidad lateral.", 51: "Además, pesan bastante.", 52: "Para la hora siete,", 53: "cargar ese peso extra",
 54: "durante más de 20,000 pasos", 55: "hizo que a nuestros probadores les dolieran", 56: "más las rodillas que los propios pies.",
 57: "Siguen los Brooks Ghost, $140.", 58: "Acolchados y bien hechos,", 59: "pero aquí está el error:", 60: "que un tenis se sienta cómodo",
 61: "al caminar", 62: "no significa que aguante", 63: "estar parada en una fila.", 64: "Ir a Disney en Año Nuevo es quedarte quieta",
 65: "sobre concreto duro", 66: "por 90 minutos seguidos.", 67: "En una fila que no avanza,", 68: "esa espuma suave se aplasta",
 69: "bajo tu peso", 70: "y los arcos te empiezan a arder.",
 71: "Y después, los Skechers,", 72: "alrededor de $90.", 73: "Accesibles, ligeros,", 74: "y el memory foam se siente",
 75: "comodísimo al principio.", 76: "Pero el memory foam se aplana por completo", 77: "bajo tu peso en cuestión de horas.",
 78: "Para media tarde,", 79: "ya estás parada sobre goma dura", 80: "y plana,", 81: "sin nada de soporte en el arco.",
 82: "Es lo peor que le puedes hacer", 83: "a tu fascia plantar.",
 84: "Entonces probamos Comfortwear,", 85: "por menos de $60,", 86: "y la prueba dejó de ser", 87: "una competencia.",
 88: "Comfortwear no está hecho para atletas.", 89: "Está diseñado para enfermeras", 90: "y viajeros cuyos pies",
 91: "tienen que sobrevivir a la vida real.", 92: "La suela protege contra el concreto duro", 93: "sin sentirse rígida.",
 94: "La punta es ancha,", 95: "para que tus dedos se acomoden de forma natural", 96: "cuando el pie se hincha.",
 97: "Y el soporte estructural del arco", 98: "no se vence a las 2 de la tarde:", 99: "te sigue sosteniendo firme", 100: "a la hora diez.",
 101: "Después de 20,000 pasos", 102: "entre la gente en Año Nuevo,", 103: "todos dijeron", 104: "lo mismo:", 105: "no les dolieron los pies.",
 106: "No menos,", 107: "cero dolor.", 108: "Así no cortas", 109: "el día antes", 110: "ni te quedas en una banca",
 111: "mientras los demás se suben a los juegos.", 112: "Estás ahí", 113: "con tu familia", 114: "hasta los", 115: "fuegos artificiales.",
 116: "En este momento,", 117: "Comfortwear tiene", 118: "hasta un 40% de descuento", 119: "con envío gratis,", 120: "a menos de $60 el par.",
 121: "Califican para HSA y FSA,", 122: "y tienen una garantía completa de 30 días para probarlos.", 123: "Úsalos en tus días más pesados",
 124: "antes del viaje.", 125: "Si no sientes tus pies", 126: "completamente distintos,", 127: "los devuelves y listo.",
 128: "Toca abajo para pedir", 129: "tu par hoy.",
}
# one take per sentence: key -> states
TAKES = {"H1": [0, 1], "P1a": [2, 3], "P1b": [4, 5, 6], "P1c": [7, 8, 9], "P2a": [10, 11, 12], "P2b": [13, 14, 15, 16], "P2c": [17, 18, 19],
 "P2d": [20, 21, 22], "P2e": [23, 24], "P3a": [25], "P3b": [26, 27, 28], "P3c": [29, 30], "P3d": [31, 32], "P3e": [33, 34, 35, 36, 37, 38],
 "P4a": [39, 40], "P4b": [41, 42], "P4c": [43, 44, 45], "P4d": [46, 47, 48, 49, 50], "P4e": [51], "P4f": [52, 53, 54, 55, 56],
 "P5a": [57], "P5b": [58, 59, 60, 61, 62, 63], "P5c": [64, 65, 66], "P5d": [67, 68, 69, 70], "P6a": [71, 72], "P6b": [73, 74, 75],
 "P6c": [76, 77], "P6d": [78, 79, 80, 81], "P6e": [82, 83], "P7a": [84, 85, 86, 87], "P7b": [88], "P7c": [89, 90, 91], "P7d": [92, 93],
 "P7e": [94, 95, 96], "P7f": [97, 98, 99, 100], "P8a": [101, 102, 103, 104, 105], "P8b": [106, 107], "P8c": [108, 109, 110, 111],
 "P8d": [112, 113, 114, 115], "P9a": [116, 117, 118, 119, 120], "P9b": [121, 122], "P9c": [123, 124], "P9d": [125, 126, 127], "P9e": [128, 129]}
HOOKS = {"H2": ["Recibir el Año Nuevo en Disney es mágico,", "hasta que a las once de la noche ya no aguantas estar parada.", "Y los tenis para correr no están hechos para eso."],
         "H3": ["¿Hoka, On Cloud o Nike", "para Disney en Año Nuevo?", "Error caro."]}
ORDER = list(TAKES)
def text(k): return " ".join(HOOKS[k]) if k in HOOKS else " ".join(SEG[s] for s in TAKES[k])
NUM = [("$130", "ciento treinta dólares"), ("$180", "ciento ochenta dólares"), ("$165", "ciento sesenta y cinco dólares"), ("$140", "ciento cuarenta dólares"),
       ("$90", "noventa dólares"), ("$60", "sesenta dólares"), ("12 horas", "doce horas"), ("45 minutos", "cuarenta y cinco minutos"), ("20,000", "veinte mil"),
       ("90 minutos", "noventa minutos"), ("las 2 de", "las dos de"), ("40%", "cuarenta por ciento"), ("30 días", "treinta días"),
       ("HSA y FSA", "hache ese a y efe ese a"), ("Hoka", "Hóhka")]
def spell(t):
    for a, b in NUM: t = t.replace(a, b)
    return t
def say(k): return spell(text(k))
def norm(t):
    return [w for w in (re.sub(r"[^a-z0-9áéíóúñü]", "", x) for x in spell(t).lower().split()) if w]
if __name__ == "__main__":
    for k in ORDER + list(HOOKS): print(k, "|", say(k))
    print(sum(len(say(k)) for k in ORDER + list(HOOKS)), "chars", sum(len(norm(text(k))) for k in ORDER), "body words")
