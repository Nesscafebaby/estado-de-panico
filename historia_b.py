# -*- coding: utf-8 -*-
"""HISTORIA - PARTE B: Temporada 2 (Pussy) y Temporada 3 (Ralph y Carmela). Mismo formato que historia_a.py"""

TEXTO = """
// ===================== TEMPORADA 2 =====================
// --- a: Richie Aprile regresa ---
@t2a1 bg:carniceria who:richie
Richie Aprile sale de prisión y exige el lugar que «se ganó». Todos esperan tu respuesta.
> Recibirlo con respeto -> t2a2 | r+1
> Ponerlo en su lugar desde el primer día -> t2a3 | r+3 c+1
> Ofrecerle el negocio de la construcción -> t2a4 | d-4 r+2 | junior_aliado

@t2a2 who:richie
Richie pide un negocio grande, y lo pide rápido.
> Darle una parte -> t2a4 | d-4 r+1
> Prometer que lo pensarás -> t2a5 | r-1

@t2a3 who:richie
Richie te insulta frente a Silvio y Paulie.
> Responder con firmeza, sin violencia -> t2a5 | r+2
> Golpearlo ahí mismo -> t2a6 | r+4 c+3 m-2 +richie_enemigo

@t2a4 who:richie
Richie acepta el trato, pero ya pide más.
> Aceptar otra concesión -> t2a6 | d-3 r-1
> Negarte y mantener tu postura -> t2a7 | r+2

@t2a5 bg:casa who:janice
Tu hermana Janice llama: anda cerca de Richie y quiere «hablar como hermanos».
> Advertirle que se cuide -> t2a7 | f+1
> Ignorar la llamada -> t2a8 | f-1

@t2a6 bg:carniceria who:paulie
Paulie te advierte que Richie habla mal de ti en las mesas.
> Hablar con Richie a solas -> t2a7 | r+1 m-1
> Pedirle a Paulie que lo vigile -> t2a8 | r+1 c+1

@t2a7 who:richie
Hay que fijar reglas del juego para que nadie se pase de listo.
> Establecer reglas claras y firmes -> t2b1 | r+3
> Alejarte de Richie y evitar problemas -> t2b1 | r-1 m+1

@t2a8 who:silvio
Silvio sugiere darle un trabajo sucio para probarlo.
> Humillarlo con un favor sucio -> t2b1 | r+2 f-1
> Pagarle para que se calle -> t2b1 | d-4

// --- b: Janice ---
@t2b1 bg:casa who:janice
Janice llega de Seattle con nombre nuevo, filosofía zen y ganas de quedarse en tu casa.
> Dejar que se quede unos días -> t2b2 | f-1 m-1
> Mandarla a un hotel -> t2b3 | f+1

@t2b2 who:janice
Janice se mete en el asunto de la herencia de Livia.
> Dejarle la casa de tu madre -> t2b4 | d-4 f+1
> Defender tu parte -> t2b5 | d+3 f-2

@t2b3 who:janice
Janice te acusa de egoísta. Tiene el don de lastimarte.
> Pedirle disculpas -> t2b5 | f+1 m+1
> Gritarle -> t2b6 | f-2 m-2

@t2b4 who:carmela
Carmela no soporta a Janice y te lo dice con todas sus letras.
> Pedirle a Janice que se vaya -> t2b6 | f+2
> Defender a tu hermana -> t2b7 | f-3

@t2b5 who:janice
Janice y Richie empiezan un romance que huele a problemas.
> Prohibirlo -> t2b7 | f-1 r+1
> Dejarlo correr -> t2b8 | c+0

@t2b6 who:meadow
Meadow pregunta quién es de verdad «tía Janice» y qué hay detrás de la familia.
> Contarle parte de la verdad -> t2b7 | f+2
> Evitar el tema -> t2b8 | f-1

@t2b7 bg:consultorio who:melfi
Melfi nota que tu familia te agota más que tus enemigos.
> Hablar de tu hermana en la terapia -> t2c1 | m+4 f+1 +confia_melfi
> Cancelar la sesión -> t2c1 | m-2 r+1

@t2b8 bg:casa who:carmela
Esa noche la casa está llena de tensión. Carmela te mira sin decir nada.
> Pedirle perdón por tanto caos -> t2c1 | f+3
> Encerrarte en tu cuarto -> t2c1 | f-3 m-1

// --- c: Pussy ---
@t2c1 bg:bing who:pussy
Big Pussy vuelve de «vacaciones» en Puerto Rico, con dolor de espalda y pocas explicaciones.
> Preguntarle abiertamente -> t2c2 | r+1
> Dejarlo pasar -> t2c3 | m+1

@t2c2 who:pussy
Pussy sonríe nervioso y cambia el tema.
> Insistir -> t2c4 | +pussy_sospecha m-1
> Invitarlo a comer -> t2c5 | f+0 r+1

@t2c3 who:silvio
Silvio comenta que Pussy está raro. No lo mira a los ojos.
> Pedir a Silvio que lo vigile -> t2c5 | +pussy_sospecha c+1
> Decirle que no invente -> t2c6 | r-1

@t2c4 who:pussy
Pussy jura lealtad con los ojos húmedos.
> Abrazarlo -> t2c6 | m+1
> Pedir pruebas -> t2c7 | +pussy_sospecha r+1

@t2c5 who:chris
Christopher dice haber visto a Pussy con un hombre en un auto gris.
> Seguir ese auto -> t2c7 | +pussy_sospecha c+2
> Restarle importancia -> t2c8 | m+1

@t2c6 who:paulie
Paulie escucha rumores de micrófonos en el Bing.
> Revisar el local -> t2c7 | c-2 +pussy_sospecha
> Descartarlo como paranoia -> t2c8 | m+1

@t2c7 bg:casa who:carmela
Esa noche no duermes pensando en tu amigo de toda la vida.
> Hablarlo con Carmela -> t2d1 | f+2 m+2
> Callártelo y guardar rencor -> t2d1 | m-3

@t2c8 bg:jardin who:pussy
Pussy te invita a pescar. Parece todo normal.
> Ir con él -> t2d1 | m+2
> Rechazar la invitación -> t2d1 | r+1
> Aprovechar para sondearlo con preguntas -> t2d1 | +pussy_sospecha r+2 | r>=55

// --- d: La muerte de Livia ---
@t2d1 bg:casa who:livia
Livia muere. Janice llora; tú sientes alivio y culpa al mismo tiempo.
> Organizar un funeral grande -> t2d2 | d-5 r+2
> Hacer un funeral sobrio -> t2d3 | f+1
> Honrar a Livia perdonando públicamente a Junior -> t2d4 | r+2 f+1 | junior_enemigo

@t2d2 who:junior
Junior y los viejos capos asisten al velorio. Todos te miran.
> Dar un discurso conmovedor -> t2d4 | r+3 m+1
> Dejar que hable Janice -> t2d5 | f+1

@t2d3 who:janice
Janice exige más dinero para «cerrar el ciclo» de su madre.
> Ceder -> t2d5 | d-3 f+1
> Mantenerte firme -> t2d6 | f-2 r+1

@t2d4 who:tony
En el velorio recuerdas cada golpe, cada frase de tu madre.
> Llorar en privado -> t2d6 | m+3
> Reprimir el llanto -> t2d7 | m-3 r+2

@t2d5 who:meadow
Meadow te abraza con ternura.
> Hablarle de tu madre con honestidad -> t2d7 | f+3
> Decir que Livia era «complicada» -> t2d8 | f+0

@t2d6 who:carmela
Carmela pregunta si de verdad estás bien.
> Admitir que no -> t2d7 | f+2 m+2
> Decir «estoy bien» -> t2d8 | f-1 m-1

@t2d7 bg:bosque who:tony
Esa noche visitas la tumba de Livia.
> Quedarte en silencio un rato largo -> t2e1 | m+2
> Volver a trabajar al día siguiente -> t2e1 | d+3 m-2

@t2d8 bg:casa who:aj
El día después del funeral, la casa se siente distinta.
> Beber hasta olvidar -> t2e1 | m-3 f-1
> Pasar el día con A.J. -> t2e1 | f+3

// --- e: Informante ---
@t2e1 bg:bing who:silvio
[[pussy_sospecha:Tu intuición crece: ]][[!pussy_sospecha:Silvio trae una pista inquietante: ]]alguien de tu círculo se reúne con el FBI.
> Pedir que averigüen quién -> t2e2 | c-2
> Fingir que no sabes nada -> t2e3 | m+1

@t2e2 who:silvio
Silvio revisa llamadas y recibos.
> Ordenar vigilar a Pussy -> t2e4 | +pussy_sospecha
> Vigilar a todos por igual -> t2e5 | r-1

@t2e3 bg:carro who:agente
Un agente del FBI te saluda en plena calle con una sonrisa demasiado cordial.
> Provocarlo -> t2e5 | c+3 r+1
> Ignorarlo -> t2e6 | c+0

@t2e4 bg:bing who:pussy
Pussy actúa como siempre, pero sudas al verlo reír.
> Ponerle una trampa con datos falsos -> t2e6 | +pussy_sospecha
> Hablarle claro -> t2e7 | r+1

@t2e5 who:chris
Christopher sugiere eliminar sospechosos a ciegas.
> Aceptar el plan -> t2e7 | r+2 c+3
> Rechazarlo -> t2e8 | c-1 f+1

@t2e6 bg:casa who:tony
Esa noche sueñas con un pez que te habla con la voz de Pussy.
> Contárselo a Melfi -> t2e7 | m+2 +confia_melfi
> Olvidar el sueño -> t2e8 | m-1

@t2e7 bg:bing who:silvio
Hay que decidir cómo proceder sin dañar tu posición.
> Esperar a tener pruebas -> t2z | m+1
> Actuar de inmediato -> t2z | r+2 m-2 +pussy_sospecha

@t2e8 who:paulie
Paulie opina que lo más seguro es alejar a Pussy del negocio.
> Mandarlo de viaje a Florida -> t2z | c-1
> Mantenerlo cerca para vigilarlo -> t2z | c+1 m-1

@t2z !check
? pussy_sospecha -> t2f1
? else -> t2g1

// --- f (si sospechas): El bote ---
@t2f1 bg:puerto who:pussy
Estás con Pussy en un bote, en altamar. Silvio y Paulie te acompañan. Pussy sospecha que lo sabes todo.
> Encararlo con la verdad -> t2f2 | r+2
> Esperar a que confiese solo -> t2f3 | m-1

@t2f2 who:pussy
Pussy admite que lleva un micrófono. Está pálido.
> Escuchar su historia -> t2f4 | m-2
> Cortarlo en seco -> t2f5 | r+2

@t2f3 who:pussy
Pussy jura que es leal y llora.
> Mostrarle lo que sabes -> t2f5 | r+1
> Dudar un instante más -> t2f6 | m-2

@t2f4 who:pussy
Pussy suplica por su familia.
> Perdonarlo y mandarlo lejos -> t2f6 | +pussy_vive r-3 c+4 f+1
> Ejecutarlo -> t2f7 | +pussy_muerto r+4 m-5 c+3

@t2f5 who:silvio
Paulie y Silvio te miran, esperando una orden.
> Dar la orden -> t2f7 | +pussy_muerto r+4 m-5
> Dejar que otro lo decida -> t2f8 | r-2

@t2f6 who:pussy
Dudas. En tu cabeza, el pez del sueño te mira desde el agua.
> Dejar que Pussy decida su destino -> t2f8 | m-1 r-1
> Cambiar de planes y volver a tierra -> t2f8 | +pussy_vive r-3 c+3

@t2f7 who:tony
Todo termina rápido. [[pussy_muerto:Pussy no vuelve del bote.]] El mar queda en calma.
> Arrojar el cuerpo con respeto -> t3a1 | m-3
> Hacerlo pasar por un accidente -> t3a1 | c-2 m-2

@t2f8 who:tony
La decisión se te escapa de las manos. Todos te miran.
> Seguir adelante con la mentira -> t3a1 | c+4 r-2
> Advertirle a Pussy que cuide sus pasos -> t3a1 | r-3 m+1

// --- g (si no sospechas): La calma antes ---
@t2g1 bg:bing who:pussy
Todo parece normal. Pussy sigue siendo tu cómplice y ayuda con un cargamento nuevo.
> Confiar más en él -> t2g2 | r+1 +pussy_vive
> Asignarle solo tareas simples -> t2g3 | r+0 +pussy_vive

@t2g2 who:pussy
Pussy te trae una buena ganancia y una sonrisa demasiado grande.
> Premiarlo con una comisión extra -> t2g4 | d-3 r+1
> Pedirle más detalles de sus movimientos -> t2g5 | c-1

@t2g3 who:silvio
Silvio te cuenta que el negocio va bien, pero el barrio está raro.
> Reforzar la seguridad -> t2g5 | d-2 c-2
> No hacer nada -> t2g6 | c+2

@t2g4 who:paulie
Paulie siente celos por la confianza que le tienes a Pussy.
> Darle una zona mejor a Paulie -> t2g6 | d-2 r+1
> Ignorarlo -> t2g7 | r-1

@t2g5 who:chris
Christopher cuenta que lo siguieron unos agentes.
> Cambiar las rutinas -> t2g7 | c-3 d-1
> Pedirle que sea más discreto -> t2g8 | c+1

@t2g6 who:silvio
Un cargamento se retrasa y los compradores se impacientan.
> Pagarles una compensación -> t2g7 | d-4 r+2
> Prometer entrega pronto -> t2g8 | r-2

@t2g7 bg:casa who:carmela
Esa noche Carmela te pregunta por qué vives con tanta tensión.
> Contarle la verdad a medias -> t3a1 | f+2 m+1
> Decir que no pasa nada -> t3a1 | f-2

@t2g8 bg:consultorio who:melfi
En terapia hablas de la sensación de ser vigilado.
> Abrirte con Melfi -> t3a1 | m+3 +confia_melfi
> Decir que es estrés laboral -> t3a1 | m-1 c-1

// ===================== TEMPORADA 3 =====================
// --- a: Ralph asciende ---
@t3a1 bg:bing who:ralph
Ralph Cifaretto genera dinero, pero es impredecible. Te propone un negocio inmobiliario de dudosa legalidad.
> Aceptar la sociedad -> t3a2 | d+5 c+2 +ralph_aliado
> Rechazar la oferta -> t3a3 | d-1 r+1

@t3a2 who:ralph
Ralph presume ganancias y pide más libertad.
> Exigir tu parte completa -> t3a4 | d+3
> Dejarlo administrar el dinero -> t3a5 | d+4 c+2

@t3a3 who:ralph
Ralph se molesta y se va con aire ofendido.
> Reconciliarte con él -> t3a5 | r+0
> Ponerlo a prueba -> t3a6 | r+2

@t3a4 who:ralph
Ralph aguanta el golpe pero lo anota en su memoria.
> Elogiar sus resultados -> t3a6 | +ralph_aliado r+1
> Marcarle límites claros -> t3a7 | r+2

@t3a5 who:silvio
Silvio opina que Ralph es un buen soldado, pero cruel.
> Dar la razón a Silvio -> t3a7 | r+1
> Defender a Ralph -> t3a8 | +ralph_aliado

@t3a6 who:paulie
Paulie se queja: «Ralph habla de ti a tus espaldas».
> Citar a Ralph para aclarar -> t3a7 | r+2 m-1
> No hacer caso -> t3a8 | r-1

@t3a7 who:ralph
Ralph te trae un regalo caro, con una sonrisa que no engaña a nadie.
> Aceptarlo -> t3b1 | d+2 r-1
> Rechazarlo con cortesía -> t3b1 | r+2

@t3a8 who:ralph
Ralph propone sumar a Christopher a un golpe arriesgado.
> Aprobar el plan -> t3b1 | d+4 c+3 r+1
> Vetarlo -> t3b1 | c-2 d-2
> Ofrecer tu propio plan, más limpio -> t3b1 | d+3 c-1 r+2 | r>=65

// --- b: Carmela ---
@t3b1 bg:casa who:carmela
Carmela te pregunta de dónde sale tanto dinero y por qué nunca hablas de nada importante.
> Responder con franqueza a medias -> t3b2 | f+2 m+1
> Cortar la conversación -> t3b3 | f-2 +carmela_distante

@t3b2 who:carmela
Carmela te acepta, pero con culpa: «vivo de eso, y lo sé».
> Agradecerle su honestidad -> t3b4 | f+3
> Decirle que es mejor no pensar en ello -> t3b5 | f-1

@t3b3 who:carmela
Carmela deja de hablarte durante dos días.
> Pedirle perdón con flores -> t3b5 | f+2 d-1
> Hacerte el ofendido -> t3b6 | f-3

@t3b4 who:carmela
Carmela sugiere ir a una cena con el padre de la parroquia.
> Aceptar la invitación -> t3b6 | f+3 m+1
> Poner una excusa -> t3b7 | f-2

@t3b5 who:meadow
Meadow percibe la tensión y se encierra en su cuarto.
> Hablar con ella con calma -> t3b7 | f+3
> Dejarla sola -> t3b8 | f-2

@t3b6 who:carmela
Carmela pregunta por qué siempre llegas tarde.
> Prometer llegar temprano -> t3b7 | f+2
> Decir que el trabajo es así -> t3b8 | f-2 r+1

@t3b7 who:carmela
Una noche, Carmela te ve mirar el teléfono con culpa.
> Confesar un pequeño desliz -> t3c1 | f-2 m+2 +carmela_distante
> Decir que es del trabajo -> t3c1 | f-1 m-1

@t3b8 bg:consultorio who:melfi
Melfi te señala que huyes de la intimidad.
> Reconocerlo -> t3c1 | m+3 +confia_melfi
> Cambiar de tema -> t3c1 | m-1
> Hablar sin filtros de tu matrimonio -> t3c1 | m+4 f+1 | confia_melfi

// --- c: Tracee ---
@t3c1 bg:bing who:ralph
Una noche en el Bing, Ralph pierde la paciencia con una bailarina llamada Tracee, que está embarazada.
> Intervenir de inmediato -> t3c2 | r+2 m+1
> Mirar a otro lado -> t3c3 | m-3

@t3c2 who:ralph
Ralph te desafía frente a todos: «No es tu problema».
> Ponerlo en su lugar -> t3c4 | r+3 +ralph_enemigo
> Calmarlo con palabras -> t3c5 | r-1

@t3c3 who:silvio
Silvio te susurra que Ralph se pasó de la raya.
> Ordenar que se disculpe -> t3c5 | r+1
> No decir nada -> t3c6 | m-2

@t3c4 who:ralph
Ralph, rojo de rabia, se aleja prometiendo cobrarse la humillación.
> Dejarlo ir -> t3c6 | m+1
> Seguirlo para amenazarlo -> t3c7 | r+2 c+2

@t3c5 bg:carro who:tony
Al salir, ves a Tracee llorando en la calle.
> Darle dinero y ayuda -> t3c7 | d-4 m+2
> Ignorarla -> t3c8 | m-3

@t3c6 who:silvio
Al día siguiente, el ambiente en el Bing está cargado.
> Reunir a todos para hablar -> t3c7 | r+2
> Mantener las cosas en silencio -> t3c8 | c-1

@t3c7 who:tony
Se enteran de que Tracee apareció muerta. Todos saben quién fue.
> Enfrentar a Ralph -> t3d1 | r+3 m-2 +ralph_enemigo +tracee_vengada
> Encubrirlo para evitar un conflicto interno -> t3d1 | m-5 r-2 +tracee_encubierta

@t3c8 who:tony
Tracee desaparece sin dejar rastro. Las preguntas empiezan a llegar.
> Investigar por tu cuenta -> t3d1 | c+2 m-2
> Cerrar el asunto -> t3d1 | m-3 c-1

// --- d: Meadow y Jackie Jr. ---
@t3d1 bg:casa who:meadow
Meadow trae a casa a Jackie Jr., hijo de un viejo amigo tuyo ya fallecido.
> Darle la bienvenida con calidez -> t3d2 | f+2
> Mostrarte frío con él -> t3d3 | f-1 r+1

@t3d2 who:meadow
Jackie Jr. pide trabajo «para tener su propio dinero».
> Prometer ayudarlo -> t3d4 | f+1 d-2
> Decirle que estudie primero -> t3d5 | f+2

@t3d3 who:meadow
Meadow te reprocha tu frialdad.
> Pedirle perdón -> t3d5 | f+2
> Defenderte con dureza -> t3d6 | f-3

@t3d4 who:chris
Christopher lo ve crecer en el ambiente y lo previene del peligro.
> Dejar que Christopher lo guíe -> t3d6 | +chris_leal
> Prohibir que se acerque al negocio -> t3d7 | f+1

@t3d5 who:carmela
Carmela te ruega que lo alejes de los negocios turbios.
> Escucharla -> t3d7 | f+3
> Decirle que no se meta -> t3d8 | f-3

@t3d6 bg:bing who:silvio
Jackie Jr. frecuenta el Bing, cada vez más imprudente.
> Sacarlo a la fuerza -> t3d7 | f+1 r+1
> Dejarlo hacer su vida -> t3d8 | f-1

@t3d7 who:meadow
Meadow te pide que no lo trates como a un soldado.
> Aceptarlo -> t3e1 | f+3
> Mantener tu postura -> t3e1 | f-2 r+1

@t3d8 who:aj
A.J. te mira discutir con Meadow y se encierra en su cuarto.
> Ir a hablar con él -> t3e1 | f+3
> Dejarlo pensar -> t3e1 | f-2 m-1
> Pedirle consejo a Melfi sobre tus hijos -> t3e1 | f+2 m+2 | confia_melfi

// --- e: Furio ---
@t3e1 bg:casa who:furio
Furio, tu hombre de confianza recién llegado de Italia, ayuda a Carmela con unos arreglos en casa.
> Agradecerle su ayuda -> t3e2 | r+1
> Mantenerlo a distancia de tu casa -> t3e3 | r+0

@t3e2 who:furio
Furio y Carmela hablan en la cocina en voz baja y se ríen.
> Observarlos con calma -> t3e4 | m-1
> Entrar de golpe -> t3e5 | f-1

@t3e3 who:carmela
Carmela te reclama que no confíes en nadie.
> Disculparte -> t3e5 | f+2
> Decir que es parte de tu trabajo -> t3e6 | f-2

@t3e4 who:furio
Notas la mirada que se cruzan. Los celos te queman.
> Hablar con Furio -> t3e6 | r+2 +furio
> Hablar con Carmela -> t3e7 | f+1 +carmela_distante

@t3e5 who:furio
Furio baja la mirada y se disculpa de inmediato.
> Aceptar su disculpa -> t3e7 | r+1
> Humillarlo en público -> t3e8 | r+2 f-2 +furio

@t3e6 who:carmela
Carmela confiesa que se siente sola desde hace años.
> Escucharla en serio -> t3e7 | f+4 m+1
> Decirle que no exagere -> t3e8 | f-3

@t3e7 who:furio
Furio te pide permiso para volver a Italia: «necesito alejarme».
> Dejarlo ir -> t3f1 | f+1 m+1
> Presionarlo para que se quede -> t3f1 | r+1 f-1

@t3e8 who:carmela
Carmela te dice: «Algo en mí se apagó».
> Prometer que cambiarás -> t3f1 | f+3 m+1
> Hacerte el sordo -> t3f1 | f-3 +carmela_distante
> Ofrecerle un viaje y tiempo juntos -> t3f1 | f+4 d-3 | d>=50

// --- f: Ralph se cobra ---
@t3f1 bg:carniceria who:ralph
Ralph te reta en la carnicería. [[tracee_vengada:Aún recuerda tu humillación.]] [[tracee_encubierta:Sabe que lo cubriste.]] Quiere más poder.
> Negociar con calma -> t3f2 | r+1
> Mostrarle quién manda -> t3f3 | r+3 c+1

@t3f2 who:ralph
Ralph exige un porcentaje mayor del negocio inmobiliario.
> Aceptar el trato -> t3f4 | d-4 r-1
> Rechazar con firmeza -> t3f5 | r+2

@t3f3 who:ralph
Ralph hace como si te obedeciera, pero la tensión se siente en cada gesto.
> Vigilarlo de cerca -> t3f5 | c+1 m-1
> Fingir que no pasa nada -> t3f6 | m+1

@t3f4 who:silvio
Silvio te advierte que dar tanto a Ralph abre la puerta a más exigencias.
> Escucharlo -> t3f6 | r+1
> Ignorarlo -> t3f7 | r-1

@t3f5 who:paulie
Paulie se ofrece a «ocuparse» de Ralph si hace falta.
> Rechazar la oferta -> t3f7 | m+1
> Aceptar guardarlo para el futuro -> t3f8 | r+1 c+1

@t3f6 who:ralph
Ralph te hace un chiste de mal gusto sobre tu terapia.
> Reírte y dejarlo pasar -> t3f7 | r-2
> Responder con frialdad -> t3f8 | r+2

@t3f7 bg:casa who:carmela
Llegas a casa agotado. Carmela y tú apenas se miran.
> Intentar acercarte -> t4a1 | f+3
> Dormir en el sofá -> t4a1 | f-2 +carmela_distante

@t3f8 bg:consultorio who:melfi
En terapia te das cuenta de cuánta rabia llevas dentro.
> Dejar que salga -> t4a1 | m+3 r-1
> Tragártela una vez más -> t4a1 | m-3 r+1
"""
