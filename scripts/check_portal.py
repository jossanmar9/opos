"""Verifica que los materiales completos lleguen al artefacto publicado."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'

def hashfile(path):
    return hashlib.sha256(path.read_bytes()).digest()

assert (SITE / 'index.html').is_file()
for slug, app, topic_glob, topics in [
    ('tai-2026', 'practica', 'bloque-*/tema-*/index.html', 34),
    ('castellon-2026', 'entrenament', 'temes/*/index.html', 18),
]:
    site = SITE / slug
    assert (site / 'index.html').is_file() and (site / app / 'index.html').is_file()
    assert len(list(site.glob(topic_glob))) == topics
    files = [p for p in (ROOT / slug / 'pdf').rglob('*') if p.suffix.lower() in ('.pdf', '.zip')]
    for file in files:
        dest = site / 'archivos' / file.relative_to(ROOT / slug / 'pdf')
        assert dest.is_file() and hashfile(file) == hashfile(dest), dest
    print(slug, topics, 'temas;', len(files), 'descargas idénticas')
tai = json.loads((SITE / 'tai-2026/practica/data/bank.json').read_text())
cas = json.loads((SITE / 'castellon-2026/entrenament/data/bank.json').read_text())
assert len(tai['reviewed']) == 170 and len(tai['exams']) == 20
assert {k:len(cas[k]) for k in ('bank','open','cases','exams')} == {'bank':467,'open':402,'cases':85,'exams':10}
assert 'location.replace' in (SITE / 'entrenament/index.html').read_text()
print('Bancos independientes y redirecciones comprobados.')
tools = SITE / 'herramientas-estudio/index.html'
assert tools.is_file() and 'UCQdb8SIyJadEbzgrVyjQJ0w' in tools.read_text()
assert 'Herramientas de estudio' in (SITE / 'index.html').read_text()
assert (SITE / 'javascripts/herramientas.js').is_file()
assert (SITE / 'estilos/herramientas.css').is_file()
assert (SITE / 'herramientas/plantillas.html').is_file()
topics = json.loads((SITE / 'herramientas/temas.json').read_text())
assert len(topics) == len({x['id'] for x in topics}) == 52
assert {k:sum(t['exam']==k for t in topics) for k in ('tai','cas')} == {'tai':34,'cas':18}
for t in topics:
    assert (SITE / t['path'] / 'index.html').is_file(), t['path']
print('Herramientas de estudio: 52 enlaces a temas y recursos comprobados.')
for page in ('repaso-inteligente','recursos-estudio','biblioteca'):
    assert (SITE / page / 'index.html').is_file(),page
cards=json.loads((SITE/'repaso/tarjetas.json').read_text())
from collections import Counter
assert len(cards)==1560 and set(Counter(c['topic'] for c in cards).values())=={30}
assert len(json.loads((SITE/'repaso/esquemas.json').read_text()))==52
assert len(json.loads((SITE/'repaso/glosario.json').read_text()))>=659
assert len(list((SITE/'recursos').glob('*.pdf')))==8
assert (SITE/'sw.js').is_file() and (SITE/'manifest.webmanifest').is_file()
print('Centro de repaso: 1.560 tarjetas, 52 esquemas, 8 PDF y PWA comprobados.')

print_cards = SITE / 'recursos' / 'tarjetas'
assert (SITE / 'tarjetas-imprimibles/index.html').is_file()
assert len(list(print_cards.glob('*.pdf'))) == 104
for t in topics:
    for fmt in ('a6','a4'):
        pdf = print_cards / (t['id'] + '-' + fmt + '.pdf')
        assert pdf.is_file() and pdf.read_bytes().startswith(b'%PDF-'), pdf
print('Tarjetas imprimibles: 52 temas en A6 individual y A4 recortable.')

prep=json.loads((SITE/'repaso/preparacion.json').read_text())
assert len(prep['summaries']) == len(prep['practice']) == len(prep['inventory']) == 52
assert len({q['topic'] for q in prep['diagnostic']}) == 52
for page in ('mi-preparacion','laboratorios','recta-final','biblioteca-recursos','control-calidad'):
    assert (SITE/page/'index.html').is_file(),page
for p in ('Resumenes_52_Temas.pdf','Cuaderno_Opositor.pdf','Mapas_Mentales_A4.pdf','Mapas_Mentales_A3.pdf'):
    assert (SITE/'recursos/preparacion'/p).read_bytes().startswith(b'%PDF-')
print('Preparación: diagnóstico, planificador, laboratorios, matriz de cobertura y cuatro nuevos PDF comprobados.')

cas_inventory=[x for x in prep['inventory'] if x['topic'].startswith('cas-')]
assert len(cas_inventory)==18 and all(x.get('official_reference',{}).get('sections') for x in cas_inventory)
assert 'Cotejo de las bases de Castellón' in (SITE/'control-calidad/index.html').read_text()
print('Castellón: 18 referencias de páginas y apartados del manual comprobadas.')

# Comprueba también el origen de las soluciones y las muestras de código.
import subprocess, sys
subprocess.run([sys.executable, str(ROOT/'castellon-2026/scripts/check_material.py')], check=True)
