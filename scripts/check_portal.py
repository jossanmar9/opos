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
