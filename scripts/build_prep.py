"""Generate study cards, coverage inventory, diagnostic and printable resources."""
from pathlib import Path
from collections import Counter
import json,re,html
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
ROOT=Path(__file__).resolve().parents[1]; DOCS=ROOT/'docs'; OUT=DOCS/'recursos'/'preparacion'
OUT.mkdir(parents=True,exist_ok=True)
DATA=DOCS/'repaso'; TOPICS=json.loads((DOCS/'herramientas/temas.json').read_text())
CARDS=json.loads((DATA/'tarjetas.json').read_text())
TAI=json.loads((DOCS/'tai-2026/practica/data/bank.json').read_text())
CAS=json.loads((DOCS/'castellon-2026/entrenament/data/bank.json').read_text())
CAS_AUDIT=json.loads((ROOT/'recursos-src/cotejo-castellon.json').read_text())
CAS_MAP={x['number']:x for x in CAS_AUDIT['topics']}
assert set(CAS_MAP)==set(range(1,19))
N=colors.HexColor('#19364a'); T=colors.HexColor('#166d64'); G=colors.HexColor('#5b6872'); L=colors.HexColor('#c2cdd2')
W,H=A4
def label(t):return f"TAI B{t['block']}.T{t['number']}" if t['exam']=='tai' else f"Castellón T{t['number']}"
def para(c,txt,x,y,w,size=11,bold=False,col=N,lead=None):
 p=Paragraph(html.escape(txt),ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=lead or size*1.35,textColor=col))
 _,h=p.wrap(w,H)
 if y-h<42:raise ValueError(f'Overflow: {txt[:80]}')
 p.drawOn(c,x,y-h);return y-h
def header(c,title,sub,pg):
 c.setFillColor(T);c.setFont('Helvetica-Bold',10);c.drawString(42,H-38,'OPOSICIONES DE INFORMÁTICA 2026')
 c.setStrokeColor(T);c.line(42,H-46,W-42,H-46)
 y=para(c,title,42,H-61,W-84,22,True)
 y=para(c,sub,42,y-8,W-84,10,col=G)
 c.setStrokeColor(L);c.line(42,43,W-42,43);c.setFillColor(G);c.setFont('Helvetica',9);c.drawString(42,29,'Material de estudio independiente');c.drawRightString(W-42,29,str(pg));return y-20
def getsource(t):
 return DOCS/(t['path'].rstrip('/')+'.md')
def normalized():
 all=[]
 for q in TAI['reviewed']+TAI['bank']:
  all.append({'id':'tai:'+q['id'],'topic':f"tai-{q['bloque']}-{q['tema']}",'q':q['enunciado'],'options':q['opciones'],'correct':'ABCD'.find(q['correcta']),'explanation':q['explicacion'],'reviewed':q in TAI['reviewed']})
 for q in CAS['bank']:
  all.append({'id':'cas:'+q['id'],'topic':f"cas-{q['topic']}",'q':q['q'],'options':q['options'],'correct':q['correct'],'explanation':q['a'],'reviewed':False})
 return all
bank=normalized()
valid=[];issues=[]
for q in bank:
 if not q['q'].strip() or not (0<=q['correct']<len(q['options'])) or len(q['options'])!=4 or len({o.strip() for o in q['options']})!=4 or not q['explanation'].strip():
  issues.append(q['id'])
 else:valid.append(q)
ids=Counter(q['id'] for q in bank)
dup=[x for x,v in ids.items() if v>1]
assert not dup,dup
entries={}
for line in (ROOT/'recursos-src/fichas-rapidas.tsv').read_text().splitlines():
 tid,bullets,compare,memory,relations=line.split('\t');entries[tid]={'facts':bullets.split(';'),'compare':compare,'mnemonic':memory,'map':relations.split('|')}
assert len(entries)==52 and set(entries)=={t['id'] for t in TOPICS}
diagnostic=[];inventory=[];practice=[]
for t in TOPICS:
 tid=t['id'];d=entries[tid];src=getsource(t).read_text();program=re.search(r'\*\*(?:Programa|Epígrafes oficiales):\*\*\s*(.+)',src)
 headings=re.findall(r'^## (.+)$',src,re.M);words=len(re.findall(r'\b[\wáéíóúñ]+\b',src))
 qs=[q for q in valid if q['topic']==tid]
 # Retain up to 5 candidate diagnostic questions per topic, selected from reviewed or direct items.
 candidate=[q for q in qs if q['reviewed']] or [q for q in qs if re.match(r'¿',q['q'])] or qs
 diagnostic.extend(candidate[:5])
 available=[c for c in CARDS if c['topic']==tid]
 if t['exam']=='cas':
  opens=[{'q':q['q'],'a':q['a']} for q in CAS['open'] if q['topic']==t['number']][:3]
 else:
  opens=[{'q':c['front'],'a':c['back']} for c in available[:3]]
 # A meaningful cloze from curated facts, not guessed answers from arbitrary text.
 blank=None
 for term in sorted(d['map'],key=len,reverse=True):
  for fact in d['facts']:
   m=re.search(r'(?<!\w)'+re.escape(term)+r'(?!\w)',fact,re.I)
   if m:
    blank={'q':fact[:m.start()]+'______'+fact[m.end():],'a':m.group()};break
  if blank:break
 if not blank:
  fixed={
    'tai-1-7':('El ______ determina los fines y medios del tratamiento.','responsable'),
    'tai-2-3':('Una pila sigue el orden ______: último en entrar, primero en salir.','LIFO'),
    'tai-4-2':('El ______ mide el tiempo objetivo de recuperación de un servicio.','RTO'),
    'tai-4-7':('El protocolo ______ ofrece transporte fiable y ordenado de un flujo de bytes.','TCP'),
    'cas-14':('La prueba ______ comprueba de forma aislada una unidad de software.','unitaria')
  }
  q,a=fixed[tid];blank={'q':q,'a':a}
 practice.append({'topic':tid,'open':opens,'blank':blank})
 inventory.append({'topic':tid,'program':program.group(1) if program else 'Consultar la convocatoria y el encabezado del tema.','headings':headings,'words':words,'questions':len(qs),'sources':len(set(re.findall(r'https?://[^\s)>]+',src))), 'status':'Correspondencia temática; revisar exactitud y profundidad' if t['exam']=='tai' else 'Anexo I cotejado con las bases aportadas; contenido temático presente, exactitud de detalle pendiente de revisión independiente'})
# The mapping is a manual review of the user-provided signed bases (Spanish column).
# Recheck that the numbered sections cited in the review still exist after source changes.
for inv in inventory:
 if inv['topic'].startswith('cas-'):
  item=CAS_MAP[int(inv['topic'].split('-')[1])]
  available={int(m.group(1)) for h in inv['headings'] if (m:=re.match(r'^(\d+)\.',h))}
  assert set(item['sections']) <= available,(inv['topic'],item['sections'],available)
  inv['official_reference']={'pages':item['pages'],'scope':item['scope'],'sections':item['sections'],'signed':CAS_AUDIT['source']['signed']}
(DATA/'preparacion.json').write_text(json.dumps({'summaries':entries,'diagnostic':diagnostic,'practice':practice,'inventory':inventory,'audit':{'total':len(bank),'valid':len(valid),'issues':issues,'duplicates':dup}},ensure_ascii=False,separators=(',',':')))
# Paginated A4 quick reference.
file=OUT/'Resumenes_52_Temas.pdf';c=canvas.Canvas(str(file),pagesize=A4,pageCompression=1,invariant=1)
c.setTitle('52 fichas de repaso rápido')
header(c,'52 fichas de repaso rápido','TAI y Ayuntamiento de Castellón · una página por tema',1)
para(c,'Utiliza estas fichas al finalizar cada tema. No sustituyen el manual completo ni la legislación consolidada. Incluyen conceptos, una confusión frecuente, una técnica de recuerdo y un pequeño mapa de relaciones.',42,H-180,W-84,13)
c.showPage()
for i,chunk in enumerate([TOPICS[:26],TOPICS[26:]],2):
 y=header(c,'Índice', 'Pulsa un tema para acceder a su ficha.',i)
 for t in chunk:
  pg=TOPICS.index(t)+4; y0=y
  y=para(c,label(t)+' · '+t['title'],42,y,W-120,9.7)-5
  c.setFillColor(N);c.setFont('Helvetica-Bold',10);c.drawRightString(W-42,y0-10,str(pg));c.linkRect('',t['id'],(42,y+2,W-42,y0),relative=0,thickness=0)
 c.showPage()
for i,t in enumerate(TOPICS,4):
 d=entries[t['id']];c.bookmarkPage(t['id']);c.addOutlineEntry(label(t)+' · '+t['title'],t['id'])
 y=header(c,t['title'],label(t)+' · Ficha de recuperación activa',i)
 y=para(c,'Conceptos esenciales',42,y,W-84,14,True,col=T)-10
 for f in d['facts']:y=para(c,'• '+f.strip(),47,y,W-94,12)-8
 y-=6;y=para(c,'No confundas',42,y,W-84,14,True,col=T)-6;y=para(c,d['compare'],42,y,W-84,12)-15
 y=para(c,'Regla de recuerdo',42,y,W-84,14,True,col=T)-6;y=para(c,d['mnemonic'],42,y,W-84,12)-18
 y=para(c,'Mapa de relaciones',42,y,W-84,14,True,col=T)-6
 # Four aligned nodes; relation is associative, not a directional causal claim.
 boxw=(W-84-30)/4;bh=45
 for j,term in enumerate(d['map']):
  x=42+j*(boxw+10);c.setStrokeColor(L);c.roundRect(x,y-bh,boxw,bh,4)
  para(c,term,x+6,y-9,boxw-12,9.5,True)
  if j<3:c.line(x+boxw,y-bh/2,x+boxw+10,y-bh/2)
 y-=bh+18
 y=para(c,'Recupera sin mirar',42,y,W-84,14,True,col=T)-5
 for q in practice[i-4]['open'][:2]:y=para(c,'• '+q['q'],42,y,W-84,11)-5
 c.showPage()
c.save()
# Practical, low-ink workbook: 12 reusable blank templates.
c=canvas.Canvas(str(OUT/'Cuaderno_Opositor.pdf'),pagesize=A4,pageCompression=1,invariant=1);c.setTitle('Cuaderno del opositor')
def lines(y,n=8,step=25):
 for j in range(n):
  c.setStrokeColor(L);c.line(42,y-j*step,W-42,y-j*step)
def table(y,cols,rows,heights=32):
 total=W-84; widths=[total/len(cols)]*len(cols);x=42
 c.setStrokeColor(L)
 for j,name in enumerate(cols):
  para(c,name,x+5,y-7,widths[j]-10,9,True);x+=widths[j]
 for j in range(rows+2):c.line(42,y-j*heights,W-42,y-j*heights)
 for j in range(len(cols)+1):c.line(42+j*widths[0],y,42+j*widths[0],y-(rows+1)*heights)
 return y-(rows+1)*heights
templates=[
 ('Calendario mensual','Mes: __________________   Año: __________','calendar'),
 ('Plan semanal','Semana del: __________ al __________ · Horas disponibles: ______','week'),
 ('Registro de estudio','Anota minutos reales, objetivo y qué debes repasar.','log'),
 ('Seguimiento de temas','Marca el estado tras demostrar que recuerdas y aplicas el contenido.','topics'),
 ('Cuaderno de errores','Un error explicado es una oportunidad de repaso.','errors'),
 ('Notas Cornell','Tema: ________________________   Fecha: __________','cornell'),
 ('Hoja de respuestas de práctica','Simulacro: ________________________  Fecha: __________','answers'),
 ('Mapa mental','Tema central: ________________________________________','map'),
 ('Hoja de referencia rápida','Conceptos, comandos, puertos y excepciones.','reference'),
 ('Plan de 30, 15 y 7 días','Fecha de examen: __________ · Prioridades realistas','final'),
 ('Caso práctico','Planteamiento, hipótesis, procedimiento, comprobación y conclusión.','case'),
 ('Balance semanal','Qué ha funcionado, qué no y cómo ajustar la próxima semana.','balance')]
for i,(title,sub,kind) in enumerate(templates,1):
 y=header(c,title,sub,i)
 if kind=='calendar':table(y,['L','M','X','J','V','S','D'],6,83)
 elif kind=='week':table(y,['Día','Tema','Objetivo','Minutos'],7,65)
 elif kind=='log':table(y,['Fecha','Tema','Actividad','Minutos','Repaso'],13,36)
 elif kind=='topics':table(y,['Tema','Estado','Último repaso','Próximo'],14,34)
 elif kind=='errors':table(y,['Pregunta','Mi error','Corrección / regla','Repaso'],8,63)
 elif kind=='reference':table(y,['Concepto','Definición','Ejemplo / confusión'],11,44)
 elif kind=='cornell':
  c.setStrokeColor(L);c.rect(42,y-430,W-84,430);c.line(197,y,197,y-430);para(c,'Preguntas / claves',50,y-10,140,11,True);para(c,'Notas',207,y-10,W-249,11,True);para(c,'Resumen sin mirar',42,y-453,W-84,11,True);lines(y-485,4,20)
 elif kind=='answers':
  for n in range(80):
   col,row=divmod(n,20);x=42+col*128;yy=y-row*24;c.setFillColor(N);c.setFont('Helvetica',9);c.drawString(x,yy,str(n+1).zfill(2))
   for j,ch in enumerate('ABCD'):
    xx=x+25+j*22;c.setStrokeColor(G);c.circle(xx,yy+3,7);c.drawCentredString(xx,yy,ch)
  para(c,'Aciertos: ____   Errores: ____   Blancas: ____',42,y-510,W-84,12,True)
 elif kind=='map':
  cy=y-240;cx=W/2;c.setStrokeColor(L);c.roundRect(cx-75,cy-25,150,50,6)
  for xx,yy in [(42,y-70),(W-192,y-70),(42,y-390),(W-192,y-390)]:c.line(cx,cy,xx+75,yy-25);c.roundRect(xx,yy-50,150,50,6)
 elif kind in ('final','case','balance'):
  labels={'final':['Últimos 30 días','Últimos 15 días','Últimos 7 días','Qué dejar de hacer'], 'case':['Datos relevantes','Hipótesis','Procedimiento','Comprobación y conclusión'],'balance':['Logros','Dificultades','Errores que he corregido','Ajuste de próxima semana']}[kind]
  for txt in labels:y=para(c,txt,42,y,W-84,12,True)-20;lines(y,4,24);y-=118
 c.showPage()
c.save()
print(f'Preparación: {len(entries)} fichas, {len(practice)} bloques de práctica, {len(valid)}/{len(bank)} tests estructuralmente válidos; {len(issues)} incidencias.')
lines=[
 '# Control de calidad y cobertura', '',
 '## Estado de revisión', '',
 '**29/12/2026.** El índice de los 34 temas de TAI se ha contrastado con el [anexo V, apartado 3, del BOE-A-2026-24839](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839). Coincidencia de los cuatro bloques y del orden temático; el inventario no certifica que cada detalle técnico o artículo legal sea correcto.',
 '',
 'Los 18 temas de Castellón se han cotejado con el documento de bases firmado el 05/11/2026, aportado por el usuario (15 páginas). El anexo I, columna castellana de las páginas 13–15, coincide con el orden y alcance de los 18 capítulos existentes. Se han identificado los apartados que desarrollan cada epígrafe. La base novena (pp. 8–9) confirma un ejercicio escrito teórico-práctico de 90 minutos, de 0 a 10 puntos, mínimo de 5, sin distribución de preguntas ni penalización test especificadas. La firma electrónica no se ha verificado en línea; la fuente puede contrastarse en la [sede electrónica](https://sede.castello.es/).',
 '',
 f'**Validación automática del banco:** {len(valid)} de {len(bank)} preguntas con cuatro opciones distintas (la diferencia entre mayúsculas y minúsculas puede ser intencionada), índice de respuesta válido y explicación no vacía. {len(dup)} identificadores repetidos; {len(issues)} incidencias estructurales. La comprobación no valida semánticamente cada respuesta.', '',
 'Las preguntas con incidencias estructurales se omiten del diagnóstico. Incidencias: '+(', '.join(issues) if issues else 'ninguna detectada por estas reglas')+'.',
 '',
 '## Matriz de correspondencia', '',
 'El número de palabras es orientativo: incluye tablas, ejemplos y bibliografía en Markdown. No equivale a profundidad o calidad. El número de preguntas corresponde al banco de práctica que supera las comprobaciones estructurales. Pulsa en cada tema para consultar el desarrollo.', ''
]
for exam,title in [('tai','TAI: ingreso libre'),('cas','Ayuntamiento de Castellón')]:
 lines += ['### '+title,'','| Tema y epígrafes registrados | Palabras | Apartados | Tests | Enlaces |','|---|---:|---:|---:|---:|']
 for t,x in zip(TOPICS,inventory):
  if t['exam']!=exam:continue
  # The registered programme is already in the repository; shorten display by linking source.
  path=t['path'].rstrip('/')+'.md'
  lines.append(f"| [{label(t)}: {t['title'].replace('|','/')} ]({path}) — {x['program'].replace('|','/')} | {x['words']} | {len(x['headings'])} | {x['questions']} | {x['sources']} |")
 lines += ['']
# Mapa específico de evidencia, con referencia al PDF original y epígrafes del manual.
lines += ['## Cotejo de las bases de Castellón','',
          'Para cada tema se indica la página de las bases y los apartados numerados del capítulo que contienen el núcleo exigido. Las ampliaciones técnicas siguen siendo recursos complementarios; esta revisión comprueba presencia y correspondencia temática, no la exactitud de cada frase.',
          '', '| Tema | Página de las bases | Alcance del anexo I (síntesis) | Apartados del manual |', '|---|---:|---|---|']
for t in TOPICS:
 if t['exam']!='cas':continue
 item=CAS_MAP[t['number']]; path=t['path'].rstrip('/')+'.md'
 nums=', '.join(str(n) for n in item['sections'])
 lines.append(f"| [{t['number']}. {t['title']}]({path}) | {item['pages']} | {item['scope']} | {nums} |")
lines += ['','**Fuente:** documento de bases firmado el 05/11/2026, aportado por el usuario, 15 páginas. SHA-256: `'+CAS_AUDIT['source']['sha256']+'`. El fichero original no se republica; la [sede municipal](https://sede.castello.es/) es la referencia para anuncios y modificaciones.','',
          'Nota: el tema 8 de las bases dice «Tipos de datos variables»; el manual desarrolla tipos de datos y variables, conforme al contenido de programación. Los seis bloques son una agrupación didáctica, no bloques oficiales.','']
lines += ['## Prioridades de comprobación manual','','- TAI I.4–I.8: reformas de empleo público, igualdad, identidad, protección de datos, IA, ENS/ENI y procedimiento; comprobar textos consolidados.',
 '- TAI II.2 y II.6: equipamiento de videoconferencia, IA, riesgos y BI; contrastar terminología y ejemplos.',
 '- TAI III.5, III.8–III.9: versiones tecnológicas, accesibilidad, pruebas e integración continua.',
 '- TAI IV.2–IV.3 y IV.5: restauración, virtualización, responsabilidades cloud, controles criptográficos y casos de soporte.',
 '- Castellón: mantener el cotejo de las bases del 05/11/2026 y verificar posibles anuncios posteriores, la exactitud de las referencias normativas y las respuestas del banco.',
 '',
 '## Historial y avisos normativos','','- 29/12/2026: inventario de 52 capítulos, cotejo del índice TAI y de los 18 temas de Castellón con los documentos de bases, y validación estructural de preguntas. Revisión de Castellón: explicación individual de los 467 tests, respuestas modelo ampliadas para las 36 preguntas principales de desarrollo, corrección de vocabulario, soluciones de código completas y rúbricas de los 40 apartados de simulacro. Se han añadido controles reproducibles de regresión; la revisión no constituye certificación de ausencia de erratas ni de toda la normativa vigente. La revisión semántica exhaustiva de TAI sigue siendo independiente.',
 '- Consulta el [historial de cambios del repositorio](https://github.com/jossanmar9/opos/commits/main/) y los [avisos de BOE consolidado](https://www.boe.es/buscar/act.php). Para recibir notificaciones oficiales configura [Mi BOE](https://www.boe.es/mi_boe/). El portal no vigila automáticamente todas las reformas ni garantiza actualización en tiempo real.',
 '',
 '## Comunicar un error','','Utiliza la plantilla para indicar convocatoria, tema, página o identificador, texto incorrecto, propuesta de corrección y fuente. Revisa los datos antes de enviar la incidencia en GitHub. No introduzcas datos personales.',
 '',
 '<div id="quality-form"><label>Localización del error <input id="qa-location" placeholder="TAI B2 T1, página o ID"></label><p><label>Explicación y fuente<textarea id="qa-description" rows="4" placeholder="Qué está mal, corrección propuesta y referencia oficial"></textarea></label></p><button id="qa-open" type="button">Preparar incidencia en GitHub</button></div>',
 '',
 '[Fuentes TAI](tai-2026/fuentes.md) · [Bibliografía Castellón](castellon-2026/bibliografia.md) · [Recursos externos](biblioteca-recursos.md)','']
(DOCS/'control-calidad.md').write_text('\n'.join(lines),encoding='utf-8')

# Printable radial mind maps in both requested formats. Relationships are associative.
from reportlab.lib.pagesizes import A3, landscape
def mind_maps(fmt,size):
 w,h=landscape(size)
 c=canvas.Canvas(str(OUT/f'Mapas_Mentales_{fmt}.pdf'),pagesize=(w,h),pageCompression=1,invariant=1)
 c.setTitle(f'Mapas mentales - {fmt}')
 k=w/842
 def node(txt,x,y,bw,bh,fill=False):
  c.setFillColor(colors.white);c.setStrokeColor(T if fill else L);c.setLineWidth(1.2*k)
  c.roundRect(x-bw/2,y-bh/2,bw,bh,8*k,fill=1)
  p=Paragraph(html.escape(txt),ParagraphStyle('n',fontName='Helvetica-Bold' if fill else 'Helvetica',fontSize=(15 if fill else 13)*k,leading=18*k,textColor=N,alignment=1))
  _,ph=p.wrap(bw-16*k,bh-12*k);assert ph<bh-8*k,txt
  p.drawOn(c,x-bw/2+8*k,y-ph/2)
 for i,t in enumerate(TOPICS,1):
  d=entries[t['id']];cx=w/2;cy=h*.56;bw=195*k;bh=65*k
  c.bookmarkPage(t['id']);c.addOutlineEntry(label(t)+' · '+t['title'],t['id'])
  c.setFillColor(T);c.setFont('Helvetica-Bold',11*k);c.drawString(40*k,h-35*k,'MAPA MENTAL · '+label(t))
  c.setStrokeColor(T);c.line(40*k,h-43*k,w-40*k,h-43*k)
  positions=[(w*.22,h*.77),(w*.78,h*.77),(w*.22,h*.35),(w*.78,h*.35)]
  for x,y in positions:c.setStrokeColor(T);c.setLineWidth(1*k);c.line(cx,cy,x,y)
  node(t['title'],cx,cy,230*k,86*k,True)
  for term,(x,y) in zip(d['map'],positions):node(term,x,y,bw,bh)
  c.setFillColor(N);c.setFont('Helvetica-Bold',12*k);c.drawString(40*k,h*.19,'Regla de recuerdo')
  p=Paragraph(html.escape(d['mnemonic']),ParagraphStyle('m',fontName='Helvetica',fontSize=12*k,leading=15*k,textColor=N))
  _,ph=p.wrap(w-80*k,80*k);p.drawOn(c,40*k,h*.16-ph)
  c.setStrokeColor(L);c.line(40*k,38*k,w-40*k,38*k);c.setFont('Helvetica',9*k);c.setFillColor(G);c.drawString(40*k,24*k,'Relaciones asociativas para repasar; no implican una secuencia causal.');c.drawRightString(w-40*k,24*k,str(i)+' / 52')
  c.showPage()
 c.save()
mind_maps('A4',A4)
mind_maps('A3',A3)
