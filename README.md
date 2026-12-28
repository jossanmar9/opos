# Oposicions informàtica C1 · Castelló

Preparació independent per a la borsa de treball de tècnic especialista en informàtica de l'Ajuntament de Castelló de la Plana (37/2026).

**[Web d'estudi](https://jossanmar9.github.io/opos/)** · [Entrenament online](https://jossanmar9.github.io/opos/entrenament/) · [PDF](pdf/README.md).

## Temari i prova

Bases signades el 5 de novembre de 2026, annex I (18 temes), base novena (un exercici escrit teoricopràctic de 90 minuts, 0–10 punts i mínim 5). No s'especifica que siga tipus test.

- 18 temes ampliats (més de 63.000 paraules), amb exemples i fonts.
- Sis blocs didàctics i un volum unificat, en PDF amb índex navegable, paginació i text justificat.
- 467 tests: 130 de redacció nova als temes 6–18, resta provinent del material anterior (algunes preguntes generades per associacions).
- 402 preguntes de desenrotllament recuperades del contingut i bancs; 85 supòsits, principalment reutilitzats del temari; 10 simulacres escrits nous, amb 40 apartats i rúbriques orientatives.
- Correcció automàtica dels tests, respostes escrites amb autoavaluació manual, repàs d'errors i historial local.

## Construcció

```bash
pip install -r requirements.txt
mkdocs serve
mkdocs build --strict
# Per regenerar els PDF (cal ReportLab i DejaVu Sans):
pip install reportlab
python scripts/build_pdf.py
```

La web es publica amb GitHub Pages. No inclou dades personals ni sistemes interns de l'Ajuntament. Les bases i normativa oficial prevalen sobre qualsevol material didàctic. Consulta [fonts](docs/bibliografia.md).
