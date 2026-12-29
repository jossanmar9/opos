"""Generate study PDFs from Markdown using ReportLab.

Requires reportlab and DejaVu Sans fonts (fonts-dejavu-core on Debian).
"""
import argparse
import re
from html import escape
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, Preformatted
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
COUNTS = (9, 6, 9, 10)
TITLES = ("Organización del Estado y Administración electrónica", "Tecnología básica",
          "Desarrollo de sistemas", "Sistemas y comunicaciones")
OUT = ROOT / "pdf"
NAVY = colors.HexColor("#18344C")
TEAL = colors.HexColor("#13776E")
GRAY = colors.HexColor("#566474")
LIGHT = colors.HexColor("#E8F0F1")
FONTDIR = Path("/usr/share/fonts/truetype/dejavu")
for name, file in [("Study", "DejaVuSans.ttf"), ("Study-Bold", "DejaVuSans-Bold.ttf"),
                   ("Study-Italic", "DejaVuSans-Oblique.ttf"), ("Study-BoldItalic", "DejaVuSans-BoldOblique.ttf"),
                   ("Study-Code", "DejaVuSansMono.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONTDIR / file)))
pdfmetrics.registerFontFamily("Study", normal="Study", bold="Study-Bold",
                              italic="Study-Italic", boldItalic="Study-BoldItalic")

STYLE = {
    "body": ParagraphStyle("Body", fontName="Study", fontSize=10.6, leading=14.9,
                           textColor=colors.HexColor("#253443"), spaceAfter=6,
                           alignment=TA_JUSTIFY, allowWidows=0, allowOrphans=0),
    "chapter": ParagraphStyle("Chapter", fontName="Study-Bold", fontSize=22, leading=28,
                              textColor=NAVY, spaceAfter=16, keepWithNext=True),
    "h2": ParagraphStyle("H2", fontName="Study-Bold", fontSize=14, leading=19,
                         textColor=TEAL, spaceBefore=12, spaceAfter=7, keepWithNext=True),
    "h3": ParagraphStyle("H3", fontName="Study-Bold", fontSize=11.5, leading=16,
                         textColor=NAVY, spaceBefore=9, spaceAfter=5, keepWithNext=True),
    "source": ParagraphStyle("Source", fontName="Study", fontSize=9.4, leading=13,
                              textColor=GRAY, spaceBefore=8, spaceAfter=5),
    "cell": ParagraphStyle("Cell", fontName="Study", fontSize=9, leading=13, spaceAfter=0),
    "th": ParagraphStyle("TH", fontName="Study-Bold", fontSize=9, leading=13,
                         textColor=colors.white),
    "list": ParagraphStyle("List", fontName="Study", fontSize=10.6, leading=14.9,
                           leftIndent=13, firstLineIndent=-10, spaceAfter=5,
                           alignment=TA_JUSTIFY, allowWidows=0, allowOrphans=0),
    "code": ParagraphStyle("Code", fontName="Study-Code", fontSize=9.2, leading=11.6,
                           textColor=colors.HexColor("#1D3445"), leftIndent=5, spaceBefore=2, spaceAfter=7),
    "cover_label": ParagraphStyle("CoverLabel", fontName="Study-Bold", fontSize=13,
                                  textColor=TEAL, leading=18, spaceAfter=14),
    "cover_title": ParagraphStyle("CoverTitle", fontName="Study-Bold", fontSize=35,
                                  textColor=NAVY, leading=42, spaceAfter=20),
    "cover_sub": ParagraphStyle("CoverSub", fontName="Study", fontSize=18,
                                leading=27, textColor=NAVY, spaceAfter=22),
    "cover_small": ParagraphStyle("CoverSmall", fontName="Study", fontSize=11,
                                  leading=17, textColor=GRAY, spaceAfter=12),
}
MARGIN = 49
WIDTH = A4[0] - 2 * MARGIN - 12


def markup(s):
    """Subset of Markdown used in study notes; inline emphasis and links."""
    s = escape(s, quote=True)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
               r'<link href="\2" color="#13776E"><u>\1</u></link>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', s)
    return s


def para(s, style="body"):
    return Paragraph(markup(s), STYLE[style])


class StudyDoc(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == "Chapter":
            key = "chapter-" + str(getattr(self, "_chapter", 0))
            self._chapter = getattr(self, "_chapter", 0) + 1
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, 0)
            self.notify("TOCEntry", (0, flowable.getPlainText(), self.page, key))
        elif isinstance(flowable, Paragraph) and flowable.style.name == "H2":
            key = "section-" + str(getattr(self, "_section", 0))
            self._section = getattr(self, "_section", 0) + 1
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, 1)
            self.notify("TOCEntry", (1, flowable.getPlainText(), self.page, key))

    def beforeDocument(self):
        self._chapter = 0
        self._section = 0


def furniture(canvas, doc):
    w, h = A4
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(colors.HexColor("#C4D8DB"))
        canvas.line(MARGIN, h - 40, w - MARGIN, h - 40)
        canvas.setFillColor(TEAL)
        canvas.setFont("Study-Bold", 9)
        canvas.drawString(MARGIN, h - 31, "TAI LIBRE")
        canvas.setFillColor(GRAY)
        canvas.setFont("Study", 8.5)
        canvas.drawRightString(w - MARGIN, h - 31, "Convocatoria noviembre de 2026")
        canvas.line(MARGIN, 36, w - MARGIN, 36)
        canvas.drawString(MARGIN, 22, "Material independiente · CC BY-SA 4.0 / MIT")
        canvas.drawRightString(w - MARGIN, 22, str(doc.page))
    canvas.restoreState()


def table(rows):
    n = len(rows[0])
    data = [[para(cell, "th" if k == 0 else "cell") for cell in row] for k, row in enumerate(rows)]
    ratios = ([.32, .68] if n == 2 else [.26, .37, .37] if n == 3 else [1/n]*n)
    tab = Table(data, colWidths=[WIDTH*r for r in ratios], repeatRows=1, hAlign="LEFT", splitByRow=True)
    tab.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY), ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT]),
        ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5), ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("RIGHTPADDING", (0,0), (-1,-1), 7), ("LINEBELOW", (0,-1), (-1,-1), .5, colors.HexColor("#C4D8DB"))
    ]))
    return [tab, Spacer(1, 8)]


def body(md):
    lines = md.splitlines()
    out, i = [], 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            out.append(Preformatted("\n".join(code), STYLE["code"], maxLineLength=82, splitChars=" ,;-", newLineChars="    "))
            i += 1
            continue
        if s.startswith("|") and i+1 < len(lines) and re.match(r"^\s*\|\s*[-:]+", lines[i+1]):
            rows = [[x.strip() for x in s.strip("|").split("|")]]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([x.strip() for x in lines[i].strip().strip("|").split("|")])
                i += 1
            out.extend(table(rows))
            continue
        if s.startswith("# "):
            out.append(para(s[2:], "chapter"))
        elif s.startswith("## "):
            out.append(para(s[3:], "h2"))
        elif s.startswith("### "):
            out.append(para(s[4:], "h3"))
        elif re.match(r"^(- |\d+\. )", s):
            out.append(para(("• " + s[2:]) if s.startswith("- ") else s, "list"))
        elif s.startswith(("**Fuentes:**", "**Fuente principal:**")):
            out.append(para(s, "source"))
        else:
            out.append(para(s))
        i += 1
    return out


def build(edition, groups):
    full = len(edition) == 4
    label = "Temario completo" if full else f"Bloque {edition[0]+1}"
    subtitle = "Los 34 temas del programa oficial" if full else TITLES[edition[0]]
    name = "TAI_Temario_Completo.pdf" if full else f"TAI_Bloque_{edition[0]+1:02d}.pdf"
    story = [
        Spacer(1, 120), para("TAI LIBRE · TEMARIO DE OPOSICIÓN", "cover_label"),
        para(label, "cover_title"), para(subtitle, "cover_sub"),
        Table([[""]], colWidths=[WIDTH], rowHeights=[5], style=[("BACKGROUND",(0,0),(-1,-1),TEAL)]),
        Spacer(1, 24), para("Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado (C1). Ingreso libre.", "cover_small"),
        para("Programa de referencia: BOE de 26 de noviembre de 2026 · Anexo V. Edición ampliada, 29 de diciembre de 2026.", "cover_small"),
        para("Teoría, ejemplos, autoevaluación y referencias normativas. Material independiente; no sustituye la consulta del texto oficial. Incluye apartados adaptados con licencia MIT y atribución por tema.", "cover_small"),
        para("https://github.com/jossanmar9/opos/tree/main/tai-2026", "cover_small"),
        PageBreak(), para("Índice", "cover_title"),
        para("Selecciona un tema o apartado para ir a su página.", "cover_small"),
    ]
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("TOC", fontName="Study-Bold", fontSize=11, leading=15,
                       leftIndent=0, rightIndent=20, spaceBefore=8, spaceAfter=5,
                       textColor=NAVY),
        ParagraphStyle("TOCSection", fontName="Study", fontSize=9.3, leading=13,
                       leftIndent=17, rightIndent=20, spaceAfter=1.5, textColor=GRAY)
    ]
    toc.dotsMinLevel = 0
    story.append(toc)
    for b in edition:
        for path in groups[b]:
            story.append(PageBreak())
            md = path.read_text(encoding="utf-8")
            if full:
                md = md.replace("# ", f"# Bloque {b+1} · ", 1)
            story.extend(body(md))
    story.append(PageBreak())
    story.append(para("Licencias y atribución", "h2"))
    story.append(para("El material propio se publica bajo CC BY-SA 4.0. Las secciones identificadas como adaptaciones de Gabrilov / tai mantienen la atribución y el aviso de licencia MIT siguientes. Se han seleccionado y adaptado contenidos y formato; no se garantiza una revisión técnica independiente de cada afirmación."))
    story.append(para("Fuente: [Gabrilov / tai](https://github.com/gabrilov/tai).", "source"))
    for paragraph in (ROOT / "LICENSE-MIT-GABRILOV.txt").read_text(encoding="utf-8").split("\n\n"):
        story.append(para(" ".join(paragraph.splitlines())))
    target = OUT / name
    doc = StudyDoc(str(target), pagesize=A4, rightMargin=MARGIN, leftMargin=MARGIN, topMargin=55,
                   bottomMargin=49, title=f"TAI Libre — {label}: {subtitle}", author="TAI Libre",
                   allowSplitting=1)
    doc.multiBuild(story, onFirstPage=furniture, onLaterPages=furniture)
    print(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bloque", type=int, choices=range(1,5), help="Genera únicamente el bloque indicado")
    args = parser.parse_args()
    groups = [[ROOT / "docs" / f"bloque-{b:02d}" / f"tema-{t:02d}.md"
               for t in range(1,n+1)] for b,n in enumerate(COUNTS,1)]
    editions = [(args.bloque-1,)] if args.bloque else [(0,), (1,), (2,), (3,), (0,1,2,3)]
    missing = [str(p.relative_to(ROOT)) for p in sorted({p for e in editions for b in e for p in groups[b]})
               if not p.is_file() or not p.read_text(encoding="utf-8").strip()]
    if missing:
        raise SystemExit("Capítulos pendientes:\n" + "\n".join(missing))
    OUT.mkdir(exist_ok=True)
    for edition in editions:
        build(edition, groups)

if __name__ == "__main__":
    main()
