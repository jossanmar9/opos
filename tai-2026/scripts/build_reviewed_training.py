"""PDF de la tanda de preguntas redactadas individualmente."""
from build_web import revised,ROOT
from build_pdf import StudyDoc, STYLE, MARGIN, NAVY, TEAL, GRAY, furniture
from reportlab.platypus import Paragraph, Spacer, PageBreak, KeepTogether, Table, TableStyle
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from html import escape
from pathlib import Path
import fitz
BLET='ABCD'
question=ParagraphStyle('Question',fontName='Study-Bold',fontSize=10.4,leading=14,spaceAfter=5,textColor=NAVY,alignment=TA_JUSTIFY)
option=ParagraphStyle('Option',fontName='Study',fontSize=10,leading=13,leftIndent=10,spaceAfter=3)
sol=ParagraphStyle('Solution',fontName='Study',fontSize=10.4,leading=14,spaceAfter=5,alignment=TA_JUSTIFY)
ctx=ParagraphStyle('Context',fontName='Study',fontSize=10,leading=14,spaceAfter=6,textColor=GRAY,alignment=TA_JUSTIFY)
def P(s,style): return Paragraph(escape(str(s)),STYLE[style] if isinstance(style,str) else style)
def render(path,title,sections,solutions,note):
    story=[Spacer(1,100),P('TAI LIBRE · ENTRENAMIENTO','cover_label'),P(title,'cover_title'),P('Solucionario razonado' if solutions else 'Cuaderno de preguntas','cover_sub'),P(note,'cover_small'),P('Material independiente. Convocatoria de referencia: noviembre de 2026. Acierto +1; error −1/3; blanco 0. No constituye una revisión externa integral.','cover_small'),P('https://github.com/jossanmar9/opos/tree/main/tai-2026','cover_small'),PageBreak(),P('Índice','cover_title')]
    toc=TableOfContents();toc.levelStyles=[ParagraphStyle('TOC0',fontName='Study-Bold',fontSize=11,leading=17,spaceBefore=5),ParagraphStyle('TOC1',fontName='Study',fontSize=9.5,leading=13,leftIndent=16)]
    story.extend([toc,PageBreak()])
    for k,s in enumerate(sections):
        if k:story.append(PageBreak())
        story.append(P(s['title'],'chapter'))
        for c in s.get('context',[]):story.append(P(c,ctx))
        for i,x in enumerate(s['questions'],1):
            if s.get('reserve',0) and i==len(s['questions'])-s['reserve']+1:story.append(P('Preguntas de reserva','h2'))
            if x.get('tema') and s.get('group_topics') and (i==1 or x['tema']!=s['questions'][i-2]['tema']):
                story.append(P(f"Tema {x['tema']}",'h2'))
            if solutions:
                block=[P(f'{i:02}. {x["correcta"]}. {x["opciones"][BLET.index(x["correcta"])]}',question),P(x['explicacion'],sol),P('Referencia: '+x['fuente']+' · '+x['id'],ctx)]
            else:
                block=[P(f'{i:02}. {x["enunciado"]}',question),*[P(f'{l}) {op}',option) for l,op in zip(BLET,x['opciones'])]]
            story.append(KeepTogether(block+[Spacer(1,7)]))
        if not solutions:
            grid=[]
            for j in range(0,len(s['questions']),5):
                row=[f'{k+1:02}. ____' for k in range(j,min(j+5,len(s['questions'])))];grid.append(row+['']*(5-len(row)))
            story.append(P('Hoja de respuestas','h2'))
            story.append(Table(grid,colWidths=[90]*5,style=[('FONTNAME',(0,0),(-1,-1),'Study'),('FONTSIZE',(0,0),(-1,-1),10),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#C4D8DB')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    doc=StudyDoc(str(path),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=48,title=title,author='TAI Libre');doc.multiBuild(story,onFirstPage=furniture,onLaterPages=furniture)
    with fitz.open(path) as d:
        assert len(d)>2 and d.get_toc()
        for p in d:
            for x in p.get_text('blocks'):
                assert x[0]>=25 and x[2]<=p.rect.width-20 and 0<=x[1]<=x[3]<=p.rect.height,(path,p.number,x)
        print(path.name,len(d),'páginas')
if __name__=='__main__':
    bank,held,cases,theory=revised()
    out=ROOT/'pdf/entrenamiento/revisado';out.mkdir(parents=True,exist_ok=True)
    sections=[dict(title=f'Bloque {b}',questions=[q for q in bank if q['bloque']==b],group_topics=True) for b in range(1,5)]
    exam=[dict(title='Primera parte · Teoría',questions=theory,reserve=5,context=['Tiempo conjunto: 120 minutos. 80 evaluables + 5 de reserva. Elige un único supuesto de la segunda parte. 20 evaluables + 5 de reserva.'])]+cases
    for name,title,ss,note in [('Banco','Banco por temas',sections,'170 preguntas nuevas de estudio, cinco por cada uno de los 34 temas.'),('Supuestos','Dos supuestos prácticos',cases,'Desarrollo y sistemas: dos escenarios nuevos con 20 preguntas evaluables y 5 de reserva cada uno.'),('Simulacro','Simulacro de práctica',exam,'85 preguntas de teoría reservadas; elige uno de los dos supuestos. Los supuestos coinciden con el cuaderno independiente: no son inéditos si ya se han practicado.')]:
        for solutions in (False,True):render(out/f'TAI_Individual_{name}_{"Soluciones" if solutions else "Preguntas"}.pdf',title,ss,solutions,note)
