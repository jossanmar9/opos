# Edición en PDF

| Volumen | Estado |
| --- | --- |
| [TAI_Bloque_01.pdf](TAI_Bloque_01.pdf) | Disponible: 114 páginas, 9 temas (tercera edición ampliada) |
| [TAI_Bloque_02.pdf](TAI_Bloque_02.pdf) | Disponible: 81 páginas, 6 temas (segunda edición ampliada) |
| [TAI_Bloque_03.pdf](TAI_Bloque_03.pdf) | Disponible: 103 páginas, 9 temas |
| [TAI_Bloque_04.pdf](TAI_Bloque_04.pdf) | Disponible: 89 páginas, 10 temas |
| [TAI_Temario_Completo.pdf](TAI_Temario_Completo.pdf) | Disponible: 382 páginas, los 34 temas con índice único |

## Material de práctica

[Descargas de entrenamiento: 23 PDF, cuestionarios, soluciones, fichas y Markdown](entrenamiento/README.md). Edición generada de variantes y casos parametrizados; consulta el alcance indicado en ese índice.

## Generación local

En Debian/Ubuntu o Linux Mint, instala fuentes DejaVu Sans y ReportLab:

```bash
sudo apt install fonts-dejavu-core
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/build_pdf.py --bloque 1
```

La opción `--bloque 1` genera el bloque de forma independiente. Para compilar todo el material, ejecuta `python3 scripts/build_pdf.py` para compilar los cinco volúmenes. La edición unificada tiene paginación propia, por lo que su número de páginas difiere de la suma de las ediciones individuales. La fuente de cada capítulo es Markdown; los PDF incluyen portada, índice navegable por capítulos y apartados, marcadores, texto justificado y paginación.
