"""Genera los PDF de temario y práctica. Requiere ReportLab y DejaVu Sans."""
import argparse
import re
from pathlib import Path
from html import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import Paragraph, Spacer, PageBreak, KeepTogether, Table
from reportlab.platypus.tableofcontents import TableOfContents
from pdf_layout import StudyDoc,body,para,STYLE,MARGIN,NAVY,TEAL,GRAY,furniture,WIDTH
from build_data import ROOT,GROUPS,load
from reportlab.platypus import Preformatted
OUT=ROOT/'pdf'
OUT.mkdir(exist_ok=True)
P=lambda s,style:Paragraph(escape(str(s)),STYLE[style] if isinstance(style,str) else style)
qstyle=ParagraphStyle('Question',fontName='Study-Bold',fontSize=10.4,leading=14,spaceAfter=5,textColor=NAVY,alignment=TA_JUSTIFY)
ostyle=ParagraphStyle('Option',fontName='Study',fontSize=10,leading=13,leftIndent=10,spaceAfter=3)
astyle=ParagraphStyle('Answer',fontName='Study',fontSize=10.3,leading=14,spaceAfter=7,alignment=TA_JUSTIFY)
class StudyContents(TableOfContents):
    """Evita que el título de un tema quede solo al final de una página del índice."""
    def wrap(self, availWidth, availHeight):
        size = super().wrap(availWidth, availHeight)
        row = 0
        for i, (level, *_rest) in enumerate(self._lastEntries):
            start = row
            row += 1 + bool(self.getLevelStyle(level).spaceBefore)
            if level == 0 and i + 1 < len(self._lastEntries) and self._lastEntries[i+1][0] == 1:
                last = row + bool(self.getLevelStyle(1).spaceBefore)
                self._table.setStyle([('NOSPLIT', (0, start), (0, last))])
        return size

def render(name,title,subtitle,sections):
    story=[Spacer(1,105),P('OPOSICIONES INFORMÁTICA · CASTELLÓN','cover_label'),P(title,'cover_title'),P(subtitle,'cover_sub'),Table([['']],colWidths=[WIDTH],rowHeights=[5],style=[('BACKGROUND',(0,0),(-1,-1),TEAL)]),Spacer(1,20),P('Bolsa de trabajo de técnico especialista en informática · C1 · Ayuntamiento de Castellón de la Plana. Bases firmadas el 5 de noviembre de 2026.','cover_small'),P('Material de estudio independiente. Ejercicio escrito teórico-práctico de 90 minutos, de 0 a 10 puntos, mínimo de 5. Las bases no fijan la modalidad de preguntas.','cover_small'),P('https://github.com/jossanmar9/opos/tree/main/castellon-2026','cover_small'),PageBreak(),P('Índice','cover_title'),P('Selecciona un tema o apartado para ir a su página.','cover_small')]
    toc = StudyContents()
    toc.levelStyles = [
        ParagraphStyle('TOC', fontName='Study-Bold', fontSize=11, leading=15,
                       leftIndent=0, rightIndent=26, spaceBefore=8, spaceAfter=5, textColor=NAVY),
        ParagraphStyle('TOCSection', fontName='Study', fontSize=9.3, leading=13,
                       leftIndent=17, rightIndent=26, spaceAfter=1.5, textColor=GRAY),
    ]
    toc.dotsMinLevel = 0
    story.append(toc)
    for section in sections:story.extend([PageBreak(),*section])
    doc=StudyDoc(str(OUT/name),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=49,title=title,author='Oposiciones Informática Castellón')
    doc.multiBuild(story,onFirstPage=furniture,onLaterPages=furniture)
    print(name,flush=True)
def exercise_text(text, style):
    """Mantiene los saltos y la indentación de los enunciados y soluciones."""
    flowables = []
    for i, part in enumerate(re.split(r'^ {0,3}(?:~~~|```)\w*\s*$',
                                      text, flags=re.M)):
        if not part.strip():
            continue
        if i % 2:
            flowables.append(Preformatted(part.strip('\n'), STYLE['code'],
                                           maxLineLength=78, splitChars=' /,;'))
        else:
            for paragraph in re.split(r'\n\s*\n', part.strip()):
                flowables.append(P(paragraph, style))
    return flowables

def questions(items,answers):
    out=[]
    for i,x in enumerate(items,1):
        block=exercise_text(f'{i}. {x["q"]}',qstyle)
        if 'options' in x:
            if answers:block.append(P(f'Respuesta: {"ABCD"[x["correct"]]}. {x["options"][x["correct"]]}',astyle))
            else:block.extend(P(f'{l}) {v}',ostyle) for l,v in zip('ABCD',x['options']))
        if answers:
            block.extend(exercise_text(x['a'],astyle));block.append(P('Fuente: '+x.get('source','Material propio')+' · '+x['id'],'source'))
        elif 'options' not in x:
            block.append(P('Espacio para la respuesta (continúa en otra hoja si es necesario).', 'source'))
            block.append(Spacer(1,37))
        out.append(KeepTogether(block+[Spacer(1,7)]))
    return out
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--temario', action='store_true', help='Regenera únicamente los seis bloques y el temario completo')
    parser.add_argument('--practica', action='store_true', help='Regenera únicamente los cuadernos de práctica')
    args = parser.parse_args()
    if args.temario and args.practica:
        parser.error('Selecciona solo un modo de generación')
    if not args.practica:
        allsections=[]
        for i,(label,topics) in enumerate(GROUPS,1):
            ss=[body((ROOT/'docs/temes'/f'{t:02}.md').read_text()) for t in topics]
            allsections.extend(body((ROOT/'docs/temes'/f'{t:02}.md').read_text()) for t in topics)
            render(f'Castello_Bloc_{i:02}.pdf',f'Bloque {i} · {label}',f'Temas {topics[0]}–{topics[-1]} · Teoría, procedimientos y ejemplos',ss)
        render('Castello_Temari_Complet.pdf','Temario completo','18 temas · Seis bloques didácticos',allsections)
    if args.temario:
        return
    data=load()
    for ans in (False,True):
        suffix='Solucions' if ans else 'Preguntes'
        label_suffix='Soluciones' if ans else 'Preguntas'
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['bank'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Tests_{suffix}.pdf','Banco de tests',f'{len(data["bank"])} preguntas · {label_suffix}',ss)
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['open'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Desenrotllament_{suffix}.pdf','Preguntas de desarrollo',f'{len(data["open"])} preguntas · {label_suffix}',ss)
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['cases'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Suposits_{suffix}.pdf','Supuestos prácticos',f'{len(data["cases"])} casos · {label_suffix}',ss)
        ss=[]
        for e in data['exams']:
            chapter=[P(e['title'],'chapter'),P('90 minutos · 10 puntos · Rúbrica orientativa; no es un examen oficial.','source'),P(e['context'],astyle)]
            for j,x in enumerate(e['tasks'],1):
                chapter.append(P(f'{j}. {x["q"]} ({x["points"]} puntos)',qstyle))
                if ans:chapter.extend(exercise_text(x['a'],astyle))
                else:chapter.append(Spacer(1,55))
            ss.append(chapter)
        render(f'Castello_Simulacres_{suffix}.pdf','10 simulacros escritos',f'40 apartados · {label_suffix}',ss)
if __name__=='__main__':main()
