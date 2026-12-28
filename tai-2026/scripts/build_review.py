"""Ficha de repaso por tema, desde la misma base de asociaciones."""
from pathlib import Path
from scripts.build_training import load_groups,ROOT
from scripts.build_pdf import StudyDoc,para,furniture,STYLE,MARGIN
from reportlab.platypus import Spacer,PageBreak
from reportlab.lib.pagesizes import A4
from collections import defaultdict
groups=defaultdict(list)
for g in load_groups(): groups[g['b'],g['t']].append(g)
out=ROOT/'pdf/entrenamiento/TAI_Fichas_Repaso.pdf'
md=['# Fichas y esquemas de repaso','', 'Resumen de asociaciones clave (no sustituye el temario exhaustivo).','']
story=[Spacer(1,110),para('TAI LIBRE · REPASO','cover_label'),para('34 fichas de repaso','cover_title'),para('Conceptos, relaciones y referencias por tema','cover_sub'),para('Material complementario al temario. No exhaustivo.','cover_small')]
for (b,t),ls in groups.items():
 title=f'Bloque {b} · Tema {t}: {ls[0]["title"]}'
 story.extend([PageBreak(),para(title,'chapter')]);md.extend(['## '+title,''])
 for g in ls:
  story.append(para(g['group'],'h2'));md.extend(['### '+g['group'],''])
  for a,d in g['pairs']:
   text=f'**{a}** — {d}.'
   story.append(para(text,'list'));md.append('- '+text)
  md.append('')
doc=StudyDoc(str(out),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=49,title='TAI Libre — Fichas de repaso')
doc.build(story,onFirstPage=furniture,onLaterPages=furniture)
(ROOT/'docs/resumenes').mkdir(exist_ok=True)
(ROOT/'docs/resumenes/fichas.md').write_text('\n'.join(md)+'\n')
print(out)
