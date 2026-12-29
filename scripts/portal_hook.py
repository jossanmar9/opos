"""Publica las dos convocatorias sin duplicar sus fuentes editables."""
from pathlib import Path
from html import escape
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = {
    'tai-2026': ('practica', 'build_web', 'TAI', 'castellon-2026', 'Castellón 2026'),
    'castellon-2026': ('entrenament', 'build_data', 'Castellón', 'tai-2026', 'TAI 2026'),
}
PDF_URL = re.compile(
    r'https://github\.com/jossanmar9/(?:oposiciones-tai|opos)/raw/refs/heads/main/'
    r'(?:(?:tai-2026|castellon-2026)/)?pdf/([^\s)>"\]]+)'
)


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_bytes() != content:
        path.write_bytes(content)


def stage_project(docs_dir, slug, settings):
    app, module, label, other, other_label = settings
    project = ROOT / slug
    destination = docs_dir / slug
    expected = set()

    def write(relative, content):
        path = destination / relative
        expected.add(path)
        put(path, content)

    for src in sorted((project / 'docs').rglob('*')):
        if not src.is_file():
            continue
        rel = src.relative_to(project / 'docs')
        if rel.parts[:2] == (app, 'data') or rel.parts[0] == 'estilos':
            continue
        content = src.read_bytes()
        if rel.suffix == '.md':
            text = content.decode('utf-8')

            def local_asset(match):
                asset = match.group(1)
                if not (project / 'pdf' / asset).is_file():
                    raise FileNotFoundError(f'{slug}: {asset}')
                return posixpath.relpath('archivos/' + asset, rel.parent.as_posix())

            text = PDF_URL.sub(local_asset, text)
            if rel == Path('index.md'):
                text += '\n\n[Volver a todas las oposiciones](../index.md)\n'
            content = text.encode('utf-8')
        if rel == Path(app) / 'index.html':
            text = content.decode('utf-8')
            text = re.sub(r'(<nav\b[^>]*>)', r'\1<a href="../../">Todas las oposiciones</a>', text, count=1)
            text = text.replace('</nav>', f'<a href="../../{other}/">{other_label}</a></nav>', 1)
            text = text.replace('href="https://github.com/jossanmar9/oposiciones-tai"', 'href="https://github.com/jossanmar9/opos"')
            content = text.encode('utf-8')
        write(rel, content)

    for src in sorted((project / 'pdf').rglob('*')):
        if src.is_file() and src.suffix.lower() in ('.pdf', '.zip'):
            write(Path('archivos') / src.relative_to(project / 'pdf'), src.read_bytes())

    # Cada aplicación conserva su propio generador y su esquema de datos.
    # Se ejecutan en procesos independientes para evitar colisiones de módulos.
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(
            [sys.executable, '-c', f'import sys; from {module} import build; build(sys.argv[1])', temp],
            cwd=project / 'scripts', check=True
        )
        write(Path(app) / 'data/bank.json', (Path(temp) / 'bank.json').read_bytes())

    # Solo se limpian las dos carpetas generadas; las fuentes están fuera de docs/.
    for stale in destination.rglob('*'):
        if stale.is_file() and stale not in expected:
            stale.unlink()


def on_pre_build(config, **kwargs):
    for slug, settings in PROJECTS.items():
        stage_project(Path(config.docs_dir), slug, settings)
    subprocess.run([sys.executable, str(ROOT / 'scripts/build_learning.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'scripts/build_print_cards.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'scripts/build_prep.py')], check=True)


def on_post_build(config, **kwargs):
    """Mantiene las antiguas URLs web de Castellón y sus anclas."""
    site = Path(config.site_dir)
    old_docs = ROOT / 'castellon-2026/docs'
    paths = []
    for src in old_docs.rglob('*.md'):
        rel = src.relative_to(old_docs)
        if rel == Path('index.md'):
            continue
        paths.append(rel.parent if rel.name == 'index.md' else rel.with_suffix(''))
    paths.append(Path('entrenament'))
    for path in paths:
        old = site / path / 'index.html'
        target = posixpath.relpath('castellon-2026/' + path.as_posix(), path.as_posix()) + '/'
        assert (site / 'castellon-2026' / path / 'index.html').is_file()
        url = escape(target, quote=True)
        old.parent.mkdir(parents=True, exist_ok=True)
        old.write_text(
            '<!doctype html><html lang="es"><meta charset="utf-8">'
            '<meta name="robots" content="noindex,follow"><title>Página trasladada</title>'
            f'<script>location.replace({json.dumps(target)}+location.search+location.hash)</script>'
            f'<meta http-equiv="refresh" content="0;url={url}">'
            f'<p>La página se ha trasladado. <a href="{url}">Continuar a Castellón 2026</a>.</p></html>',
            encoding='utf-8'
        )
