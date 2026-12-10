# Oposicions · Tècnic especialista en informàtica (C1)

Materials d'estudi **no oficials** per a la borsa de treball de tècnic especialista en informàtica de l'Ajuntament de Castelló de la Plana (convocatòria 37/2026).

El temari seguix els 18 epígrafs de l'annex I de les bases específiques (novembre de 2026). El format de la prova indicat a les bases és un exercici **escrit teoricopràctic de 90 minuts**, qualificat de 0 a 10 punts, amb un mínim de 5 per a superar-lo. Les bases no concreten que siga tipus test; els tests d'aquest repositori seran únicament material d'entrenament.

## Desenvolupament

- [Web amb MkDocs](mkdocs.yml) i publicació automàtica amb GitHub Pages.
- 18 pàgines de temari, organitzades en set blocs.
- Exercicis, qüestionaris i simulacres, que s'incorporaran progressivament.
- Referències a documentació tècnica i normativa oficial quan pertoque.

**Important:** els capítols identificats com a pendents són esquemes, **no temes desenvolupats**. Consulta sempre les bases oficials i els textos legals consolidats.

## Provar la web en local

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
mkdocs serve
```

La publicació a GitHub Pages requerix habilitar **Settings → Pages → Build and deployment → GitHub Actions** si no ho està ja.

## Fonts

- Bases específiques de la convocatòria, novembre de 2026, Ajuntament de Castelló.
- [Microsoft Learn](https://learn.microsoft.com/es-es/)
- [INCIBE](https://www.incibe.es/)
- [AEPD](https://www.aepd.es/)
- [ENS, RD 311/2022](https://www.boe.es/eli/es/rd/2022/05/03/311/con)
- [Administració electrònica / Xarxa SARA](https://administracionelectronica.gob.es/ctt/redsara)

Projecte d'estudi independent, sense vinculació amb l'Ajuntament.
