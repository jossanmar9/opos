"""Generate the shared printable study guide from the portal Markdown."""
from pathlib import Path
from urllib.parse import urljoin
import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak, Spacer
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tai-2026/scripts'))
from build_pdf import StudyDoc, para, body, MARGIN, NAVY, GRAY, TEAL

def furniture(canvas, doc):
    w, h = A4
    canvas.saveState()
    canvas.setStrokeColor(TEAL)
    canvas.line(MARGIN, h-40, w-MARGIN, h-40)
    canvas.setFillColor(TEAL)
    canvas.setFont('Study-Bold', 9)
    canvas.drawString(MARGIN, h-31, 'OPOSICIONES DE INFORMÁTICA')
    canvas.setFillColor(GRAY)
    canvas.setFont('Study', 8.5)
    canvas.drawRightString(w-MARGIN, h-31, 'TAI y Ayuntamiento de Castellón')
    canvas.line(MARGIN, 36, w-MARGIN, 36)
    canvas.drawString(MARGIN, 22, 'Guía de estudio independiente')
    canvas.drawRightString(w-MARGIN, 22, str(doc.page))
    canvas.restoreState()

def main():
    md=(ROOT/'docs/guia-estudio.md').read_text(encoding='utf-8')
    md=re.sub(r'^# .+\n\n', '', md, count=1)
    md=re.sub(r'^\*\*TAI 2026 y Ayuntamiento de Castellón 2026\*\*\n\n', '', md, count=1)
    md=re.sub(r'^\[Descargar guía en PDF\].*\n\n', '', md, count=1, flags=re.M)
    def link(m):
        label,path=m.groups()
        if path.startswith(('http://','https://')): return m.group(0)
        if path.endswith('/index.md'): path=path[:-len('index.md')]
        elif path.endswith('.md'): path=path[:-3]+'/'
        return f'[{label}]({urljoin("https://jossanmar9.github.io/opos/",path)})'
    md=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,md)
    toc=TableOfContents()
    toc.levelStyles=[
       ParagraphStyle('GuideTOC',fontName='Study-Bold',fontSize=11,leading=16,textColor=NAVY),
       ParagraphStyle('GuideSectionTOC',fontName='Study',fontSize=10.4,leading=16,leftIndent=16,rightIndent=20,textColor=GRAY,spaceAfter=4)]
    toc.dotsMinLevel=0
    main_md,tips_md=md.split('## 12. ',1)
    story=[Spacer(1,20),para('GUÍA DE ESTUDIO · 2026','cover_label'),para('Preparar las oposiciones de Informática','cover_title'),para('TAI y Ayuntamiento de Castellón','cover_sub'),para('Método de estudio, técnicas de memorización, planificación conjunta, ejercicios, seguimiento de errores y consejos prácticos.','cover_small'),para('Consulta también el [portal de preparación](https://jossanmar9.github.io/opos/guia-estudio/).','source'),para('Guía de estudio','chapter'),toc,PageBreak(),*body(main_md),PageBreak(),*body('## 12. '+tips_md)]
    target=ROOT/'docs/archivos/Guia_Estudio_Oposiciones_2026.pdf'
    target.parent.mkdir(exist_ok=True,parents=True)
    doc=StudyDoc(str(target),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=49,title='Guía de estudio — Oposiciones de Informática 2026',author='Oposiciones de Informática')
    doc.multiBuild(story,onFirstPage=furniture,onLaterPages=furniture)
    print(target)

if __name__=='__main__':main()
