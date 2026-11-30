# -*- coding: utf-8 -*-
"""HISTORIA - PARTE D: Temporada 6, epílogo (Phil y la cena final) y los 9 finales."""

TEXTO = """
// ===================== TEMPORADA 6 =====================
// --- a: El disparo ---
@t6a1 bg:casa who:junior
Tu tío Junior, ya con demencia, te recibe sin reconocerte del todo. [[junior_enemigo:Bajo la confusión sigue vivo su viejo rencor.]]
> Hablarle con paciencia -> t6a2 | m+1
> Ir directo al grano -> t6a3 | r+1

@t6a2 who:junior
Junior pregunta por Livia como si siguiera viva.
> Seguirle la corriente -> t6a4 | m-1
> Decirle la verdad -> t6a5 | m+1

@t6a3 who:junior
Junior se asusta al verte alzar la voz.
> Calmarlo -> t6a5 | f+1
> Presionarlo -> t6a6 | r+1 m-1

@t6a4 who:junior
Junior sonríe, perdido en su mundo.
> Despedirte con cariño -> t6a6 | f+1
> Revisar sus papeles -> t6a7 | d+2

@t6a5 who:junior
Tu escolta espera afuera. Estás a solas con él.
> Quedarte solo un poco más -> t6a7 | m+0
> Llamar a tu escolta -> t6a8 | c+0

@t6a6 who:junior
Junior te clava la mirada con una lucidez repentina.
> Darle la espalda -> t6a7 | m-1
> Sostenerle la mirada -> t6a8 | r+1

@t6a7 who:junior
Un estruendo. Sientes un golpe en el pecho y el suelo te llega al rostro.
> Intentar quitarle el arma -> t6b1 | m-3 r+1 +herido
> Tirarte al suelo y pedir ayuda -> t6b1 | m-2 +herido

@t6a8 who:junior
Un disparo seco. El aire se llena de gritos.
> Gritar pidiendo auxilio -> t6b1 | m-2 +herido
> Quedarte en silencio, desangrándote -> t6b1 | m-3 +herido

// --- b: El coma ---
@t6b1 bg:hospital who:-
En coma, sueñas que eres Kevin Finnerty, un vendedor perdido en un hotel de California con la maleta equivocada.
> Aceptar ser Kevin por un rato -> t6b2 | m+1
> Buscar a tu familia -> t6b3 | f+1

@t6b2 who:-
Un hombre vestido como monje te ofrece pistas sobre un secreto que no entiendes.
> Seguirlo -> t6b4 | m+1
> Ignorarlo -> t6b5 | m-1

@t6b3 who:-
Marcas un número desde el teléfono del hotel. La voz de Carmela suena lejana.
> Insistir en hablar -> t6b5 | f+2
> Colgar -> t6b6 | f-1

@t6b4 who:-
El monje te pregunta si estás dispuesto a soltar la maleta.
> Soltarla -> t6b6 | m+3
> Aferrarte a ella -> t6b7 | m-2

@t6b5 who:-
Entras a un bar a beber algo y todo se siente irreal.
> Beber en silencio -> t6b7 | m-1
> Caminar sin rumbo -> t6b8 | m+0

@t6b6 who:-
Ves una puerta con luz brillante al fondo del pasillo.
> Abrir la puerta de luz -> t6b7 | m+3 +coma_luz
> Entrar a una casa cerrada -> t6b8 | m-1

@t6b7 who:-
Una voz que reconoces te llama por tu nombre real.
> Responder -> t6c1 | m+4 +coma_luz
> Alejarte -> t6c1 | m-2

@t6b8 who:-
Una tormenta de viento amenaza con borrar el hotel.
> Cubrirte y esperar -> t6c1 | m+1
> Correr hacia la luz -> t6c1 | m+2 +coma_luz
> Admitir que eres Tony y pedir volver -> t6c1 | m+4 f+1 | confia_melfi

// --- c: Recuperación ---
@t6c1 bg:casa who:carmela
Despiertas. Carmela está a tu lado, agotada. [[carmela_separada:Todo lo que pasó entre ustedes pesa en el aire.]]
> Pedirle perdón -> t6c2 | f+3
> Preguntar por el negocio -> t6c3 | d+1 f-3

@t6c2 who:carmela
Carmela te cuenta cómo fueron los días sin saber si despertarías.
> Escucharla con atención -> t6c4 | f+3
> Decirle que ya pasó -> t6c5 | f-1

@t6c3 who:silvio
Silvio te pone al día: Phil Leotardo se mueve en la sombra.
> Pedirle detalles -> t6c5 | r+1
> Decirle que lo dejarás para después -> t6c6 | m+1

@t6c4 who:carmela
Carmela te pide que cambies, aunque sea un poco.
> Prometerlo de corazón -> t6c6 | f+3 +carmela_perdona
> Prometerlo para salir del paso -> t6c7 | f-1

@t6c5 who:meadow
Meadow te visita con una noticia: estudiará algo que no esperabas.
> Apoyarla con cariño -> t6c7 | f+3
> Opinar en contra -> t6c8 | f-3

@t6c6 bg:consultorio who:melfi
Melfi te cuestiona: ¿cambiaste algo después de casi morir?
> Admitir que no lo sabes -> t6c7 | m+3 +confia_melfi
> Responder con ironía -> t6c8 | m-2

@t6c7 bg:casa who:carmela
Carmela mira la foto familiar sobre la repisa.
> Sentarte a su lado en silencio -> t6d1 | f+3
> Dejarla sola con sus pensamientos -> t6d1 | f-1

@t6c8 who:aj
A.J. aparece en la puerta con cara de cansancio y algo de tristeza.
> Abrazarlo -> t6d1 | f+3
> Decirle que no es momento -> t6d1 | f-3
> Confiarle a A.J. lo que viste en el coma -> t6d1 | f+3 m+2 | coma_luz

// --- d: A.J. ---
@t6d1 bg:casa who:aj
A.J. cae en una depresión profunda: apenas sale de su cuarto y casi no come.
> Hablar con él con paciencia -> t6d2 | f+3
> Exigirle que reaccione -> t6d3 | f-3

@t6d2 who:aj
A.J. dice por primera vez que no ve sentido en nada.
> Escucharlo sin interrumpir -> t6d4 | f+3 m-1
> Quitarle importancia -> t6d5 | f-3

@t6d3 who:carmela
Carmela te reprocha tu dureza con el chico.
> Reconocer tu error -> t6d5 | f+2
> Defender tu método -> t6d6 | f-2

@t6d4 who:aj
A.J. se abre un poco más: sabe quién eres, y eso lo atormenta.
> Prometerle que lo ayudarás -> t6d6 | f+3
> Evitar el tema -> t6d7 | f-1

@t6d5 who:melfi
Melfi sugiere que A.J. necesita ayuda profesional urgente.
> Buscarle un especialista -> t6d7 | d-3 f+3
> Decir que él puede solo -> t6d8 | f-3

@t6d6 who:aj
Una madrugada, A.J. tiene una crisis y debes llevarlo al hospital.
> Salir corriendo con él -> t6d7 | f+4 m-2
> Llamar a emergencias y esperar -> t6d8 | f+2 m-3

@t6d7 bg:hospital who:carmela
Carmela y tú esperan noticias con el corazón en un puño.
> Quedarte a su lado toda la noche -> t6e1 | f+5 +aj_apoyado
> Salir a hacer llamadas de negocios -> t6e1 | f-4 d+2

@t6d8 who:aj
El hospital te recuerda cuánto pesa tu apellido en tus hijos.
> Prometerle a A.J. un nuevo comienzo -> t6e1 | f+4 +aj_apoyado
> Culpar a otros en voz baja -> t6e1 | f-3 m-2
> Financiar su tratamiento con tus mejores recursos -> t6e1 | f+4 d-5 +aj_apoyado | d>=50

// --- e: Phil Leotardo ---
@t6e1 bg:restaurante who:phil
Phil Leotardo, jefe de Nueva York, te cita en un restaurante. Está decidido a cobrar viejas cuentas. [[tonyb_muerto:Aún no perdona la muerte de su primo político.]]
> Ir con tus hombres -> t6e2 | r+1
> Ir solo en señal de respeto -> t6e3 | r+2 m-1

@t6e2 who:phil
Phil te exige una compensación enorme por el pasado.
> Pagar para evitar la guerra -> t6e4 | d-6 +phil_paz
> Negarte con calma -> t6e5 | r+2

@t6e3 who:phil
Phil te trata con aire de superioridad.
> Mantener la compostura -> t6e5 | r+1
> Responderle con cinismo -> t6e6 | r+2 m-1

@t6e4 who:silvio
Silvio te mira: pagar mucho dinero no será bien visto por tus hombres.
> Explicarles que es para evitar bajas -> t6e6 | r+1
> Prometer recuperar el dinero -> t6e7 | d+1

@t6e5 who:paulie
Paulie sugiere atacar antes de que Phil lo haga.
> Rechazar el ataque -> t6e7 | m+1
> Aceptar preparar el golpe -> t6e8 | r+2 c+3 +phil_guerra

@t6e6 who:chris
Christopher ofrece un plan arriesgado para ganarte el favor de tus hombres. [[chris_resentido:Su rencor se nota.]]
> Aprobar el plan -> t6e7 | r+1 c+2
> Rechazarlo -> t6e8 | r+0

@t6e7 bg:carro who:tony
Tienes que decidir cómo cerrar el conflicto.
> Buscar una tregua duradera -> ea1 | m+2 +phil_paz
> Preparar la guerra en silencio -> ea1 | r+2 c+3 +phil_guerra
> Entregarle información al FBI para acabar con Phil -> ea1 | c+4 r-4 +testigo | trato_fbi

@t6e8 bg:carniceria who:silvio
Los hombres esperan órdenes y la ciudad contiene el aliento.
> Esperar al mejor momento -> ea1 | m+1
> Ordenar el primer movimiento -> ea1 | r+2 c+3 +phil_guerra

// ===================== EPÍLOGO =====================
// --- ea: La guerra con Phil ---
@ea1 bg:puerto who:phil
[[phil_guerra:La guerra con Nueva York está en marcha. ]][[!phil_guerra:La tregua es frágil como el cristal. ]]Un mensajero trae noticias: Phil se mueve.
> Convocar a tus capos -> ea2 | r+2
> Esconderte unos días -> ea3 | r-2 m+1

@ea2 who:silvio
Silvio ofrece protección y vigilancia las 24 horas.
> Aceptarla -> ea4 | c+1 m+1
> Rechazarla por orgullo -> ea5 | r+2 m-2

@ea3 who:carmela
Carmela te ruega que pienses en tu familia primero.
> Escucharla -> ea5 | f+3
> Decir que no hay otra opción -> ea6 | f-3

@ea4 who:paulie
Paulie descubre un auto sospechoso frente a la casa.
> Enfrentarlo con tus hombres -> ea6 | r+2 c+2
> Esperar y observar -> ea7 | m-1

@ea5 who:chris
Christopher te ofrece su vida si hace falta. [[chris_leal:Hablas en serio, y lo sabes.]]
> Agradecerle y rechazar el sacrificio -> ea7 | f+1 m+1
> Aceptar su oferta -> ea8 | r+2 m-2

@ea6 who:meadow
Meadow te pide que le prometas que todo terminará pronto.
> Prometérselo -> ea7 | f+3
> Decirle que no puedes -> ea8 | f-2

@ea7 bg:consultorio who:melfi
Melfi te dice que sus sesiones ya no pueden continuar: «no creo que esto te esté ayudando».
> Aceptarlo en silencio -> eb1 | m-3
> Discutir con ella -> eb1 | m-1 r+1

@ea8 bg:bing who:silvio
Los últimos días se sienten como una cuenta regresiva.
> Reunir a los tuyos para una cena -> eb1 | f+2 r+1
> Cerrar los negocios y desaparecer unos días -> eb1 | d-3 c-2

// --- eb: La cena ---
@eb1 bg:restaurante who:carmela
Una noche tranquila: entras a un restaurante pequeño de Nueva Jersey. Carmela y A.J. ya están en la mesa; Meadow llega tarde.
> Sentarte mirando hacia la puerta -> eb2 | c-1
> Sentarte cómodo, de espaldas al resto -> eb3 | m+1

@eb2 who:aj
A.J. habla de su futuro; parece, por primera vez en años, esperanzado.
> Escucharlo con atención -> eb4 | f+3
> Distraerte vigilando la puerta -> eb5 | f-1 c-1

@eb3 who:carmela
Carmela comenta que todo parece estar en calma.
> Creerle -> eb5 | m+2
> Desconfiar de la calma -> eb6 | m-1

@eb4 who:aj
Piden unos aros de cebolla para compartir.
> Ponerlos en el centro -> eb6 | f+2
> Pedir otro plato solo para ti -> eb7 | f-1

@eb5 who:carmela
Un hombre con chamarra entra y se sienta en la barra.
> Observarlo sin disimulo -> eb7 | c+1
> Fingir que no lo notas -> eb8 | m+1

@eb6 who:aj
En la rocola suena una canción conocida.
> Cantarla en voz baja -> eb7 | m+2
> Pedir que la cambien -> eb8 | m-1

@eb7 who:carmela
La campanilla de la puerta suena otra vez. Alguien entra.
> Levantar la vista -> ez | m+0
> Seguir con la mirada en tu familia -> ez | f+2

@eb8 who:meadow
Meadow llega al fin y apenas puede estacionar el auto afuera. La campanilla suena de nuevo.
> Mirar hacia la puerta -> ez | m+0
> Mirar a tu familia a los ojos -> ez | f+2

@ez !check
? c>=85 -> fin_prision
? testigo -> fin_testigo
? m>=70 & confia_melfi & f>=60 -> fin_redencion
? r>=60 & d>=55 & f<50 -> fin_rey
? r<40 & !phil_paz -> fin_muerte
? else -> fin_negro

// ===================== LOS 9 FINALES =====================
@fin_negro !fin bg:negro who:-
# Corte a negro
La campanilla suena. Alguien entra. Levantas la vista... y todo se apaga. Silencio absoluto. Nadie sabrá nunca qué le ocurrió a Tony Soprano: ¿siguió comiendo, murió, vivió una vida más? Tú, {apodo}, tampoco.

@fin_prision !fin bg:carcel who:agente
# Tras las rejas
Tanta presión del FBI termina por alcanzarte. Una madrugada, agentes federales rodean tu casa. Los cargos son numerosos y las pruebas, sólidas. Tu imperio se derrumba y empiezas a cumplir condena.

@fin_testigo !fin bg:bosque who:agente
# El testigo
Entregaste información al FBI para acabar con Phil. Tu nombre cambia, tu casa también. Estás vivo y a salvo, pero para la mafia eres un traidor y para ti mismo, un desconocido.

@fin_redencion !fin bg:consultorio who:melfi
# El intento de cambiar
La terapia, la familia y la fe en el cambio te devuelven algo de paz. No eres un santo ni lo serás, pero por primera vez eliges ser mejor padre y esposo. Quizá esto sea lo más cerca que se puede estar de una redención.

@fin_rey !fin bg:ciudad who:silvio
# El rey de Nueva Jersey
Tienes el dinero, el respeto y a todo el estado a tus pies. Pero tu casa está vacía y la cena de domingo, silenciosa. Ganaste el imperio y perdiste todo lo demás.

@fin_muerte !fin bg:restaurante who:phil
# Un mensaje de Nueva York
Sin respeto y sin acuerdos, tu círculo se desmorona. Una noche, en un estacionamiento, aparece alguien con una gorra. El último mensaje de Phil Leotardo llega con un solo disparo.

@fin_abandono !fin bg:casa who:carmela
# La casa vacía
Carmela y los niños empacan y se van. Ya no hay excusas ni promesas que valgan. Te quedas con todo el dinero... y con un silencio que retumba en cada habitación.

@fin_traicion !fin bg:bing who:paulie
# La traición
Sin respeto, tu gente se rebela. Una noche, en el Bing, nadie levanta el vaso por ti. Paulie, Silvio y los demás ya han elegido otro jefe. Tu reinado terminó.

@fin_colapso !fin bg:consultorio who:melfi
# El colapso
Los ataques de pánico se vuelven insoportables. Dejas de dormir, de comer y de decidir. Melfi te recomienda internarte. Hay cosas que ni el dinero ni el miedo pueden arreglar.
"""
