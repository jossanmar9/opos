# Oposiciones Informática C1 · Castellón

Material independiente en castellano para preparar la bolsa de trabajo de técnico especialista en informática del Ayuntamiento de Castellón de la Plana (37/2026).

**[Web de estudio](https://jossanmar9.github.io/opos/castellon-2026/)** · [Entrenamiento online](https://jossanmar9.github.io/opos/castellon-2026/entrenament/) · [PDF](pdf/README.md).

[Volver al portal común](../README.md)

## Contenido

- 18 temas desarrollados, con teoría, casos técnicos, procedimientos, código y referencias oficiales. Navegación lateral izquierda.
- Seis bloques didácticos y un volumen unificado con índice, numeración y párrafos justificados.
- 467 tests, 402 preguntas abiertas, 85 supuestos, 10 simulacros escritos.
- Corrección automática de tests; respuestas escritas y autoevaluación manual; historial local.

Las bases firmadas el 5 de noviembre de 2026 establecen un ejercicio escrito teórico-práctico de 90 minutos, 0–10 puntos, mínimo 5. No especifican que sea tipo test. Los bloques son organizativos y el contenido complementario amplía el programa como apoyo al estudio.

La versión castellana se ha preparado a partir de los materiales previos, con revisión terminológica y ampliaciones originales, reutilizando secciones pertinentes del repositorio de TAI. No es un manual oficial y la revisión lingüística y técnica completa puede continuar.

## Generación

```bash
pip install -r requirements.txt
mkdocs serve
mkdocs build --strict
pip install reportlab
python scripts/build_pdf.py
```

GitHub Pages publica automáticamente la web común. Consulta [fuentes](docs/bibliografia.md).
