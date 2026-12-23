"""Arma guiones.js del tablero de Sergio Rosa (noviembre-diciembre 2026) con el molde de los tableros de guiones.

    py armar-tablero.py

Fuente: vault-obsidian-git/clientes/sergio-rosa/REELS-2026-11.md. Trece temas, tres versiones cada uno (A/B/C),
cada versión con su reel de referencia. Los ya guionados (C-17, C-16, R-01) y los cuatro publicados salen de
guiones-octubre.js. Códigos de quién habla: V a cámara · E pregunta en off · P en pantalla · C chat ·
S «sin abogado» · K «con abogado». Nada de cifras ni artículos de ley; «A validar» = lo confirma Sergio.
"""
import json, subprocess

OCT = json.loads(subprocess.run(['node', '-e', '''
global.window={};require('./guiones-octubre.js');const D=window.GUIONES;const o={};
D.refs.forEach(r=>r.guiones.forEach(g=>{o[r.n+g.v]={titulo:g.titulo,dur:g.dur,hook:g.hook,hooks:g.hooks,beats:g.beats,id:r.id}}));
process.stdout.write(JSON.stringify(o))'''], capture_output=True, text=True, encoding='utf8').stdout)


def de_octubre(k):
    g = OCT[k]
    quien = lambda q: 'E' if 'off' in (q or '').lower() else 'V'
    hk = g['hook']
    lin = [['0:00', quien(hk.get('quien')), hk['dice'], 'Arranque']]
    lin += [[b[0], quien(b[3]), b[2], ('A validar · ' + b[4]) if len(b) > 4 and b[4] else ''] for b in g['beats']]
    hooks = [h[1] for h in (g.get('hooks') or []) if not str(h[2] if len(h) > 2 else '').startswith('✗')][:8]
    return lin, hooks


F = {  # formato: (mecánica, reel de referencia, de quién, cómo se graba)
 'pyr': ('pregunta y respuesta', 'Dd2bqaeRFmN', '«¿Esto se denuncia o no?» · @clemente.jimenez_', 'Sergio de frente en el escritorio; Emanuel pregunta desde atrás de la cámara. Respuestas cortas, se corta seco entre pregunta y respuesta.'),
 'jamas': ('jamás', 'DeHHucjoZG8', '«Jamás te vayas de una empresa sin reclamar esto» · @juanmalorente_laboralista', 'De pie al lado de la ventana, plano medio. Corte con zoom y placa en cada número.'),
 'sipodes': ('sí, podés', 'Dd1KV0LIqb4', '«Sí, podés irte con indemnización» · @juanmalorente_laboralista', 'De pie al lado de la ventana, plano medio. Corte con zoom y placa en cada número.'),
 'pov': ('POV', 'Dbo8iYZR1M7', 'POV: la consulta', 'Cámara a la altura de quien se sienta enfrente; Emanuel pregunta en off y el abogado contesta a cámara.'),
 'coment': ('contestando un comentario', 'DaTxtkvuAlz', 'Contestando un comentario · @nahuelaltieri', 'El comentario en pantalla al principio; el abogado lo lee y contesta de frente.'),
 'pizarron': ('pizarrón', 'DdSDh_hD9SU', 'El pizarrón · @laboralista.ok', 'Plano entero; escribe en el pizarrón mientras explica. Pizarrón limpio y fibrón que se lea.'),
 'placa': ('pregunta en placa', 'De7zcEUIAs5', '«¿Quién cobra la indemnización cuando fallece el trabajador?» · @derechosart (128 mil, 13 veces su normal)', 'La pregunta escrita grande desde el primer cuadro; el abogado contesta de frente, plano cerrado.'),
 '60s': ('60 segundos', 'DexDbW7JAl7', '«6 objections in 60 seconds» · @wolfofwallst', 'Escritorio con la notebook adelante y un reloj de 60 segundos corriendo que se ve todo el video. Se graba de corrido. La palabra clave de cada respuesta, grande en dorado.'),
 'solovs': ('solo vs con abogado', 'DfDWqalkdn_', '«Arreglar con el seguro: solo vs con abogado» · @dc.legalstudio', 'Dos personas del estudio de pie frente a la biblioteca, «SIN ABOGADO» y «CON ABOGADO» fijos arriba de cada una. Charlan entre ellas; al final una habla a cámara.'),
 'cadena': ('cadena de repreguntas', 'Dez56Kxx_Rf', '«¿Lo puedo sancionar?» · @ani.petratti.abogada', 'Sentado, plano medio. La primera pregunta en una caja arriba; las repreguntas en off, cortas. Respuestas de una o dos frases.'),
 'esverdad': ('¿es verdad?', 'DfDWRLStGwO', '«¿Ya no hay multas con la Ley Bases?» · @ani.petratti.abogada', 'Sentado a una mesa con el celular en la mano, como si leyera la pregunta. La pregunta en una caja en el primer cuadro; papeles de b-roll a la mitad.'),
 'animado': ('cuatro casos animado', 'DfM2TRWIZWI', '«¿Siempre es culpa del de atrás?» · @futuroseguro.ok', 'Todo en motion graphics (la receta del R-17, ónix y dorado): cada caso con su etiqueta y el veredicto abajo. Sergio recortado entra al costado al principio y al final; la voz se graba aparte.'),
 'papel': ('papel en la mesa', 'DeHp3Qyucg7', '«Esta cláusula» · @reyessulbaran.juridico', 'Cenital del escritorio: el papel sobre la mesa y la mano que marca cada parte. Voz del abogado. Ninguna cifra legible.'),
 'chat': ('chat en pantalla', 'DU5r_mnDkj5', 'Consultas por WhatsApp · @estudiojuridicoarancibia', 'El chat en pantalla, armado en edición con nombres inventados; el abogado lo lee y explica.'),
}
L = lambda t, q, x, n='': [t, q, x, n]
AV = 'A validar'


def ver(v, f, titulo, lineas, cierre, hooks, cierres, meta='Duración ≈35 s'):
    mec, ej, ejde, nota = F[f]
    return {'v': v, 'f': f, 'titulo': titulo, 'mecanica': mec, 'meta': meta, 'ej': ej, 'ejde': ejde, 'nota': nota,
            'lineas': lineas, 'cierre': cierre, 'hooks': hooks, 'cierres': cierres, 'hookIdx': 0}


def tema(r, tema_txt, persona, palabra, rec, porque, versiones, aviso=''):
    a, *otras = versiones
    it = {'r': r, 'v': a['v'], 'tipo': F[a['f']][0].capitalize() + ' · ' + persona + ' · ' + palabra, 'titulo': tema_txt,
          'meta': a['meta'] + ' · ' + persona + ' · cierra en ' + palabra, 'ej': a['ej'], 'ejde': a['ejde'], 'nota': a['nota'],
          'lineas': a['lineas'], 'cierre': a['cierre'], 'hooks': a['hooks'], 'cierres': a['cierres'], 'hookIdx': 0,
          'recomendacion': 'grabar ' + rec + ' — ' + porque + (' ' + aviso if aviso else ''),
          'versiones': [{k: x[k] for k in x if k != 'f'} for x in otras]}
    return it


T = []

# 01 · aguinaldo en el despido de diciembre
T.append(tema('T01', 'Me echaron en diciembre: ¿y el aguinaldo?', 'Diego', 'DESPIDO', 'A',
  'despido es el tema que más rinde en la cuenta, y la pregunta y respuesta sacó el mejor reel (2.772 vistas).', [
  ver('A', 'pyr', 'Me echaron en diciembre: ¿y el aguinaldo?', [
    L('0:00', 'E', 'Me echaron en diciembre. ¿Me tienen que pagar el aguinaldo?', 'Arranque · En pantalla: DESPIDO EN DICIEMBRE'),
    L('0:03', 'V', 'Sí. Aunque te echen antes de cobrarlo, la parte que ya trabajaste te la tienen que pagar.', AV),
    L('0:09', 'E', '¿Y si renuncié yo?'),
    L('0:10', 'V', 'También. Renuncies o te echen, esa parte va en la liquidación final.', AV),
    L('0:15', 'E', '¿Y las vacaciones que no me tomé?'),
    L('0:17', 'V', 'También entran. Y los días que trabajaste del mes.', AV),
    L('0:21', 'E', '¿Y si me dicen que ya está todo pago?'),
    L('0:23', 'V', 'Pedí la liquidación por escrito y no firmes nada hasta que alguien la revise.')],
    'Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos con vos.',
    ['Me echaron en diciembre. ¿Me tienen que pagar el aguinaldo?', 'Si te echan en diciembre, esto te lo tienen que pagar igual.',
     '¿Te despidieron justo antes de fin de año? Escuchá esto antes de firmar.', 'El aguinaldo no se pierde porque te echen. Te explico.'],
    ['Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos con vos.',
     'Antes de firmar la liquidación, comentá DESPIDO o escribinos.', 'Mandáselo a alguien al que echaron este mes, y comentá DESPIDO si querés que la miremos.']),
  ver('B', 'chat', '«Ya te liquidamos todo»', [
    L('0:00', 'C', 'Encargado: Te pasamos la liquidación. Firmala y mañana cobrás.', 'Arranque'),
    L('0:03', 'C', 'Vos: ¿Y el aguinaldo?'),
    L('0:05', 'C', 'Encargado: No, el aguinaldo es para los que siguen.'),
    L('0:07', 'V', 'Esa respuesta no es así.', AV),
    L('0:09', 'V', 'Aunque te vayas en diciembre, la parte del aguinaldo que ya trabajaste es tuya.', AV),
    L('0:15', 'V', 'Y también las vacaciones que no te tomaste y los días del mes.', AV),
    L('0:19', 'V', 'Guardá ese chat y no firmes conforme hasta que alguien la revise.')],
    'Si te mandaron un mensaje así, comentá DESPIDO o mandanos una captura y la revisamos.',
    ['«El aguinaldo es para los que siguen.» ¿Te dijeron esto?', 'Si tu encargado te escribió esto, no firmes todavía.',
     'Este chat se repite mucho en diciembre.', '«Firmala y mañana cobrás.» Esperá.'],
    ['Si te mandaron un mensaje así, comentá DESPIDO o mandanos una captura y la revisamos.', 'Guardá el chat y escribinos.',
     'Comentá DESPIDO y te escribimos por privado.']),
  ver('C', 'pizarron', 'La liquidación de diciembre, en el pizarrón', [
    L('0:00', 'V', 'Si te echan en diciembre, esto es lo que tiene que traer tu liquidación. Te lo muestro.', 'Arranque · pizarrón limpio'),
    L('0:05', 'V', 'Uno: la parte del aguinaldo que ya trabajaste.', AV + ' · lo escribe'),
    L('0:10', 'V', 'Dos: las vacaciones que no te tomaste.', AV + ' · lo escribe'),
    L('0:14', 'V', 'Tres: los días que trabajaste del mes.', 'lo escribe'),
    L('0:18', 'V', 'Y si te echaron, la indemnización va aparte.', AV + ' · lo escribe y lo encierra'),
    L('0:23', 'V', 'Si falta alguna, no firmes conforme.')],
    'Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos.',
    ['Si te echan en diciembre, esto es lo que tiene que traer tu liquidación.', 'La liquidación de fin de año, en un pizarrón.',
     'Te muestro qué tiene que decir tu liquidación de diciembre.', 'Cuatro renglones que tienen que estar en tu liquidación.'],
    ['Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos.', 'Sacale una foto a tu liquidación y escribinos.',
     '¿Te falta alguna? Comentá DESPIDO o escribinos.'], 'Duración ≈32 s')]))

# 02 · no me renuevan el contrato
T.append(tema('T02', 'No me renuevan el contrato para enero', 'Diego', 'DESPIDO', 'B',
  'el formato «¿es verdad?» todavía no se usó y la pregunta es la que se escucha en esta época.', [
  ver('A', 'pyr', 'No me renuevan el contrato para enero', [
    L('0:00', 'E', 'Me dijeron que no me renuevan el contrato para enero.', 'Arranque'),
    L('0:03', 'V', 'Primero fijate qué firmaste. Muchos contratos que dicen «a plazo» en realidad no lo son.', AV),
    L('0:09', 'E', '¿Y cómo me doy cuenta?'),
    L('0:10', 'V', 'Si hacés lo mismo que un empleado fijo y te renuevan una y otra vez, eso hay que mirarlo.', AV),
    L('0:16', 'E', '¿Y me corresponde algo?'),
    L('0:17', 'V', 'Como mínimo, la liquidación final. Y según el caso, puede haber más.', AV)],
    'Si te avisaron que no te renuevan, comentá DESPIDO o mandanos un mensaje y miramos tu contrato.',
    ['Me dijeron que no me renuevan el contrato para enero.', 'Si no te renuevan el contrato, escuchá esto antes de irte.',
     '«Se terminó el contrato» no siempre es tan simple.', '¿Te avisaron que en enero no seguís? Mirá esto.'],
    ['Si te avisaron que no te renuevan, comentá DESPIDO o mandanos un mensaje y miramos tu contrato.',
     'Traé el contrato y lo vemos: comentá DESPIDO o escribinos.', 'Mandáselo a alguien con contrato que vence en diciembre.']),
  ver('B', 'esverdad', '¿Es verdad que si tengo contrato a plazo no me pagan nada?', [
    L('0:00', 'E', 'Doctor, ¿es verdad que si tengo contrato a plazo no me tienen que pagar nada?', 'Arranque · la pregunta en una caja'),
    L('0:04', 'V', 'Te lo respondo porque me lo preguntan mucho en esta época. Sí y no.'),
    L('0:08', 'V', 'Que se termine el plazo no es lo mismo que te echen.', AV),
    L('0:12', 'V', 'Pero la liquidación final te la tienen que pagar igual.', AV),
    L('0:16', 'V', 'Y si te renovaron muchas veces haciendo lo mismo, puede que el contrato no sea a plazo.', AV),
    L('0:22', 'V', 'No alcanza con saber qué dice el contrato. Hay que saber cómo trabajaste.')],
    'Si te vence el contrato, comentá DESPIDO o mandanos un mensaje y lo vemos.',
    ['Doctor, ¿es verdad que si tengo contrato a plazo no me tienen que pagar nada?', '¿Es verdad que cuando se termina el contrato no te pagan nada?',
     'Te lo respondo porque me lo preguntan mucho en diciembre.', 'Sí y no. Te explico qué pasa cuando no te renuevan.'],
    ['Si te vence el contrato, comentá DESPIDO o mandanos un mensaje y lo vemos.', 'Comentá DESPIDO y te escribimos por privado.',
     '¿Te renovaron más de una vez? Contanos por mensaje.']),
  ver('C', 'chat', 'El mensaje de «para enero no te renovamos»', [
    L('0:00', 'C', 'Encargado: Hola, te aviso que para enero no te renovamos.', 'Arranque'),
    L('0:03', 'C', 'Vos: ¿Y qué me pagan?'),
    L('0:05', 'C', 'Encargado: Nada, se terminó el contrato.'),
    L('0:07', 'V', 'Esa última respuesta no es tan así.'),
    L('0:10', 'V', 'Aunque se termine el contrato, la liquidación final te la tienen que pagar.', AV),
    L('0:15', 'V', 'Y si te renovaron una y otra vez, hay que ver si de verdad era a plazo.', AV),
    L('0:20', 'V', 'Guardá ese chat.')],
    'Si te mandaron un mensaje así, comentá DESPIDO o mandanos una captura y lo vemos.',
    ['«Para enero no te renovamos.» ¿Te llegó este mensaje?', 'Si tu encargado te escribió esto, no le contestes todavía.',
     'Este chat se repite mucho en diciembre.', '«Nada, se terminó el contrato.» No es tan así.'],
    ['Si te mandaron un mensaje así, comentá DESPIDO o mandanos una captura y lo vemos.', 'Guardá el chat y escribinos.',
     'Comentá DESPIDO y te escribimos por privado.'])]))

# 03 · control médico
T.append(tema('T03', 'No fui al control médico de la empresa', 'Diego', 'DESPIDO', 'A',
  'es el formato de la referencia tal cual, del lado del trabajador.', [
  ver('A', 'cadena', '¿Me pueden echar por no ir al control médico?', [
    L('0:00', 'E', 'Doctor, no fui al control médico que me mandó la empresa. ¿Me pueden echar?', 'Arranque · la pregunta en una caja'),
    L('0:04', 'V', 'Cuidado. Primero fijate si te avisaron bien: cuándo, dónde y por qué medio.', AV),
    L('0:09', 'E', '¿Y si me avisaron bien y no fui?'),
    L('0:11', 'V', 'Justificá por qué no fuiste, por escrito, y pedí que te vuelvan a citar.', AV),
    L('0:16', 'E', '¿Y con una sola falta me pueden despedir?'),
    L('0:18', 'V', 'No debería ser automático.', AV),
    L('0:20', 'E', '¿Y si el médico de la empresa dice una cosa y el mío otra?'),
    L('0:23', 'V', 'Ahí no lo decide la empresa sola.', AV),
    L('0:26', 'V', 'No improvises: primero guardá todo por escrito, después decidís.')],
    'Si te pasó, comentá DESPIDO o mandanos un mensaje y lo vemos.',
    ['Doctor, no fui al control médico que me mandó la empresa. ¿Me pueden echar?', 'No fuiste al control médico. Cuidado con lo que hacés ahora.',
     '¿Te pueden despedir por faltar a un control médico?', 'Te mandaron un médico a tu casa y no estabas. ¿Y ahora?'],
    ['Si te pasó, comentá DESPIDO o mandanos un mensaje y lo vemos.', 'No improvises: comentá DESPIDO o escribinos.',
     'Mandáselo a alguien que está de licencia.'], 'Duración ≈32 s'),
  ver('B', 'placa', '¿Te pueden echar por no ir al control médico?', [
    L('0:00', 'P', '¿TE PUEDEN ECHAR POR NO IR AL CONTROL MÉDICO?', 'Arranque'),
    L('0:03', 'V', 'Depende. Y casi nunca es tan automático como te dicen.', AV),
    L('0:07', 'V', 'Si no te avisaron bien, no podés faltar a algo que no sabías.', AV),
    L('0:12', 'V', 'Si te avisaron y no fuiste, justificalo por escrito.', AV),
    L('0:16', 'V', 'Y si los médicos no coinciden, no lo decide la empresa sola.', AV)],
    'Si te pasó, comentá DESPIDO o mandanos un mensaje.',
    ['¿Te pueden echar por no ir al control médico?', 'Faltar al control médico no es lo mismo que faltar al trabajo.',
     'Lo que nadie te dice del control médico.', 'Si estás de licencia, esto te conviene saberlo.'],
    ['Si te pasó, comentá DESPIDO o mandanos un mensaje.', 'Guardalo por si te toca.', 'Comentá DESPIDO y te escribimos por privado.']),
  ver('C', 'animado', 'No fuiste al control médico: cuatro casos', [
    L('0:00', 'V', 'No fuiste al control médico. Mirá estos cuatro casos.', 'Arranque · Sergio entra al costado'),
    L('0:04', 'P', 'CASO 1 · Te avisaron mal → No te pueden sancionar por algo que no sabías.', AV),
    L('0:10', 'P', 'CASO 2 · Te avisaron bien y justificaste → Pedí otra fecha, por escrito.', AV),
    L('0:16', 'P', 'CASO 3 · Una sola falta sin justificar → No debería ser automático.', AV),
    L('0:22', 'P', 'CASO 4 · Faltás siempre → Ahí el riesgo es real.', AV)],
    '¿En cuál estás? Comentá DESPIDO o mandanos un mensaje.',
    ['No fuiste al control médico. Mirá estos cuatro casos.', 'Faltaste al control médico: en cuál de estos cuatro casos estás.',
     'Cuatro casos de control médico y qué pasa en cada uno.', '¿Te pueden echar por el control médico? Depende del caso.'],
    ['¿En cuál estás? Comentá DESPIDO o mandanos un mensaje.', 'Mandáselo a alguien que está de licencia.', 'Comentá DESPIDO y te escribimos.'])]))

# 04 · Ley Bases
T.append(tema('T04', 'Ley Bases y trabajo en negro', 'Diego', 'CONSULTA', 'A',
  'es el formato de la referencia tal cual.', [
  ver('A', 'esverdad', '¿Es verdad que con la Ley Bases ya no podés reclamar si trabajás en negro?', [
    L('0:00', 'E', 'Doctor, ¿es verdad que con la Ley Bases si trabajás en negro ya no podés reclamar nada?', 'Arranque · la pregunta en una caja'),
    L('0:05', 'V', 'Te lo respondo porque me lo preguntan mucho. Sí y no.'),
    L('0:08', 'V', 'Lo que cambió: (Sergio lo dice en una frase).', '🔒 Sergio explica la reforma'),
    L('0:14', 'V', 'Lo que sigue igual: (Sergio, en otra).', '🔒 Sergio explica la reforma'),
    L('0:20', 'V', 'Lo que se fue es la multa. El derecho a reclamar, no.', AV),
    L('0:25', 'V', 'No alcanza con saber que la ley cambió. Hay que saber en qué cambió y qué sigue igual.')],
    'Si trabajás o trabajaste en negro, comentá CONSULTA o mandanos un mensaje.',
    ['Doctor, ¿es verdad que con la Ley Bases si trabajás en negro ya no podés reclamar nada?', 'Te lo respondo porque me lo preguntan mucho: la Ley Bases y el trabajo en negro.',
     'Con la Ley Bases cambió algo. No lo que te dijeron.', 'Sí y no. Lo que cambió y lo que sigue igual.'],
    ['Si trabajás o trabajaste en negro, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y te escribimos por privado.',
     'Mandáselo a alguien que trabaja sin estar anotado.'], 'Duración ≈32 s'),
  ver('B', 'pizarron', 'Ley Bases: lo que cambió y lo que sigue igual', [
    L('0:00', 'V', 'Te dijeron que con la Ley Bases ya no podés reclamar si trabajabas en negro. Te muestro.', 'Arranque · pizarrón con dos columnas'),
    L('0:05', 'V', 'De este lado, lo que cambió.', '🔒 Sergio completa la columna'),
    L('0:12', 'V', 'De este, lo que sigue igual.', '🔒 Sergio completa la columna'),
    L('0:20', 'V', 'Lo que se fue es la multa. El derecho a reclamar, no.', AV)],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje.',
    ['Te dijeron que con la Ley Bases ya no podés reclamar. Te muestro.', 'Ley Bases: lo que cambió y lo que sigue igual, en un pizarrón.',
     'Dos columnas para entender la Ley Bases si trabajás en negro.', 'Esto es lo que cambió. Y esto, lo que no.'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje.', 'Guardalo y comentá CONSULTA si tenés dudas.', 'Comentá CONSULTA y te escribimos.']),
  ver('C', 'coment', '«Leí que con la Ley Bases ya no hay multas»', [
    L('0:00', 'P', 'Comentario: «Leí que con la Ley Bases ya no hay multas. ¿Entonces no puedo reclamar?»', 'Arranque'),
    L('0:04', 'V', 'Buena pregunta, porque es lo que más se escucha.'),
    L('0:07', 'V', 'Que no haya multa no quiere decir que no puedas reclamar.', '🔒 ' + AV),
    L('0:12', 'V', '(Sergio: qué se sigue pudiendo reclamar, en una frase.)', '🔒 Sergio explica la reforma'),
    L('0:18', 'V', 'Y si tenés otra pregunta, dejala abajo: la contestamos así.')],
    'Comentá CONSULTA o mandanos un mensaje con tu caso.',
    ['«Leí que con la Ley Bases ya no hay multas. ¿Entonces no puedo reclamar?»', 'Te contesto este comentario porque lo leo todos los días.',
     'Que no haya multa no quiere decir esto.', 'Respuesta a un comentario sobre la Ley Bases.'],
    ['Comentá CONSULTA o mandanos un mensaje con tu caso.', 'Dejá tu pregunta abajo y la contestamos así.', 'Comentá CONSULTA y te escribimos.'])],
  aviso='🔒 No se graba hasta que Sergio explique qué cambió con la reforma.'))

# 05 · volví de la ART
T.append(tema('T05', 'Volví de la ART y me quieren echar', 'Roberto', 'ART', 'A',
  'la pregunta y respuesta es el formato que mejor rindió; la referencia (#bajamedica de juanmalorente) sacó 369 mil.', [
  ver('A', 'pyr', 'Volví de la ART y me quieren echar', [
    L('0:00', 'E', 'Volví al trabajo después de la ART y me quieren echar.', 'Arranque'),
    L('0:03', 'V', 'Lo primero: que te hayan dado el alta no quiere decir que estés como antes.'),
    L('0:07', 'E', '¿Me pueden despedir?'),
    L('0:08', 'V', 'Pueden, pero no les sale gratis. Y si es por el accidente, eso se mira con lupa.', AV),
    L('0:14', 'E', '¿Y si me cambian de puesto?'),
    L('0:15', 'V', 'Si no podés hacer lo de antes, te tienen que dar tareas que puedas hacer.', AV),
    L('0:20', 'E', '¿Qué hago?'),
    L('0:21', 'V', 'No firmes nada y guardá todo: el alta, los estudios y los mensajes.')],
    'Si volviste de la ART y te pasa esto, comentá ART o mandanos un mensaje.',
    ['Volví al trabajo después de la ART y me quieren echar.', 'Te dieron el alta y te quieren despedir. Escuchá esto.',
     'Que te den el alta no quiere decir que estés como antes.', 'Volver de la ART y que te echen no es lo mismo que un despido cualquiera.'],
    ['Si volviste de la ART y te pasa esto, comentá ART o mandanos un mensaje.', 'Comentá ART y te escribimos por privado.',
     'Mandáselo a un compañero que volvió de la ART.']),
  ver('B', 'cadena', 'Volví de la ART y me cambiaron de puesto', [
    L('0:00', 'E', 'Doctor, volví de la ART y me cambiaron de puesto.', 'Arranque · la pregunta en una caja'),
    L('0:03', 'V', 'Cuidado. Si es porque no podés hacer lo de antes, puede corresponder.', AV),
    L('0:08', 'E', '¿Y si me pagan menos?'),
    L('0:09', 'V', 'Eso no. Que te muevan no es que te bajen el sueldo.', AV),
    L('0:13', 'E', '¿Y si me echan?'),
    L('0:14', 'V', 'Si es por el accidente, eso se mira con lupa.', AV),
    L('0:18', 'V', 'No improvises: guardá el alta y los mensajes, después decidís.')],
    'Si te pasó, comentá ART o mandanos un mensaje.',
    ['Doctor, volví de la ART y me cambiaron de puesto.', 'Te dieron el alta y te movieron de puesto. ¿Y el sueldo?',
     'Volviste de la ART. Tres preguntas que te vas a hacer.', 'Lo que te pueden cambiar y lo que no cuando volvés de la ART.'],
    ['Si te pasó, comentá ART o mandanos un mensaje.', 'No improvises: comentá ART o escribinos.', 'Mandáselo a un compañero que volvió de la ART.']),
  ver('C', 'coment', '«Me dieron el alta y a la semana me echaron»', [
    L('0:00', 'P', 'Comentario: «Me dieron el alta y a la semana me echaron. ¿Es legal?»', 'Arranque'),
    L('0:04', 'V', 'Te contesto porque esto pasa más de lo que creés.'),
    L('0:07', 'V', 'Que te den el alta no cierra lo que tenés que reclamarle a la ART.', AV),
    L('0:12', 'V', 'Y que te echen después no borra lo que te pasó trabajando.'),
    L('0:16', 'V', 'Son dos cosas distintas, y se pueden reclamar las dos.', AV)],
    'Si te pasó, comentá ART o mandanos un mensaje y lo vemos.',
    ['«Me dieron el alta y a la semana me echaron. ¿Es legal?»', 'Te contesto este comentario porque pasa más de lo que creés.',
     'El alta y el despido son dos cosas distintas.', 'Te echaron después de la ART. Esto no se borra.'],
    ['Si te pasó, comentá ART o mandanos un mensaje y lo vemos.', 'Dejá tu pregunta abajo y la contestamos así.', 'Comentá ART y te escribimos.'])],
  aviso='Antes de publicar: arreglar el ManyChat de ART (todavía manda la guía de in itinere).'))

# 06 · en negro y me lastimé (A = R-01 de octubre)
r01, r01h = de_octubre('5A')
T.append(tema('T06', 'Trabajo en negro y me lastimé', 'Roberto', 'CONSULTA', 'A',
  'ya está guionado (R-01 de octubre).', [
  ver('A', 'coment', '«Trabajo en negro y me lastimé laburando»', r01,
    'Si te pasó, comentá CONSULTA o mandanos un mensaje, y lo vemos.', r01h or ['Trabajo en negro y me lastimé laburando. ¿Puedo reclamar algo?'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje, y lo vemos.', 'Dejá tu pregunta abajo: la contestamos así.', 'Comentá CONSULTA y te escribimos por privado.']),
  ver('B', 'pov', 'Me caí en la obra y estoy en negro', [
    L('0:00', 'E', 'Trabajo en negro y me caí de una escalera en la obra.', 'Arranque'),
    L('0:03', 'V', '¿Te atendieron? ¿Tenés algo de la guardia?'),
    L('0:05', 'E', 'Sí, pero el patrón dice que no puedo reclamar porque no estoy anotado.'),
    L('0:09', 'V', 'Eso no es así. Que no te hayan registrado no juega a su favor.', AV),
    L('0:14', 'V', 'Juntá los mensajes, las fotos, los testigos y cómo te pagaban.', AV),
    L('0:19', 'V', 'Con eso se muestra que trabajabas ahí.')],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje.',
    ['Trabajo en negro y me caí de una escalera en la obra.', '«No podés reclamar porque no estás anotado.» No es así.',
     'Te lastimaste trabajando en negro. Lo primero que te preguntamos.', 'Vino a consultar porque el patrón le dijo que no podía reclamar.'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y te escribimos por privado.', 'Mandáselo a alguien que trabaja en una obra.']),
  ver('C', 'placa', '¿Se puede reclamar si trabajás en negro?', [
    L('0:00', 'P', 'TE LASTIMASTE TRABAJANDO EN NEGRO. ¿PODÉS RECLAMAR?', 'Arranque'),
    L('0:03', 'V', 'Sí. Que no te hayan registrado no borra lo que te pasó.', AV),
    L('0:07', 'V', 'Lo que hay que mostrar es que trabajabas ahí.', AV),
    L('0:10', 'V', 'Los mensajes con el patrón, fotos, testigos y cómo te pagaban.', AV),
    L('0:15', 'V', 'Guardá todo eso antes de que te lo pidan.')],
    'Si te lastimaste trabajando en negro, comentá CONSULTA o mandanos un mensaje.',
    ['Te lastimaste trabajando en negro. ¿Podés reclamar?', 'Trabajar en negro no te deja sin derechos.',
     'Lo que sirve para mostrar que trabajabas ahí.', 'En negro no quiere decir sin nada.'],
    ['Si te lastimaste trabajando en negro, comentá CONSULTA o mandanos un mensaje.', 'Guardalo y comentá CONSULTA si te pasó.',
     'Mandáselo a alguien que trabaja sin estar anotado.'])]))

# 07 · quién cobra si fallece
T.append(tema('T07', '¿Quién cobra si el trabajador fallece?', 'Mónica', 'CONSULTA', 'A',
  'es la mecánica del reel que más rindió en el rubro este mes (@derechosart, 128 mil, 13 veces su normal); el único para Mónica.', [
  ver('A', 'placa', 'Si un trabajador fallece, ¿quién cobra?', [
    L('0:00', 'P', 'SI UN TRABAJADOR FALLECE POR UN ACCIDENTE DE TRABAJO, ¿QUIÉN COBRA?', 'Arranque'),
    L('0:03', 'V', 'Es una pregunta que nadie se hace hasta que le toca.'),
    L('0:06', 'V', 'Su familia puede reclamar.', AV),
    L('0:09', 'V', '(Sergio: quiénes, en una frase.)', AV),
    L('0:14', 'V', 'Y no hace falta que haya sido en el lugar de trabajo: también cuenta el camino.', AV),
    L('0:19', 'V', 'Si te pasó con alguien de tu familia, no lo dejes pasar.')],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje. Te escribimos por privado.',
    ['Si un trabajador fallece por un accidente de trabajo, ¿quién cobra?', 'Es una pregunta que nadie se hace hasta que le toca.',
     'Si pasa lo peor, la familia también puede reclamar.', '¿Quién cobra cuando el trabajador ya no está?'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje. Te escribimos por privado.', 'Mandáselo a alguien que lo necesite.',
     'Escribinos por privado y lo vemos con tiempo.'], 'Duración ≈30 s'),
  ver('B', 'pyr', 'Mi papá falleció en un accidente de trabajo', [
    L('0:00', 'E', 'Mi papá falleció en un accidente de trabajo. ¿Podemos reclamar algo?', 'Arranque · tono sobrio, sin música arriba'),
    L('0:04', 'V', 'Lo siento mucho. Y sí: la familia puede reclamar.', AV),
    L('0:08', 'E', '¿Quiénes?'),
    L('0:09', 'V', '(Sergio, en una frase.)', AV),
    L('0:14', 'E', '¿Hay apuro?'),
    L('0:15', 'V', 'Los reclamos tienen plazo. Mejor consultarlo con tiempo.', AV)],
    'Si te pasó, mandanos un mensaje o comentá CONSULTA. Te escribimos por privado.',
    ['Mi papá falleció en un accidente de trabajo. ¿Podemos reclamar algo?', 'Si perdiste a alguien en un accidente de trabajo, esto te importa.',
     'La familia también puede reclamar.', 'Una pregunta difícil, con una respuesta corta.'],
    ['Si te pasó, mandanos un mensaje o comentá CONSULTA. Te escribimos por privado.', 'Escribinos por privado, sin apuro.',
     'Mandáselo a quien lo necesite.']),
  ver('C', 'esverdad', '¿Es verdad que la familia no puede reclamar?', [
    L('0:00', 'E', 'Doctor, ¿es verdad que si el trabajador fallece la familia no puede reclamar nada?', 'Arranque · la pregunta en una caja'),
    L('0:05', 'V', 'Te lo respondo porque me lo preguntan mucho. No.', AV),
    L('0:08', 'V', 'La familia puede reclamar. (Sergio: quiénes.)', AV),
    L('0:14', 'V', 'Y cuenta aunque haya sido en el camino al trabajo.', AV),
    L('0:18', 'V', 'Lo que no hay que hacer es dejarlo pasar: los reclamos tienen plazo.', AV)],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje.',
    ['Doctor, ¿es verdad que si el trabajador fallece la familia no puede reclamar nada?', '¿Es verdad que la familia se queda sin nada?',
     'Te lo respondo porque me lo preguntan mucho.', 'No. Y te explico por qué.'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje.', 'Escribinos por privado.', 'Mandáselo a quien lo necesite.'])]))

# 08 · choque de atrás
T.append(tema('T08', '¿Siempre es culpa del que choca de atrás?', 'Carlos', 'CHOQUE', 'A',
  'tránsito tuvo cero reels el ciclo pasado y el animado ya tiene receta (R-17).', [
  ver('A', 'animado', 'Me chocaste de atrás: cuatro casos', [
    L('0:00', 'E', 'Me chocaste de atrás, la culpa es tuya.', 'Arranque · otra voz, en off · dos autos animados'),
    L('0:03', 'V', 'Casi siempre, sí. Pero mirá estos cuatro casos.', 'Sergio entra al costado'),
    L('0:06', 'P', 'CASO 1 · El de adelante tira marcha atrás y te pega → responde él.', AV),
    L('0:11', 'P', 'CASO 2 · Te chocan de atrás y te empujan contra el de adelante → responde el que empezó la cadena.', AV),
    L('0:17', 'P', 'CASO 3 · El de adelante frena de golpe, sin motivo → la culpa puede ser compartida.', AV),
    L('0:22', 'P', 'CASO 4 · Frena por el semáforo, un peatón o un perro → la culpa es tuya: tenías que mantener la distancia.', AV)],
    'Si te chocaron y te dicen que la culpa es tuya, comentá CHOQUE o mandanos un mensaje. Y mandáselo a ese amigo que maneja pegado.',
    ['Me chocaste de atrás, la culpa es tuya.', '¿Siempre es culpa del que choca de atrás? Casi siempre. Pero mirá estos cuatro casos.',
     'Cuatro choques de atrás y quién paga en cada uno.', 'Si chocás de atrás, no siempre es tuya la culpa.'],
    ['Si te chocaron y te dicen que la culpa es tuya, comentá CHOQUE o mandanos un mensaje. Y mandáselo a ese amigo que maneja pegado.',
     'Mandáselo a ese amigo que maneja pegado.', '¿En cuál te pasó? Comentá CHOQUE o escribinos.'], 'Duración ≈32 s'),
  ver('B', 'pyr', 'Me chocaron de atrás y dicen que frené de golpe', [
    L('0:00', 'E', 'Me chocaron de atrás y el otro dice que frené de golpe.', 'Arranque'),
    L('0:03', 'V', 'Casi siempre, el que choca de atrás es el responsable.', AV),
    L('0:07', 'E', '¿Y si de verdad frené?'),
    L('0:08', 'V', 'Si frenaste por algo, el semáforo o alguien que cruzaba, sigue siendo de él: tenía que mantener la distancia.', AV),
    L('0:15', 'E', '¿Y si frené sin motivo?'),
    L('0:16', 'V', 'Ahí la culpa puede ser compartida.', AV),
    L('0:19', 'V', 'Por eso: sacá fotos de cómo quedaron los autos antes de moverlos.')],
    'Si te chocaron de atrás, comentá CHOQUE o mandanos un mensaje.',
    ['Me chocaron de atrás y el otro dice que frené de golpe.', '«Frenaste de golpe.» Lo que te dicen cuando te chocan de atrás.',
     'Te chocaron de atrás y te quieren pasar la culpa.', 'Frenar no te hace culpable. Depende de por qué.'],
    ['Si te chocaron de atrás, comentá CHOQUE o mandanos un mensaje.', 'Comentá CHOQUE y te escribimos por privado.',
     'Mandáselo a alguien que maneja todos los días.']),
  ver('C', 'placa', '¿Siempre es culpa del que choca de atrás?', [
    L('0:00', 'P', '¿SIEMPRE ES CULPA DEL QUE CHOCA DE ATRÁS?', 'Arranque'),
    L('0:03', 'V', 'Casi siempre, sí. Pero hay casos que conviene conocer.', AV),
    L('0:07', 'V', 'Si el de adelante tira marcha atrás, responde él.', AV),
    L('0:11', 'V', 'Si te empujan contra el de adelante, responde el que empezó.', AV),
    L('0:15', 'V', 'Y si frenó de golpe sin motivo, la culpa puede ser compartida.', AV)],
    'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
    ['¿Siempre es culpa del que choca de atrás?', 'Casi siempre, sí. Pero no siempre.',
     'Tres casos en los que la culpa no es del de atrás.', 'Chocaste de atrás. ¿Seguro que es tuya la culpa?'],
    ['Si te pasó, comentá CHOQUE o mandanos un mensaje.', 'Mandáselo a ese amigo que maneja pegado.', 'Comentá CHOQUE y te escribimos.'])]))

# 09 · qué traer (A = C-17)
c17, c17h = de_octubre('1A')
T.append(tema('T09', 'Qué traer a la primera consulta después de un choque', 'Carlos', 'CHOQUE', 'A',
  'ya está guionado (C-17 de octubre); el POV todavía no se usó en la cuenta.', [
  ver('A', 'pov', '«Tuve un choque»', c17, 'Si te pasó un choque, comentá CHOQUE o mandanos un mensaje, y te decimos por dónde empezar.',
    c17h or ['Tuve un choque. Vengo a consultar qué se puede hacer.'],
    ['Si te pasó un choque, comentá CHOQUE o mandanos un mensaje, y te decimos por dónde empezar.', 'Guardalo para cuando te toque.',
     'Mandáselo a alguien que maneja todos los días.'], 'Duración ≈42 s'),
  ver('B', '60s', 'Lo que tenés que juntar después de un choque, contra reloj', [
    L('0:00', 'V', 'Lo que tenés que juntar después de un choque, antes de que se termine el reloj.', 'Arranque · reloj en 01:00'),
    L('0:04', 'V', 'Fotos de los dos autos y del lugar.', 'En pantalla: FOTOS'),
    L('0:08', 'V', 'Patente, nombre y seguro del otro.', 'En pantalla: EL OTRO'),
    L('0:12', 'V', 'La denuncia en tu seguro.', AV + ' · En pantalla: DENUNCIA'),
    L('0:16', 'V', 'La constancia de la guardia y los recibos de lo que gastaste.', 'En pantalla: GUARDIA'),
    L('0:21', 'V', 'Si alguien vio todo, su teléfono.', 'En pantalla: TESTIGOS'),
    L('0:25', 'V', 'Y si no pudiste trabajar, tu recibo de sueldo.', 'En pantalla: RECIBO')],
    'Si te pasó, comentá CHOQUE o mandanos un mensaje y te decimos por dónde empezar.',
    ['Lo que tenés que juntar después de un choque, antes de que se termine el reloj.', 'Seis cosas después de un choque, en sesenta segundos.',
     'Te chocaron. Tenés un minuto: juntá esto.', 'Contra reloj: lo que no podés no tener después de un choque.'],
    ['Si te pasó, comentá CHOQUE o mandanos un mensaje y te decimos por dónde empezar.', 'Guardalo para cuando te toque.',
     'Mandáselo a alguien que maneja todos los días.'], 'Duración ≈45 s'),
  ver('C', 'cadena', 'Tuve un choque: ¿qué tengo que guardar?', [
    L('0:00', 'E', 'Doctor, tuve un choque. ¿Qué tengo que guardar?', 'Arranque · la pregunta en una caja'),
    L('0:03', 'V', 'Las fotos de los dos autos y del lugar. Y no las borres.'),
    L('0:07', 'E', '¿Y si ya las borré?'),
    L('0:08', 'V', 'Fijate si alguien más sacó. Un testigo o el otro conductor.'),
    L('0:12', 'E', '¿Y los papeles?'),
    L('0:13', 'V', 'La denuncia en tu seguro, la constancia de la guardia y los recibos de lo que gastaste.', AV),
    L('0:19', 'E', '¿Y si no pude ir a trabajar?'),
    L('0:20', 'V', 'Tu recibo de sueldo, o algo que muestre cuánto cobrabas.'),
    L('0:24', 'V', 'No improvises: primero juntá todo, después decidís.')],
    'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
    ['Doctor, tuve un choque. ¿Qué tengo que guardar?', 'Después de un choque, cuatro preguntas que te vas a hacer.',
     '«¿Y si ya borré las fotos?» Te contesto.', 'Lo que tenés que guardar después de un choque, pregunta por pregunta.'],
    ['Si te pasó, comentá CHOQUE o mandanos un mensaje.', 'Guardalo para cuando te toque.', 'Comentá CHOQUE y te escribimos por privado.'])]))

# 10 · lo que te ofrece el seguro (A = C-16)
c16, c16h = de_octubre('1B')
T.append(tema('T10', 'Lo que te ofrece el seguro', 'Carlos', 'CHOQUE', 'A', 'ya está guionado (C-16 de octubre).', [
  ver('A', 'pov', '«Me ofrecieron esto por el choque»', c16,
    'Si te ofrecieron algo y todavía no firmaste, comentá CHOQUE o mandanos un mensaje, y lo miramos antes de que firmes.',
    c16h or ['...estuve un mes sin poder laburar. Y me ofrecieron esto.'],
    ['Si te ofrecieron algo y todavía no firmaste, comentá CHOQUE o mandanos un mensaje, y lo miramos antes de que firmes.',
     'Comentá CHOQUE y te escribimos por privado.', 'Mandáselo a alguien al que le acaban de ofrecer algo.'], 'Duración ≈40 s'),
  ver('B', 'chat', 'El mensaje del seguro', [
    L('0:00', 'C', 'Seguro: Te ofrecemos cerrar hoy. (el monto, borroneado)', 'Arranque · sin cifra legible'),
    L('0:03', 'C', 'Vos: ¿Y eso por qué?'),
    L('0:05', 'C', 'Seguro: Es lo que corresponde por los daños.'),
    L('0:07', 'V', 'Ese número lo calcularon mirando el auto.', AV),
    L('0:11', 'V', '¿Y tu lesión? ¿Y los días que no fuiste a trabajar? Eso se mira aparte.', AV),
    L('0:17', 'V', 'Antes de contestar «dale», que alguien lo mire.')],
    'Si te llegó un mensaje así, comentá CHOQUE o mandanos una captura y lo vemos.',
    ['«Te ofrecemos cerrar hoy.» ¿Te llegó este mensaje?', 'Si el seguro te escribió esto, no contestes todavía.',
     '«Es lo que corresponde.» No siempre.', 'Este mensaje llega a los pocos días del choque.'],
    ['Si te llegó un mensaje así, comentá CHOQUE o mandanos una captura y lo vemos.', 'Guardá el chat y escribinos.',
     'Comentá CHOQUE y te escribimos por privado.']),
  ver('C', 'esverdad', '¿Es verdad que lo que te ofrece el seguro es lo que te corresponde?', [
    L('0:00', 'E', 'Doctor, ¿es verdad que lo que te ofrece el seguro es lo que te corresponde?', 'Arranque · la pregunta en una caja'),
    L('0:04', 'V', 'Te lo respondo porque me lo preguntan mucho. No necesariamente.', AV),
    L('0:08', 'V', 'Lo que te ofrecen sale de mirar el auto.', AV),
    L('0:12', 'V', 'Lo que te corresponde sale de mirarte a vos: la lesión, el tratamiento y los días que no trabajaste.', AV),
    L('0:19', 'V', 'Son dos cuentas distintas.')],
    'Si te ofrecieron algo, comentá CHOQUE o mandanos un mensaje antes de firmar.',
    ['Doctor, ¿es verdad que lo que te ofrece el seguro es lo que te corresponde?', '¿Es verdad que el seguro te paga lo justo?',
     'Lo que te ofrecen y lo que te corresponde son dos cuentas distintas.', 'Te lo respondo porque me lo preguntan mucho.'],
    ['Si te ofrecieron algo, comentá CHOQUE o mandanos un mensaje antes de firmar.', 'Comentá CHOQUE y te escribimos por privado.',
     'Mandáselo a alguien que acaba de chocar.'])]))

# 11 · solo o con abogado
T.append(tema('T11', 'Arreglar con el seguro: solo o con abogado', 'Carlos', 'CHOQUE', 'A',
  'es el formato de la referencia tal cual; dos personas en cámara (las colaboraciones son lo que más rinde en la cuenta).', [
  ver('A', 'solovs', 'Arreglar con el seguro: solo vs con abogado', [
    L('0:00', 'S', 'Me ofrecieron una plata rápido y firmé.', 'Arranque · arriba: SIN ABOGADO / CON ABOGADO'),
    L('0:03', 'K', 'A mí me ofrecieron lo mismo, pero mi abogado lo rechazó en el acto.'),
    L('0:07', 'K', 'Me mandó al médico para documentar la lesión.', AV),
    L('0:10', 'S', 'Yo con eso no llegué a pagar ni los repuestos. Y la kinesio me salió de mi bolsillo.'),
    L('0:16', 'K', 'Yo no puse un peso. Reclamamos los gastos médicos y los días que no pude ir a trabajar.', AV + ' · «no puse un peso» depende de cómo cobra el estudio'),
    L('0:23', 'V', 'La aseguradora no es tu amiga. Es una empresa, y su negocio es pagarte lo menos posible.', 'A cámara')],
    'Antes de firmar, comentá CHOQUE o mandanos un mensaje.',
    ['Me ofrecieron una plata rápido y firmé.', 'Mismo choque, mismo seguro, dos decisiones distintas.',
     'Arreglar con el seguro: solo o con abogado.', 'Los dos tuvieron el mismo choque. Uno firmó.'],
    ['Antes de firmar, comentá CHOQUE o mandanos un mensaje.', 'La aseguradora no es tu amiga: comentá CHOQUE o escribinos.',
     'Mandáselo a alguien que está por firmar.'], 'Duración ≈35 s'),
  ver('B', 'cadena', 'El seguro me ofrece arreglar rápido. ¿Acepto?', [
    L('0:00', 'E', 'Doctor, el seguro me ofrece arreglar rápido. ¿Acepto?', 'Arranque · la pregunta en una caja'),
    L('0:03', 'V', 'Cuidado. Primero fijate qué incluye.'),
    L('0:06', 'E', '¿Y si necesito la plata ya?'),
    L('0:08', 'V', 'Lo entiendo. Pero lo que firmás hoy después no se vuelve a abrir.', AV),
    L('0:13', 'E', '¿Y la kinesio quién la paga?'),
    L('0:15', 'V', 'Eso también se reclama, igual que los días que no fuiste a trabajar.', AV),
    L('0:20', 'V', 'No improvises: primero que lo mire alguien, después decidís.')],
    'Si te ofrecieron arreglar, comentá CHOQUE o mandanos un mensaje.',
    ['Doctor, el seguro me ofrece arreglar rápido. ¿Acepto?', 'Te ofrecen arreglar rápido. Tres preguntas antes de aceptar.',
     '«¿Y si necesito la plata ya?» Te contesto.', 'Arreglar rápido con el seguro: lo que nadie te pregunta.'],
    ['Si te ofrecieron arreglar, comentá CHOQUE o mandanos un mensaje.', 'No improvises: comentá CHOQUE o escribinos.',
     'Mandáselo a alguien que está por firmar.']),
  ver('C', 'pizarron', 'Lo que te paga el seguro y lo que te corresponde', [
    L('0:00', 'V', 'Lo que te ofrece el seguro y lo que te corresponde no son lo mismo. Te lo muestro.', 'Arranque · pizarrón con dos columnas'),
    L('0:05', 'V', 'De este lado, lo que suele mirar el seguro: el auto.', AV + ' · escribe «EL AUTO»'),
    L('0:10', 'V', 'De este otro, lo tuyo: la lesión, los médicos y los remedios.', AV + ' · escribe en la otra columna'),
    L('0:16', 'V', 'Y los días que no pudiste trabajar.', AV),
    L('0:20', 'V', 'Si el arreglo solo tiene la primera columna, no firmes.')],
    'Si estás por arreglar, comentá CHOQUE o mandanos un mensaje.',
    ['Lo que te ofrece el seguro y lo que te corresponde no son lo mismo. Te lo muestro.', 'Dos columnas antes de arreglar con el seguro.',
     'Esto mira el seguro. Esto te corresponde a vos.', 'Si tu arreglo tiene una sola columna, no firmes.'],
    ['Si estás por arreglar, comentá CHOQUE o mandanos un mensaje.', 'Guardalo para cuando te toque.', 'Mandáselo a alguien que está por firmar.'], 'Duración ≈30 s')]))

# 12 · las excusas para no consultar
T.append(tema('T12', 'Las excusas para no consultar', 'amplio', 'CONSULTA', 'A',
  'es el formato que más te gustó y se graba en una sola toma.', [
  ver('A', '60s', 'Seis excusas para no consultar, en sesenta segundos', [
    L('0:00', 'V', 'Seis excusas para no consultar, en sesenta segundos.', 'Arranque · reloj en 01:00'),
    L('0:03', 'E', 'Lo voy a pensar.'),
    L('0:04', 'V', '¿Qué querés pensar? ¿Si tenés caso? Eso te lo decimos nosotros.'),
    L('0:08', 'E', 'Un abogado es caro.'),
    L('0:09', 'V', 'Caro es firmar lo primero que te ofrecen.', AV + ' · sin prometer nada de honorarios'),
    L('0:12', 'E', 'Lo hablo con mi señora.'),
    L('0:13', 'V', 'Buenísimo. Vengan los dos y lo vemos juntos.'),
    L('0:16', 'E', 'No es el momento.'),
    L('0:17', 'V', '¿Qué tiene que pasar para que sea el momento? Los reclamos tienen plazo.', AV),
    L('0:21', 'E', 'Mandame información.'),
    L('0:22', 'V', '¿Qué querés saber? Te lo digo ahora, más rápido que un mail.'),
    L('0:25', 'E', 'Lo arreglo solo con el seguro.'),
    L('0:27', 'V', 'Perfecto. ¿Y cómo vas a saber si lo que te ofrecen es poco?'),
    L('0:30', 'V', 'Cada excusa es una duda disfrazada.')],
    'Comentá CONSULTA o mandanos un mensaje, y la duda te la sacamos hoy.',
    ['Seis excusas para no consultar, en sesenta segundos.', 'Seis excusas que escuchamos todas las semanas. Tengo un minuto.',
     '«Lo voy a pensar.» Y otras cinco, contra reloj.', 'Un minuto, seis excusas, seis respuestas.'],
    ['Comentá CONSULTA o mandanos un mensaje, y la duda te la sacamos hoy.', '¿Cuál de las seis es la tuya? Comentá CONSULTA o escribinos.',
     'Mandáselo a alguien que lo viene pensando hace meses.'], 'Duración ≈40 s'),
  ver('B', 'cadena', '¿Y si lo pienso un tiempo?', [
    L('0:00', 'E', 'Doctor, ¿y si lo pienso un tiempo?', 'Arranque · la pregunta en una caja'),
    L('0:03', 'V', 'Cuidado: los reclamos tienen plazo.', AV),
    L('0:06', 'E', '¿Y si sale caro?'),
    L('0:07', 'V', 'Caro es firmar lo primero que te ofrecen.'),
    L('0:10', 'E', '¿Y si no tengo caso?'),
    L('0:11', 'V', 'Te lo decimos y listo.'),
    L('0:13', 'V', 'No improvises: primero preguntá, después decidís.')],
    'Comentá CONSULTA o mandanos un mensaje.',
    ['Doctor, ¿y si lo pienso un tiempo?', 'Las tres dudas antes de consultar, contestadas.',
     '¿Y si no tengo caso? Te contesto.', 'Lo estás pensando hace meses. Escuchá esto.'],
    ['Comentá CONSULTA o mandanos un mensaje.', 'No improvises: comentá CONSULTA o escribinos.', 'Mandáselo a alguien que lo viene pensando.']),
  ver('C', 'solovs', 'El que lo pensó y el que consultó', [
    L('0:00', 'S', 'Yo lo estoy pensando.', 'Arranque · arriba: LO PENSÓ / CONSULTÓ'),
    L('0:02', 'K', 'Yo ya consulté.'),
    L('0:04', 'S', 'Es que me da miedo que salga caro.'),
    L('0:06', 'K', 'A mí me dijeron primero si tenía caso. Después hablamos de lo otro.', AV),
    L('0:11', 'S', 'Y mientras, el seguro me sigue llamando.'),
    L('0:14', 'K', 'A mí ya no: ahora hablan con mi abogado.'),
    L('0:17', 'V', 'Pensarlo está bien. Pero los reclamos tienen plazo.', 'A cámara · ' + AV)],
    'Comentá CONSULTA o mandanos un mensaje.',
    ['Yo lo estoy pensando. Yo ya consulté.', 'Mismo accidente: uno lo pensó, el otro consultó.',
     'Los dos tenían la misma duda. Uno preguntó.', 'Lo que pasa mientras lo pensás.'],
    ['Comentá CONSULTA o mandanos un mensaje.', 'Mandáselo a alguien que lo viene pensando.', 'Comentá CONSULTA y te escribimos por privado.'])]))

# 13 · feriado
T.append(tema('T13', 'Trabajar un feriado', 'amplio', 'CONSULTA', 'A',
  'la pregunta la tiene cualquiera antes de un fin de semana largo; solo tiene sentido publicarlo antes de un feriado.', [
  ver('A', 'esverdad', '¿Es verdad que el feriado se paga como un día más?', [
    L('0:00', 'E', 'Doctor, ¿es verdad que si trabajo el feriado me lo pagan como un día más?', 'Arranque · la pregunta en una caja'),
    L('0:04', 'V', 'Te lo respondo porque me lo preguntan mucho antes de cada fin de semana largo. No.', AV),
    L('0:09', 'V', 'El feriado trabajado se paga distinto.', AV),
    L('0:12', 'V', 'Y tiene que figurar aparte en tu recibo.', AV),
    L('0:16', 'V', 'Si no figura, se puede reclamar. No alcanza con saber que trabajaste: guardá el recibo.', AV)],
    'Si trabajaste un feriado y no te lo pagaron bien, comentá CONSULTA o mandanos un mensaje.',
    ['Doctor, ¿es verdad que si trabajo el feriado me lo pagan como un día más?', '¿Es verdad que el feriado es un día más?',
     'Te lo respondo porque me lo preguntan antes de cada fin de semana largo.', 'No. Y te explico cómo te das cuenta.'],
    ['Si trabajaste un feriado y no te lo pagaron bien, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo a alguien que trabaja el feriado.',
     'Guardalo para el próximo feriado.'], 'Duración ≈28 s'),
  ver('B', 'placa', '¿Te pueden hacer trabajar un feriado?', [
    L('0:00', 'P', '¿TE PUEDEN HACER TRABAJAR UN FERIADO?', 'Arranque'),
    L('0:03', 'V', 'Depende del trabajo. Pero si lo trabajás, no se paga como un día cualquiera.', AV),
    L('0:08', 'V', 'Tiene que figurar en tu recibo.', AV),
    L('0:11', 'V', 'Y si no te lo pagaron bien, se puede reclamar.', AV)],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje.',
    ['¿Te pueden hacer trabajar un feriado?', 'Te toca trabajar el feriado. Esto te tienen que pagar.',
     'El feriado trabajado no es un día más.', 'Antes del fin de semana largo, mirá esto.'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo a alguien que trabaja el feriado.', 'Guardalo para el próximo feriado.']),
  ver('C', 'pyr', 'Me pagaron el feriado como un día normal', [
    L('0:00', 'E', 'Me hicieron trabajar el feriado y me lo pagaron como un día normal.', 'Arranque'),
    L('0:03', 'V', 'Eso no está bien. El feriado trabajado se paga distinto.', AV),
    L('0:07', 'E', '¿Y cómo me doy cuenta?'),
    L('0:08', 'V', 'Fijate en tu recibo: tiene que figurar aparte.', AV),
    L('0:11', 'E', '¿Y si no figura?'),
    L('0:12', 'V', 'Se puede reclamar. Guardá el recibo.', AV)],
    'Si te pasó, comentá CONSULTA o mandanos un mensaje.',
    ['Me hicieron trabajar el feriado y me lo pagaron como un día normal.', 'Trabajaste el feriado. ¿Te lo pagaron bien?',
     'El feriado trabajado se paga distinto. Te explico.', 'Fijate esto en tu recibo después del feriado.'],
    ['Si te pasó, comentá CONSULTA o mandanos un mensaje.', 'Comentá CONSULTA y te escribimos por privado.', 'Mandáselo a alguien que trabajó el feriado.'])],
  aviso='Si nadie lo elige para antes del fin de semana largo de diciembre, vuelve al banco.'))

# ── formatos ganadores (búsqueda en Instagram del 2026-11-16, ~120 posts del rubro; detalle en REELS-2026-11.md) ──
F.update({
 'jefe': ('el que sabe sus derechos', 'DfumIwPzWCO', '«¿Estás despedida? Perfecto, mandámelo por escrito» · @errantipestrin (170 mil likes, 14-11, Argentina)',
          'Dos del estudio: uno hace de jefe y el otro de empleado que le contesta, tranquilo, con lo que dice la ley. Tono de oficina real, sin exagerar. Al final, el abogado a cámara cierra. Otra referencia: @un_tio_legal_ «5 abusos ilegales» (151 mil).'),
 'contra': ('contracorriente a cámara', 'DH__ZwjyCfz', '«El certificado médico no es necesario para justificar el día» · @abogadosgbacaba (27 mil likes, 1.461 comentarios, Argentina)',
            'A cámara, plano medio, micrófono de mano a la vista. La frase que contradice lo que todos creen, arriba en placa desde el primer cuadro. Sin artículos en placa.'),
 'lista': ('lista numerada', 'DdscIYoObQB', '«¿Atropellaste a alguien? Lo que hagas en los primeros minutos…» · @everardoabogado (47 mil likes)',
           'Sentado, fondo oscuro, plano entero. Cada punto entra numerado en placa grande mientras habla.'),
 'frases': ('lo que te dicen', 'DbZVitMOjoq', '«"No tengo seguro, no tengo plata, no me vas a sacar nada"» · @hablandode.derecho (45 mil likes)',
            'A cámara, plano medio. Cada frase entre comillas en una caja arriba; abajo, la respuesta.'),
 'animado2': ('animado con datos', 'DfsTUmLBJXI', '«¿Te toca trabajar este lunes? Ojo: no es un día normal» · @abogadify.mx (51 mil likes, 13-11)',
              'Todo animado: un muñeco en una oficina y los datos que entran en placa, sin cifras. Voz en off de Sergio.'),
})

# ── Diciembre 2026 (11-12): el video del equipo + cuatro más. Fuente: REELS-2026-12.md §0 y §2 ──
F.update({
 'equipo': ('cada uno se presenta', 'Dginu7HBO-d', '«Conoce a tus consultores» · @ubconsultoriaempresarial, con el look de «Meet the team» de @rhousebaltimore',
            'Los cuatro en el mismo banco, delante de la misma pared, luz cálida de costado y dos cámaras. Cada uno lo dice dos o tres veces con sus palabras; se usa la mejor. No leen nada.'),
 'inst': ('trayectoria con texto gigante', 'DYVjlxvAHcm', '«50 años defendiendo víctimas de accidentes» · @lenayasociados (guardado de Emanuel)',
          'Entra por la puerta del estudio caminando hacia cámara; la trayectoria en tipografía enorme encima. Placa animada sobre ónix a la mitad. El final, a cámara y quieto.'),
 'serie': ('serie: uno por video', 'DY2tIKVS2Vb', '«What do you do? Staff Edition» · @yourstrulyhotel (una persona por episodio)',
           'Cada uno sentado en un sillón con la oficina atrás, luz cálida de costado, mirando un poco al costado de cámara. Entre frase y frase, tomas de esa persona trabajando: en el escritorio, con un expediente, atendiendo, entrando al estudio. Título grande en serif al principio; subtítulos en mayúsculas al medio. Sin preguntas: habla solo.'),
 'noticia': ('comentar la noticia', 'Dffuchyqcni', '«Narco créditos» · @dr.abdala.abogado (2,7 M, 15,5 mil compartidos, orgánico)',
             'Sentado, plano cerrado, una palabra gigante arriba con el tema de la noticia. Habla como si se lo contara a un amigo. Solo casos públicos.'),
 'avanzan': ('el equipo que avanza', 'DW4o-vNBAWQ', 'El equipo y lo que le dicen los clientes · @g21.agency (97,6 mil, 75 veces su normal)',
             'Los cuatro caminan hacia la cámara fija (trípode) por una vereda de San Pedro, paso firme, sin correr. Las frases entran arriba entre comillas. Cuatro pasadas.'),
})

T.append(tema('R-21', 'El equipo detrás de Sergio Rosa y Asociados', 'amplio', 'CONSULTA', 'esta',
  'es el video del equipo que eligió Emanuel: lo que más trae seguidores en la cuenta son las caras («¿Quiénes somos?», «Por qué elegirnos»).', [
  ver('A', 'equipo', 'El equipo detrás de Sergio Rosa y Asociados', [
    L('0:00', 'B', 'Los cuatro juntos en la oficina; se acomodan, alguno se ríe.', 'En pantalla: EL EQUIPO DETRÁS DE SERGIO ROSA Y ASOCIADOS'),
    L('0:03', 'V', 'Hola, soy Sergio Rosa, el titular del estudio. Hace treinta años que ejerzo en San Pedro. Mi especialidad es el derecho tributario. Lo que más me gusta de esto es…', 'Placa: Titular · Derecho tributario · completa con sus palabras'),  # guardian:ok cita de su presentación
    L('0:13', 'V', 'Soy Matías Seery, abogado. Me especializo en derecho penal. Hace … que trabajo en el estudio. Lo que más me gusta es…', 'Placa: Derecho penal · completa con sus palabras'),  # guardian:ok cita de su presentación
    L('0:23', 'V', 'Soy Ayelén Barzala, abogada. Estoy en el estudio desde… Lo que más veo son… Y lo que más me gusta es…', 'Placa: Abogada · completa con sus palabras'),  # guardian:ok cita de su presentación
    L('0:33', 'V', 'Soy Lucía Patthey, abogada. Hace … que trabajo acá. Lo que más me toca son… Lo que más me gusta es…', 'Placa: Abogada · completa con sus palabras'),  # guardian:ok cita de su presentación
    L('0:43', 'B', 'El gesto de cada uno en el banco: saluda, señala, se cruza de brazos. Un segundo cada uno.'),
    L('0:47', 'P', 'Plano grupal + lockup · San Pedro · Baradero · Capital · 3329 39-1831')],
    'Comentá CONSULTA o mandanos un mensaje.',
    ['El equipo detrás de Sergio Rosa y Asociados.', 'Si venís al estudio, te atiende uno de estos cuatro.', 'Cuatro abogados, treinta años en San Pedro.'],
    ['Comentá CONSULTA o mandanos un mensaje.', '¿Tenés una duda? Comentá CONSULTA o escribinos.'], 'Duración ≈50 s'),
  ver('B', 'serie', '¿Qué hacés? · Edición equipo (uno por video)', [
    L('0:00', 'P', '¿QUÉ HACÉS? / Edición equipo', 'Arranque · título grande en serif sobre la persona sentada'),
    L('0:04', 'V', 'Soy … y soy abogada (o abogado) en Sergio Rosa y Asociados.', 'Placa con nombre y cargo · cada episodio, uno de los cuatro'),
    L('0:09', 'B', 'Toma de la persona en su escritorio, con un expediente.'),
    L('0:11', 'V', 'Lo que hago todos los días es…', 'con sus palabras'),
    L('0:17', 'V', 'Estoy en el estudio desde… y antes…', 'con sus palabras'),
    L('0:22', 'B', 'Toma atendiendo a alguien (de espaldas, sin cara del cliente) o entrando por la puerta de Pellegrini.'),
    L('0:25', 'V', 'Lo que más me gusta es…', 'algo concreto y propio'),
    L('0:32', 'V', 'Y a veces es difícil, porque…', 'opcional, como en la referencia: le da verdad'),
    L('0:37', 'B', 'La fachada del estudio.'),
    L('0:40', 'P', 'La próxima: conocé a … · Comentá CONSULTA o mandanos un mensaje', 'cierre de cada episodio')],
    'Comentá CONSULTA o mandanos un mensaje.',
    ['¿Qué hacés? Edición equipo.', 'Hoy te presentamos a una de las personas que te atiende en el estudio.', 'Detrás de cada consulta hay alguien. Hoy, …'],
    ['Comentá CONSULTA o mandanos un mensaje.', 'La próxima semana, otro del equipo. Comentá CONSULTA o escribinos.'], 'Duración ≈45 s por episodio · 4 episodios')]))

T.append(tema('R-22', 'Treinta años viendo cómo trabajan los seguros', 'Carlos', 'CHOQUE', 'A',
  'tránsito no tuvo un solo reel desde agosto y enero es el mes de las rutas; A es el formato de un guardado de Emanuel (@lenayasociados).', [
  ver('A', 'inst', 'Treinta años viendo cómo trabajan los seguros', [
    L('0:00', 'V', 'Treinta años atendiendo choques en San Pedro. Y el seguro casi siempre hace lo mismo.', 'Hook · entra por la puerta · en pantalla: 30 AÑOS'),
    L('0:05', 'V', 'Después de un choque, el seguro del otro te llama rápido y te ofrece un arreglo.', 'Problema'),
    L('0:10', 'V', 'Ese arreglo lo calculan mirando el auto. Lo que te pasó a vos, el dolor, los días sin trabajar, muchas veces no entra.', AV + ' · Explica el problema · placa animada sobre ónix'),
    L('0:19', 'V', 'Y si firmás conforme, después es muy difícil volver a reclamar.', AV + ' · Explica el problema'),
    L('0:24', 'V', 'Lo que hay que hacer: antes de aceptar, que alguien mire todo lo que te corresponde.', 'Muestra la solución · a cámara, quieto'),
    L('0:29', 'V', 'Juntá las fotos, el parte del médico y los recibos de lo que gastaste. Con eso se arma el reclamo completo, no solo el del auto.', AV + ' · Explica la solución'),
    L('0:38', 'V', 'Si te chocaron en la ruta estas vacaciones, no firmes lo primero que te ofrezcan.')],
    'Si te chocaron, comentá CHOQUE o mandanos un mensaje.',
    ['Treinta años atendiendo choques en San Pedro. Y el seguro casi siempre hace lo mismo.', 'Treinta años viendo cómo trabajan los seguros.', 'Si te chocaron en la ruta, esto te lo digo después de treinta años.'],
    ['Si te chocaron, comentá CHOQUE o mandanos un mensaje.', 'Antes de firmar, comentá CHOQUE o escribinos.'], 'Duración ≈45 s'),
  ver('B', 'frases', '«Es lo que corresponde»: lo que te dice el seguro', [
    L('0:00', 'P', '«Es lo que corresponde.»', 'Hook · la frase en una caja arriba'),
    L('0:02', 'V', 'Si te chocaron y el seguro te dijo esto, esperá antes de firmar.', 'Problema'),
    L('0:06', 'V', 'Esa cifra sale de mirar el daño del auto. Tu lesión, los remedios y los días que no trabajaste van aparte.', AV + ' · Explica el problema'),
    L('0:14', 'P', '«Firmá hoy y mañana cobrás.»', 'segunda frase'),
    L('0:16', 'V', 'El apuro es de ellos. Lo que firmás conforme después no se vuelve a abrir.', AV + ' · Explica el problema'),
    L('0:22', 'V', 'Antes de aceptar, pedí la oferta por escrito y que alguien la revise.', 'Muestra la solución'),
    L('0:27', 'V', 'Así se ve si la cifra cubre todo lo que te pasó o solo el auto, y se reclama la diferencia.', AV + ' · Explica la solución')],
    'Si te dijeron alguna de estas, comentá CHOQUE o mandanos un mensaje antes de firmar.',
    ['«Es lo que corresponde.» ¿Te lo dijo el seguro?', '«Firmá hoy y mañana cobrás.» Esperá.', 'Lo que te dice el seguro después de un choque, y lo que no.'],
    ['Si te dijeron alguna de estas, comentá CHOQUE o mandanos un mensaje antes de firmar.', '¿Cuál te dijeron a vos? Comentá CHOQUE o escribinos.'], 'Duración ≈40 s'),
  ver('C', 'chat', 'El mensaje del seguro', [
    L('0:00', 'C', 'Seguro: Hola, te ofrecemos este arreglo por el choque. Si estás de acuerdo, firmá y te depositamos esta semana.', 'Hook · el chat en pantalla'),
    L('0:04', 'V', 'Si te llegó un mensaje así después de un choque, leé esto antes de contestar.', 'Problema'),
    L('0:08', 'V', 'Ese arreglo suele cubrir el auto. Si te lastimaste, eso es otro reclamo y no está en ese número.', AV + ' · Explica el problema'),
    L('0:15', 'V', 'Y «si estás de acuerdo, firmá» quiere decir que después no hay más.', AV + ' · Explica el problema'),
    L('0:20', 'V', 'No contestes «sí» todavía. Guardá el mensaje y pedí el detalle por escrito.', 'Muestra la solución'),
    L('0:25', 'V', 'Con el detalle, las fotos y lo que te dijo el médico se ve cuánto vale de verdad tu caso.', AV + ' · Explica la solución')],
    'Si te llegó un mensaje así, comentá CHOQUE o mandanos una captura.',
    ['Si te llegó este mensaje después de un choque, no contestes todavía.', '«Firmá y te depositamos esta semana.»', 'El mensaje que manda el seguro después de un choque.'],
    ['Si te llegó un mensaje así, comentá CHOQUE o mandanos una captura.', 'Guardá el mensaje y escribinos.'], 'Duración ≈35 s')]))

T.append(tema('R-23', 'La noticia, explicada por el penalista', 'amplio', 'CONSULTA', 'A',
  'es la única cuenta del nicho con orgánico enorme (@dr.abdala.abogado, 2,7 M y 15,5 mil compartidos) y es penal, la materia del estudio que todavía no tuvo un reel. Lo que está entre [corchetes] se completa la semana que se graba, cuando el penalista elige la noticia: solo casos públicos, sin nombrar culpables.', [
  ver('A', 'noticia', 'La noticia, explicada por el penalista', [
    L('0:00', 'V', '¿Viste lo de [la noticia]? Te cuento qué puede pasar ahora.', 'Gancho · en pantalla, gigante: la palabra de la noticia'),
    L('0:05', 'V', '[Qué pasó, contado en una frase.]', 'Problema'),
    L('0:10', 'V', 'Para la ley, eso es [el delito, en palabras simples]. Y es grave porque [el motivo].', AV + ' · Explica el problema'),
    L('0:18', 'V', 'Si te pasa a vos, lo primero es [el primer paso].', AV + ' · Muestra la solución'),
    L('0:24', 'V', 'Ese paso importa porque [qué se pierde si no se hace].', AV + ' · Explica la solución')],
    'Si tenés una duda, comentá CONSULTA o mandanos un mensaje.',
    ['¿Viste lo de [la noticia]? Te cuento qué puede pasar ahora.', 'Todos hablan de [la noticia]. ¿Qué pasa ahora?', '¿Es delito lo de [la noticia]?'],
    ['Si tenés una duda, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo al que te habló de esto. Y si tenés una duda, comentá CONSULTA.'], 'Duración ≈35 s'),
  ver('B', 'placa', '¿Qué hacés si te pasa lo de la noticia?', [
    L('0:00', 'P', '¿QUÉ HACÉS SI TE PASA ESTO?', 'Gancho · la pregunta grande desde el primer cuadro, con la palabra de la noticia'),
    L('0:03', 'V', 'Esta semana todos hablan de [la noticia]. ¿Y si te pasa a vos?', 'Problema'),
    L('0:08', 'V', 'Lo que más se hace mal es [el error]. Y después eso complica [qué cosa].', AV + ' · Explica el problema'),
    L('0:16', 'V', 'Lo primero es [el paso].', AV + ' · Muestra la solución'),
    L('0:22', 'V', 'Así cuidás [lo que se protege con ese paso].', AV + ' · Explica la solución')],
    'Si te pasó algo así, comentá CONSULTA o mandanos un mensaje.',
    ['¿Qué hacés si te pasa lo de [la noticia]?', 'Te pasa lo de [la noticia]. ¿A quién llamás primero?', 'Lo de [la noticia] le puede pasar a cualquiera.'],
    ['Si te pasó algo así, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo al que te habló de esto. Y si te pasó, comentá CONSULTA.'], 'Duración ≈32 s'),
  ver('C', 'esverdad', '¿Es verdad lo que dicen de la noticia?', [
    L('0:00', 'P', '¿Es verdad que [la frase que circula]?', 'Gancho · la frase, en una caja'),
    L('0:03', 'V', 'Es lo que más se repite esta semana con lo de [la noticia].', 'Problema · con el celular en la mano'),
    L('0:08', 'V', 'Es cierto que [la parte cierta]. Lo que no es cierto es [la otra parte].', AV + ' · Explica el problema'),
    L('0:16', 'V', 'La ley dice [la regla, en una frase].', AV + ' · Muestra la solución'),
    L('0:22', 'V', 'O sea que, si te pasa a vos, [qué cambia].', AV + ' · Explica la solución')],
    'Si tenés una duda, comentá CONSULTA o mandanos un mensaje.',
    ['¿Es verdad que [la frase que circula]?', 'Lo que se dice de [la noticia] no es tan así.', 'Te mandaron esto por WhatsApp. No es verdad.'],
    ['Si tenés una duda, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo al que lo compartió. Y si tenés una duda, comentá CONSULTA.'], 'Duración ≈32 s')]))

T.append(tema('R-24', '«Fue mi culpa, ¿igual puedo reclamar?»', 'amplio', 'CONSULTA', 'A',
  'la referencia de A sacó 75 veces su normal y repite a los cuatro que se presentaron en R-21; la frase es la duda que más frena a la gente antes de consultar.', [
  ver('A', 'avanzan', '«Fue mi culpa, ¿igual puedo reclamar?»', [
    L('0:00', 'P', '«Fue mi culpa, ¿igual puedo reclamar?»', 'Hook · los cuatro caminan hacia la cámara por una vereda de San Pedro · la frase arriba'),
    L('0:03', 'V', 'Es lo que más escuchamos en la primera consulta.', 'Problema · habla el que va adelante'),
    L('0:07', 'V', 'Mucha gente no consulta porque cree que, si tuvo algo de culpa, no le corresponde nada.', 'Explica el problema'),
    L('0:13', 'V', 'Y no siempre es así: la culpa casi nunca es toda de uno solo.', AV + ' · Explica el problema'),
    L('0:18', 'V', 'Antes de darlo por perdido, contanos qué pasó.', 'Muestra la solución · llegan los cuatro al primer plano'),
    L('0:22', 'V', 'Se mira cómo fue, quién tenía qué responsabilidad, y recién ahí se sabe si hay algo para reclamar.', AV + ' · Explica la solución')],
    'Comentá CONSULTA o mandanos un mensaje.',
    ['«Fue mi culpa, ¿igual puedo reclamar?»', 'Lo que más escuchamos en la primera consulta.', 'Antes de darlo por perdido, escuchá esto.'],
    ['Comentá CONSULTA o mandanos un mensaje.', '¿Te pasó? Comentá CONSULTA o escribinos.'], 'Duración ≈35 s'),
  ver('B', 'coment', 'Contestando: «fue mi culpa, ¿puedo reclamar?»', [
    L('0:00', 'P', 'Comentario: «Me caí en el trabajo, pero fue mi culpa por no mirar. ¿Puedo reclamar algo?»', 'Hook · la burbuja del comentario'),
    L('0:04', 'V', 'Te contesto, porque esta duda la tiene mucha gente.', 'Problema'),
    L('0:07', 'V', 'Un accidente en el trabajo no se mira por quién se distrajo. Lo cubre la ART igual.', AV + ' · Explica el problema'),
    L('0:13', 'V', 'Pensar que fue tu culpa hace que muchos no lo denuncien, y ahí sí se complica.', AV + ' · Explica el problema'),
    L('0:19', 'V', 'Avisá en el trabajo, pedí que hagan la denuncia a la ART y guardá todo lo que te den.', AV + ' · Muestra la solución'),
    L('0:25', 'V', 'Con la denuncia hecha te atienden, te cubren los días y, si queda alguna secuela, se reclama.', AV + ' · Explica la solución')],
    'Si te pasó, comentá ART o mandanos un mensaje.',
    ['«Fue mi culpa, ¿puedo reclamar?» Te contesto.', 'Te caíste en el trabajo por distraído. Escuchá esto.', 'Esta duda hace que mucha gente no reclame.'],
    ['Si te pasó, comentá ART o mandanos un mensaje.', 'Mandáselo a un compañero que se lastimó.'], 'Duración ≈35 s'),
  ver('C', 'cadena', '¿Y si tuve algo de culpa en el choque?', [
    L('0:00', 'P', '¿Y SI TUVE ALGO DE CULPA EN EL CHOQUE?', 'Hook · la pregunta en una caja arriba'),
    L('0:03', 'V', 'Mucha gente no reclama por eso.', 'Problema'),
    L('0:05', 'E', '¿Pero si yo también venía rápido?'),
    L('0:07', 'V', 'Puede pasar que la culpa sea compartida. Eso no quiere decir que no te corresponda nada.', AV + ' · Explica el problema'),
    L('0:13', 'E', '¿Y quién decide cuánto?'),
    L('0:14', 'V', 'Se mira cómo fue el choque: las fotos, el lugar, los testigos.', AV + ' · Muestra la solución'),
    L('0:19', 'E', '¿Y entonces?'),
    L('0:20', 'V', 'Según cuánto tuvo cada uno, se reparte lo que se reclama. Por eso no hay que darlo por perdido.', AV + ' · Explica la solución')],
    'Si te pasó, comentá CHOQUE o mandanos un mensaje.',
    ['¿Y si tuve algo de culpa en el choque?', 'Tener algo de culpa no quiere decir que no te corresponda nada.', 'Mucha gente no reclama por esto.'],
    ['Si te pasó, comentá CHOQUE o mandanos un mensaje.', 'Mandáselo a alguien que chocó y no reclamó.'], 'Duración ≈30 s')]))

POR_TEMA = {t['r']: t for t in T}


def ganador(r, v, porque):
    """Suma la versión ganadora a un tema y la deja recomendada."""
    t = POR_TEMA[r]
    v = dict(v); v['v'] = 'D'
    if v.get('f') == 'jefe': v['lineas'] = [[l[0], {'S': 'J', 'K': 'W'}.get(l[1], l[1])] + l[2:] for l in v['lineas']]
    v.pop('f', None); v['mecanica'] = '★ ' + v['mecanica'] + ' (ganador)'
    t['versiones'].append(v)
    t['recomendacion'] = 'grabar D — formato ganador en Instagram: ' + porque


def recomendar(r, letra, porque):
    POR_TEMA[r]['recomendacion'] = 'grabar ' + letra + ' — formato ganador en Instagram: ' + porque


ganador('T01', ver('D', 'jefe', '«Estás despedido» · el que sabe sus derechos', [
    L('0:00', 'S', 'Estás despedido. Pasá por administración que te dan la liquidación.', 'Arranque · hace de jefe'),
    L('0:03', 'K', 'Perfecto. Mandámelo por escrito.', 'hace de empleado, tranquilo'),
    L('0:05', 'S', '¿Para qué? Si te lo estoy diciendo.'),
    L('0:07', 'K', 'Porque de palabra no se puede probar.', AV),
    L('0:09', 'S', 'Te pagamos los días del mes y las vacaciones.'),
    L('0:12', 'K', '¿Y el aguinaldo?'),
    L('0:13', 'S', 'El aguinaldo es para los que siguen.'),
    L('0:15', 'K', 'No. La parte que ya trabajé me la tenés que pagar, aunque me eches.', AV),
    L('0:19', 'K', 'Y la indemnización es otra cosa: va aparte.', AV),
    L('0:22', 'V', 'Si te echan en diciembre, no firmes nada sin que alguien revise la liquidación.', 'A cámara')],
    'Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos.',
    ['Estás despedido. Pasá por administración que te dan la liquidación.', '«El aguinaldo es para los que siguen.» No.',
     'Así le contesta alguien que sabe sus derechos.', 'Te echan en diciembre: lo que tenés que contestar.'],
    ['Si te echaron este mes, comentá DESPIDO o mandanos un mensaje y la revisamos.', 'Mandáselo a alguien al que echaron este mes.',
     'Comentá DESPIDO y te escribimos por privado.']),
  'la escena del jefe y el empleado que conoce sus derechos es el reel argentino más visto de despido en la búsqueda (@errantipestrin, 170 mil likes, del 14-11), con este mismo tema: liquidación, aguinaldo e indemnización.')

ganador('T02', ver('D', 'jefe', '«Para enero no te renovamos» · el que sabe sus derechos', [
    L('0:00', 'S', 'Para enero no te renovamos. Se terminó el contrato.', 'Arranque · hace de jefe'),
    L('0:03', 'K', 'Perfecto. Mandámelo por escrito.', 'hace de empleado'),
    L('0:05', 'S', 'Y no te corresponde nada, eh.'),
    L('0:07', 'K', 'La liquidación final me la pagás igual: los días, las vacaciones y el aguinaldo.', AV),
    L('0:12', 'S', 'Pero era un contrato a plazo.'),
    L('0:14', 'K', 'Me lo renovaron una y otra vez haciendo lo mismo. Eso hay que mirarlo.', AV),
    L('0:19', 'V', 'Si no te renuevan, no te vayas sin que alguien mire tu contrato.', 'A cámara')],
    'Si te avisaron que no te renuevan, comentá DESPIDO o mandanos un mensaje.',
    ['Para enero no te renovamos. Se terminó el contrato.', '«No te corresponde nada.» Así se contesta.',
     'Te avisan que no te renuevan: lo que tenés que decir.', 'Contrato a plazo no quiere decir que te vas con las manos vacías.'],
    ['Si te avisaron que no te renuevan, comentá DESPIDO o mandanos un mensaje.', 'Mandáselo a alguien con contrato que vence.',
     'Comentá DESPIDO y te escribimos por privado.']),
  'la escena del jefe y el empleado es lo que más rinde en despido (170 mil y 151 mil likes en las dos referencias).')

ganador('T03', ver('D', 'contra', 'Faltar al control médico no es causa automática de despido', [
    L('0:00', 'V', 'Faltar a un control médico no te deja despedido automáticamente.', 'Arranque · placa arriba: CONTROL MÉDICO'),
    L('0:04', 'V', 'Lo que te piden es avisar que estás enfermo el primer día.', AV),
    L('0:08', 'V', 'Y la empresa tiene derecho a mandarte un médico a controlar.', AV),
    L('0:12', 'V', 'Si no estabas o no fuiste, justificalo por escrito y pedí otra fecha.', AV),
    L('0:17', 'V', 'Una falta aislada no es lo mismo que faltar siempre.', AV),
    L('0:21', 'V', 'No dejes que te digan lo contrario sin preguntar.')],
    'Si te pasó, comentá DESPIDO o mandanos un mensaje.',
    ['Faltar a un control médico no te deja despedido automáticamente.', 'Lo que te dicen del control médico no es tan así.',
     'El control médico no es una trampa. Pero ojo con esto.', 'Te mandaron el médico y no estabas. No es el fin.'],
    ['Si te pasó, comentá DESPIDO o mandanos un mensaje.', 'Mandáselo a alguien que está de licencia.', 'Comentá DESPIDO y te escribimos por privado.']),
  'la frase que contradice lo que todos creen, sobre este mismo tema, sacó 1.461 comentarios en una cuenta argentina (@abogadosgbacaba).')

recomendar('T04', 'C', 'contestar un comentario es el formato más visto del relevamiento (@honorem.sac, 202 mil likes, respuesta corta con la burbuja del comentario).')

ganador('T05', ver('D', 'jefe', '«Volviste de la ART, pero ya no te necesitamos»', [
    L('0:00', 'S', 'Volviste de la ART, pero ya no te necesitamos.', 'Arranque · hace de jefe'),
    L('0:03', 'K', 'Perfecto. Mandámelo por escrito.', 'hace de empleado'),
    L('0:05', 'S', 'Igual estás de alta, podés buscar otra cosa.'),
    L('0:08', 'K', 'Que me hayan dado el alta no quiere decir que esté como antes.', AV),
    L('0:12', 'S', 'Te pasamos a otro puesto, con otro sueldo.'),
    L('0:14', 'K', 'Me podés dar otras tareas. El sueldo no me lo bajás.', AV),
    L('0:18', 'V', 'Si volviste de la ART y te pasa esto, guardá el alta y los mensajes.', 'A cámara')],
    'Si te pasó, comentá ART o mandanos un mensaje.',
    ['Volviste de la ART, pero ya no te necesitamos.', 'Así se contesta cuando volvés de la ART y te quieren echar.',
     '«Te pasamos a otro puesto, con otro sueldo.» No.', 'Volviste de la ART: lo que te pueden cambiar y lo que no.'],
    ['Si te pasó, comentá ART o mandanos un mensaje.', 'Mandáselo a un compañero que volvió de la ART.', 'Comentá ART y te escribimos por privado.']),
  'la escena del jefe y el empleado que conoce sus derechos (170 mil y 151 mil likes) le da al trabajador la frase exacta para contestar.')

recomendar('T06', 'A', 'contestar un comentario es el formato más visto del relevamiento (@honorem.sac, 202 mil likes).')

ganador('T09', ver('D', 'lista', 'Te chocaron: lo que hacés apenas pasa', [
    L('0:00', 'V', 'Te chocaron. Lo que hagas en los primeros minutos vale más que todo lo demás.', 'Arranque · fondo oscuro'),
    L('0:04', 'P', '1 · No muevas el auto hasta sacar fotos.'),
    L('0:08', 'P', '2 · Fotos de los dos autos, las patentes y el lugar.'),
    L('0:12', 'P', '3 · Nombre, teléfono y seguro del otro.'),
    L('0:16', 'P', '4 · Si alguien vio todo, su teléfono.'),
    L('0:20', 'P', '5 · Si te duele algo, a la guardia, aunque parezca poco.', AV),
    L('0:24', 'P', '6 · No firmes ni reconozcas nada en el momento.', AV)],
    'Si te pasó, comentá CHOQUE o mandanos un mensaje y te decimos por dónde seguir.',
    ['Te chocaron. Lo que hagas en los primeros minutos vale más que todo lo demás.', 'Seis cosas que tenés que hacer apenas te chocan.',
     'Guardalo: lo vas a necesitar el día que te choquen.', 'Después de un choque, en este orden.'],
    ['Si te pasó, comentá CHOQUE o mandanos un mensaje y te decimos por dónde seguir.', 'Guardalo para cuando te toque.',
     'Mandáselo a alguien que maneja todos los días.']),
  'la lista numerada de «qué hacer en los primeros minutos» sacó 47 mil likes (@everardoabogado); es lo que la gente guarda.')

ganador('T10', ver('D', 'frases', 'Lo que te dice el seguro', [
    L('0:00', 'P', '«Es lo que corresponde.»', 'Arranque · la frase en una caja'),
    L('0:02', 'V', 'Es lo que calcularon mirando el auto. Tu lesión va aparte.', AV),
    L('0:07', 'P', '«Firmá hoy y mañana cobrás.»'),
    L('0:09', 'V', 'Lo que firmás hoy después no se vuelve a abrir.', AV),
    L('0:13', 'P', '«Si vas a juicio, tarda años.»'),
    L('0:15', 'V', 'No siempre hace falta un juicio. Y el apuro es de ellos, no tuyo.', AV),
    L('0:20', 'V', '¿Qué logran con estas frases? Que firmes rápido.')],
    'Si te dijeron alguna, comentá CHOQUE o mandanos un mensaje antes de firmar.',
    ['«Es lo que corresponde.» Lo que te dice el seguro, y lo que no te dice.', 'Tres frases que te dice el seguro después de un choque.',
     '«Firmá hoy y mañana cobrás.» Esperá.', '¿Qué logra el seguro con estas frases?'],
    ['Si te dijeron alguna, comentá CHOQUE o mandanos un mensaje antes de firmar.', '¿Cuál te dijeron a vos? Comentá CHOQUE o escribinos.',
     'Mandáselo a alguien que acaba de chocar.']),
  '«lo que te dice el que te chocó», con las frases entre comillas, sacó 45 mil likes (@hablandode.derecho).')

ganador('T13', ver('D', 'animado2', 'Trabajar el feriado: no es un día normal', [
    L('0:00', 'V', '¿Te toca trabajar el feriado? Ojo: no es un día normal.', 'Arranque · muñeco animado en la oficina'),
    L('0:04', 'V', 'Si tu jefe te pide ir, no te lo puede pagar como un día cualquiera.', AV + ' · en placa: NO ES UN DÍA NORMAL'),
    L('0:09', 'V', 'Se paga distinto, y tiene que figurar en tu recibo.', AV),
    L('0:14', 'V', 'Es un derecho que no se negocia.', AV),
    L('0:17', 'V', 'Si no aparece en tu recibo, se puede reclamar.', AV),
    L('0:21', 'V', 'Trabajar el feriado no es un favor.')],
    'Si trabajaste el feriado y no te lo pagaron bien, comentá CONSULTA o mandanos un mensaje.',
    ['¿Te toca trabajar el feriado? Ojo: no es un día normal.', 'Trabajar el feriado no es un favor.',
     'Si trabajás el feriado, mirá tu recibo.', 'El feriado no se paga como un día cualquiera.'],
    ['Si trabajaste el feriado y no te lo pagaron bien, comentá CONSULTA o mandanos un mensaje.', 'Mandáselo a alguien que trabaja el feriado.',
     'Guardalo para el próximo feriado.']),
  'el animado de @abogadify.mx sobre trabajar el feriado sacó 51 mil likes hace tres días (sin sus cifras).')

recomendar('T07', 'A', 'la pregunta en placa es la mecánica del reel que más rindió en el rubro este mes (@derechosart, 128 mil vistas, 13 veces su normal).')
recomendar('T08', 'A', 'el animado de casos con veredicto (@futuroseguro.ok) es el mismo lenguaje del animado de @abogadify.mx (51 mil likes).')
recomendar('T11', 'A', 'dos personas en cámara: las colaboraciones son lo que más rinde en la cuenta, y la referencia es exacta del tema.')
recomendar('T12', 'A', 'el reloj de 60 segundos (@wolfofwallst, 14 mil likes; @abogadify.mx lo usa en «Tienes 60 segundos»).')

# hechos: los cuatro publicados
def hecho(r, k, tipo, titulo, ej, ejde, meta, pal):
    lin, _ = de_octubre(k)
    return {'r': r, 'tipo': tipo, 'titulo': titulo, 'meta': meta, 'ej': ej, 'ejde': ejde, 'nota': '', 'lineas': lin,
            'cierre': 'Comentá ' + pal + ' o mandanos un mensaje.', 'hooks': [], 'cierres': [], 'hookIdx': 0, 'versiones': []}

H = [
  hecho('B-G3', '3B', 'Pregunta y respuesta · Diego · DESPIDO', 'Despidos', 'DeuyEQRp-cp', 'El reel publicado', 'Publicado el 20-10 · 2.772 vistas · 6 seguidores nuevos · el mejor de la cuenta', 'DESPIDO'),
  hecho('D-08', '2A', 'Jamás · Diego · DESPIDO', 'Jamás te vayas de un trabajo sin cobrar esto', 'De-KjTUpS4c', 'El reel publicado', 'Publicado el 26-10 · 1.229 vistas · 4 compartidos', 'DESPIDO'),
  hecho('B-G4', '3A', 'Pregunta y respuesta · Mónica · CONSULTA', '¿Firmar o no firmar?', 'DfQK3ctBpza', 'El reel publicado', 'Publicado el 02-11 · 650 vistas · 1 seguidor nuevo', 'CONSULTA'),
  hecho('R-17', '2B', 'Sí, podés · Roberto · ART', 'No hace falta un accidente', 'Dfp3W1nBWJN', 'El reel publicado', 'Publicado el 12-11 · 530 vistas a los 4 días', 'ART'),
]


# hechos de noviembre-diciembre (vistos en el perfil el 11-12)
def publicado(r, meta, ej):
    t = dict(POR_TEMA[r]); t['meta'] = meta; t['ej'] = ej; t['ejde'] = 'El reel publicado'; t['versiones'] = []
    t['recomendacion'] = ''
    return t
H += [
  {'r': 'F-25', 'tipo': 'A cámara · Diego · CONSULTA', 'titulo': '¿Facturás todos los meses a la misma empresa?', 'meta': 'Publicado el 25-11 · 1.100 vistas al 11-12',
   'ej': 'DgLcarfJSOa', 'ejde': 'El reel publicado', 'nota': '', 'hooks': [], 'cierres': [], 'hookIdx': 0, 'versiones': [],
   'lineas': [L('0:00', 'V', '¿Facturás todos los meses a la misma empresa? Puede ser una relación laboral encubierta.', 'Arranque'),
              L('0:05', 'V', 'Te piden la factura como monotributista, pero trabajás como empleado.'),
              L('0:10', 'V', 'Fijate si tenés horario, si te dan las tareas y si facturás siempre a la misma.')],
   'cierre': 'Comentá CONSULTA o mandanos un mensaje.'},
  publicado('T09', 'Publicado el 03-12 · 444 vistas al 11-12 · en colaboración', 'DggCMW4Jfyg'),
  publicado('T01', 'Publicado el 10-12 · 741 vistas al 11-12 · en colaboración', 'Dgx_RnkxxGy'),
]

# ── Enero 2027 (22-12): seis videos nuevos con formatos de otras cuentas, más R-23. R-21, R-22 y R-24 quedaron afuera (no gustaron) ──
import guiones_enero as EN
F.update(EN.FORMATOS)
# Animados de muestra (22-12): salen de vault-obsidian-git/clientes/sergio-rosa/animados-2026-12, achicados a 720 px en muestras/
# Van en su propia fila, «Videos animados», con su guion. La letra de cada versión no cambia aunque la animada salga de la lista.
MUESTRAS = {
  'R-27': {'v': 'B', 'archivo': 'r27', 'dur': 'Dura 32 s'},
  'R-29': {'v': 'A', 'archivo': 'r29', 'dur': 'Dura 35 s'},
  'R-33': {'v': 'A', 'archivo': 'r33', 'dur': 'Dura 40 s'},
}
NM = 'Es una prueba para ver el estilo. La voz es provisoria y falta que Sergio valide el texto.'
ANIMADOS, ORDEN = [], []
for r, tit, per, pal, rec, porque, vs in EN.TEMAS:
    M = MUESTRAS.get(r)
    hechas = [ver(v, f, t, lin, cie, hk, ci, 'Duración ' + dur) for v, f, t, lin, cie, hk, ci, dur in vs]
    grabar = [x for x in hechas if not (M and x['v'] == M['v'])]
    if grabar:
        T.append(tema(r, tit, per, pal, rec, porque, grabar)); POR_TEMA[r] = T[-1]; ORDEN.append(r)
    if M:
        a = next(x for x in hechas if x['v'] == M['v'])
        a['meta'] = M['dur']
        it = tema(r + ('-' + M['v'] if grabar else ''), a['titulo'], per, pal, '', '', [a])
        it['recomendacion'] = ''
        it['muestra'] = {'archivo': M['archivo'], 'titulo': a['titulo'], 'nota': NM}
        ANIMADOS.append(it)
ORDEN.append('R-23')  # ya estaba y se queda
PORQUE = {**EN.PORQUE, 'R-23': 'El penalista comenta la noticia del momento.'}

D = {
  'titulo': 'Guiones para grabar y videos animados.',
  'intro': [
    'Actualizado el 23-12. Arriba están los guiones para grabar, con formatos que ya funcionaron en otras cuentas de abogados. Los tres videos animados van aparte, en su propia fila: no hace falta grabar a nadie.',
    'En los guiones con varias versiones, tocá las letras para cambiar de formato: el guion cambia entero, no solo la forma de filmarlo. A la derecha está el video de referencia, con sus números.',
    'Con «Copiar guion» te llevás el texto de la versión que estás viendo, con tus cambios, listo para pegar en WhatsApp o en el teleprompter.',
    'Son opciones para elegir: el orden es una sugerencia y se publica uno por semana.',
    'Todos los textos se pueden cambiar: tocá cualquier frase y escribí encima. Se guarda solo. Abajo de cada guion hay otros arranques y cierres para elegir.',
    'Lo marcado «A validar» lo tiene que confirmar Sergio antes de publicar. Ninguno lleva montos, plazos ni artículos de ley.',
  ],
  'reglas': [
    'Un reel por semana.',
    'Todos cierran pidiendo un comentario con la palabra (CHOQUE, ART, DESPIDO o CONSULTA) o un mensaje.',
    'Cuando un reel se graba, tocá «Marcar hecho» y pasa a la fila «Hechos».',
  ],
  'refs': [],
  'tanda': {'titulo': 'Para grabar ahora', 'resumen': 'El orden sugerido, con su referencia al lado',
            'items': [POR_TEMA[r] for r in ORDEN] + H, 'variaciones': []},
  'jornada': {'orden': ORDEN, 'porque': PORQUE},
  'hechos': [h['r'] for h in H],
  'animados': {'titulo': 'Videos animados', 'resumen': 'Ya hechos, para ver el estilo. Cada uno con su guion', 'items': ANIMADOS},
}
src = ('/* Guiones de enero 2027 · Sergio Rosa y Asociados. Lo genera armar-tablero.py: no editar a mano.\n'
       '   Fuente: vault-obsidian-git/clientes/sergio-rosa/REELS-2027-01.md. */\nwindow.GUIONES = ' + json.dumps(D, ensure_ascii=False, indent=1) + ';\n')
open('guiones.js', 'w', encoding='utf8').write(src)
print('ok', len(T), 'temas,', sum(1 + len(t['versiones']) for t in T), 'versiones,', len(H), 'hechos')
