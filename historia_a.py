# -*- coding: utf-8 -*-
"""
HISTORIA - PARTE A: Prólogo y Temporada 1

FORMATO DEL GUION (lo interpreta cargar_historia() en juego.py):
  @id [!check|!fin] [bg:escena] [who:personaje]   -> encabezado de nodo
  texto libre                                      -> narración (varias líneas se unen)
  > Texto de la opción -> destino | efectos | requisito
  ? requisito -> destino                           -> reglas de un nodo !check (if / elif / else)
  [[flag:texto]] / [[!flag:texto]]                 -> texto condicionado por una bandera

EFECTOS: d=dinero  r=respeto  f=familia  m=paz mental  c=calor FBI   (ej. "r+3 m-2")
         +bandera  /  -bandera   (activa o desactiva una variable de estado)
REQUISITOS: bandera, !bandera, r>=60, m<30 ... (se combinan con &)
"""

TEXTO = """
@intro bg:ciudad who:-
Nueva Jersey, 1999. Eres Tony Soprano, jefe de la familia criminal DiMeo: violento, carismático y mucho más frágil de lo que aparentas. Tienes esposa, dos hijos, una madre imposible... y un secreto: algo dentro de ti empieza a romperse.
> Continuar -> intro2

@intro2
Cada decisión moverá cinco medidores: DINERO, RESPETO, FAMILIA, PAZ MENTAL y CALOR FBI. Si RESPETO, FAMILIA o PAZ MENTAL llegan a 0, o el CALOR llega a 100, tu historia termina. Ojo: el respeto se desgasta con el tiempo y hay que ganárselo de nuevo en cada temporada. Hay 9 finales posibles. Bienvenido, {apodo}.
> Entrar a la casa de North Caldwell -> pa1

// ===================== PRÓLOGO =====================
@pa1 bg:jardin who:tony
Amanece en North Caldwell. Los patos de tu alberca levantan el vuelo y, de pronto, sientes un vacío en el pecho. ¿Qué haces?
> Verlos irse y respirar hondo -> pa2 | m+3 +patos
> Entrar a la casa y servirte café sin pensar -> pa3 | m-2

@pa2 bg:casa who:carmela
Carmela nota que andas ido. «¿Otra vez con esa cara?», pregunta mientras prepara el desayuno.
> Contarle lo que sientes -> pa4 | f+4 m+2
> Decirle que no pasa nada -> pa5 | f-2 r+1

@pa3 who:carmela
Carmela te pide llevar a A.J. a la escuela y revisar unos papeles con el contador.
> Aceptar sin quejarte -> pa5 | f+3
> Decir que tienes cosas más importantes -> pa6 | f-3 r+2

@pa4 who:carmela
Carmela sugiere ir al médico. Tu orgullo se retuerce como una soga.
> Aceptar la idea -> pa6 | m+3 +medico
> Negarte rotundamente -> pa7 | m-2 +orgullo

@pa5 bg:carniceria who:paulie
En la carnicería Satriale's, Paulie se queja de su porcentaje mientras Silvio te observa con atención.
> Calmar a Paulie con dinero -> pa7 | d-4 r+3
> Mandarlo a callar frente a todos -> pa8 | r+4 f-1

@pa6 bg:carro who:tony
Conduces por la autopista. Un recuerdo de tu madre te aprieta la garganta.
> Llamar a Livia -> pa7 | f+2 m-3
> Subir la música y seguir -> pa8 | m+2

@pa7 bg:hospital who:tony
En la barbacoa familiar el mundo se apaga: te desmayas. En urgencias, el doctor habla de ataques de pánico y recomienda a una psiquiatra, la doctora Melfi.
> Aceptar la cita -> t1a1 | +terapia m+4 f+1
> Rechazar: un Soprano no va con loqueros -> t1a1 | m-3 r+3 +orgullo

@pa8 who:carmela
Te desmayas en plena barbacoa. Al despertar, Carmela sostiene tu mano y el médico te entrega una tarjeta con el nombre de la doctora Melfi.
> Llamar tú mismo a la doctora -> t1a1 | +terapia m+3
> Guardar la tarjeta y decir que fue el calor -> t1a1 | +orgullo m-2 r+2

// ===================== TEMPORADA 1 =====================
// --- a: Primera sesión con la Dra. Melfi ---
@t1a1 bg:consultorio who:melfi
[[orgullo:Llegas a regañadientes. ]]La doctora Melfi te pide que hables de lo que te trajo aquí. Sabe poco de ti, y tú sabes que cada palabra puede costarte caro.
> Contar lo de los patos y el desmayo -> t1a2 | m+3 +confia_melfi
> Decir que eres «empresario de residuos» -> t1a3 | m-1 r+1
> Hablarle del ataque con total franqueza -> t1a4 | m+4 f+1 | m>=50 & !orgullo

@t1a2 who:melfi
Melfi pregunta por tu madre. El nombre de Livia cae como una piedra en la sala.
> Hablar de Livia con rabia -> t1a4 | m+2 f-1
> Cambiar de tema -> t1a5 | m-1

@t1a3 who:melfi
Melfi insiste en que dejes de mentir si quieres mejorar.
> Reconocer que eres mafioso -> t1a5 | m+2 c+3 +confia_melfi
> Amenazarla con sutileza -> t1a6 | m-3 c+2 r+2

@t1a4 who:melfi
Recuerdas la cocina de tu infancia, los gritos, el cigarro de tu madre.
> Llorar de pronto -> t1a6 | m+4
> Sonreír con cinismo -> t1a7 | m-2 r+1

@t1a5 who:melfi
Melfi te receta Prozac para controlar los ataques.
> Aceptarlo -> t1a7 | m+4 +prozac
> Rechazarlo: «yo no necesito pastillas» -> t1a8 | m-2 r+2

@t1a6 bg:casa who:carmela
En casa, Carmela pregunta cómo te fue en la terapia.
> Contarle algo -> t1a7 | f+4
> Mentirle -> t1a8 | f-4

@t1a7 bg:carniceria who:paulie
Paulie te vio salir del consultorio y pregunta qué hacías ahí.
> Decir que era un chequeo médico -> t1b1 | r+1
> Responder: «tengo un problema de cabeza, ¿y qué?» -> t1b1 | r-3 m+2 +abierto

@t1a8 bg:bing who:silvio
Llegas al Bing: tus hombres notan que algo cambió en ti.
> Mostrar mano dura con alguien -> t1b1 | r+4 f-1 m-2
> Invitar una ronda a todos -> t1b1 | d-3 r+2

// --- b: Livia y Junior ---
@t1b1 bg:casa who:livia
Tu madre te recibe con reproches: nunca la visitas, nadie la quiere. Su mirada es fría como un cuchillo.
> Disculparte y llevarle comida -> t1b2 | f+2 m-2
> Decirle que está bien en su casa y que no la mudarás -> t1b3 | m+1 f-1

@t1b2 who:livia
Livia critica a Carmela: «esa mujer solo quiere tu dinero».
> Defender a Carmela -> t1b4 | f+3 m-1
> Quedarte callado -> t1b5 | f-2

@t1b3 who:livia
Livia propone mudarse al asilo Green Grove. Suena a trampa y a chantaje.
> Aceptar la idea -> t1b5 | m+2 +asilo
> Rechazarla -> t1b6 | f+1 m-3

@t1b4 who:livia
Livia llora, o finge llorar. Nunca sabes cuál de las dos.
> Consolarla -> t1b6 | m-2
> Irte sin decir nada -> t1b7 | m+1 f-1

@t1b5 bg:restaurante who:junior
Tu tío Junior te cita en un restaurante. Habla de «respeto» y de «las viejas costumbres».
> Ir con tus hombres -> t1b7 | r+2
> Ir solo para mostrar confianza -> t1b8 | r+3 c+1

@t1b6 bg:casa who:livia
En la entrada de la casa de Livia ves a Junior salir a escondidas.
> Seguirlo -> t1b7 | +sospecha_junior c+1
> Ignorarlo -> t1b8 | m+1

@t1b7 who:junior
Junior te trata con una amabilidad que no le conocías. Algo no cuadra.
> Preguntarle de frente si trama algo -> t1c1 | +sospecha_junior r+2
> Seguirle el juego -> t1c1 | r-1 m-1

@t1b8 bg:casa who:livia
Livia te pide dinero «para sus cosas» y vuelve a llamarte desagradecido.
> Dárselo -> t1c1 | d-4 f+2
> Negárselo -> t1c1 | f-2 r+1
> Hacerle saber que sabes de sus intrigas -> t1c1 | r+3 m-2 | sospecha_junior

// --- c: Christopher ---
@t1c1 bg:bing who:chris
Christopher llega presumiendo que «arregló» a un tipo de la competencia sin permiso. Quiere reconocimiento.
> Felicitarlo frente a todos -> t1c2 | r+2 +chris_leal
> Regañarlo por actuar sin permiso -> t1c3 | r+3

@t1c2 who:paulie
Paulie se pone celoso del ascenso de Christopher.
> Darle a Paulie una zona mejor -> t1c4 | d-3 r+1
> Ignorar su berrinche -> t1c5 | r-2

@t1c3 who:chris
Christopher se enfurece y amenaza con irse a trabajar por su cuenta.
> Calmarlo con un abrazo -> t1c5 | f+1 +chris_leal
> Humillarlo para dejar clara la jerarquía -> t1c6 | r+1 +chris_resentido

@t1c4 who:silvio
Silvio trae un rumor: un antiguo socio habla con los federales.
> Investigar con discreción -> t1c6 | c-2
> Mandar a Christopher a «convencerlo» -> t1c7 | r+3 c+4

@t1c5 who:adriana
Adriana, la novia de Christopher, te pide que no lo metas en problemas.
> Prometerle que lo cuidarás -> t1c7 | f+1 +chris_leal
> Decirle que el negocio es el negocio -> t1c8 | r+1

@t1c6 who:chris
Christopher aparece drogado a medianoche, balbuceando.
> Llevarlo a casa -> t1c7 | f+1 m-1
> Dejarlo solo -> t1c8 | r+2 +chris_resentido

@t1c7 who:silvio
Llega un cargamento robado al Bing: mucho dinero, mucho riesgo.
> Aceptarlo -> t1d1 | d+6 c+3
> Rechazarlo por prudencia -> t1d1 | d-2 c-3

@t1c8 who:paulie
Un policía local empieza a hacer preguntas incómodas.
> Pagarle para que se olvide -> t1d1 | d-4 c-4
> Confiar en la suerte -> t1d1 | c+2 d+3
> Hacer que Silvio lo «convenza» de otra forma -> t1d1 | r+3 c+5 | r>=60

// --- d: Viaje con Meadow ---
@t1d1 bg:carro who:meadow
Viaje con Meadow a visitar universidades. Ella pregunta qué haces realmente para vivir.
> Decirle una verdad a medias -> t1d2 | f+3 m+1
> Mentir: «recolección de residuos» -> t1d3 | f-2

@t1d2 who:meadow
Meadow insiste: «¿Eres como en las películas, papá?».
> Admitir que a veces sí -> t1d4 | f+2 m-1
> Cambiar de tema -> t1d5 | f-1

@t1d3 who:meadow
Meadow sospecha, pero calla. Se nota la distancia.
> Comprarle un regalo en la ciudad -> t1d5 | d-3 f+2
> Hacerle prometer que no preguntará más -> t1d6 | f-3

@t1d4 bg:puerto who:tony
En una gasolinera reconoces a Fabian, un antiguo socio que ahora es informante.
> Dejar que Meadow se adelante y seguirlo -> t1d6 | c+3
> Fingir que no lo viste -> t1d7 | m+1

@t1d5 who:tony
Un hombre te mira con miedo desde otro auto. Es Fabian, el informante.
> Seguirlo con disimulo -> t1d7 | c+2
> Subirte al auto de prisa -> t1d8 | m-1

@t1d6 bg:bosque who:tony
Sigues a Fabian mientras Meadow recorre el campus con una guía. Estás a solas con él.
> Acabar con él ahí mismo -> t1d7 | r+5 c+6 m-5 +mato_informante
> Solo vigilarlo y avisar a Silvio -> t1d8 | c+2 r+2

@t1d7 bg:carro who:meadow
Meadow vuelve entusiasmada del campus. [[mato_informante:Tus manos aún tiemblan.]]
> Celebrar con una buena cena -> t1e1 | f+3
> Volver a casa en silencio -> t1e1 | m-2

@t1d8 who:meadow
Camino a casa, Meadow se duerme en el asiento. Te quedas con tus pensamientos.
> Prometerte cambiar por ella -> t1e1 | f+3
> Concentrarte solo en el negocio -> t1e1 | d+3 m-1
> Contarle todo a Melfi en tu próxima sesión -> t1e1 | m+4 +confia_melfi | terapia

// --- e: A.J. y Carmela ---
@t1e1 bg:casa who:aj
El director llama: A.J. se metió en problemas por burlarse de un compañero.
> Ir tú a hablar con el director -> t1e2 | r+1
> Dejar que Carmela se encargue -> t1e3 | f-2

@t1e2 who:aj
El director no cede fácilmente.
> Amenazarlo con sutileza -> t1e4 | r+3 f-2 c+2
> Prometer disciplinar a A.J. -> t1e5 | f+2

@t1e3 who:carmela
Carmela te reclama que nunca estás cuando se te necesita.
> Prometer cambiar -> t1e5 | f+3
> Decirle que el dinero paga todo -> t1e6 | f-4

@t1e4 who:aj
A.J. te mira con admiración al saber lo que hiciste.
> Regañarlo en serio -> t1e6 | f+1 m+1
> Reírte con él -> t1e7 | f-1 m+1

@t1e5 who:carmela
Carmela propone ir con un sacerdote a hablar de la familia.
> Acompañarla -> t1e7 | f+4
> Negarte -> t1e8 | f-3

@t1e6 who:aj
A.J. rompe una ventana por frustración.
> Castigarlo con dureza -> t1e7 | f-1 m-1
> Hablar con él de lo que siente -> t1e8 | f+2 m+2

@t1e7 who:carmela
Cena familiar tensa. Todos fingen que todo está bien.
> Brindar por la familia -> t1f1 | f+3
> Salir a atender una llamada de «trabajo» -> t1f1 | r+2 f-3

@t1e8 who:aj
A.J. te pide que lo lleves a un partido, como cuando era niño.
> Llevarlo -> t1f1 | f+4 d-2
> Decirle que estás ocupado -> t1f1 | d+3 f-2
> Llevarlo y presentarle a tus hombres -> t1f1 | r+2 f+1 m-1 | r>=60

// --- f: El golpe de Junior ---
@t1f1 bg:restaurante who:junior
Junior te cita de nuevo con demasiada amabilidad. [[sospecha_junior:Recuerdas lo que viste: algo huele mal.]]
> Ir acompañado de Silvio -> t1f2 | r+1 c+1
> Ir solo y confiar -> t1f3 | r+2 m-1
> Confrontarlo con lo que sabes -> t1f4 | r+3 | sospecha_junior

@t1f2 who:junior
Junior habla de lealtad con una sonrisa que no llega a los ojos.
> Preguntarle qué quiere de verdad -> t1f4 | r+2
> Fingir que le crees -> t1f5 | r-1

@t1f3 who:junior
En la mesa, Junior evita tu mirada. Un mesero desconocido te observa.
> Cambiar de mesa -> t1f5 | m+1
> Quedarte para no mostrar miedo -> t1f6 | m-3 r+2

@t1f4 who:silvio
Silvio nota un auto sospechoso afuera con dos hombres dentro.
> Salir por la cocina -> t1f6 | m+1
> Salir por la puerta principal -> t1f7 | r+3 m-2

@t1f5 bg:casa who:livia
Livia te llama con una dulzura sospechosa. Quiere saber dónde estarás.
> Interrogarla -> t1f7 | f-2 m-1
> Seguirle el juego -> t1f8 | m-1

@t1f6 bg:restaurante who:tony
Dos hombres armados irrumpen. Se oyen disparos.
> Responder y huir -> t1f7 | r+4 c+5
> Esconderte y esperar -> t1f8 | r-3 m-2

@t1f7 bg:carro who:silvio
Sobrevives. Sabes quién movió los hilos: tu tío y, sobre todo, tu madre.
> Vengarte de inmediato -> t2a1 | r+4 c+5 m-3 +junior_enemigo
> Negociar la paz con Junior -> t2a1 | r+1 m+2 +junior_aliado

@t1f8 bg:casa who:livia
Livia confiesa, con desprecio, que habló de más con Junior. No pide perdón.
> Cortarla definitivamente de tu vida -> t2a1 | f-3 m+1 +livia_traicion +junior_enemigo
> Perdonarla y mantenerla cerca -> t2a1 | f+2 m-3 +junior_aliado
"""
