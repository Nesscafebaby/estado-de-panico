# -*- coding: utf-8 -*-
"""HISTORIA - PARTE C: Temporada 4 (ruptura con Carmela y Ralph) y Temporada 5 (Tony Blundetto)."""

TEXTO = """
// ===================== TEMPORADA 4 =====================
// --- a: La ruptura ---
@t4a1 bg:casa who:carmela
Carmela descubre pruebas de tus infidelidades. [[carmela_distante:Ya estaba herida desde hace tiempo. ]]Te espera con las maletas hechas.
> Rogarle que se quede -> t4a2 | f+3 m-1
> Aceptar que se vaya -> t4a3 | f-3 m-2

@t4a2 who:carmela
Carmela te exige que dejes la casa. Su voz tiembla, pero no cede.
> Aceptar irte -> t4a4 | f+1 +carmela_separada
> Negarte rotundamente -> t4a5 | f-4 r+1

@t4a3 who:carmela
Carmela te mira con dureza: «Ya no te creo nada».
> Prometer cambiar -> t4a5 | f+2
> Callarte -> t4a6 | f-2

@t4a4 who:meadow
Meadow te llama llorando: sabe todo y no quiere verte por un tiempo.
> Respetar su espacio -> t4a6 | f+2 m-1
> Insistir en verla -> t4a7 | f-2

@t4a5 who:aj
A.J. escucha la discusión desde las escaleras, pálido y callado.
> Abrazarlo -> t4a7 | f+3
> Pedirle que se vaya a su cuarto -> t4a8 | f-2

@t4a6 who:carmela
Carmela te entrega los papeles de una separación formal.
> Firmarlos -> t4a7 | f-3 +carmela_separada
> Pedir un tiempo para pensar -> t4a8 | f+1

@t4a7 bg:consultorio who:melfi
Melfi te pregunta por qué sabotearías lo que más quieres.
> Reconocer que no lo sabes -> t4b1 | m+3 +confia_melfi
> Culpar a Carmela -> t4b1 | m-2 f-1

@t4a8 bg:bing who:silvio
Silvio te acompaña a beber, sin decir nada.
> Beber hasta la madrugada -> t4b1 | m-3 r-1
> Dejar el vaso y volver a casa -> t4b1 | m+1 f+1
> Pedirle un consejo honesto sobre Carmela -> t4b1 | f+2 m+2 | r>=55

// --- b: Tony solo ---
@t4b1 bg:casa who:tony
[[carmela_separada:Vives solo en una casa que no se siente tuya. ]]Cada ruido te recuerda lo vacío que está todo.
> Salir a caminar para despejarte -> t4b2 | m+2
> Encender el televisor y dejarlo sonando -> t4b3 | m-2

@t4b2 who:tony
En la calle te cruzas con una antigua amiga que te sonríe con intención.
> Charlar y despedirte -> t4b4 | m+1
> Aceptar su invitación a tomar algo -> t4b5 | m-1 f-2

@t4b3 who:tony
Llama Paulie para pedirte un favor a medianoche.
> Atender el favor -> t4b5 | r+2 m-1
> Dejarlo sonar -> t4b6 | r-1

@t4b4 who:meadow
Meadow te escribe un mensaje breve y distante.
> Responderle con cariño -> t4b6 | f+3
> Dejarlo sin respuesta -> t4b7 | f-2

@t4b5 who:carmela
Carmela te pide que mantengas la distancia, pero se la nota debilitada.
> Respetarlo -> t4b7 | f+2
> Aparecer en su puerta con un ramo -> t4b8 | f+1 r-1

@t4b6 who:aj
A.J. te pide dinero para unas cosas de la escuela y se le nota la tristeza.
> Darle dinero y escucharlo -> t4b7 | d-2 f+3
> Decir que hable con su madre -> t4b8 | f-2

@t4b7 bg:consultorio who:melfi
Melfi te pregunta si crees que mereces perdón.
> Decir que no lo sabes -> t4c1 | m+3
> Responder con rabia -> t4c1 | m-2
> Hablar de tu madre y de los patos -> t4c1 | m+4 | patos & confia_melfi

@t4b8 bg:bing who:silvio
Silvio te recuerda que los negocios no se detienen por tu vida personal.
> Ponerte al día con el negocio -> t4c1 | d+3 r+2 m-1
> Pedirle que se encargue de todo -> t4c1 | d-2 m+1

// --- c: El caballo ---
@t4c1 bg:jardin who:ralph
Ralph compra un caballo de carreras, Pie-O-My, y presume de él ante todos.
> Felicitarlo con sinceridad -> t4c2 | r+0
> Hacerle un comentario cortante -> t4c3 | r+1

@t4c2 who:ralph
Ralph te invita a ver entrenar al caballo y te cuenta que lo quiere como a un hijo.
> Ir con él -> t4c4 | m+2
> Poner una excusa -> t4c5 | m-1

@t4c3 who:ralph
Ralph se pone a la defensiva: «No te metas con lo que es mío».
> Disculparte -> t4c5 | r-1
> Responder con dureza -> t4c6 | r+2

@t4c4 who:ralph
Ves al caballo correr: es hermoso y fuerte.
> Admitir que te impresiona -> t4c6 | m+2
> Pedirle que lo venda -> t4c7 | r+1

@t4c5 who:silvio
Silvio te cuenta que Ralph habla mal de ti y de Carmela.
> Guardarlo en la memoria -> t4c7 | r+1 m-1
> Citar a Ralph -> t4c8 | r+2

@t4c6 who:ralph
Ralph sube la apuesta con un negocio ilegal en torno al caballo.
> Aceptar el trato -> t4c7 | d+4 c+2
> Rechazarlo -> t4c8 | r+2

@t4c7 bg:jardin who:tony
Un incendio misterioso mata al caballo. Nadie sabe quién fue. [[ralph_enemigo:Ralph te mira con odio.]]
> Fingir sorpresa y pésame -> t4d1 | m-2 +culpa_caballo
> Mostrarte ajeno a todo -> t4d1 | m+1

@t4c8 who:ralph
Ralph sospecha de ti sin pruebas, y se le nota el dolor.
> Darle tu apoyo -> t4d1 | r+1 m+1
> Desafiarlo a que lo pruebe -> t4d1 | r+3 m-2
> Revisar quién tuvo acceso al establo -> t4d1 | c+2 m+1 | m>=55

// --- d: El insulto ---
@t4d1 bg:bing who:ralph
Ralph llega al Bing de pésimo humor y lanza un insulto sobre ti y Carmela frente a todos.
> Ponerte de pie y mirarlo fijo -> t4d2 | r+3
> Fingir que no oíste -> t4d3 | r-3 m-2

@t4d2 who:ralph
Ralph repite la frase, más despacio.
> Golpearlo -> t4d4 | r+4 m-1 c+2
> Pedirle que se vaya -> t4d5 | r+1

@t4d3 who:silvio
Silvio y Paulie intercambian miradas: esperaban otra reacción.
> Ordenar silencio -> t4d5 | r+1
> Reírte para quitarle hierro -> t4d6 | r-2

@t4d4 who:ralph
Ralph cae, pero se levanta con una sonrisa torcida.
> Seguir golpeándolo -> t4d6 | r+3 m-3 c+2
> Detenerte y dejarlo ir -> t4d7 | m+1

@t4d5 who:paulie
Paulie te ofrece un trago y una opinión que no pediste.
> Escucharlo -> t4d7 | m+1
> Mandarlo a callar -> t4d8 | r+1

@t4d6 who:tony
Todos en el Bing miran sin respirar.
> Dar un discurso corto sobre el respeto -> t4d7 | r+3
> Salir en silencio -> t4d8 | m-1

@t4d7 bg:consultorio who:melfi
Le cuentas a Melfi lo que pasó en el Bing. Ella te mira con seriedad.
> Aceptar que te dejaste llevar por la ira -> t4e1 | m+3 +confia_melfi
> Justificarte -> t4e1 | m-2

@t4d8 bg:casa who:carmela
Carmela se entera por otros de lo ocurrido y te llama preocupada.
> Hablarle con sinceridad -> t4e1 | f+2
> Decirle que no es asunto suyo -> t4e1 | f-2

// --- e: El enfrentamiento ---
@t4e1 bg:carniceria who:ralph
Ralph pide hablar contigo a solas. Está tenso, pero sereno.
> Aceptar la cita -> t4e2 | r+1
> Pedir que alguien te acompañe -> t4e3 | r+0

@t4e2 who:ralph
Ralph te dice que los dos se pasaron y que podrían empezar de cero.
> Aceptar la tregua -> t4e4 | m+2 +ralph_paz
> Rechazarla con frialdad -> t4e5 | r+2 +ralph_enemigo

@t4e3 who:silvio
Silvio te cubre mientras Ralph habla. La tensión es insoportable.
> Dejar que Ralph termine -> t4e5 | r+1
> Interrumpirlo -> t4e6 | r+2

@t4e4 who:ralph
Ralph sonríe y sugiere repartir el negocio.
> Aceptar el reparto -> t4e6 | d-2 r+1
> Mantener el control total -> t4e7 | r+2 d+2

@t4e5 who:ralph
Ralph hace un comentario sobre tus hijos. Algo se rompe dentro de ti.
> Contener la rabia -> t4e7 | m-2
> Dejarla salir -> t4e8 | m-3 r+2

@t4e6 who:ralph
La conversación se hace más áspera.
> Pedirle que se calme -> t4e7 | r+0
> Insultarlo de vuelta -> t4e8 | r+2

@t4e7 who:tony
Es el momento de decidir cómo termina esto.
> Dejarlo vivir y marcar territorio -> t5a1 | r+2 m+1
> Perdonarlo públicamente -> t5a1 | r-1 m+3 +ralph_paz
> Acabar con la amenaza para siempre -> t5a1 | r+3 m-6 c+5 +ralph_muerto

@t4e8 who:tony
La pelea estalla en la carnicería. Todo ocurre muy rápido.
> Controlarte a tiempo y apartarte -> t5a1 | m+2 r-1
> Dejar que tu rabia decida -> t5a1 | m-6 r+3 c+5 +ralph_muerto

// ===================== TEMPORADA 5 =====================
// --- a: Llega Tony Blundetto ---
@t5a1 bg:carro who:tonyb
Tony Blundetto, tu primo, sale de la cárcel tras años de condena. Quiere empezar una vida limpia.
> Recibirlo como a un hermano -> t5a2 | f+2 d-2 +tonyb_cerca
> Recibirlo con cautela -> t5a3 | r+1

@t5a2 who:tonyb
Tony B te agradece y te cuenta lo que vivió en prisión.
> Ofrecerle un trabajo legal -> t5a4 | d-3 f+1
> Ofrecerle un lugar en el negocio -> t5a5 | d+2 c+2

@t5a3 who:tonyb
Tony B percibe tu desconfianza y se encoge de hombros.
> Aclararle que no es personal -> t5a5 | f+1
> Callarte -> t5a6 | f-1

@t5a4 who:tonyb
Tony B se emociona al ver tu confianza.
> Ayudarlo a instalarse -> t5a6 | d-3 f+2
> Presentarlo a tus hombres -> t5a7 | r+1

@t5a5 who:silvio
Silvio te advierte que Tony B es demasiado impulsivo.
> Escucharlo -> t5a7 | r+1
> Defender a tu primo -> t5a8 | f+1

@t5a6 bg:casa who:carmela
Carmela, en la distancia, te pregunta si la historia va a repetirse con tu primo.
> Prometer que no -> t5a7 | f+2
> Callar -> t5a8 | f-1

@t5a7 bg:bing who:paulie
Paulie opina que Tony B es peligroso. Hay desconfianza en el aire.
> Poner a Paulie en su lugar -> t5b1 | r+2
> Escuchar su preocupación -> t5b1 | m+1

@t5a8 bg:carniceria who:silvio
Silvio te recuerda que los problemas del pasado siempre vuelven.
> Reforzar tu círculo de confianza -> t5b1 | r+2 d-2
> Mantener tu postura -> t5b1 | r+0

// --- b: El golpe de Tony B ---
@t5b1 bg:puerto who:tonyb
Tony B, aburrido de su trabajo legal, propone un robo en el puerto: «solo una vez».
> Rechazarlo con firmeza -> t5b2 | f+1 r+1
> Escuchar el plan con interés -> t5b3 | d+2 c+2

@t5b2 who:tonyb
Tony B insiste en que no puede vivir de salarios miserables.
> Prestarle dinero -> t5b4 | d-4 f+1
> Decirle que se adapte -> t5b5 | f-2

@t5b3 who:tonyb
Los detalles del plan son audaces y arriesgados.
> Pedir cambios para reducir riesgos -> t5b5 | c-1 d+1
> Dar luz verde sin más -> t5b6 | d+4 c+4

@t5b4 who:tonyb
Tony B acepta el dinero pero mira hacia otro lado.
> Insistir en que se mantenga limpio -> t5b6 | f+1
> Dejarlo con su orgullo -> t5b7 | f-1

@t5b5 who:silvio
Silvio te trae noticias de un robo a gente de Phil Leotardo.
> Investigar quién fue -> t5b7 | c+2 m-1
> Dejarlo pasar -> t5b8 | r-1

@t5b6 who:tonyb
El golpe sale casi bien, pero muere un hombre de Phil.
> Cubrir a tu primo -> t5b7 | r+1 c+3 +phil_resentido
> Entregarlo a Phil para evitar la guerra -> t5b8 | f-3 r+2 +tonyb_traicionado

@t5b7 bg:restaurante who:phil
Phil exige una explicación por la muerte de uno de los suyos.
> Ofrecer una compensación -> t5c1 | d-5 r+1
> Negar toda responsabilidad -> t5c1 | r+2 c+2

@t5b8 who:phil
Phil te lanza una advertencia con frialdad.
> Prometer una solución -> t5c1 | m-1
> Desafiarlo con la mirada -> t5c1 | r+2 c+1
> Ofrecerle un trato de paz con un buen sobre -> t5c1 | d-4 r+1 +phil_paz | d>=60

// --- c: Adriana y el FBI ---
@t5c1 bg:bing who:adriana
Adriana se muestra nerviosa en el Bing: Christopher y ella viven bajo presión constante.
> Hablar con ella en privado -> t5c2 | f+1
> Ignorar su nerviosismo -> t5c3 | f-1

@t5c2 who:adriana
Adriana evita explicar sus llamadas y sus salidas.
> Preguntar con sutileza por sus llamadas -> t5c4 | c+1 +adriana_fbi
> Dejar que se vaya -> t5c5 | m+1

@t5c3 who:chris
Christopher te cuenta que Adriana está «rara», pero no quiere hablar.
> Aconsejarlo con paciencia -> t5c5 | f+1
> Decirle que se concentre en el negocio -> t5c6 | r+1

@t5c4 who:adriana
Adriana rompe a llorar y admite que le tienen miedo, sin decir más.
> Consolarla -> t5c6 | f+1 m+1
> Seguir presionando -> t5c7 | +adriana_fbi c+2

@t5c5 bg:carro who:agente
Un agente del FBI te aborda: ofrece protección y una salida si colaboras.
> Escuchar la oferta con atención -> t5c7 | +trato_fbi c+2
> Rechazarla con desprecio -> t5c8 | c+1 r+1

@t5c6 who:silvio
Silvio ha oído que alguien filtra información desde adentro.
> Pedirle que investigue -> t5c7 | c-2 +adriana_fbi
> Calmarlo: «son rumores» -> t5c8 | m+1

@t5c7 bg:consultorio who:melfi
Melfi escucha tu angustia por los traidores. Te pregunta qué buscas realmente.
> Responder con honestidad -> t5d1 | m+3 +confia_melfi
> Responder con evasivas -> t5d1 | m-2

@t5c8 bg:casa who:tony
Esa noche piensas en que todos a tu alrededor ocultan algo.
> Dejar de confiar en todos -> t5d1 | m-3 r+1
> Intentar hablar con Carmela -> t5d1 | f+2 m+1
> Guardar la tarjeta del agente por si acaso -> t5d1 | +trato_fbi c+1 | !trato_fbi & c>=20

// --- d: Christopher ---
@t5d1 bg:bing who:chris
Christopher vuelve a consumir. Llega tarde, nervioso y sudoroso.
> Llevarlo a rehabilitación -> t5d2 | f+2 d-3 +chris_sobrio
> Regañarlo duramente -> t5d3 | r+1 +chris_resentido

@t5d2 who:chris
Christopher acepta ir, pero exige que Adriana se quede cerca.
> Aceptar la condición -> t5d4 | f+1
> Rechazar la condición -> t5d5 | r+1

@t5d3 who:chris
Christopher se enfurece y rompe una botella contra la pared.
> Contenerlo con un abrazo -> t5d5 | f+1 m-1
> Mandarlo a dormir a su casa -> t5d6 | r+1

@t5d4 who:adriana
Adriana sonríe agradecida, pero se le nota el miedo.
> Preguntarle qué pasa -> t5d6 | +adriana_fbi f+1
> Dejarla en paz -> t5d7 | f+0

@t5d5 who:silvio
Silvio avisa que Christopher habló de más estando drogado.
> Reprender a Christopher -> t5d7 | r+1 m-1
> Pedir a Silvio discreción -> t5d8 | r+0

@t5d6 who:paulie
Paulie se burla de Christopher y la tensión sube.
> Cortar a Paulie -> t5d7 | r+2
> Dejarlos pelear -> t5d8 | r-1

@t5d7 bg:casa who:tony
Esa noche, solo, piensas qué tan frágil es la lealtad.
> Beber -> t5z | m-2
> Escribir una carta que no enviarás -> t5z | m+2

@t5d8 bg:carro who:tony
Conduces sin rumbo mientras el pasado te alcanza.
> Parar y respirar -> t5z | m+2
> Seguir acelerando -> t5z | m-2 c+1

@t5z !check
? adriana_fbi -> t5e1
? else -> t5g1

// --- e (Adriana descubierta) ---
@t5e1 bg:carro who:adriana
Descubres que Adriana colabora con el FBI desde hace tiempo. Está acorralada y asustada.
> Hablar con ella cara a cara -> t5e2 | m-1
> Contárselo a Christopher -> t5e3 | f-3 r+2 +chris_sabe

@t5e2 who:adriana
Adriana te suplica que no la lastimes: «Me obligaron».
> Escucharla -> t5e4 | m-2
> Cortarla con dureza -> t5e5 | r+1 m-2

@t5e3 who:chris
Christopher se quiebra al saberlo y jura vengarse.
> Intentar calmarlo -> t5e5 | f+1
> Dejar que decida solo -> t5e6 | r+1 m-3

@t5e4 who:adriana
Adriana te ofrece información del FBI a cambio de su vida.
> Aceptar el trato -> t5e6 | c-4 r-1 +adriana_viva
> Rechazarlo -> t5e7 | r+1

@t5e5 who:silvio
Silvio te recuerda que tu posición depende de dar ejemplo.
> Seguir su consejo -> t5e7 | r+2 m-3
> Pedir otra opción -> t5e8 | m+1

@t5e6 who:chris
Christopher y Adriana discuten a gritos en la distancia.
> Intervenir para evitar lo peor -> t5e7 | m+2 r-1
> Mantenerte al margen -> t5e8 | m-2

@t5e7 who:tony
La decisión final te corresponde, y lo sabes.
> Dejarla huir con una advertencia -> t5f1 | r-3 m+3 +adriana_viva
> Dar la orden contra ella -> t5f1 | r+4 m-6 c+3 +adriana_muerta

@t5e8 who:tony
El tiempo se agota para ella y para ti.
> Ayudarla a desaparecer del estado -> t5f1 | d-4 m+3 c-2 +adriana_viva
> Dejar que Christopher decida -> t5f1 | m-4 +adriana_muerta

// --- g (Sin Adriana) ---
@t5g1 bg:bing who:chris
Christopher te cuenta que escribe un guion de cine sobre mafiosos. Presume de un estreno cercano.
> Alentarlo con sinceridad -> t5g2 | f+2
> Ridiculizarlo -> t5g3 | f-2 r+1

@t5g2 who:chris
Christopher te pide dinero para filmar.
> Financiarlo -> t5g4 | d-4 f+2
> Negarle el dinero -> t5g5 | f-1 d+1

@t5g3 who:chris
Christopher se siente humillado y se va.
> Pedirle perdón -> t5g5 | f+1
> Dejarlo ir -> t5g6 | f-2

@t5g4 who:paulie
Paulie te advierte que Christopher habla demasiado de sus negocios.
> Pedirle a Paulie que lo cuide -> t5g6 | r+1
> Reprender a Christopher -> t5g7 | r+2 f-1

@t5g5 who:silvio
Silvio te cuenta que la gente se burla del guion en el Bing.
> Defender a Christopher -> t5g7 | f+2
> Reírte con ellos -> t5g8 | r+1 f-2

@t5g6 who:chris
Christopher cae otra vez en las drogas.
> Llevarlo a rehabilitación -> t5g7 | f+2 d-3 +chris_sobrio
> Echarlo del negocio -> t5g8 | r+2 +chris_resentido

@t5g7 bg:casa who:carmela
Carmela te cuenta que Christopher le pidió un consejo sobre su vida.
> Agradecerle que lo escuchara -> t5f1 | f+2
> Pedirle que no se meta -> t5f1 | f-2

@t5g8 bg:consultorio who:melfi
Melfi te hace ver cuánto de tu rabia se dirige contra los más débiles.
> Aceptarlo -> t5f1 | m+3
> Rechazarlo -> t5f1 | m-2

// --- f: Tony B ---
@t5f1 bg:bosque who:tonyb
Tony B mató a un hombre de Phil y la tregua pende de un hilo. Phil exige que te encargues de tu primo.
> Citar a Tony B en el bosque -> t5f2 | m-2
> Mandar a otro a hablar con él -> t5f3 | r-1

@t5f2 who:tonyb
Tony B llega a la cita con los hombros caídos. Sabe a qué vino.
> Hablarle con firmeza pero sin amenazas -> t5f4 | m+1
> Mostrarle tu enojo -> t5f5 | r+1

@t5f3 who:silvio
Silvio regresa con malas noticias: Tony B huyó.
> Perseguirlo -> t5f5 | c+2
> Dejar que se esfume -> t5f6 | r-2

@t5f4 who:tonyb
Tony B se justifica: «Nadie me dio otra oportunidad».
> Ofrecerle una salida con dinero -> t5f6 | d-4 +tonyb_vivo
> Insistir en que debe pagar -> t5f7 | r+2

@t5f5 who:tonyb
Tony B se arma, la escena está al borde de explotar.
> Calmarlo con palabras -> t5f7 | m+1
> Sacar tu arma -> t5f8 | r+2 c+2

@t5f6 who:phil
Phil llama impaciente: «¿Ya está resuelto?».
> Pedir un poco más de tiempo -> t5f7 | r-1
> Prometer que habrá noticias pronto -> t5f8 | r+1

@t5f7 who:tonyb
Ya no hay marcha atrás. Todos esperan tu movimiento.
> Entregarlo a la policía de forma anónima -> t6a1 | f-2 c-2 +tonyb_preso
> Perdonarlo y dejarlo huir -> t6a1 | r-3 m+3 +tonyb_vivo +phil_guerra

@t5f8 who:tonyb
El silencio pesa en el bosque.
> Bajar el arma y dejarlo ir -> t6a1 | m+2 r-3 +tonyb_vivo +phil_guerra
> Terminar con tu primo -> t6a1 | r+3 m-7 f-2 c+4 +tonyb_muerto +phil_paz
"""
