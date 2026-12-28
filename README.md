# Oposiciones de Informática 2026

Portal de preparación independiente, gratuito y en castellano.

**[Web de estudio unificada](https://jossanmar9.github.io/opos/)**

| Convocatoria | Temario | Práctica |
| --- | --- | --- |
| [TAI 2026 — Administración del Estado](tai-2026/README.md) | [34 temas y 4 bloques](tai-2026/docs/index.md) · [PDF](tai-2026/pdf/README.md) | [Entrenamiento online](https://jossanmar9.github.io/opos/tai-2026/practica/) |
| [Ayuntamiento de Castellón 2026](castellon-2026/README.md) | [18 temas y 6 bloques](castellon-2026/docs/index.md) · [PDF](castellon-2026/pdf/README.md) | [Entrenamiento online](https://jossanmar9.github.io/opos/castellon-2026/entrenament/) |

Cada carpeta contiene sus fuentes Markdown, archivos PDF, datos de preguntas y scripts de generación. Las dos convocatorias mantienen sus propios formatos de examen y las aplicaciones sus historiales locales separados.

## Organización

- `tai-2026/`: material de TAI, incluida la licencia original y el historial de cambios.
- `castellon-2026/`: material municipal, con sus siete PDF de teoría y cuadernos de práctica.
- `docs/`: portada compartida y estilos; el resto se genera durante la compilación.
- `scripts/portal_hook.py`: integra fuentes, descargas y bancos de datos y conserva las antiguas URLs web de Castellón.
- `pdf/`: copia histórica de los PDF de Castellón para mantener sus enlaces antiguos. Las ediciones nuevas se gestionan en la carpeta de la convocatoria.

## Desarrollo y publicación

Desde la raíz del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs build --strict
mkdocs serve
```

GitHub Actions publica automáticamente la web común. Los PDF se sirven también desde el propio portal y no necesitan el repositorio TAI anterior. Para regenerarlos, consulta las instrucciones de cada convocatoria (ReportLab y fuentes DejaVu Sans).

## Procedencia y licencias

TAI procede de [oposiciones-tai](https://github.com/jossanmar9/oposiciones-tai), que se conserva como repositorio histórico. Su contenido original mantiene la licencia [CC BY-SA 4.0](tai-2026/LICENSE). Consulta las referencias y condiciones aplicables a cada material de terceros y las bases oficiales: [TAI](tai-2026/docs/fuentes.md) · [Castellón](castellon-2026/docs/bibliografia.md). Material no oficial.
