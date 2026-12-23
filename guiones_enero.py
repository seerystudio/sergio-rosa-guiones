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
TEMAS = []

# ── 23-12: los formatos que mandó Emanuel. R-27, R-29 y R-33 no están: ya se hicieron animados (animados.html). Las versiones viejas quedaron en
# REELS-2027-01-VERSIONES-ANTERIORES.md. Los tiempos se calculan solos según las palabras de cada línea.
FORMATOS.update({
 'tele': ('teleprompter, con un ejemplo', 'CzsLyJKMxE0', '«¿Qué es el fideicomiso?» · @jorgecervantesmx',
   'Sentado, plano medio y fijo, saco y micrófono de solapa, leyendo en el teleprompter. La pregunta en una placa blanca al principio y subtítulo de pocas palabras. Contesta en una frase y después lo baja a un ejemplo que empieza con «imaginá que…».'),
 'teledos': ('teleprompter, desarma una frase', 'CzsLyJKMxE0', '«¿Qué es el fideicomiso?» · @jorgecervantesmx',
   'Sentado, plano medio y fijo, saco y micrófono de solapa, leyendo en el teleprompter. Empieza con la frase que le dijeron a la persona, en una placa blanca, y después separa las dos cosas que esa frase mezcla.'),
 'dinamico': ('dinámico, con micrófono en mano', 'DgdaAxtH3A8', '«¿Cuál es el peor error cuando querés ganar más dinero?» · @ferloymx',
   'En la calle. Se ve la mano de quien pregunta, con el micrófono. El abogado baja del auto o sale del estudio y contesta mientras se mueve; cada respuesta es una toma distinta. El que pregunta no se la cree y le discute. En las preguntas, la imagen pasa a blanco y negro.'),
 'dinamicodos': ('dinámico, pregunta el abogado', 'DgdaAxtH3A8', '«¿Cuál es el peor error cuando querés ganar más dinero?» · @ferloymx',
   'En la calle, al lado de un auto estacionado, en movimiento y con una toma distinta por respuesta. Al revés que en la referencia: el abogado lleva el micrófono y le pregunta al dueño del auto, que no se la cree. Las respuestas del dueño, en blanco y negro.'),
 'dos': ('elegir entre dos opciones', 'DbcPElHRNu0', '«Cárcel o no cárcel» · @clemente.jimenez_ · su otro video con este formato, «Legal o ilegal», tiene 21 mil me gusta',
   'Sentado, cámara fija, micrófono en mano. Arriba, las dos opciones escritas todo el video. Arranca directo con el primer caso, sin presentar el tema: eso ya está escrito arriba. Dice la situación, contesta en una o dos palabras y da el porqué. Una foto redonda de cada caso aparece abajo y sube al lado que corresponde.'),
 'top': ('top 10', 'DajR77LDNRo', '«Ranking de habilidades de la vida» · @pedro.castre · 105 mil me gusta y 1.718 comentarios',
   'Sentado, cámara fija. Los números del 1 al 10 a la izquierda, vacíos desde el primer cuadro. Arranca directo con la primera, sin presentar el tema: eso ya lo dice el título. Nombra la cosa, dice el puesto y por qué, en desorden, y una foto redonda ocupa ese lugar. El 1 queda para el final: es lo que sostiene el video.'),
 'banco': ('el banco: uno y otro', 'DalNb38xFNN', '«Emprendedor y empresario» · @dr.juanpablogalvez · 5,4 mil me gusta',
   'Dos personas sentadas en un banco de plaza, plano general fijo. Arriba de cada una, su cartel; se pone dorado el del que habla. Hablan a cámara por turnos y recién al final se miran.'),
 'bancodos': ('el banco: el mismo choque, dos versiones', 'DalNb38xFNN', '«Emprendedor y empresario» · @dr.juanpablogalvez · 5,4 mil me gusta',
   'Dos personas sentadas en un banco de plaza, plano general fijo, con su cartel arriba; se pone dorado el del que habla. No son dos casos parecidos: es el mismo choque, contado por el que chocó y por el que estaba parado. Recién al final se miran.'),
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
('R-25', 'El estudio: con quién vas a hablar', 'amplio', 'CONSULTA', 'A', 'sigue el video de referencia, nombra las áreas y muestra a los cuatro.', [
 _v('A', 'problema', 'No saber por dónde empezar', [
  ('V', 'Cuando te chocan o te echan del trabajo, muchas veces no sabés por dónde empezar.', 'Gancho y problema'),
  ('V', 'Para eso está Sergio Rosa y Asociados. Hace treinta años que el estudio atiende en San Pedro.', S),
  ('V', 'Hacemos accidentes de tránsito, accidentes de trabajo y despidos.', 'Una placa por área, a medida que las nombra'),
  ('V', 'Y también sucesiones, familia, penal e impuestos.', 'Una placa por área'),
  ('V', 'Somos Sergio Rosa, especialista en derecho tributario.', 'Placa: Dr. Sergio H Rosa'),
  ('V', 'Matías Seery, especialista en derecho penal.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  ('V', 'Ayelén Barzala, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  ('V', 'Y Lucía Patthey, abogada.', 'Placa con el nombre completo'),  # guardian:ok se presenta con su nombre
  ('V', 'Nos contás qué te pasó y leemos los papeles que tengas. Después te decimos qué se puede hacer.', va(Y + ' · los cuatro en el mismo plano'))],
  'Si no sabés por dónde empezar, comentá CONSULTA o mandanos un mensaje.',
  ['Te chocaron o te echaron, y no sabés ni a quién llamar.', 'Cuando tenés un problema legal, muchas veces no sabés por dónde empezar.', 'Te lastimaste trabajando y cada uno te dice una cosa distinta.'],
  ['Comentá CONSULTA y contanos qué te pasó.']),
 _v('B', 'primera', 'Nunca fui a un abogado', [
  ('E', 'Nunca fui a un abogado. No sé ni cómo es.', 'Gancho · se abre la puerta del estudio · en pantalla: NUNCA FUI A UN ABOGADO'),
  ('V', 'Pasá, sentate. ¿Qué te pasó?'),
  ('E', 'Me chocaron. Pero no sé si esto es para un abogado.', P),
  ('V', 'Le pasa a mucha gente. Lo van dejando, y cuando vienen ya firmaron algo.', va(X)),
  ('E', '¿Y ustedes hacen accidentes?'),
  ('V', 'Sí, de tránsito y de trabajo. También despidos, sucesiones, familia, penal e impuestos.', S + ' · una placa por área'),
  ('E', '¿Y qué tengo que traer?'),
  ('V', 'Lo que tengas. Lo leemos y te decimos si hay algo para reclamar. Si no hay, también te lo decimos.', va(Y)),
  ('E', '¿Y me atendés vos?'),
  ('V', 'Somos cuatro abogados. Según el tema, te atiende uno u otro.', va('los cuatro en el mismo plano, placa con el nombre completo de cada uno'))],
  'Si no sabés si lo tuyo es para un abogado, comentá CONSULTA o mandanos un mensaje.',
  ['No sé si lo mío es para un abogado.', 'Me da vergüenza preguntar, pero no entiendo este papel.'],
  ['Comentá CONSULTA y contanos qué te pasó.'])]),

('R-26', '«Desde mañana no vengas más»', 'Diego', 'DESPIDO', 'A', 'cada caso es una duda de verdad y se contesta en dos palabras.', [
 _v('A', 'dos', 'Te echaron de palabra: qué te conviene', [
  ('V', 'Quedarte en tu casa esperando que te llamen. No te conviene. Después pueden decir que faltaste.', va(P + ' · arranca directo, sin presentación · arriba, todo el video: TE CONVIENE / NO TE CONVIENE, y el título TE ECHARON DE PALABRA')),
  ('V', 'Pedir que te lo digan por escrito. Te conviene. De palabra es difícil de probar.', va(X)),
  ('V', 'Firmar un papel sin leerlo para irte rápido. No te conviene. Puede ser tu renuncia.', va()),
  ('V', 'Guardar los mensajes de tu jefe. Te conviene. Ahí puede estar lo que te dijo.'),
  ('V', 'Contestarle enojado por WhatsApp. No te conviene. Eso también queda guardado.'),
  ('V', 'Mandar un telegrama para que aclaren si seguís trabajando. Te conviene, y para el trabajador no tiene costo.', va(S)),
  ('V', 'Pero antes de mandarlo, mostranos el texto. Si en el apuro ponés que te vas, puede parecer que renunciaste.', va(Y))],
  'Si te dijeron «no vengas más», comentá DESPIDO o mandanos un mensaje.',
  ['Firmar un papel sin leerlo para irte rápido. No te conviene.', 'Contestarle enojado a tu jefe por WhatsApp. No te conviene.'],
  ['Antes de mandar el telegrama, comentá DESPIDO y lo leemos.']),
 _v('B', 'tele', '¿Qué pasa si te echan de palabra?', [
  ('V', '¿Qué pasa si te echan de palabra?', 'Gancho · placa con la pregunta'),
  ('V', 'Que no queda nada escrito. Y después cada uno puede contar otra cosa.', va(P)),
  ('V', 'Te lo explico con un ejemplo. Imaginá que el viernes tu jefe te dice que no vengas más.', X),
  ('V', 'Vos te quedás en tu casa, porque te lo dijo él. Y a los días te llega una carta: dice que faltaste sin avisar.', va(X)),
  ('V', 'Ahora parece que el que se fue sos vos.', va(X)),
  ('V', '¿Cómo se arregla? Con un telegrama donde preguntás si seguís trabajando.', va(S)),
  ('V', 'Así tienen que aclararlo por escrito. Y si no contestan, ese silencio también sirve para reclamar.', va(Y))],
  'Si te echaron de palabra, comentá DESPIDO o mandanos un mensaje antes de escribirles.',
  ['¿Te pueden echar sin darte ningún papel?', 'Te echaron un viernes y el lunes figura que faltaste.'],
  ['Comentá DESPIDO y vemos juntos qué poner en el telegrama.']),
 _v('C', 'dinamico', 'Me echaron hoy, ¿mañana voy igual?', [
  ('E', 'Me echaron hoy. ¿Mañana voy igual?', 'Gancho'),
  ('V', '¿Te dieron algo escrito?'),
  ('E', 'No, me lo dijo en la puerta.', P),
  ('V', 'Entonces no te quedes callado. Después pueden decir que faltaste.', va(X)),
  ('E', 'Bueno, le mando un WhatsApp.'),
  ('V', 'Mandale un telegrama. Le preguntás si seguís trabajando.', va(S)),
  ('E', 'Uh, ¿y eso cuánto sale?'),
  ('V', 'Para el trabajador, nada. Se manda desde el correo.', va(Y)),
  ('E', 'Listo, voy ahora.'),
  ('V', 'Pará. Primero pasame el texto. Si ponés que te vas, parece que renunciaste.', va(Y))],
  'Si te echaron, comentá DESPIDO o mandanos un mensaje.',
  ['Mi jefe me dijo «después te llamo». ¿Eso es que me echó?', 'Me dijeron que no vaya más, pero no me dieron ningún papel.'],
  ['Antes de mandarlo, comentá DESPIDO y lo leemos.']),
 _v('D', 'top', 'Top 10: qué te sirve cuando te echan', [
  ('V', 'Discutir con tu jefe en la puerta. Diez. No cambia nada y te podés arrepentir de lo que dijiste.', 'Arranca directo, sin presentación · título fijo: QUÉ TE SIRVE CUANDO TE ECHAN'),
  ('V', 'Guardar los recibos de sueldo. Cuatro. Muestran cuánto cobrabas.', va()),
  ('V', 'Contárselo a un compañero. Ocho. Si estaba ahí, puede ser testigo.', va()),
  ('V', 'Buscar en internet cuánto te toca. Siete. Te da una idea, pero cada sueldo es distinto.'),
  ('V', 'Esperar que te llamen. Nueve. Pasan los días y después dicen que faltaste.', va(P)),
  ('V', 'Anotar qué día fue y quién te lo dijo. Cinco. En un mes no te vas a acordar.'),
  ('V', 'Pedir la liquidación. Seis. Te corresponde, pero hacela revisar.', va()),
  ('V', 'Guardar los mensajes de tu jefe. Tres. Ahí puede estar lo que no te quiso firmar.'),
  ('V', 'No firmar nada ese día. Dos. Un papel firmado después es difícil de dar vuelta.', va(X)),
  ('V', 'Mandar un telegrama. La número uno. Es la forma de que aclaren por escrito si seguís trabajando.', va(S + ' y la explica'))],
  'Si te echaron, comentá DESPIDO o mandanos un mensaje.',
  ['Buscar en internet cuánto te toca. Siete.', 'Esperar que te llamen. Nueve.'],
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
  ('1', 'Pensé que no se podía hacer nada.', 'se miran por primera vez'),
  ('2', 'Yo también. Por eso pregunté antes.')],
  'Si te pasó, comentá DESPIDO o mandanos un mensaje.',
  ['A mí me echaron un viernes.', 'Trabajábamos en el mismo lugar y nos echaron el mismo día.'], ['Antes de contestarles, comentá DESPIDO.'],
  {'1': 'Esperó', '2': 'Mandó el telegrama'})]),

('R-30', 'Te chocaron y no tenés seguro', 'Carlos', 'CHOQUE', 'A', 'cuentan el mismo choque desde los dos lados y se entiende sin audio.', [
 _v('A', 'bancodos', 'El que chocó y el que no tenía seguro', [
  ('1', 'Lo choqué de atrás. Venía mirando el celular.', 'Gancho'),
  ('2', 'Estaba parado en el semáforo. Y no tenía seguro.', P),
  ('1', 'Cuando me lo dijo, le contesté: «Entonces no me podés reclamar nada».', X),
  ('2', 'Me dio vergüenza. Casi me voy.', X),
  ('1', 'Yo quería que se fuera.'),
  ('2', 'Pero antes le saqué una foto a la patente.', va(S)),
  ('1', 'Al final tuvo que responder mi seguro.', va(Y)),
  ('2', 'A mí me podían hacer una multa por andar sin seguro. Pero el choque lo causó él.', va(Y)),
  ('1', '¿Y a vos quién te avisó?', 'se miran por primera vez'),
  ('2', 'Le mandé las fotos al estudio antes de arreglar el auto.')],
  'Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.',
  ['Lo choqué yo. Pero le dije que la culpa era de él.', 'Me chocaron y el que tenía miedo era yo.'],
  ['¿Te pasó? Comentá CHOQUE y mandanos las fotos.'], {'1': 'Chocó', '2': 'Sin seguro'}),
 _v('B', 'dinamicodos', 'Se me venció el seguro', [
  ('V', '¿Este auto es tuyo? ¿Tiene seguro?', 'Gancho · esta vez pregunta el abogado, señalando el auto'),
  ('E', 'Se me venció el mes pasado.', P),
  ('V', '¿Y si ahora viene uno y te choca?'),
  ('E', 'Y… me la tengo que bancar.', X),
  ('V', 'No. Si el choque lo causó él, tiene que responder su seguro.', va(S)),
  ('E', '¿Aunque yo esté en falta?'),
  ('V', 'Aunque estés en falta. A vos te pueden hacer una multa, y es otro tema.', va(Y)),
  ('E', 'Ah, buenísimo. Entonces no lo renuevo.'),
  ('V', 'Renovalo hoy. Si mañana chocás vos, el arreglo del otro sale de tu bolsillo.', va(Y))],
  'Si te chocaron y no tenías seguro, comentá CHOQUE o mandanos un mensaje.',
  ['¿Hace cuánto que andás sin seguro?', '¿Qué hacés si te chocan ahora mismo?'],
  ['¿Te pasó? Comentá CHOQUE y mandanos las fotos.'], {'E': 'El dueño del auto'}),
 _v('C', 'teledos', '«Sin seguro no me podés reclamar nada»', [
  ('V', '«Sin seguro no me podés reclamar nada.»', 'Gancho · la frase en la placa, entre comillas'),
  ('V', 'Te lo dice el que te acaba de chocar. Y vos, que no tenías seguro, le creés.', P),
  ('V', 'Pero está mezclando dos cosas.', X),
  ('V', 'Una es tu falta: andar sin seguro. Por eso te pueden hacer una multa.', va(X)),
  ('V', 'La otra es quién causó el choque. Si fue él, el que responde es su seguro.', va(S)),
  ('V', 'Así que no te vayas. Pedile los datos del seguro y sacale una foto a la patente.', va(Y)),
  ('V', 'Y no le firmes nada ahí, aunque te ofrezca plata.', Y)],
  'Si te lo dijeron a vos, comentá CHOQUE o mandanos un mensaje.',
  ['«Arreglemos acá, total vos no tenés seguro.»', 'Te chocan, y el que se quiere ir sos vos.'],
  ['Mandáselo al que anda sin seguro. Y si te chocaron, comentá CHOQUE.']),
 _v('D', 'dos', 'Sin seguro: cuándo podés reclamar', [
  ('V', 'Te chocan de atrás en un semáforo y vos no tenés seguro. Podés reclamar. Responde el seguro del que te chocó.', va(P + ' · arranca directo, sin presentación · arriba, todo el video: PODÉS RECLAMAR / NO PODÉS, y el título NO TENÍAS SEGURO')),
  ('V', 'Pasás en rojo y chocás a otro. No podés. Y encima el arreglo sale de tu bolsillo.', va(X)),
  ('V', 'Vas de acompañante y el que maneja no tiene seguro. Podés reclamar. Vos no tenés la culpa de eso.', va()),
  ('V', 'Te chocan con el registro vencido. Podés reclamar. Tener el registro vencido no causó el choque.', va()),
  ('V', 'Te chocan y firmás en la calle que está todo bien. Acá se complica. Por eso no se firma nada ahí.', va('la foto queda en el medio')),
  ('V', 'No tener seguro es una falta, y te pueden multar. Que te hayan chocado es otra cosa.', va(S + ' y la explica'))],
  'Si no sabés de qué lado estás, comentá CHOQUE o mandanos un mensaje.',
  ['Te chocan con el registro vencido. Podés reclamar.', 'Vas de acompañante y el que maneja no tiene seguro. Podés reclamar.'],
  ['¿Cuál te pasó a vos? Comentá CHOQUE.']),
 _v('E', 'top', 'Top 10: lo que más te complica después de un choque', [
  ('V', 'No tener seguro. Nueve. Te pueden hacer una multa, pero si te chocaron igual podés reclamar.', va(P + ' · arranca directo, sin presentación · título fijo: LO QUE MÁS TE COMPLICA DESPUÉS DE UN CHOQUE')),
  ('V', 'Tirar la factura del arreglo. Siete. Ahí dice cuánto gastaste.', va()),
  ('V', 'Discutir a los gritos. Diez. No cambia quién chocó a quién.'),
  ('V', 'Mover los autos sin sacar una foto. Cinco. Ya no se ve cómo quedaron.', va()),
  ('V', 'No pedirle el teléfono al que lo vio. Seis. Después no lo encontrás más.', va()),
  ('V', 'Aguantarte el dolor. Cuatro. Si no vas a la guardia, no queda escrito.', va()),
  ('V', 'Arreglar el auto antes de consultar. Ocho. Si no hay fotos, no se ven los golpes.', va()),
  ('V', 'Decir «fue culpa mía» por los nervios. Tres. Después lo pueden usar en tu contra.', va(X)),
  ('V', 'Firmar en la calle que está todo bien. Dos. Después cuesta mucho reclamar.', va(X)),
  ('V', 'Irte sin la patente del otro. La número uno. Sin ese dato no sabés a quién reclamarle.', va(S + ' y la explica'))],
  'Si te chocaron, comentá CHOQUE o mandanos un mensaje.',
  ['Decir «fue culpa mía» por los nervios. Tres.', 'Tirar la factura del arreglo. Siete.'],
  ['¿Cuál hiciste? Comentá CHOQUE y lo vemos.'])]),
]

PORQUE = {
  'R-25': 'La presentación del estudio, con sus áreas y los cuatro abogados.',
  'R-26': 'La duda más urgente: qué hacer el día que te echan sin darte un papel.',
  'R-30': 'La duda que hace que la gente ni pregunte.',
}
