"""Guiones de enero 2027 (22 y 23-12). Los usa armar-tablero.py. Fuente y números de cada referencia: REELS-2027-01.md del cliente.
Quién habla: V a cámara · E pregunta en off · P en pantalla · 1 y 2 las dos personas del banco (con el cartel de VOCES).
Sin cifras ni artículos de ley.
"""
L = lambda t, q, x, n='': [t, q, x, n]
AV = 'A validar'

FORMATOS = {
 'problema': ('el problema primero, después el equipo', 'DduVFonpSP-', '«Conoce quiénes somos» · @actua_legal · 15,9 mil vistas · el video de equipo de abogados con más vistas que encontré',
   'De pie en la oficina, plano medio, con el logo atrás. La primera mitad la dice una sola persona. Después cada uno dice su nombre en un plano propio, con la misma luz y el mismo fondo.'),
 'primera': ('la primera vez en el estudio', 'De-erbFjkp6', '«Me chocaron, pero no tengo licencia ni seguro» · @abogado.nicoparisi (La Plata) · se toma solo la forma de filmar · 34,2 mil vistas; lo normal en su cuenta son 700',
   'La cámara es la persona que entra por primera vez: se ve la puerta, el escritorio y a veces sus manos. No se le ve la cara. El abogado le contesta mirándola. En la última respuesta se ven los cuatro, con una placa por persona.'),
}

# (código, tema, persona, palabra, recomendada, por qué, [versiones])
# versión = (letra, formato, título, líneas, cierre, arranques, cierres, duración)
TEMAS = [
('R-25', 'El estudio: con quién vas a hablar', 'amplio', 'CONSULTA', 'A',
 'es el formato elegido el 22-12 y muestra a los cuatro. La B contesta las dudas de alguien que nunca consultó.', [
 ('A', 'problema', 'No sabés ni a quién llamar', [
  L('0:00', 'V', 'Te llegó una carta documento y no sabés ni a quién llamar.', 'Gancho · en pantalla: ¿A QUIÉN LLAMO?'),
  L('0:05', 'V', 'Un amigo te dice una cosa. En internet dice otra.', 'Problema'),
  L('0:09', 'V', 'Y ninguno leyó tus papeles.', 'Explica el problema'),
  L('0:12', 'V', 'En el estudio empezamos por ahí. Nos contás qué pasó y leemos lo que tengas.', 'Muestra la solución'),
  L('0:18', 'V', 'Puede ser un divorcio o una herencia. Empezamos siempre igual.', 'Muestra la solución'),
  L('0:22', 'V', 'Después te decimos qué se puede hacer y cuál es el primer paso.', AV + ' · Explica la solución'),
  L('0:27', 'V', 'Sergio Rosa, derecho tributario.', 'Placa: Dr. Sergio H Rosa'),
  L('0:30', 'V', 'Matías Seery, derecho penal.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:33', 'V', 'Ayelén Barzala, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:36', 'V', 'Lucía Patthey, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  L('0:39', 'V', 'Somos Sergio Rosa y Asociados. Hace treinta años que atendemos en San Pedro.', 'Los cuatro en el mismo plano')],
  'Si no sabés por dónde empezar, comentá CONSULTA o mandanos un mensaje.',
  ['Te llegó una carta documento y no sabés ni a quién llamar.', 'Hay que hacer una sucesión y en la familia nadie sabe por dónde empezar.', 'Te querés separar y no sabés qué pasa con la casa.', 'Todos te dan consejos. Nadie leyó tus papeles.'],
  ['Si no sabés por dónde empezar, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y empezamos por leer lo que tengas.'], '≈50 s'),
 ('B', 'primera', 'Nunca fui a un abogado', [
  L('0:00', 'E', 'Nunca fui a un abogado. No sé ni cómo es.', 'Gancho · se abre la puerta del estudio · en pantalla: NUNCA FUI A UN ABOGADO'),
  L('0:04', 'V', 'Pasá, sentate. ¿Qué te pasó?'),
  L('0:06', 'E', 'Es que no sé si esto es para un abogado.', 'Problema'),
  L('0:09', 'V', 'Le pasa a mucha gente. Lo van dejando, y cuando vienen ya firmaron algo.', AV + ' · Explica el problema'),
  L('0:15', 'E', '¿Y qué tengo que traer?'),
  L('0:17', 'V', 'Lo que tengas. Con una carta o un mensaje ya podemos empezar.', AV + ' · Muestra la solución'),
  L('0:22', 'E', '¿Y después?'),
  L('0:23', 'V', 'Lo leemos y te decimos si hay algo para hacer. Si no hay, también te lo decimos.', AV + ' · Explica la solución'),
  L('0:29', 'E', '¿Y quién me va a atender?'),
  L('0:31', 'V', 'Somos cuatro abogados. Según el tema, te atiende uno u otro.', AV + ' · Explica la solución · los cuatro en el mismo plano, placa con el nombre completo de cada uno'),
  L('0:36', 'V', 'Y hace treinta años que el estudio está en San Pedro.', 'Los cuatro en el mismo plano')],
  'Si tenés una duda y no sabés si es para un abogado, comentá CONSULTA o mandanos un mensaje.',
  ['Nunca fui a un abogado. No sé ni cómo es.', 'No sé si lo mío es para un abogado.', 'Me llegó una carta documento. ¿Se la muestro a alguien?', 'Me da vergüenza preguntar, pero no entiendo este papel.'],
  ['Si tenés una duda y no sabés si es para un abogado, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y contanos qué te pasó.'], '≈48 s')]),
]

# ── 23-12: R-26, R-27, R-29 y R-30 en los formatos que mandó Emanuel. Las versiones viejas quedaron en
# REELS-2027-01-VERSIONES-ANTERIORES.md. Los tiempos se calculan solos según las palabras de cada línea.
FORMATOS.update({
 'tele': ('teleprompter, con un ejemplo', 'CzsLyJKMxE0', '«¿Qué es el fideicomiso?» · @jorgecervantesmx',
   'Sentado, plano medio y fijo, saco y micrófono de solapa, leyendo en el teleprompter. La pregunta en una placa blanca al principio y subtítulo de pocas palabras. Contesta en una frase y después lo baja a un ejemplo que empieza con «imaginá que…».'),
 'dinamico': ('dinámico, con micrófono en mano', 'DgdaAxtH3A8', '«¿Cuál es el peor error cuando querés ganar más dinero?» · @ferloymx',
   'En la calle. Se ve la mano de quien pregunta, con el micrófono. El abogado baja del auto o sale del estudio y contesta mientras se mueve; cada respuesta es una toma distinta. El que pregunta no se la cree y le discute. En las preguntas, la imagen pasa a blanco y negro.'),
 'dos': ('elegir entre dos opciones', 'DbcPElHRNu0', '«Cárcel o no cárcel» · @clemente.jimenez_ · su otro video con este formato, «Legal o ilegal», tiene 21 mil me gusta',
   'Sentado, cámara fija, micrófono en mano. Arriba, las dos opciones escritas todo el video. Dice la situación, contesta en una o dos palabras y da el porqué. Una foto redonda de cada caso aparece abajo y sube al lado que corresponde.'),
 'cual': ('elegir entre dos opciones: ¿cuál sirve más?', 'Dao0y_wuPhq', '«¿Qué vale más como prueba: tres testigos o una cámara?» · @dorrego_abogado · se toma la mecánica, no el resultado (6 me gusta)',
   'Alguien pregunta desde atrás de la cámara y da siempre dos opciones. Las dos aparecen dibujadas, una a cada lado, y queda solo la que elige. Contesta con una y da el porqué en una frase.'),
 'top': ('top 10', 'DajR77LDNRo', '«Ranking de habilidades de la vida» · @pedro.castre · 105 mil me gusta y 1.718 comentarios',
   'Sentado, cámara fija. Los números del 1 al 10 a la izquierda, vacíos desde el primer cuadro. Nombra la cosa, dice el puesto y por qué, en desorden, y una foto redonda ocupa ese lugar. El 1 queda para el final: es lo que sostiene el video.'),
 'banco': ('el banco: uno y otro', 'DalNb38xFNN', '«Emprendedor y empresario» · @dr.juanpablogalvez · 5,4 mil me gusta',
   'Dos personas sentadas en un banco de plaza, plano general fijo. Arriba de cada una, su cartel; se pone dorado el del que habla. Hablan a cámara por turnos y recién al final se miran.'),
})


def _v(letra, formato, titulo, lineas, cierre, arranques, cierres, voces=None):
    """Arma una versión con los tiempos calculados: unas 2,7 palabras por segundo."""
    t, out = 0.0, []
    for quien, texto, *nota in lineas:
        out.append(L(f'{int(t) // 60}:{int(t) % 60:02d}', quien, texto, nota[0] if nota else ''))
        t += max(1.6, len(texto.split()) / 2.7 + .3)
    t += len(cierre.split()) / 2.7
    v = (letra, formato, titulo, out, cierre, [lineas[0][1]] + arranques, [cierre] + cierres, f'≈{round(t)} s')
    if voces: VOCES[titulo] = voces
    return v


VOCES = {}
P, X, S = 'Problema', 'Explica el problema', 'Muestra la solución'
Y = 'Explica la solución'
va = lambda n='': AV + (' · ' + n if n else '')

TEMAS += [
('R-26', '«Desde mañana no vengas más»', 'Diego', 'DESPIDO', 'A', 'cada caso es una duda de verdad y se contesta en dos palabras.', [
 _v('A', 'dos', 'Te echaron de palabra: ¿lo hacés o no?', [
  ('V', 'Te dijeron «no vengas más». ¿Esto lo hacés o no?', 'Gancho · arriba, todo el video: SÍ / NO'),
  ('V', 'Quedarte en tu casa esperando que te llamen. No. Después pueden decir que faltaste.', va(X + ' · va a NO')),
  ('V', 'Pedir que te lo digan por escrito. Sí. De palabra es difícil de probar.', va(S + ' · va a SÍ')),
  ('V', 'Firmar un papel sin leerlo para irte rápido. No. Puede ser tu renuncia.', va('va a NO')),
  ('V', 'Guardar los mensajes de tu jefe. Sí. Ahí puede estar lo que te dijo.', 'va a SÍ'),
  ('V', 'Contestarle enojado por WhatsApp. No. Eso también queda guardado.', 'va a NO'),
  ('V', 'Mandar un telegrama para que aclaren si seguís trabajando. Sí. Para el trabajador no tiene costo.', va(S + ' · va a SÍ')),
  ('V', 'Pero antes mostranos el texto. Si en el apuro ponés que te vas, puede parecer que renunciaste.', va(Y))],
  'Si te dijeron «no vengas más», comentá DESPIDO o mandanos un mensaje.',
  ['Te echaron de palabra. ¿Mañana vas a trabajar o no?', 'Tu jefe te dijo «después te llamo». ¿Esperás o no?'],
  ['Antes de mandar el telegrama, comentá DESPIDO y lo leemos.']),
 _v('B', 'tele', '¿Qué pasa si te echan de palabra?', [
  ('V', '¿Qué pasa si te echan de palabra?', 'Gancho · placa con la pregunta'),
  ('V', 'Que no queda nada escrito. Y después cada uno puede contar otra cosa.', va(P)),
  ('V', 'Te lo explico con un ejemplo. Imaginá que el viernes tu jefe te dice que no vengas más.', X),
  ('V', 'Vos te quedás en tu casa, porque te lo dijo él. Y a los días te llega una carta: dice que faltaste sin avisar.', va(X)),
  ('V', 'Ahora parece que el que se fue sos vos.', va(X)),
  ('V', '¿Cómo se arregla? Con un telegrama donde preguntás si seguís trabajando.', va(S)),
  ('V', 'Así tienen que aclararlo por escrito. Y si no contestan, ese silencio también sirve para reclamar.', va(Y)),
  ('V', 'Se manda desde el correo y para el trabajador no tiene costo.', va(Y))],
  'Si te echaron de palabra, comentá DESPIDO o mandanos un mensaje antes de escribirles.',
  ['¿Te pueden echar sin darte ningún papel?', 'Te echaron un viernes y el lunes figura que faltaste.'],
  ['Comentá DESPIDO y vemos juntos qué poner en el telegrama.']),
 _v('C', 'dinamico', 'El peor error cuando te echan de palabra', [
  ('E', '¿Cuál es el peor error cuando te echan de palabra?', 'Gancho'),
  ('V', 'Irte a tu casa y esperar que te llamen.', P),
  ('E', '¿Pero por qué? Si me dijeron que no vaya más.'),
  ('V', 'Te lo dijeron, pero no lo escribieron. Después pueden decir que faltaste.', va(X)),
  ('E', 'Ah, entonces voy igual y me siento en mi escritorio.'),
  ('V', 'No hace falta. Mandás un telegrama y preguntás si seguís trabajando.', va(S)),
  ('E', '¿Y si no me contestan?'),
  ('V', 'Ese silencio también sirve para reclamar.', va(Y)),
  ('E', '¿Y cuánto me sale?'),
  ('V', 'El telegrama, nada. Para el trabajador no tiene costo.', va(Y)),
  ('E', '¿Y qué escribo?')],
  'Comentá DESPIDO o mandanos un mensaje, y lo vemos antes de que lo mandes.',
  ['Me echaron, pero no me dieron ningún papel. ¿Qué hago?', 'Me dijeron «no vengas más». ¿Mañana voy o no?'],
  ['Si te pasó, comentá DESPIDO o mandanos un mensaje.']),
 _v('D', 'top', 'Top 10: lo que más te sirve si te echan', [
  ('V', 'Te echaron de palabra. ¿Qué es lo que más te sirve?', 'Gancho · título fijo: TOP 10 SI TE ECHAN'),
  ('V', 'Discutir en la puerta. El diez. No cambia nada y te podés arrepentir de lo que dijiste.', P),
  ('V', 'Guardar los recibos de sueldo. El cuatro. Muestran cuánto cobrabas.', va()),
  ('V', 'Contárselo a un compañero. El ocho. Si estaba ahí, puede ser testigo.', va()),
  ('V', 'Buscar en internet cuánto te toca. El siete. Te da una idea, pero cada sueldo es distinto.'),
  ('V', 'Esperar que te llamen. El nueve. Pasan los días y después dicen que faltaste.', va(X)),
  ('V', 'Anotar qué día fue y quién te lo dijo. El cinco. En un mes no te vas a acordar.'),
  ('V', 'Pedir la liquidación. El seis. Te corresponde, pero hacela revisar.', va()),
  ('V', 'Guardar los mensajes de tu jefe. El tres. Ahí puede estar lo que no te quiso firmar.'),
  ('V', 'No firmar nada ese día. El dos. Un papel firmado después es difícil de dar vuelta.', va()),
  ('V', 'Y mandar un telegrama. El uno. Es la forma de que aclaren por escrito si seguís trabajando.', va(S + ' y la explica'))],
  'Si te echaron, comentá DESPIDO o mandanos un mensaje.',
  ['Te echaron. El uno de esta lista casi nadie lo hace a tiempo.', 'Te quedaste sin trabajo hoy. ¿Qué hacés primero?'],
  ['¿En cuál estás vos? Comentá DESPIDO y lo vemos.']),
 _v('E', 'banco', 'Uno esperó, el otro mandó un telegrama', [
  ('1', 'Me dijeron «no vengas más» y me fui a mi casa.', 'Gancho'),
  ('2', 'Me dijeron «no vengas más» y pedí que me lo escriban.'),
  ('1', 'Me quedé esperando que me llamaran.', P),
  ('2', 'Mandé un telegrama para preguntar si seguía trabajando.', va(S)),
  ('1', 'A los días me llegó una carta. Decía que yo había faltado.', va(X)),
  ('2', 'A mí no me contestaron. Y eso también me sirvió para reclamar.', va(Y)),
  ('1', 'Cuando me dieron la liquidación, la firmé en el momento.', X),
  ('2', 'Yo la hice revisar antes de firmar.', Y),
  ('1', '¿Y cómo sabías todo eso?', 'se miran por primera vez'),
  ('2', 'No lo sabía. Le mandé un mensaje al estudio antes de contestar.')],
  'Si te pasó, comentá DESPIDO o mandanos un mensaje.',
  ['A los dos nos echaron el mismo día.', 'A mí me echaron un viernes.'], ['Antes de contestarles, comentá DESPIDO.'],
  {'1': 'Esperó', '2': 'Mandó el telegrama'})]),

('R-27', 'Un pozo en la ruta: ¿quién paga?', 'Carlos', 'CHOQUE', 'A', 'el que pregunta dice lo mismo que pensaría cualquiera, y la respuesta trae un caso real.', [
 _v('A', 'dinamico', 'El peor error cuando agarrás un pozo', [
  ('E', '¿Cuál es el peor error cuando rompés el auto en un pozo?', 'Gancho'),
  ('V', 'Cambiar la cubierta y seguir viaje.', P),
  ('E', '¿Y qué voy a hacer? Fue mala suerte.'),
  ('V', 'No siempre. Esa calle la tiene que mantener alguien: el municipio o Vialidad.', va(X)),
  ('E', 'Ah, ¿y me lo van a pagar así nomás?'),
  ('V', 'No. Lo más probable es que te digan que ibas rápido.', X),
  ('E', '¿Entonces pierdo?'),
  ('V', 'En Mendoza a un hombre le dijeron eso. Una pericia mostró que fue el pozo, y la Justicia condenó a Vialidad a pagarle.', 'Caso público, revisar contra el fallo'),
  ('E', '¿Y yo qué hago?'),
  ('V', 'Antes de irte, sacale una foto al pozo. Después lo tapan y no tenés cómo mostrarlo.', va(S + ' y la explica'))],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Agarré un pozo y rompí la llanta. ¿La pago yo?', 'Rompí la moto en un pozo. ¿A quién le reclamo?'],
  ['Si querés leer el fallo, comentá CHOQUE y te lo mandamos.']),
 _v('B', 'tele', '¿Quién paga si un pozo te rompe la moto?', [
  ('V', '¿Quién paga si un pozo te rompe la moto?', 'Gancho · placa con la pregunta'),
  ('V', 'El que tiene a cargo esa calle. Tiene que mantenerla y avisar si hay peligro.', va(P)),
  ('V', 'Te lo explico con un caso real. Un hombre iba en moto por la ruta, en Mendoza. Agarró un pozo sin ninguna señal y se le reventó la cubierta.', 'Caso público (El Sol y Diario Judicial, septiembre de 2026)'),
  ('V', 'Reclamó. Y Vialidad le contestó que la culpa era de él, por ir rápido.', X + ' · caso público, revisar contra el fallo'),
  ('V', 'Con esa respuesta, mucha gente deja de reclamar. Él siguió.', X),
  ('V', 'Una pericia mostró que la causa fue el pozo, y la Justicia condenó a Vialidad a pagarle.', S + ' · caso público'),
  ('V', '¿Qué necesitás vos? Mostrar que el pozo estaba ahí. Una foto de ese día vale mucho, porque después lo tapan.', va(Y))],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Rompiste el auto en un pozo. ¿A quién le reclamás el arreglo?', 'Un pozo le reventó la cubierta y demandó a Vialidad. Ganó.'],
  ['Si querés leer el fallo, comentá CHOQUE y te lo mandamos.']),
 _v('C', 'top', 'Top 10: lo que más te sirve si agarrás un pozo', [
  ('V', 'Rompiste la moto en un pozo. ¿Qué es lo que más te sirve para reclamar?', 'Gancho · título fijo: TOP 10 SI AGARRÁS UN POZO'),
  ('V', 'Quejarte en el grupo del barrio. El diez. Te desahogás, pero nadie te paga el arreglo.', P),
  ('V', 'El presupuesto del mecánico. El cinco. Muestra cuánto cuesta arreglarla.', va()),
  ('V', 'Volver otro día a sacar la foto. El nueve. Puede que ya lo hayan tapado.', X),
  ('V', 'La ubicación en el mapa. El siete. Dice en qué calle y a qué altura fue.'),
  ('V', 'La cubierta rota. El seis. No la tires: muestra cómo fue el golpe.', va()),
  ('V', 'Avisarle a tu seguro. El ocho. Fijate si tu póliza lo cubre.', va()),
  ('V', 'Averiguar quién mantiene esa calle. El cuatro. A ese le vas a reclamar.', va()),
  ('V', 'El teléfono de alguien que lo vio. El tres. Puede contar que el pozo estaba ahí.', va()),
  ('V', 'Si te golpeaste, el papel de la guardia. El dos. Dice qué día te atendieron.', va()),
  ('V', 'Y la foto del pozo ese mismo día. El uno. Sin esa foto cuesta mucho mostrar que estaba.', va(S + ' y la explica'))],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Agarraste un pozo. ¿Qué hacés antes de irte?', 'El uno de esta lista lo tenés que hacer en el momento.'],
  ['Si tenés la foto, comentá CHOQUE y la miramos.']),
 _v('D', 'cual', '¿Qué te sirve más después de un pozo?', [
  ('E', 'Te rompió la moto un pozo. ¿Qué te sirve más: una foto o un testigo?', 'Gancho · las dos opciones, una a cada lado'),
  ('V', 'La foto. El pozo lo tapan y el testigo se puede olvidar. La foto queda.', va(P + ' · se enciende FOTO')),
  ('E', '¿Una foto de la moto o una del pozo?'),
  ('V', 'La del pozo. La moto rota no dice contra qué te la rompiste.', va(X + ' · se enciende EL POZO')),
  ('E', '¿El pozo de cerca o la calle entera?'),
  ('V', 'Si tenés que elegir, la calle con el pozo. Se ve dónde fue y que no había ninguna señal.', va(S + ' · se enciende LA CALLE')),
  ('E', '¿Ir a la guardia hoy o mañana?'),
  ('V', 'Hoy, si te golpeaste. Así el papel tiene la misma fecha que el accidente.', va(Y + ' · se enciende HOY')),
  ('E', '¿Arreglar la moto o pedir el presupuesto?'),
  ('V', 'Primero el presupuesto. Dice cuánto cuesta el arreglo, y eso es lo que vas a reclamar.', va(Y + ' · se enciende EL PRESUPUESTO'))],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Un pozo te rompió la moto. ¿Primero la foto o la grúa?', 'Rompiste el auto en un pozo. ¿Qué te guardás?'],
  ['Si tenés la foto, comentá CHOQUE y la miramos.'])]),

('R-29', 'Te lastimaste en el trabajo: ¿quién te paga el mes?', 'Roberto', 'ART', 'A', 'es el formato con más me gusta de los guardados (105 mil) y el tema se presta a ordenar qué hacer primero.', [
 _v('A', 'top', 'Top 10: lo que más te sirve si te lastimás trabajando', [
  ('V', 'Te lastimaste en el trabajo. ¿Qué es lo que más te sirve para seguir cobrando?', 'Gancho · título fijo: TOP 10 SI TE LASTIMÁS TRABAJANDO'),
  ('V', 'Aguantar y seguir trabajando. El diez. Empeora, y después te preguntan por qué no paraste.', va(P)),
  ('V', 'Una foto del lugar. El siete. Muestra con qué te lastimaste.', va()),
  ('V', 'Guardar los recibos de sueldo. El cinco. Se ve cuánto venías cobrando.', va()),
  ('V', 'Que tu jefe te pague el médico. El nueve. Si mañana seguís mal, no quedó ninguna denuncia.', va(X)),
  ('V', 'El nombre del compañero que estaba. El seis. Puede contar cómo fue.', va()),
  ('V', 'Escribirlo en el grupo del trabajo. El ocho. Queda la fecha, pero no es una denuncia.', va()),
  ('V', 'Leer el alta antes de firmarla. El tres. Si todavía te duele, pedí tiempo.', va()),
  ('V', 'Ir a la guardia. El cuatro. Y decir que te pasó trabajando, para que quede escrito.', va()),
  ('V', 'Avisarle a tu empleador por escrito ese mismo día. El dos. De palabra no queda constancia.', va(S)),
  ('V', 'Y la denuncia a la ART. El uno. Con eso te atienden, y seguís cobrando mientras no puedas trabajar.', va(S + ' y la explica'))],
  'Si te lastimaste trabajando, comentá ART o mandanos un mensaje.',
  ['Te lastimaste en el trabajo. ¿Y ahora quién te paga el mes?', 'Te caíste en el trabajo. ¿Qué hacés primero?'],
  ['¿Cuál te faltó hacer? Comentá ART y lo vemos.']),
 _v('B', 'dinamico', 'Me lastimé en el trabajo, ¿quién me paga?', [
  ('E', 'Me lastimé en el trabajo. ¿Quién me paga el mes?', 'Gancho'),
  ('V', 'Primero tu empleador y después la ART. Vos seguís cobrando.', va(P)),
  ('E', '¿Seguro? Mi jefe me dijo que si no voy, no cobro.'),
  ('V', 'Si te lastimaste trabajando, cobrás igual mientras no puedas volver.', va(X)),
  ('E', 'Ah, entonces me quedo en casa y listo.'),
  ('V', 'No. Avisá por escrito hoy y pedí que hagan la denuncia a la ART.', va(S)),
  ('E', '¿Y si mi jefe no la quiere hacer?'),
  ('V', 'La hacés vos. El trabajador también puede.', va(Y)),
  ('E', '¿Y si ya pasaron unos días?'),
  ('V', 'Se complica un poco más, pero preguntá igual.', va(Y))],
  'Si te lastimaste trabajando, comentá ART o mandanos un mensaje.',
  ['Me caí en el trabajo y no dije nada. ¿Hice mal?', 'Mi jefe no quiere llamar a la ART. ¿Qué hago?'],
  ['¿Te lo dijeron a vos? Comentá ART.']),
 _v('C', 'tele', '¿Quién te paga el mes si te lastimás?', [
  ('V', '¿Quién te paga el mes si te lastimás en el trabajo?', 'Gancho · placa con la pregunta'),
  ('V', 'Primero tu empleador y después la ART. Seguís cobrando mientras no puedas trabajar.', va(P)),
  ('V', 'Te lo explico con un ejemplo. Imaginá que te caés de una escalera y te lastimás la espalda.', X),
  ('V', 'Tu jefe te dice: «Tomate unos días y no hagas la denuncia». Y vos le hacés caso.', X),
  ('V', 'Pasan los días y te sigue doliendo. Pero para la ART, ese accidente no existió.', va(X)),
  ('V', '¿Qué había que hacer? Avisar por escrito ese mismo día y pedir la denuncia.', va(S)),
  ('V', 'Con la denuncia te tienen que dar el tratamiento. Y si tu jefe no la hace, la podés hacer vos.', va(Y))],
  'Si te pasó, comentá ART o mandanos un mensaje.',
  ['No podés trabajar por una lesión. ¿Seguís cobrando?', '«No hagas la denuncia, yo te pago el médico.»'],
  ['Si te pidieron que no denuncies, comentá ART.']),
 _v('D', 'dos', '¿Lo cubre la ART, sí o no?', [
  ('V', '¿Esto lo cubre la ART, sí o no?', 'Gancho · arriba, todo el video: LO CUBRE / NO LO CUBRE'),
  ('V', 'Te caés de una escalera trabajando. Lo cubre.', va('va a LO CUBRE')),
  ('V', 'Te lastimás jugando al fútbol el domingo. No lo cubre. No fue trabajando.', va('va a NO LO CUBRE')),
  ('V', 'Te chocan yendo al trabajo, por el camino de siempre. Lo cubre, aunque no hayas llegado.', va('va a LO CUBRE')),
  ('V', 'Te desviaste a visitar a un amigo y te chocan ahí. En principio, no. Saliste del camino.', va('va a NO LO CUBRE')),
  ('V', 'Te duele la espalda por cargar peso todos los días. Lo puede cubrir. No hace falta un accidente.', va('va a LO CUBRE')),
  ('V', '¿Y quién te paga el mes? Primero tu empleador y después la ART, mientras no puedas trabajar.', va(X)),
  ('V', 'Pero tiene que haber una denuncia. Si tu jefe no la hace, la podés hacer vos.', va(S + ' y la explica'))],
  'Si no sabés de qué lado cae lo tuyo, comentá ART o mandanos un mensaje.',
  ['Te chocaron yendo al trabajo. ¿Lo cubre la ART?', 'Te duele la espalda de cargar peso. ¿Es de la ART o no?'],
  ['¿Cuál te pasó a vos? Comentá ART.'])]),

('R-30', 'Te chocaron y no tenés seguro', 'Carlos', 'CHOQUE', 'A', 'se entiende sin audio: los dos tuvieron el mismo choque y les fue distinto.', [
 _v('A', 'banco', 'A los dos los chocaron sin seguro', [
  ('1', 'Me chocaron de atrás y yo no tenía seguro.', 'Gancho'),
  ('2', 'Me chocaron de atrás y yo tampoco tenía seguro.'),
  ('1', 'Me dio vergüenza y me fui.', P),
  ('2', 'Le saqué una foto a la patente y a los dos autos.', va(S)),
  ('1', 'Pensé que, sin seguro, no me correspondía nada.', X),
  ('2', 'El que me chocó sí tenía seguro. Le reclamé a ese.', va(S)),
  ('1', 'El arreglo lo pagué yo.', X),
  ('2', 'A mí me podían multar por no tener seguro. Pero eso es otro tema.', va(Y)),
  ('1', '¿Y quién te explicó eso?', 'se miran por primera vez'),
  ('2', 'Le mandé las fotos al estudio antes de arreglar el auto.')],
  'Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.',
  ['A los dos nos chocaron. Ninguno tenía seguro.', 'Me chocaron y me fui, porque no tenía seguro.'],
  ['¿Te pasó? Comentá CHOQUE y mandanos las fotos.'], {'1': 'No reclamó', '2': 'Reclamó'}),
 _v('B', 'dinamico', 'Me chocaron y no tenía seguro, ¿perdí?', [
  ('E', 'Me chocaron y no tenía seguro. ¿Perdí?', 'Gancho'),
  ('V', 'Pará. ¿Quién chocó a quién?', P),
  ('E', 'Me chocaron de atrás. Estaba parado en el semáforo.'),
  ('V', 'Entonces lo que importa es el seguro del que te chocó.', va(X)),
  ('E', '¿Pero cómo? Si el que está en falta soy yo.'),
  ('V', 'Te pueden hacer una multa. Eso no te saca el derecho a reclamar.', va(S)),
  ('E', 'Ah, entonces arreglo el auto y después veo.'),
  ('V', 'Al revés. Primero las fotos y los datos del otro.', va(Y)),
  ('E', '¿Y si me ofrecen plata ahí mismo?'),
  ('V', 'No firmes nada hasta que lo veamos.', Y)],
  'Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.',
  ['El que me chocó dice que sin seguro no me paga nada. ¿Es así?', 'Me chocaron y tenía el registro vencido. ¿Puedo reclamar?'],
  ['¿Te pasó? Comentá CHOQUE y mandanos las fotos.']),
 _v('C', 'tele', '¿Podés reclamar si no tenías seguro?', [
  ('V', '¿Podés reclamar si te chocaron y no tenías seguro?', 'Gancho · placa con la pregunta'),
  ('V', 'Sí. No tener seguro es una falta tuya, pero el choque lo causó el otro.', va(P)),
  ('V', 'Te lo explico con un ejemplo. Imaginá que estás parado en un semáforo y te chocan de atrás.', X),
  ('V', 'El otro se baja y te dice: «Sin seguro no me podés reclamar nada». Te da vergüenza y te vas.', X),
  ('V', 'Y el arreglo lo terminás pagando vos.', X),
  ('V', 'Son dos temas distintos. Por no tener seguro, te pueden multar. Por el choque, responde el seguro del que te chocó.', va(S)),
  ('V', 'Para reclamarle necesitás la patente y el nombre de ese seguro. Si tenés fotos, mejor.', va(Y))],
  'Si te chocaron así, comentá CHOQUE o mandanos un mensaje.',
  ['Te chocan y no tenés seguro. ¿Quién paga?', '«Sin seguro no me podés reclamar nada.» ¿Es verdad?'],
  ['Mandáselo al que anda sin seguro. Y si te chocaron, comentá CHOQUE.']),
 _v('D', 'dos', 'Sin seguro: ¿podés reclamar o no?', [
  ('V', 'Hubo un choque y no tenías seguro. ¿Podés reclamar o no?', 'Gancho · arriba, todo el video: SÍ / NO'),
  ('V', 'Te chocaron de atrás. Sí. Responde el seguro del que te chocó.', va(S + ' · va a SÍ')),
  ('V', 'Chocaste vos. No. Y el arreglo del otro lo podés terminar pagando vos.', va('va a NO')),
  ('V', 'Ibas de acompañante. Sí. El que va al lado tiene su propio reclamo.', va('va a SÍ')),
  ('V', 'Te chocaron y además tenías el registro vencido. Sí. Es una falta, pero no causó el choque.', va('va a SÍ')),
  ('V', 'Ya firmaste que estabas conforme. Ahí se complica. Por eso no firmes nada en la calle.', va(X + ' · va a NO')),
  ('V', 'No tener seguro te puede traer una multa. No te deja sin reclamo.', va(Y))],
  'Si no sabés de qué lado estás, comentá CHOQUE o mandanos un mensaje.',
  ['Te chocaron y no tenías seguro. ¿Sí o no?', 'Tenías el registro vencido y te chocaron. ¿Podés reclamar?'],
  ['¿Cuál te pasó a vos? Comentá CHOQUE.']),
 _v('E', 'top', 'Top 10: te chocaron y no tenías seguro', [
  ('V', 'Te chocaron y no tenías seguro. ¿Qué es lo que más te sirve?', 'Gancho · título fijo: TOP 10 SI TE CHOCAN SIN SEGURO'),
  ('V', 'Irte rápido por vergüenza. El diez. Te quedás sin los datos del otro.', P),
  ('V', 'Pedir el presupuesto del arreglo. El cinco. Muestra cuánto cuesta.', va()),
  ('V', 'Discutir de quién fue la culpa. El ocho. Eso se ve después, con las fotos.', va()),
  ('V', 'Sacar un seguro al otro día. El siete. Te sirve para adelante, no para este choque.', va()),
  ('V', 'Pedirle perdón al que te chocó. El nueve. Después puede decir que la culpa fue tuya.', va(X)),
  ('V', 'El teléfono de alguien que lo vio. El cuatro. Puede contar quién chocó a quién.', va()),
  ('V', 'Esperar para arreglar el auto. El seis. Primero fotos de todos los golpes.', va()),
  ('V', 'Si te duele algo, ir a la guardia. El tres. Queda escrito qué día fue.', va()),
  ('V', 'Las fotos de los dos autos como quedaron. El dos. Ahí se ve cómo fue el choque.', va(S)),
  ('V', 'Y los datos del seguro del que te chocó. El uno. A ese seguro le vas a reclamar.', va(S + ' y la explica'))],
  'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
  ['Te chocaron, no tenías seguro y te querés ir. Esperá.', 'No tenías seguro y te chocaron. ¿Qué hacés primero?'],
  ['¿Te pasó? Comentá CHOQUE y mandanos las fotos.'])]),
]

PORQUE = {
  'R-25': 'La presentación del estudio, para cualquier consulta.',
  'R-26': 'La duda más urgente: qué hacer el día que te echan sin darte un papel.',
  'R-27': 'Para enero, con la gente en la ruta.',
  'R-29': 'La duda es el sueldo. Sirve para quien se lastimó y para el compañero que estaba al lado.',
  'R-30': 'La duda que hace que la gente ni pregunte.',
}
