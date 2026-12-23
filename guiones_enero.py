"""Seis videos nuevos (2026-12-22), cada uno en 2 o 3 formatos que funcionaron en otras cuentas de abogados.

Los usa armar-tablero.py. Fuente y números de cada referencia: REELS-2027-01.md del cliente.
Quién habla: V a cámara · O voz en off · E pregunta en off · P en pantalla · B imagen · J hace de jefe ·
W hace de empleado · N el clip de arriba · D el abogado en la mesa · M el otro en la mesa. Sin cifras ni artículos de ley.
"""
L = lambda t, q, x, n='': [t, q, x, n]
AV = 'A validar'

FORMATOS = {
 'problema': ('el problema primero, después el equipo', 'DduVFonpSP-', '«Conoce quiénes somos» · @actua_legal · 15,9 mil vistas · el video de equipo de abogados con más vistas que encontré',
   'De pie en la oficina, plano medio, con el logo atrás. La primera mitad la dice una sola persona. Después cada uno dice su nombre en un plano propio, con la misma luz y el mismo fondo.'),
 'jefe': ('lo que tu jefe no quiere que sepas', 'DgGRlT9NK1K', '«Lo que tu jefe no quiere que sepas» · @errantipestrin (Argentina, 23-11) · 5,9 millones de vistas; lo normal en su cuenta son 10 mil',
   'Dos personas del estudio y dos planos: el jefe en la puerta, el empleado en el escritorio. Nunca aparecen juntos. Tono seco, como una charla de trabajo cualquiera. Arriba, fijo todo el video: LO QUE TU JEFE NO QUIERE QUE SEPAS.'),
 'jefe2': ('lo que tu jefe no quiere que sepas', 'DgI20jgCNw8', '«¿Tu jefe te cambia el horario de un día para el otro?» · @errantipestrin (Argentina, 24-11) · 295 mil vistas; lo normal en su cuenta son 10 mil',
   'Dos personas del estudio y dos planos: el jefe de pie, el empleado sentado. Nunca aparecen juntos. Arriba, fijo todo el video: LO QUE TU JEFE NO QUIERE QUE SEPAS.'),
 'prohibido': ('esto está prohibido', 'Dg7i0JSoL3f', '«Esto está prohibido si tienes jornada completa» · @juanmalorente_laboralista (España, 14-12) · 451 mil vistas',
   'Sentado, plano cerrado, fondo liso. La placa de dos renglones se queda fija los primeros cinco segundos: arriba en negro lo prohibido, abajo en blanco a quién le habla.'),
 'legal': ('¿legal o ilegal?', 'DcvM0zntY0p', '«¿Legal o ilegal?» · @lozano.abogados (España) · 39,5 mil me gusta y 287 comentarios',
   'Sentado de frente, plano medio, cámara fija. Las palabras LEGAL e ILEGAL quedan en pantalla todo el video y se enciende la que corresponde. La pregunta la hace otra voz, detrás de cámara.'),
 'fallo': ('contar un fallo como en la radio', 'DeXpncUJpT8', '«¿Qué pasa si tenés un accidente por culpa de un pozo?» · @abogadosiasalta con @abog.guillen (Salta) · 1,4 millones de vistas, 66,9 mil me gusta y 4.549 comentarios',
   'Sentado a una mesa con micrófono y el fallo impreso adelante. No mira a cámara: se lo cuenta a alguien que está al costado. La pregunta va en letras grandes los primeros cinco segundos y en el segundo tres entra la imagen de la ruta con el pozo.'),
 'animado': ('animado con la pregunta arriba', 'DhD1EzQRmrh', '«20 años juntos, sin casarse» · @somosabogados.ar (Argentina, 17-12) · 897 mil vistas y 8,6 mil me gusta',
   'Todo animado, con voz en off. Nadie se graba. La pregunta en una placa de dos renglones desde el primer cuadro y una escena nueva cada tres o cuatro segundos. En negro, blanco y dorado.'),
 'animadoart': ('animado con la pregunta arriba', 'DhETXWtx1s1', '«Te lastimaste en el trabajo, ¿quién me paga el mes?» · @estudiotajman (Argentina, 17-12) · 279 mil vistas y 24 mil me gusta; muchos de sus videos no llegan a mil',
   'Todo animado, con voz en off. Nadie se graba. La caída en el primer segundo, sin placa previa, y una escena nueva cada tres o cuatro segundos. En negro, blanco y dorado.'),
 'escena': ('vos estás ahí', 'DhGzOw2hDbU', 'Escena en primera persona con voz en off · @ignaciobarriosok (Argentina, 18-12) · se toma solo la forma de filmar · 56,7 mil me gusta',
   'Se ve lo que vería la persona: las manos, el objeto, el lugar. No aparece ninguna cara hasta el final. Voz en off grabada aparte, título gigante los primeros cuatro segundos y después una placa por paso.'),
 'pov': ('vos le preguntás al abogado', 'De-erbFjkp6', '«Me chocaron, pero no tengo licencia ni seguro» · @abogado.nicoparisi (La Plata) · 34,2 mil vistas; lo normal en su cuenta son 700',
   'La cámara es la persona que consulta: a la altura de los ojos, del otro lado del escritorio, y a veces se le ven las manos. Los primeros cuatro segundos en blanco y negro; pasa a color cuando el abogado contesta.'),
 'povcalle': ('vos le preguntás al abogado', 'Dd30ethiPvK', '«Me acaban de chocar, ¿le saco una foto al auto y listo?» · @abogado.nicoparisi (La Plata) · 44,3 mil vistas; lo normal en su cuenta son 700',
   'La cámara es la persona que consulta y se le ven las manos. El abogado está saliendo del estudio y le contesta ahí mismo. Un solo lugar, dos planos.'),
 'autitos': ('explicado con autitos', 'DSn2YZwgbx6', '«¿Qué pasa si chocás un auto de lujo?» · @boga_accidentes (Argentina) · 27,5 mil me gusta',
   'Dos autitos de juguete sobre el escritorio. Plano cerrado de las manos para el choque y plano medio para la explicación. Los autitos quedan a la vista todo el video.'),
 'graficos': ('animado con gráficos', 'DhG4zyHBEco', '«¿Te pagaron correctamente el aguinaldo?» · @nahuelaltieri (abogado laboralista, 18-12) · elegido por el estilo',
   'Todo animado, con voz en off. Nadie se graba. Un solo objeto en el centro (el recibo, las barras, el calendario) que cambia mientras se explica. Título arriba, subtítulo palabra por palabra abajo con la palabra clave en dorado, y una línea fina de avance en el borde de arriba. Fondo negro, blanco y dorado. Sin montos: las barras van sin números.'),
}

# (código, tema, persona, palabra, recomendada, por qué, [versiones])
# versión = (letra, formato, título, líneas, cierre, arranques, cierres, duración)
TEMAS = [
('R-25', 'El estudio: con quién vas a hablar', 'amplio', 'CONSULTA', 'A',
 'es el formato elegido (22-12).', [
 ('A', 'problema', 'No sabés ni a quién llamar', [
  L('0:00', 'V', 'Te chocaron y no sabés ni a quién llamar primero.', 'Gancho · en pantalla: ¿A QUIÉN LLAMO?'),
  L('0:04', 'V', 'Un amigo te dice una cosa. El seguro te dice otra.', 'Problema'),
  L('0:09', 'V', 'Y ninguno de los dos leyó tus papeles.', 'Explica el problema'),
  L('0:13', 'V', 'En el estudio empezamos por ahí. Nos contás qué pasó y leemos lo que tengas.', 'Muestra la solución'),
  L('0:20', 'V', 'Después te decimos si hay algo para reclamar y cuál es el primer paso.', AV + ' · Explica la solución'),
  L('0:27', 'V', 'Sergio Rosa, derecho tributario.', 'Placa: Dr. Sergio H Rosa'),
  L('0:30', 'V', 'Matías Seery, derecho penal.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:33', 'V', 'Ayelén Barzala, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:36', 'V', 'Lucía Patthey, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:39', 'V', 'Somos Sergio Rosa y Asociados. Hace treinta años que atendemos en San Pedro.', 'Los cuatro en el mismo plano')],
  'Si no sabés por dónde empezar, comentá CONSULTA o mandanos un mensaje.',
  ['Te chocaron y no sabés ni a quién llamar primero.', 'Te echaron y no sabés ni qué preguntar.', 'Todos te dan consejos. Nadie leyó tus papeles.', 'Te llegó un telegrama y no sabés a quién mostrárselo.'],
  ['Si no sabés por dónde empezar, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y empezamos por leer lo que tengas.'], '≈50 s')]),

('R-26', '«Desde mañana no vengas más»', 'Diego', 'DESPIDO', 'A',
 'es el formato con más vistas de toda la búsqueda, es argentino y es de hace un mes. Lo copió una abogada española y también le explotó (199 mil me gusta).', [
 ('A', 'jefe', '«Desde mañana no vengas más»', [
  L('0:00', 'J', 'Desde mañana no vengas más.', 'Gancho'),
  L('0:02', 'W', '¿Me estás despidiendo?', 'Problema'),
  L('0:04', 'J', 'Quedate en tu casa y después vemos.', 'Problema'),
  L('0:07', 'W', 'Entonces ponémelo por escrito.'),
  L('0:09', 'J', '¿Para qué? Si ya te lo estoy diciendo.'),
  L('0:11', 'W', 'Porque si no vengo y no hay nada escrito, después podés decir que falté.', AV + ' · Explica el problema'),
  L('0:16', 'J', '¿Y qué vas a hacer?'),
  L('0:18', 'W', 'Mandarte un telegrama para que me aclares si sigo trabajando o no.', AV + ' · Muestra la solución'),
  L('0:23', 'J', 'Eso te va a salir caro.'),
  L('0:25', 'W', 'Para el trabajador no tiene costo. Se manda desde el correo.', AV + ' · Explica la solución'),
  L('0:29', 'J', '¿Y quién te explicó todo eso?'),
  L('0:31', 'W', 'Mi abogado. Me dijo que antes de mandarlo se lo muestre.', 'Explica la solución')],
  'Si te dijeron «no vengas más», comentá DESPIDO o mandanos un mensaje.',
  ['Desde mañana no vengas más.', 'Se terminó. Dejá las llaves y andá.', 'No hay más trabajo para vos. Yo te aviso.', 'Tomate unos días y después te llamo.'],
  ['Si te dijeron «no vengas más», comentá DESPIDO o mandanos un mensaje.', 'Antes de mandar el telegrama, comentá DESPIDO y lo leemos.'], '≈40 s'),
 ('B', 'prohibido', 'Que te echen de palabra', [
  L('0:00', 'V', 'Si tu jefe te dijo que no vengas más y no te dio nada escrito, no te quedes en tu casa esperando.', 'Gancho · placa: NO TE QUEDES EN TU CASA / SI TE ECHARON DE PALABRA'),
  L('0:07', 'V', 'Pasa mucho. Te lo dicen en la puerta un viernes y te piden que esperes el llamado.', 'Problema'),
  L('0:13', 'V', 'El llamado no llega. Y a los días te reclaman a vos por haber faltado.', AV + ' · Explica el problema'),
  L('0:19', 'V', 'Parece que abandonaste el trabajo, cuando en realidad te echaron.', AV + ' · Explica el problema'),
  L('0:24', 'V', 'Lo que hay que hacer es mandar un telegrama y preguntar si seguís trabajando.', AV + ' · Muestra la solución'),
  L('0:30', 'V', 'Así tienen que aclararlo por escrito. Y si no contestan, ese silencio también sirve para reclamar.', AV + ' · Explica la solución'),
  L('0:38', 'V', 'Antes de mandarlo, mostranos el texto. Si en el apuro ponés que te vas, puede parecer que renunciaste.', AV + ' · Explica la solución')],
  'Si te echaron de palabra, comentá DESPIDO o mandanos un mensaje antes de escribirles.',
  ['Si tu jefe te dijo que no vengas más y no te dio nada escrito, no te quedes en tu casa esperando.', 'Te echaron de palabra. ¿Mañana vas a trabajar o no?', 'Te dijeron «después te llamo». ¿Estás despedido o no?', 'Te echaron un viernes y el lunes figura que faltaste.'],
  ['Si te echaron de palabra, comentá DESPIDO o mandanos un mensaje antes de escribirles.', 'Comentá DESPIDO y vemos juntos qué poner en el telegrama.'], '≈52 s'),
 ('C', 'legal', '¿Legal o ilegal? Lo que te hace tu jefe', [
  L('0:00', 'E', '¿Tu jefe te puede hacer firmar una renuncia?', 'Gancho · en pantalla: LEGAL / ILEGAL'),
  L('0:03', 'V', 'Ilegal. Renunciar es una decisión tuya. Nadie te puede obligar.', AV),
  L('0:08', 'E', '¿Te puede echar de palabra?', 'Problema'),
  L('0:10', 'V', 'No. Tiene que ser por escrito. Si solo te lo dijo, pedí que lo escriba.', AV + ' · Explica el problema · acá no se enciende ninguna de las dos palabras'),
  L('0:16', 'E', '¿Y podés grabar esa charla?'),
  L('0:18', 'V', 'Legal, si vos estás en la conversación.', AV),
  L('0:22', 'E', '¿Te puede bajar el sueldo porque el mes vino flojo?'),
  L('0:26', 'V', 'Ilegal. Si el negocio anda mal, eso no se descuenta de tu sueldo.', AV),
  L('0:31', 'V', 'Si te está pasando, no discutas en la puerta. Pedí todo por escrito.', 'Muestra la solución'),
  L('0:37', 'V', 'Sin nada escrito, es tu palabra contra la de ellos. Con un papel o un mensaje se puede reclamar.', AV + ' · Explica la solución')],
  'Si te pasó alguna, comentá DESPIDO o mandanos un mensaje.',
  ['¿Tu jefe te puede hacer firmar una renuncia?', '¿Te pueden echar de palabra?', '¿Podés grabar a tu jefe?', '¿Te pueden bajar el sueldo porque el mes vino flojo?'],
  ['Si te pasó alguna, comentá DESPIDO o mandanos un mensaje.', '¿Cuál te pasó a vos? Comentá DESPIDO y la vemos.'], '≈48 s')]),

('R-27', 'Un pozo en la ruta: ¿quién paga?', 'Carlos', 'CHOQUE', 'A',
 'el mismo tema hizo 1,4 millones de vistas en una cuenta de Salta, y ofrecer el fallo le trajo 4.549 comentarios. Sirve para enero, con la gente en la ruta.', [
 ('A', 'fallo', '¿Quién paga si un pozo te rompe la moto?', [
  L('0:00', 'V', '¿Quién paga si un pozo te rompe la moto?', 'Gancho · en pantalla: ¿QUIÉN PAGA SI UN POZO TE ROMPE LA MOTO?'),
  L('0:04', 'V', 'Le pasó a un hombre en Mendoza. Iba por la ruta, agarró un pozo sin ninguna señal y se le reventó la cubierta.', 'Problema · caso público (El Sol y Diario Judicial, septiembre de 2026)'),
  L('0:12', 'V', 'Reclamó. Y Vialidad le contestó que la culpa era de él, por ir rápido.', 'Explica el problema · caso público, revisar contra el fallo'),
  L('0:20', 'V', 'Con esa respuesta, mucha gente deja de reclamar.', 'Explica el problema'),
  L('0:23', 'V', 'Él siguió. Una pericia mostró que la causa fue el pozo, y la Justicia condenó a Vialidad a pagarle.', 'Muestra la solución · caso público'),
  L('0:29', 'V', '¿Por qué? Porque el que tiene a cargo la ruta tiene que mantenerla y avisar si hay peligro.', AV + ' · Explica la solución'),
  L('0:36', 'V', 'Pero al pozo hay que probarlo. Una foto de ese día vale mucho, porque después lo tapan.', AV + ' · Explica la solución')],
  'Si querés leer el fallo, comentá CHOQUE y te lo mandamos.',
  ['¿Quién paga si un pozo te rompe la moto?', 'Un pozo le reventó la cubierta y demandó a Vialidad. Ganó.', 'Le dijeron que la culpa era suya. El juez dijo otra cosa.', 'Rompiste el auto en un pozo. ¿A quién le reclamás el arreglo?'],
  ['Si querés leer el fallo, comentá CHOQUE y te lo mandamos.', 'Si te pasó, comentá CHOQUE o mandanos un mensaje.'], '≈45 s'),
 ('B', 'animado', 'Un pozo te rompió la moto', [
  L('0:00', 'O', 'Un pozo te rompió la moto. ¿Alguien te lo paga?', 'Gancho · placa: UN POZO TE ROMPIÓ LA MOTO / ¿QUIÉN PAGA?'),
  L('0:04', 'O', 'Casi nadie reclama, porque parece mala suerte.', 'Problema · la moto en la banquina'),
  L('0:09', 'O', 'Pero esa calle tiene un responsable. Puede ser el municipio o Vialidad.', AV + ' · Explica el problema · el pozo con un cartel de cada uno'),
  L('0:16', 'O', 'Si no la arreglaron ni pusieron una señal, se les puede reclamar.', AV + ' · Muestra la solución'),
  L('0:22', 'O', 'Para eso tenés que mostrar que el pozo estaba ahí. Sacale una foto con algo al lado, para que se vea el tamaño.', AV + ' · Explica la solución · una zapatilla al lado del pozo'),
  L('0:30', 'O', 'Y si te lastimaste, andá a la guardia ese mismo día. Ese papel dice cuándo fue.', AV + ' · Explica la solución')],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Un pozo te rompió la moto. ¿Alguien te lo paga?', 'Ese pozo lo tenía que arreglar alguien.', 'Rompiste la llanta en un pozo. ¿La pagás vos?', 'Nadie arregló ese pozo. ¿Por qué lo pagás vos?'],
  ['Si te pasó, comentá CHOQUE o mandanos un mensaje.', 'Mandáselo al que anda en moto. Y si te pasó, comentá CHOQUE.'], '≈40 s'),
 ('C', 'escena', 'Qué hacer si te caés por un pozo', [
  L('0:00', 'O', 'Venís en la moto, no ves el pozo y te vas al piso.', 'Gancho · se ve la ruta desde el manubrio · título: QUÉ HACER SI TE CAÉS POR UN POZO'),
  L('0:05', 'O', 'Te levantás, corrés la moto y te vas a tu casa con bronca.', 'Problema · las manos levantando la moto'),
  L('0:10', 'O', 'Cuando querés reclamar, el pozo ya está tapado. Y sin una foto no tenés cómo mostrarlo.', AV + ' · Explica el problema'),
  L('0:17', 'O', 'Antes de irte, sacá el celular.', 'Muestra la solución · placa: ANTES DE IRTE'),
  L('0:20', 'O', 'Filmá el pozo y después levantá la cámara, para que se vea la calle.', AV + ' · Explica la solución · el celular filmando'),
  L('0:26', 'O', 'Si alguien vio la caída, pedile el teléfono.', AV + ' · Explica la solución'),
  L('0:30', 'O', 'Y hacete ver ese mismo día, aunque creas que fue un golpe nomás.', AV + ' · Explica la solución')],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Venís en la moto, no ves el pozo y te vas al piso.', 'Te caíste por un pozo. No te vayas todavía.', 'Mañana ese pozo puede estar tapado.', 'Antes de levantar la moto, sacale una foto al pozo.'],
  ['Si te pasó, comentá CHOQUE o mandanos un mensaje.', 'Si tenés la foto, comentá CHOQUE y la miramos.'], '≈38 s')]),

('R-29', 'Te lastimaste en el trabajo: ¿quién te paga el mes?', 'Roberto', 'ART', 'B',
 'es el formato con más vistas de toda la búsqueda (5,9 millones), llevado a la ART. La versión animada está en «Videos animados».', [
 ('A', 'animadoart', '¿Y ahora quién me paga el mes?', [
  L('0:00', 'O', 'Te lastimaste en el trabajo. ¿Y ahora quién te paga el mes?', 'Gancho · la caída desde una escalera'),
  L('0:05', 'O', 'Por ese miedo, muchos vuelven a trabajar doloridos.', 'Problema'),
  L('0:10', 'O', 'La lesión empeora. Y cuando reclamás, te preguntan por qué seguiste trabajando.', AV + ' · Explica el problema'),
  L('0:17', 'O', 'Avisá el mismo día y pedí que hagan la denuncia a la ART.', AV + ' · Muestra la solución'),
  L('0:23', 'O', 'Con la denuncia te tienen que dar el tratamiento.', AV + ' · Explica la solución · la camilla y el médico'),
  L('0:27', 'O', 'Y mientras no puedas trabajar, seguís cobrando. Primero paga tu empleador y después la ART.', AV + ' · Explica la solución · el calendario cambia de mano'),
  L('0:35', 'O', 'Si te dan el alta y todavía te duele, preguntá antes de firmar conforme.', AV + ' · Explica la solución')],
  'Si te pasó, comentá ART o mandanos un mensaje.',
  ['Te lastimaste en el trabajo. ¿Y ahora quién te paga el mes?', 'No podés trabajar por la lesión. ¿Seguís cobrando?', 'Volviste a trabajar dolorido por miedo a no cobrar.', 'Te caíste en el trabajo y lo primero que pensaste fue en el sueldo.'],
  ['Si te pasó, comentá ART o mandanos un mensaje.', 'Mandáselo a un compañero. Y si te pasó a vos, comentá ART.'], '≈42 s'),
 ('B', 'jefe2', '«No hagas la denuncia, yo te pago el médico»', [
  L('0:00', 'J', 'No hagas la denuncia. Yo te pago el médico.', 'Gancho'),
  L('0:03', 'W', '¿Y si mañana no puedo mover la mano?', 'Problema'),
  L('0:06', 'J', 'Te tomás unos días y listo.'),
  L('0:08', 'W', '¿Y esos días me los pagás?'),
  L('0:10', 'J', 'Vemos.', 'Problema'),
  L('0:12', 'W', 'Si no hay denuncia, para la ART no me pasó nada. Y si la mano me queda mal, me arreglo solo.', AV + ' · Explica el problema'),
  L('0:20', 'J', 'Es que me vas a traer problemas.'),
  L('0:23', 'W', 'La ART está para eso. Si la llamás hoy, me atienden y sigo cobrando.', AV + ' · Muestra la solución'),
  L('0:29', 'J', '¿Y si no la llamo?'),
  L('0:31', 'W', 'La llamo yo. El trabajador también puede hacer la denuncia.', AV + ' · Explica la solución')],
  'Si te pidieron que no denuncies, comentá ART o mandanos un mensaje.',
  ['No hagas la denuncia. Yo te pago el médico.', 'No digas que fue acá. Decí que te caíste en tu casa.', 'Si hacés la denuncia, me complicás a mí.', 'Es un golpe. Mañana venís y no pasó nada.'],
  ['Si te pidieron que no denuncies, comentá ART o mandanos un mensaje.', '¿Te lo dijeron a vos? Comentá ART.'], '≈40 s'),
 ('C', 'povcalle', '¿Voy al hospital y listo?', [
  L('0:00', 'E', 'Doctor, me lastimé en el trabajo. ¿Voy al hospital y listo?', 'Gancho · se ve una mano vendada'),
  L('0:04', 'V', 'Andá. Pero no digas solo que te duele: decí que te pasó trabajando.', AV + ' · Problema'),
  L('0:09', 'E', '¿Y qué cambia?'),
  L('0:10', 'V', 'Que si el papel de la guardia no lo dice, la ART puede contestar que no te pasó trabajando.', AV + ' · Explica el problema'),
  L('0:16', 'E', '¿Y en el trabajo qué hago?'),
  L('0:18', 'V', 'Avisá hoy, por mensaje, así queda la fecha. Y pedí el teléfono de la ART.', AV + ' · Muestra la solución'),
  L('0:24', 'E', '¿Y si mi jefe no quiere?'),
  L('0:26', 'V', 'Llamás vos. La denuncia la puede hacer el trabajador.', AV + ' · Explica la solución'),
  L('0:30', 'E', '¿Y el sueldo?'),
  L('0:31', 'V', 'Lo seguís cobrando mientras no puedas trabajar.', AV + ' · Explica la solución')],
  'Si te lastimaste trabajando, comentá ART o mandanos un mensaje.',
  ['Doctor, me lastimé en el trabajo. ¿Voy al hospital y listo?', 'Doctor, me caí en el trabajo y no dije nada. ¿Hice mal?', 'Doctor, mi jefe no quiere llamar a la ART. ¿Qué hago?', 'Doctor, si no puedo trabajar, ¿me siguen pagando?'],
  ['Si te lastimaste trabajando, comentá ART o mandanos un mensaje.', '¿Tenés el papel de la guardia? Comentá ART y lo vemos.'], '≈38 s')]),

('R-30', 'Te chocaron y no tenés seguro', 'Carlos', 'CHOQUE', 'A',
 'dos cuentas argentinas de abogados ya lo contaron. Es la duda que hace que la gente ni pregunte.', [
 ('A', 'pov', 'Me chocaron y no tengo seguro', [
  L('0:00', 'E', 'Doctor, me chocaron, pero yo no tenía seguro. Ya fue, ¿no?', 'Gancho · en pantalla: NO TENÍA SEGURO'),
  L('0:04', 'V', 'Pará. ¿Te chocaron o chocaste vos?', 'Problema'),
  L('0:07', 'E', 'Me chocaron de atrás. Estaba parado en el semáforo.'),
  L('0:10', 'V', 'Entonces lo que importa es el seguro del que te chocó. El tuyo es otro tema.', AV + ' · Explica el problema'),
  L('0:16', 'E', '¿O sea que puedo reclamar igual?'),
  L('0:18', 'V', 'Sí. Que no tengas seguro te puede traer una multa. No te saca el derecho a reclamar.', AV + ' · Muestra la solución'),
  L('0:25', 'E', '¿Y qué necesito?'),
  L('0:26', 'V', 'Los datos del otro auto y las fotos. Con eso le reclamamos a su seguro.', AV + ' · Explica la solución'),
  L('0:32', 'E', '¿Y si me ofrecen algo antes?'),
  L('0:34', 'V', 'No firmes nada hasta que lo veamos.', 'Explica la solución')],
  'Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.',
  ['Doctor, me chocaron, pero yo no tenía seguro. Ya fue, ¿no?', 'Doctor, me chocaron y tenía el registro vencido. ¿Puedo reclamar?', 'Me da vergüenza preguntar, pero no tenía seguro.', 'Doctor, el que me chocó dice que sin seguro no me paga nada.'],
  ['Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.', '¿Te pasó? Comentá CHOQUE y mandanos las fotos.'], '≈42 s'),
 ('B', 'autitos', 'Este auto no tiene seguro', [
  L('0:00', 'V', 'Este auto no tiene seguro. Y este lo choca de atrás. ¿Quién paga?', 'Gancho · los dos autitos sobre el escritorio'),
  L('0:05', 'V', 'Mucha gente cree que el que no tiene seguro pierde.', 'Problema'),
  L('0:10', 'V', 'Por eso no reclama. Y el que lo chocó se va sin pagar.', 'Explica el problema'),
  L('0:15', 'V', 'Pero al choque lo causó este. Entonces responde el seguro de este.', AV + ' · Muestra la solución · señala el auto de atrás'),
  L('0:21', 'V', 'El que no tiene seguro igual está en falta y le pueden hacer una multa. Son dos problemas distintos.', AV + ' · Explica la solución'),
  L('0:29', 'V', 'Para reclamar necesitás la patente de este auto y el nombre de su seguro.', AV + ' · Explica la solución')],
  'Si te chocaron así, comentá CHOQUE o mandanos un mensaje.',
  ['Este auto no tiene seguro. Y este lo choca de atrás. ¿Quién paga?', 'Te chocan y no tenés seguro. ¿Perdiste?', '¿Quién paga este choque? Uno de los dos no tiene seguro.', 'No tener seguro no quiere decir que la culpa sea tuya.'],
  ['Si te chocaron así, comentá CHOQUE o mandanos un mensaje.', 'Mandáselo al que anda sin seguro. Y si te chocaron, comentá CHOQUE.'], '≈38 s')]),

('R-33', 'Te pagan una parte en mano', 'Diego', 'DESPIDO', 'A',
 'es el formato elegido (22-12).', [
 ('A', 'graficos', 'Lo que no dice tu recibo', [
  L('0:00', 'O', 'Te pagan una parte por recibo y otra en mano. ¿Sabés qué pasa si te echan?', 'Gancho · un recibo de sueldo en el centro y al lado un sobre con billetes · título: UNA PARTE EN MANO'),
  L('0:06', 'O', 'Te hacen la cuenta con lo que dice el recibo. El sobre no aparece.', AV + ' · Problema · el recibo se ilumina y el sobre se borra'),
  L('0:11', 'O', 'La indemnización sale de tu sueldo. Si en el papel ganás menos, te pagan menos.', AV + ' · Explica el problema · dos barras: una baja, «lo que dice el recibo», y una alta, «lo que cobrás»'),
  L('0:17', 'O', 'Con el aguinaldo pasa lo mismo.', AV + ' · Explica el problema · las mismas barras, con el título AGUINALDO'),
  L('0:20', 'O', 'Esa parte también se puede reclamar. Pero hay que poder mostrarla.', AV + ' · Muestra la solución · la barra baja crece hasta igualar a la alta'),
  L('0:26', 'O', 'Guardá los mensajes donde te avisan del pago. Y si un compañero cobra igual que vos, puede contarlo.', AV + ' · Explica la solución · un chat y, al lado, dos personas'),
  L('0:33', 'O', 'Anotá cuánto te dieron cada mes. Con el tiempo, nadie se acuerda.', AV + ' · Explica la solución · un calendario que se va llenando'),
  L('0:38', 'O', 'Y si ya te dieron la liquidación, traela antes de firmar.', AV + ' · Explica la solución · la liquidación con la línea de la firma vacía')],
  'Si cobrás una parte en mano, comentá DESPIDO o mandanos un mensaje.',
  ['Te pagan una parte por recibo y otra en mano. ¿Sabés qué pasa si te echan?', 'Tu recibo dice que ganás menos de lo que ganás.', 'Hay una parte de tu sueldo que no figura en ningún lado.', '«Te doy una parte en mano, así te conviene.» ¿A quién le conviene?'],
  ['Si cobrás una parte en mano, comentá DESPIDO o mandanos un mensaje.', 'Mandáselo a un compañero que cobra igual. Y si te echaron, comentá DESPIDO.'], '≈45 s')]),
]

PORQUE = {
  'R-25': 'La presentación del estudio, con un solo formato: ya está elegido.',
  'R-26': 'El formato con más vistas de toda la búsqueda.',
  'R-27': 'Para enero, con la gente en la ruta. Al que comenta se le manda el fallo.',
  'R-29': 'La duda es el sueldo. Se graba con dos personas o como consulta en la puerta del estudio.',
  'R-30': 'Se graba en diez minutos, en el escritorio.',
  'R-33': 'No hace falta grabar a nadie: es todo animado.',
}
