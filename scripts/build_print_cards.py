"""Generate individual A6 flashcards and duplex A4 cut-out sheets for every topic."""
from collections import defaultdict
from html import escape
from pathlib import Path
import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, A6, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
OUT = DOCS / 'recursos' / 'tarjetas'
NAVY = colors.HexColor('#19364a')
TEAL = colors.HexColor('#166d64')
GRAY = colors.HexColor('#53616d')
LINE = colors.HexColor('#9aa8ad')


def topic_label(t):
    return f"TAI · B{t['block']} · T{t['number']}" if t['exam'] == 'tai' else f"Castellón · T{t['number']}"


def paragraph(c, text, x, top, w, max_h, font, max_size, min_size, color):
    """Fit without truncating; fail the build if a future card cannot fit."""
    for size in range(max_size, min_size - 1, -1):
        p = Paragraph(escape(text).replace('\n', '<br/>'),
                      ParagraphStyle('card', fontName=font, fontSize=size,
                                     leading=size*1.25, textColor=color))
        _, h = p.wrap(w, max_h)
        if h <= max_h:
            p.drawOn(c, x, top-h)
            return h
    raise ValueError(f'Text does not fit: {text}')


def card(c, t, item, n, side, x, y, w, h, cut=False):
    """Draw a question or answer with matching code and a printable, low-ink design."""
    pad = 7*mm
    left, right = x+pad, x+w-pad
    top = y+h-pad
    if cut:
        c.setStrokeColor(LINE)
        c.setLineWidth(.45)
        c.setDash(2.5, 2)
        c.rect(x, y, w, h)
        c.setDash()
    c.setFillColor(TEAL if side == 'Pregunta' else NAVY)
    c.setFont('Helvetica-Bold', 10)
    c.drawString(left, top-9, f'{side.upper()} · {topic_label(t)}')
    c.drawRightString(right, top-9, f'{n:02d}/30')
    c.setStrokeColor(TEAL if side == 'Pregunta' else NAVY)
    c.setLineWidth(1)
    c.line(left, top-15, right, top-15)
    title_height = paragraph(c, t['title'], left, top-21, right-left,
                             33, 'Helvetica', 10, 8, GRAY)
    body_top = top-21-title_height-14
    footer_y = y+pad
    body = item['front'] if side == 'Pregunta' else item['back']
    paragraph(c, body, left, body_top, right-left, body_top-footer_y-19,
              'Helvetica-Bold' if side == 'Pregunta' else 'Helvetica',
              16 if side == 'Pregunta' else 15, 11, NAVY)
    c.setStrokeColor(LINE)
    c.setLineWidth(.35)
    c.line(left, footer_y+10, right, footer_y+10)
    c.setFont('Helvetica', 8)
    c.setFillColor(GRAY)
    c.drawString(left, footer_y, f'{topic_label(t)} · Tarjeta {n:02d}')
    c.drawRightString(right, footer_y, item['source'])


def generate_a6(t, items, path):
    w, h = landscape(A6)
    c = canvas.Canvas(str(path), pagesize=(w, h), pageCompression=1, invariant=1)
    c.setTitle(f"{topic_label(t)} - Tarjetas A6")
    for n, item in enumerate(items, 1):
        c.bookmarkPage(f'card-{n}')
        c.addOutlineEntry(f'Tarjeta {n:02d}', f'card-{n}')
        for side in ('Pregunta', 'Respuesta'):
            card(c, t, item, n, side, 0, 0, w, h)
            c.showPage()
    c.save()


def generate_a4(t, items, path):
    # Landscape, short-edge duplex: physical turnover mirrors the columns.
    # A 7 mm outer margin leaves room for desktop printer non-printable areas.
    w, h = landscape(A4)
    margin = 7*mm
    cw, ch = (w-2*margin)/2, (h-2*margin)/2
    c = canvas.Canvas(str(path), pagesize=(w, h), pageCompression=1, invariant=1)
    c.setTitle(f"{topic_label(t)} - 4 tarjetas por hoja A4")
    for offset in range(0, len(items), 4):
        for side in ('Pregunta', 'Respuesta'):
            for i, item in enumerate(items[offset:offset+4]):
                row, col = divmod(i, 2)
                if side == 'Respuesta':
                    col = 1-col
                x, y = margin+col*cw, margin+(1-row)*ch
                card(c, t, item, offset+i+1, side, x, y, cw, ch, cut=True)
            c.showPage()
    c.save()


def generate():
    OUT.mkdir(parents=True, exist_ok=True)
    topics = json.loads((DOCS/'herramientas/temas.json').read_text())
    items = defaultdict(list)
    for c in json.loads((DOCS/'repaso/tarjetas.json').read_text()):
        items[c['topic']].append(c)
    assert len(topics) == 52 and all(len(items[t['id']]) == 30 for t in topics)
    lines = [
        '# Tarjetas imprimibles', '',
        'Las 1.560 tarjetas están disponibles en dos formatos, por tema. No es necesario imprimir el banco entero.',
        '', '## Elegir formato', '',
        '| Formato | Tamaño | PDF por tema |',
        '|---|---|---|',
        '| **A6 individual** | 148 × 105 mm, horizontal | 60 páginas (30 tarjetas a dos caras) |',
        '| **A4 recortable** | 4 tarjetas de 141,5 × 98 mm por hoja horizontal | 16 páginas (8 hojas a dos caras) |',
        '', '## Cómo imprimir', '',
        '- Para papel A6, usa el archivo A6, orientación horizontal, tamaño real (100 %) y doble cara por el borde corto.',
        '- Para papel A4 normal, usa el archivo A4, orientación horizontal, tamaño real (100 %) e impresión a doble cara **por el borde corto**. Recorta por las líneas discontinuas. Las respuestas están colocadas en espejo para que coincidan al dar la vuelta al papel.',
        '- En el A6, cada tarjeta ocupa dos páginas consecutivas: pregunta y respuesta. Para imprimir solo la tarjeta 1, elige las páginas 1–2; para la 2, las páginas 3–4; para la 30, las páginas 59–60. El índice lateral del lector PDF permite localizar cada tarjeta.',
        '- Si tu impresora no tiene doble cara automática, imprime una hoja de prueba antes de continuar; la forma de reintroducir el papel depende de la impresora.',
        '- Si no puedes imprimir en A6, utiliza la versión A4 recortable. Se recomienda cartulina compatible con tu impresora.',
        '', 'Las tarjetas reutilizan las preguntas del banco de estudio; no son preguntas de examen oficialmente validadas.', '',
    ]
    expected = set()
    for exam, title in [('tai', 'TAI 2026'), ('cas', 'Ayuntamiento de Castellón 2026')]:
        lines += [f'## {title}', '', '| Tema (30 tarjetas) | Individual A6 | Recortable A4 |', '|---|---|---|']
        for t in topics:
            if t['exam'] != exam:
                continue
            tid = t['id']
            a6, a4 = f'{tid}-a6.pdf', f'{tid}-a4.pdf'
            generate_a6(t, items[tid], OUT/a6)
            generate_a4(t, items[tid], OUT/a4)
            expected.update([a6, a4])
            lines.append(f"| {topic_label(t)} · {t['title'].replace('|', '/')} | [PDF A6](recursos/tarjetas/{a6}) | [PDF A4](recursos/tarjetas/{a4}) |")
        lines.append('')
    for p in OUT.glob('*.pdf'):
        if p.name not in expected:
            p.unlink()
    lines += ['[Versión anterior de tarjetas plegables](recursos/Tarjetas_Recortables.pdf) · [Repaso interactivo](repaso-inteligente.md)', '']
    (DOCS/'tarjetas-imprimibles.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Tarjetas imprimibles: {len(expected)} PDF por tema, en A6 y A4 a doble cara.')


if __name__ == '__main__':
    generate()
