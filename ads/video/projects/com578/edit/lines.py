"""COM578 Spanish lines: the brief's words exactly (display), and the spelling sent to the voice (numbers in words, Hoka as Hóhka,
HSA/FSA spelled). Keys: HB/HC hooks, S H N B V O rival doctor lines, mS.. male brand names, C1 the reveal, P7a.. body, P8a.. offer."""
DOC = {
 "HB": "Si tienes más de sesenta años, estos son los tenis que jamás deberías usar.",
 "HC": "Si tienes fascitis plantar, estos tenis populares están empeorando tu dolor de talón. Vamos a calificarlos.",
 "S": "Dos de diez. Sin soporte de arco. Te va a doler el talón en una semana.",
 "H": "Tres de diez. La amortiguación es tan alta que altera tu equilibrio y sobrecarga directo tus rodillas.",
 "N": "Tres de diez. Demasiado pesados para caminar a diario. Desgastan tus caderas y rodillas más rápido de lo debido.",
 "B": "Cuatro de diez. El arco se aplasta con tu peso. La fascitis plantar no mejora con estos.",
 "V": "Cuatro de diez. La punta es demasiado estrecha. Si tienes juanetes o artritis, los empeora.",
 "O": "Tres de diez. Doscientos dólares, y el arco sigue en la posición incorrecta para la mayoría de los pies.",
 "C1": "Comfortwear. Diez de diez. ¿Por qué diez de diez?",
 "P7a": "Tiene todo lo que necesitan los pies que han cambiado con la edad.",
 "P7b": "Soporte de arco firme, no de espuma, que aguanta todo el día en vez de aplastarse al mediodía.",
 "P7c": "Punta ancha para que tus dedos se acomoden de forma natural: clave para el equilibrio y para quien lidia con juanetes o artritis.",
 "P7d": "Ligeros, para que tus piernas no se cansen al caminar.",
 "P7e": "Suela antideslizante.",
 "P7f": "Y el material transpira para que tus pies no se hinchen ni te duelan por la tarde.",
 "P8a": "Más de 500,000 mujeres ya se cambiaron.",
 "P8b": "Ahora mismo tienen 60% de descuento, envío gratis y son elegibles para HSA y FSA.",
 "P8c": "Tienes 30 días para probarlos y recibir tu dinero de vuelta si no son para ti.",
 "P8d": "El enlace está aquí abajo.",
}
MALE = {"mS": "Skechers GoWalk.", "mH": "Hoka Bondi.", "mN": "New Balance.", "mB": "Brooks.", "mV": "Vionic.", "mO": "OrthoFeet."}
SAY = {"P8a": "Más de quinientas mil mujeres ya se cambiaron.",
       "P8b": "Ahora mismo tienen sesenta por ciento de descuento, envío gratis y son elegibles para hache ese a y efe ese a.",
       "P8c": "Tienes treinta días para probarlos y recibir tu dinero de vuelta si no son para ti.",
       "mH": "Hóhka Bondi.",
       # revision 2 (Charlotte): she sounded the silent h of "hinchen" (Whisper: "jinchen"); spelling for the voice only, caption unchanged
       "P7f": "Y el material transpira para que tus pies no se inchen ni te duelan por la tarde."}
ORDER = ["HB", "HC", "S", "H", "N", "B", "V", "O", "C1", "P7a", "P7b", "P7c", "P7d", "P7e", "P7f", "P8a", "P8b", "P8c", "P8d"]
def say(k): return SAY.get(k, DOC.get(k) or MALE.get(k))
