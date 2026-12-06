"""Brief rows (Spanish verbatim from the Notion brief, Mica) mapped to the English original's time spans (COM320_HO1, whisper word times).
src: 'brief' = strategist's Spanish, 'SB' = StefanBrain (line missing/out of date in the brief)."""
ROWS = [  # id, EN start (s), Spanish, source, avatar on screen
 ("H1", 0.00, "Si vas a viajar a Disney, tienes que ver esto.", "brief"),
 ("B01", 2.867, "Cuando recorres Epcot, Magic Kingdom o Animal Kingdom, no solo estás caminando.", "brief"),
 ("B02", 7.36, "Caminas por calles empedradas, subes escaleras, haces filas y pasas por terrenos irregulares durante ocho, nueve y a veces hasta diez horas seguidas.", "brief"),
 ("B03", 16.18, "Así que pusimos a prueba los siete modelos de calzado más populares entre quienes viajan a Disney.", "brief"),
 ("B04", 20.48, "Empezamos con las Nike Air Max, que cuestan unos $130.", "brief"),
 ("B05", 24.00, "Parecen la opción obvia, ¿verdad? Son cómodas para estar en casa y se ven lo suficientemente bien para salir a cenar.", "brief"),
 ("B06", 28.34, "Nike las diseñó para pistas de atletismo y pisos de gimnasio, no para las calles empedradas de Disney.", "brief"),
 ("B07", 34.24, "Son estrechas en la punta. Para correr 45 minutos, está bien. Para pasar todo el día recorriendo el parque, es otra historia.", "brief"),
 ("B08", 39.54, "A las cinco horas, las dos personas que las probaron ya buscaban dónde sentarse. Tenían los pies destrozados.", "brief"),
 ("B09", 46.66, "Siguen las On Cloud, de $180. Son ligeras y se ven bien, pero fíjate en la punta. Tiene forma triangular y deja poco espacio para los dedos.", "brief"),
 ("B10", 55.00, "Para la hora del almuerzo, ya te aprietan muchísimo. Y todavía te queda otro parque por recorrer.", "brief"),
 ("B11", 63.04, "Después probamos las Hoka, las de suela gruesa, que cuestan unos $165. La verdad, durante las primeras dos horas se sintieron muy cómodas.", "brief"),
 ("B12", 70.50, "Pero ahí está el truco con las Hoka. La espuma se siente bien cuando el impacto va directo hacia abajo, como al correr sobre una superficie plana.", "brief"),
 ("B13", 75.28, "Sobre los adoquines, el pie se inclina de un lado a otro con cada paso, y toda esa espuma apenas te da apoyo para ese movimiento.", "brief"),
 ("B14", 83.20, "De hecho, tienes menos estabilidad que con un zapato de suela más plana.", "brief"),
 ("B15", 86.32, "Además, pesan casi el doble que un zapato normal. A las siete horas, ya tienes los pies cansados y las piernas siguen cargando ese peso extra con cada paso.", "brief"),
 ("B16", 97.58, "Al final del día, quienes las probaron dijeron que les dolían más las rodillas que los pies.", "brief"),
 ("B17", 101.70, "Luego están las Brooks Ghost, de $140. Tienen amortiguación y están diseñadas para correr y caminar. Parecen una opción razonable, pero hay un detalle que se suele pasar por alto.", "brief"),
 ("B18", 110.04, "Un zapato puede sentirse cómodo al caminar y aun así molestarte cuando llevas una hora de pie en una fila.", "brief"),
 ("B19", 115.68, "En Disney haces una hora de fila, caminas hasta la siguiente atracción y vuelves a esperar de pie.", "brief"),
 ("B20", 121.10, "También tienes que fijarte en cómo se sienten cuando estás de pie sin moverte. La fila sigue igual de larga cuando te empiezan a doler los pies.", "brief"),
 ("B21", 127.72, "Siguen las Skechers, de $90. Son económicas, ligeras y la espuma viscoelástica se siente increíble apenas te las pones.", "brief"),
 ("B22", 135.20, "Pero hay un problema que casi nadie considera antes de ir a Disney. La espuma se aplasta con tu peso a lo largo del día y, para cuando termina, acaba siendo una de las peores opciones para el arco del pie.", "brief"),
 ("B23", 148.82, "Después probamos ComfortWear, de $60. Y ahí se acabó la competencia.", "brief"),
 ("B24", 154.48, "ComfortWear no diseña calzado para deportistas. Lo diseña para personas que necesitan que sus pies aguanten el ritmo de todos los días.", "brief"),
 ("B25", 160.94, "Personal de enfermería, profesionales de la salud y viajeros que quieren disfrutar ese viaje para el que tanto ahorraron.", "brief"),
 ("B26", 166.90, "La suela es lo bastante firme para protegerte de los adoquines y lo bastante flexible para que no sientas que caminas con botas de senderismo.", "brief"),
 ("B27", 174.46, "La punta es amplia, así que los dedos tienen espacio para separarse y moverse con naturalidad. Después de casi cinco kilómetros, todavía no están apretados.", "brief"),
 ("B28", 181.74, "Y el soporte del arco sigue ahí después de las dos de la tarde. Lo sigues sintiendo nueve horas después, cuando regresas de cenar caminando junto al río.", "brief"),
 ("B29", 189.10, "Después de un día entero de pruebas y 22.000 pasos por un centro histórico, todos los que las probaron dijeron lo mismo.", "brief"),
 ("B30", 196.32, "No les dolían los pies. Cero dolor.", "brief"),   # v2: word for word (claims conflict reported, not rewritten)
 ("B31", 199.80, "Eso significa que puedes seguir disfrutando del parque hasta el final del día. Puedes seguir recorriendo todo lo que viniste a ver, en vez de quedarte en una banca mirando cómo los demás lo disfrutan.", "brief"),
 ("B32", 210.34, "Ahora mismo, por la venta navideña, ComfortWear tiene un 60 % de descuento, envío gratis y 30 días para probarlas.", "SB"),   # brief: "Ahora mismo, ComfortWear tiene un 40 % de descuento, envío gratis y 30 días para probarlas." Adjusted by StefanBrain to the Holiday Sale on the user's instruction (2026-12-06)
 ("B33", 216.10, "Tiempo de sobra para ponerlas a prueba en un viaje de verdad. Si no aguantan mejor que cualquier otro par que hayas llevado de viaje, devuélvelas.", "brief"),
 ("B34", 223.30, "Después de todo lo que probamos, creemos que nunca vas a empacar otra cosa.", "SB"),   # brief cuts off at "...empacar o"; completed by StefanBrain (user, 2026-12-06)
]

# New hook openings (strategist: "Create 2 new variations opening with hook 2 and 3, with new broll. Keep the same body")
HOOKS = {"H1": ROWS[0][2],
         "H2": "Tus tenis favoritos pueden sentirse increíbles al caminar. ¿Pero seguirán siendo cómodos después de una hora de pie en la fila de Space Mountain?",   # brief
         "H3": "Si vas a Disney y estás esperando a la venta navideña para comprarte unos tenis, mira esto antes de elegir."}   # brief said "al Black Friday"; adjusted by StefanBrain (user, 2026-12-06)
# On-screen graphics: the brief gives no Spanish for them, so the words are StefanBrain's (chat_be96c9b4c9c34ac7a47a0fc99def52af), offer adjusted to the Holiday Sale 60 % on the user's instruction of 2026-12-06 (run_341ef0c4e072442a8bdf6ce6b9fe729c)
END_CARD = {"headline": "APROVECHA LOS DESCUENTOS", "bar": "60% DE DESCUENTO EN TODO", "badges": ["GARANTÍA\nDE REEMBOLSO\nEN 30 DÍAS", "ENVÍO\nGRATIS", "RECOMENDADO\nPOR DOCTORES"]}
STICKER = "60%\nDESCUENTO"; LOWER_THIRD = ("Dr. Brown, DPM", "MÉDICO PODIATRA")
TAKES = {"H1": ["H1"], "H2": ["H2"], "H3": ["H3"], "A": ["B01", "B02"], "B03": ["B03"], "N": ["B04", "B05", "B06", "B07", "B08"], "O": ["B09", "B10"],
         "K": ["B11", "B12", "B13", "B14", "B15", "B16"], "R": ["B17", "B18", "B19", "B20"], "S": ["B21", "B22"], "B23": ["B23"],
         "C1": ["B24", "B25"], "C2": ["B26", "B27", "B28"], "C3": ["B29", "B30", "B31"], "F": ["B32", "B33", "B34"]}
