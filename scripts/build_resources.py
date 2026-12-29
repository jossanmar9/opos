"""Generate complementary study PDFs from original notes and the existing banks."""
from pathlib import Path
import sys,json,ipaddress,sqlite3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import PageBreak,Spacer,Table,TableStyle,KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tai-2026/scripts'))
from build_pdf import StudyDoc,body,para,MARGIN,NAVY,GRAY,STYLE,WIDTH
from build_study_guide import furniture
OUT=ROOT/'docs/recursos';OUT.mkdir(exist_ok=True)
DATA=ROOT/'docs/repaso'
topics={t['id']:t for t in json.loads((ROOT/'docs/herramientas/temas.json').read_text())}
cards=json.loads((DATA/'tarjetas.json').read_text())
def label(t):return ('TAI B'+str(t['block'])+'.' if t['exam']=='tai' else 'Castellón T')+str(t['number'])+' · '+t['title']
def pdf(name,title,content,subtitle):
    toc=TableOfContents();toc.dotsMinLevel=0
    toc.levelStyles=[ParagraphStyle('TOC0',fontName='Study-Bold',fontSize=11,leading=16,textColor=NAVY),ParagraphStyle('TOC1',fontName='Study',fontSize=9.6,leading=13,textColor=GRAY,leftIndent=15,rightIndent=15)]
    story=[Spacer(1,35),para('RECURSOS DE ESTUDIO · 2026','cover_label'),para(title,'cover_title'),para('TAI y Ayuntamiento de Castellón','cover_sub'),para(subtitle,'cover_small'),para('Material complementario independiente. Los temarios y las bases oficiales son la referencia.','cover_small'),PageBreak(),para('Índice','cover_title'),toc,PageBreak(),*content]
    doc=StudyDoc(str(OUT/(name+'.pdf')),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=49,title=title,author='Oposiciones de Informática')
    doc.multiBuild(story,onFirstPage=furniture,onLaterPages=furniture)
    print(name)
def source(name):return (ROOT/'recursos-src'/name).read_text()
def make():
    pdf('Comandos_Linux_Windows','Comandos Linux y Windows',body(source('comandos.md')),'Tablas comparativas, diagnóstico y cuatro prácticas.')
    net=source('redes.md')
    for i in range(1,25):
        a=ipaddress.ip_interface(f'192.168.{i}.{(i*37)%256}/{24+(i%7)}');n=a.network;hosts=list(n.hosts())
        net+=f'\n### Ejercicio {i}\nCalcula red, broadcast, máscara y rango útil para {a}.\n\nSolución: red {n.network_address}, broadcast {n.broadcast_address}, máscara {n.netmask}, hosts {hosts[0]} a {hosts[-1]} ({len(hosts)}).\n'
    pdf('Redes_Subnetting','Redes y subnetting',body(net),'Capas, puertos, cálculo y 24 ejercicios resueltos.')
    sql=source('sql.md');con=sqlite3.connect(':memory:');con.executescript(sql.split('```sql\n')[1].split('```')[0])
    queries=[
      'SELECT * FROM ticket ORDER BY id','SELECT id,dias FROM ticket WHERE dias>=4 ORDER BY id','SELECT DISTINCT estado FROM ticket ORDER BY estado','SELECT COUNT(*) FROM ticket','SELECT COUNT(unidad_id) FROM ticket','SELECT id FROM ticket WHERE unidad_id IS NULL','SELECT id FROM ticket WHERE estado=\'Abierto\' AND dias>2 ORDER BY id','SELECT unidad_id,COUNT(*) FROM ticket GROUP BY unidad_id ORDER BY unidad_id','SELECT unidad_id,COUNT(*) FROM ticket GROUP BY unidad_id HAVING COUNT(*)>1 ORDER BY unidad_id','SELECT t.id,u.nombre FROM ticket t INNER JOIN unidad u ON t.unidad_id=u.id ORDER BY t.id','SELECT u.nombre,COUNT(t.id) FROM unidad u LEFT JOIN ticket t ON u.id=t.unidad_id GROUP BY u.id ORDER BY u.id','SELECT AVG(dias),MAX(dias) FROM ticket','SELECT SUM(dias) FROM ticket WHERE dias>100','SELECT id FROM ticket WHERE dias BETWEEN 2 AND 6 ORDER BY id','SELECT id FROM ticket WHERE dias>(SELECT AVG(dias) FROM ticket) ORDER BY id','SELECT u.nombre FROM unidad u WHERE NOT EXISTS (SELECT 1 FROM ticket t WHERE t.unidad_id=u.id)']
    for i,q in enumerate(queries,1):
        res=con.execute(q).fetchall();sql+=f'\n### Ejercicio {i}\nPredice las filas que devuelve la consulta y explica el filtro o agregación.\n\n```sql\n{q}\n```\n\nResultado: {res if res else "ninguna fila"}. Los valores None representan NULL.\n'
    pdf('SQL_Ejercicios','SQL con ejercicios resueltos',body(sql),'16 consultas ejecutadas y comprobadas con SQLite.')
    pdf('Legislacion_Referencia','Legislación de referencia',body(source('legislacion.md')),'Índice de fuentes oficiales por tema y rutas de estudio.')
    gl=json.loads((DATA/'glosario.json').read_text());content=[];prev=''
    for x in gl:
        letter=x['term'][0].upper()
        if letter!=prev:content.append(para(letter,'h2'));prev=letter
        content.append(para('**'+x['term']+'**: '+x['definition']))
        content.append(para(label(topics[x['topic']]),'source'))
    pdf('Glosario','Glosario técnico y jurídico',[para('Entradas alfabéticas','chapter'),*content],f'{len(gl)} asociaciones conceptuales extraídas del banco de estudio. Algunas entradas son referencias jurídicas o comparaciones.')
    content=[]
    for i,x in enumerate(json.loads((DATA/'esquemas.json').read_text())):
        if i:content.append(PageBreak())
        content.append(para(label(topics[x['topic']]),'chapter'))
        content.append(para('Mapa del contenido','h2'))
        items=[para(v,'cell') for v in x['branches']]
        rows=[[items[j],items[j+1] if j+1<len(items) else ''] for j in range(0,len(items),2)]
        if rows:content.append(Table(rows,colWidths=[WIDTH/2]*2,style=[('BOX',(0,0),(-1,-1),.6,colors.HexColor('#89A4AD')),('INNERGRID',(0,0),(-1,-1),.4,colors.HexColor('#C2CDD2')),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#EFF5F4')),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
        content.append(para('Preguntas de recuperación','h2'))
        for c in x['recall']:content.append(para(c['front'],'list'))
        content.append(para('[Consultar tema completo](https://jossanmar9.github.io/opos/'+topics[x['topic']]['path']+')','source'))
    pdf('Esquemas_52_Temas','Esquemas de los 52 temas',content,'Mapa de epígrafes por tema y preguntas de recuperación.')
    content=[]
    for idx,(tid,t) in enumerate(topics.items()):
        if idx:content.append(PageBreak())
        content.append(para(label(t),'chapter'))
        content.append(para('Recorta cada fila por las líneas y dobla entre pregunta y respuesta.','source'))
        for i,c in enumerate([a for a in cards if a['topic']==tid],1):
            table=Table([[para(str(i)+'. '+c['front'],'cell'),para(c['back'],'cell')]],colWidths=[WIDTH*.48,WIDTH*.52],style=[('BOX',(0,0),(-1,-1),.65,colors.HexColor('#9FABBA')),('LINEAFTER',(0,0),(0,0),.8,colors.HexColor('#9FABBA')),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(0,0),colors.HexColor('#EDF3F5')),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)])
            content.append(KeepTogether([table,Spacer(1,3)]))
    pdf('Tarjetas_Recortables','Tarjetas recortables',content,'1.560 tarjetas, 30 por cada tema. Adaptadas de los bancos de práctica existentes; pendientes de revisión independiente.')
    final=source('final.md');tai=json.loads((ROOT/'docs/tai-2026/practica/data/bank.json').read_text());sel=[]
    for b in range(1,5):
        sel+= [q for q in tai['bank'] if q['bloque']==b and 'INCORRECTA' in q['enunciado']][:5]
    for i,q in enumerate(sel,1):final+=f'\n### Pregunta {i}\n{q["enunciado"]}\n\n'+ '\n'.join('- '+o for o in q['opciones'])+f'\n\nSolución: {q["opciones"]["ABCD".index(q["correcta"])]}. {q["explicacion"]}\n'
    pdf('Repaso_Final','Repaso final y preguntas trampa',body(final),'Plan de siete días, tabla de diferencias y 20 preguntas de contraste.')
if __name__=='__main__':make()
