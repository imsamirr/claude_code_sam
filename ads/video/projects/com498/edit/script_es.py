"""COM498 Spanish script: the card's words verbatim (brief page COM498, StefanBrain copy), one row per sentence,
each anchored to the English span it replaces in SOURCE.mp4 (seconds). H2 replaces h1* with h2* and p1a with p1a2."""
S = [
 # id, section, spanish (verbatim from the card), english span t0, t1 (start of the English words .. start of next line)
 ("h1a","H1","Si pesas un poco más de lo que a tus pies les gustaría y tienes un viaje a Disney a la vuelta de la esquina, deja de pedirle consejos de zapatos a gente que no camina en tu cuerpo.",0.00,7.80),
 ("h1b","H1","Pregúntale a cualquiera sobre una semana en los parques y te dirán que los pies te van a doler sí o sí.",7.80,11.24),
 ("h1c","H1","Que así es Disney.",11.24,12.52),
 ("h1d","H1","Que te lleves tus tenis más cómodos y, cuando ya no des más, te busques una banca.",12.52,16.43),
 ("p1a","P1","Soy podóloga y eso es un error.",16.43,18.80),
 ("p1b","P1","Vas a empacar exactamente lo que te dijeron, y eso es lo que te va a fallar.",18.80,23.06),
 ("p1c","P1","Esto es lo que nadie planifica: un día en el parque son unos 20,000 pasos.",23.06,27.22),
 ("p1d","P1","Cada uno de ellos es tu peso completo aterrizando sobre dos pies.",27.22,30.80),
 ("p1e","P1","Para las mujeres que pesamos un poco más, los pies cargan más que el resto, y cada pisada impacta con mayor fuerza.",30.80,36.40),
 ("p2a","P2","El día uno, la mayoría sobrevive, aunque ya sientes el dolor cuando termina el día.",36.40,40.36),
 ("p2b","P2","Para el día dos, se acabó.",40.36,41.60),
 ("p2c","P2","La espuma de esos tenis queda totalmente aplastada y tus pies comienzan a hincharse, así que los tenis que te quedaban bien en el desayuno se sienten dos tallas más chicos por la tarde.",41.60,48.60),
 ("p2d","P2","Como la espuma se vence, tus pies reciben todo el golpe directo, y ahí es cuando aparece ese dolor punzante en la planta del pie y en el talón.",48.60,55.46),
 ("p2e","P2","Al día tres, o antes, estás sentada en una banca cuidando las bolsas mientras tu familia sigue en las atracciones sin ti.",55.46,60.28),
 ("p2f","P2","Pones los pies en alto por la noche y les pones hielo.",60.28,62.54),
 ("p2g","P2","Ayuda un poco, pero no soluciona el problema.",62.54,65.16),
 ("p3a","P3","Pero hay una forma de caminar cada día de parque, de principio a fin, y levantarte a la mañana siguiente con los pies listos para el siguiente.",65.16,71.64),
 ("p3b","P3","Tus tenis deportivos tradicionales tienen mucha espuma blanda, pero poco soporte.",71.64,75.20),
 ("p3c","P3","Por eso se sentían tan cómodos en la tienda, y por eso no aguantan más peso todo el día.",75.20,79.16),
 ("p3d","P3","La espuma se aplasta, tu arco cae, y ese es el ardor que te manda directo a la banca.",79.16,83.10),
 ("p4a","P4","Este es el calzado Comfortwear.",83.10,85.82),
 ("p4b","P4","La suela absorbe el impacto de cada pisada antes de que llegue a ti, y el soporte de arco está integrado en la estructura del zapato.",85.82,92.64),
 ("p4c","P4","Mantiene tu arco elevado paso tras paso.",92.64,95.44),
 ("p4d","P4","Como está construido dentro, no hay espuma que se aplaste ni que ceda con las horas.",95.44,99.30),
 ("p4e","P4","Y su tejido elástico se adapta cuando tus pies se hinchan, para que el zapato que te quedó perfecto en el desayuno te siga quedando bien a la hora de los fuegos artificiales.",99.30,104.78),
 ("p5a","P5","La mayoría de las mujeres que atiendo se culpan a su peso, porque cada par que han probado se siente bien unas horas y después el dolor regresa.",104.78,110.84),
 ("p5b","P5","Pero el calzado es justo la parte que sí puedes cambiar antes de este viaje.",110.84,113.16),
 ("p6a","P6","Tienen un 60% de descuento, envío gratis, y además puedes usar tus fondos de HSA o FSA.",113.16,120.62),
 ("p6b","P6","¿Compraste zapatos cómodos antes y aun así terminaste con dolor?",120.62,123.40),
 ("p6c","P6","Siente la diferencia en 30 días, o te devolvemos el 100% de tu dinero.",123.40,127.72),
 ("p7a","P7","Tu viaje ya está reservado, así que pide tu par hoy y asegura tu talla.",127.72,131.10),
 ("p7b","P7","Llegan listos para caminar.",131.10,132.78),
 ("p7c","P7","Es un zapato hecho para sostenerte.",132.78,134.54),
 ("p7d","P7","Sé la que sigue caminando cuando empiezan los fuegos artificiales.",134.54,136.43),
 ("p7e","P7","Toca el botón aquí abajo.",136.43,136.43),
]
H2 = [
 ("h2a","H2","La peor sorpresa para una mujer gorda en Disney no son las filas de dos horas ni el calor."),
 ("h2b","H2","Es levantarte la segunda mañana del viaje, apoyar el primer pie en el suelo del hotel y sentir una punzada aguda en el talón, porque la suela de tus tenis se venció desde el primer día."),
 ("p1a2","P1","Soy podóloga, y esa punzada no es tu peso ni tu culpa."),
 ("p1b2","P1","Es la espuma blanda de tus tenis, que se venció bajo la presión."),
]
SAY = [("20,000","veinte mil"),("60%","sesenta por ciento"),("100%","cien por ciento"),("30 días","treinta días"),("HSA o FSA","hache ese a o efe ese a"),("Comfortwear","Comfortwear")]
def say(t):
    for a,b in SAY: t=t.replace(a,b)
    return t
if __name__=="__main__":
    import re
    for i,s,es,t0,t1 in S:
        n=len(es.split()); print(f"{i:5} {t1-t0:5.2f}s {n:3}w need {n/(t1-t0)*60 if t1>t0 else 0:5.0f} wpm")
    tot=sum(len(x[2].split()) for x in S); print("total words",tot,"english span 136.4 s ->",round(tot/136.4*60),"wpm needed")
