"""Genera els PDF de temari i pràctica. Requereix ReportLab i DejaVu Sans."""
from pathlib import Path
from html import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import Paragraph, Spacer, PageBreak, KeepTogether, Table
from reportlab.platypus.tableofcontents import TableOfContents
from pdf_layout import StudyDoc,body,para,STYLE,MARGIN,NAVY,TEAL,GRAY,furniture,WIDTH
from build_data import ROOT,GROUPS,load
OUT=ROOT/'pdf'
OUT.mkdir(exist_ok=True)
P=lambda s,style:Paragraph(escape(str(s)),STYLE[style] if isinstance(style,str) else style)
qstyle=ParagraphStyle('Question',fontName='Study-Bold',fontSize=10.4,leading=14,spaceAfter=5,textColor=NAVY,alignment=TA_JUSTIFY)
ostyle=ParagraphStyle('Option',fontName='Study',fontSize=10,leading=13,leftIndent=10,spaceAfter=3)
astyle=ParagraphStyle('Answer',fontName='Study',fontSize=10.3,leading=14,spaceAfter=7,alignment=TA_JUSTIFY)
def render(name,title,subtitle,sections):
    story=[Spacer(1,105),P('OPOSICIONS INFORMÀTICA · CASTELLÓ','cover_label'),P(title,'cover_title'),P(subtitle,'cover_sub'),Table([['']],colWidths=[WIDTH],rowHeights=[5],style=[('BACKGROUND',(0,0),(-1,-1),TEAL)]),Spacer(1,20),P('Borsa de treball de tècnic especialista en informàtica · C1 · Ajuntament de Castelló de la Plana. Bases signades el 5 de novembre de 2026.','cover_small'),P('Material d’estudi independent. Exercici escrit teoricopràctic de 90 minuts, de 0 a 10 punts, mínim 5. Les bases no fixen la modalitat de preguntes.','cover_small'),P('https://github.com/jossanmar9/opos','cover_small'),PageBreak(),P('Índex','cover_title')]
    toc=TableOfContents();toc.levelStyles=[ParagraphStyle('TOC',fontName='Study-Bold',fontSize=11,leading=16,spaceAfter=5,textColor=NAVY)];toc.dotsMinLevel=0;story.append(toc)
    for section in sections:story.extend([PageBreak(),*section])
    doc=StudyDoc(str(OUT/name),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=49,title=title,author='Oposicions informàtica Castelló')
    doc.multiBuild(story,onFirstPage=furniture,onLaterPages=furniture)
    print(name,flush=True)
def questions(items,answers):
    out=[]
    for i,x in enumerate(items,1):
        block=[P(f'{i}. {x["q"]}',qstyle)]
        if 'options' in x:
            if answers:block.append(P(f'Resposta: {"ABCD"[x["correct"]]}. {x["options"][x["correct"]]}',astyle))
            else:block.extend(P(f'{l}) {v}',ostyle) for l,v in zip('ABCD',x['options']))
        if answers:
            block.append(P(x['a'],astyle));block.append(P('Font: '+x.get('source','Material propi')+' · '+x['id'],'source'))
        elif 'options' not in x:
            block.append(P('Espai per a la resposta (continua en un full si cal).', 'source'))
            block.append(Spacer(1,37))
        out.append(KeepTogether(block+[Spacer(1,7)]))
    return out
def main():
    data=load()
    allsections=[]
    for i,(label,topics) in enumerate(GROUPS,1):
        ss=[body((ROOT/'docs/temes'/f'{t:02}.md').read_text()) for t in topics]
        allsections.extend(body((ROOT/'docs/temes'/f'{t:02}.md').read_text()) for t in topics)
        render(f'Castello_Bloc_{i:02}.pdf',f'Bloc {i} · {label}',f'Temes {topics[0]}–{topics[-1]} · Teoria, procediments i exemples',ss)
    render('Castello_Temari_Complet.pdf','Temari complet','18 temes · Sis blocs didàctics',allsections)
    for ans in (False,True):
        suffix='Solucions' if ans else 'Preguntes'
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['bank'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Tests_{suffix}.pdf','Banc de tests',f'{len(data["bank"])} preguntes · {suffix}',ss)
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['open'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Desenrotllament_{suffix}.pdf','Preguntes de resposta oberta',f'{len(data["open"])} preguntes · {suffix}',ss)
        ss=[[P(data['topics'][t],'chapter'),*questions([q for q in data['cases'] if q['topic']==t],ans)] for t in range(1,19)]
        render(f'Castello_Suposits_{suffix}.pdf','Supòsits pràctics',f'{len(data["cases"])} casos · {suffix}',ss)
        ss=[]
        for e in data['exams']:
            chapter=[P(e['title'],'chapter'),P('90 minuts · 10 punts · Rúbrica orientativa; no és un examen oficial.','source'),P(e['context'],astyle)]
            for j,x in enumerate(e['tasks'],1):
                chapter.append(P(f'{j}. {x["q"]} ({x["points"]} punts)',qstyle))
                if ans:chapter.append(P(x['a'],astyle))
                else:chapter.append(Spacer(1,55))
            ss.append(chapter)
        render(f'Castello_Simulacres_{suffix}.pdf','10 simulacres escrits',f'40 apartats · {suffix}',ss)
if __name__=='__main__':main()
