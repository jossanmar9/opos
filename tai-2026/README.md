# TAI Libre

Temario abierto y gratuito para preparar el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado (TAI, C1).

**Convocatoria de referencia:** Resolución de 24 de noviembre de 2026, publicada en el BOE el 26 de noviembre, [anexo V, apartado 3](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).

## Web de estudio

[TAI Libre en GitHub Pages](https://jossanmar9.github.io/opos/tai-2026/) · [Entrenamiento interactivo](https://jossanmar9.github.io/opos/tai-2026/practica/) (requiere Pages activo).

Incluye lectura de los 34 temas, descargas, tests por tema y bloque, supuestos, simulacros, correcciones razonadas, repaso de errores e historial local. La publicación se configura en el repositorio común, mediante GitHub Actions.

[Volver al portal común](../README.md)

## Estado del proyecto

**Temario desarrollado completo: 34 de 34 temas**, 253.158 palabras en las fuentes Markdown y 650 páginas sumando las ediciones independientes de los cuatro bloques. También está disponible el [PDF unificado](pdf/TAI_Temario_Completo.pdf), de 643 páginas, con índice y numeración únicos. Disponible también la primera edición generada de entrenamiento; queda pendiente la revisión independiente.

## Temario

| Bloque | Temas | Material |
| --- | ---: | --- |
| 1. Organización del Estado y Administración electrónica | 9 | [Temario](docs/bloque-01/index.md) · [PDF](pdf/TAI_Bloque_01.pdf) |
| 2. Tecnología básica | 6 | [Temario](docs/bloque-02/index.md) · [PDF](pdf/TAI_Bloque_02.pdf) |
| 3. Desarrollo de sistemas | 9 | [Temario](docs/bloque-03/index.md) · [PDF](pdf/TAI_Bloque_03.pdf) |
| 4. Sistemas y comunicaciones | 10 | [Temario](docs/bloque-04/index.md) · [PDF](pdf/TAI_Bloque_04.pdf) |
| **Total** | **34** | |

Cada tema incluye desarrollo teórico, ejemplos, conceptos clave y referencias de consulta. Se añadirán resúmenes, esquemas, preguntas razonadas y supuestos prácticos.

## Entrenamiento

Disponible primera edición generada: 3.400 ítems, 136 test por temas, 80 por bloques, 10 acumulativos, 40 casos prácticos y 20 simulacros. [Descargas de los 23 PDF](pdf/entrenamiento/README.md) · [Markdown](pdf/entrenamiento/TAI_Entrenamiento_Markdown.zip) · [34 fichas](docs/resumenes/index.md).

- [Banco y test](docs/test/index.md)
- [Supuestos prácticos](docs/supuestos-practicos/index.md)
- [Simulacros](docs/simulacros/index.md)
- [Análisis histórico](docs/test/referencia-examenes.md)

**Alcance de la edición generada:** 7.100 instancias de ítems con IDs diferentes, no 7.100 preguntas conceptualmente inéditas. La base consta de 680 asociaciones curadas (170 grupos de cuatro); de ellas se generan 3.400 ítems de banco y 1.700 variantes reservadas. Los casos se construyen desde dos familias de escenarios parametrizados (40 variantes por familia, 25 preguntas cada una), con ejercicios y algunos enunciados compartidos. Los simulacros usan variantes del mismo núcleo conceptual, no una colección completamente inédita. Se han comprobado recuentos, cuatro opciones distintas, claves, consultas de lectura SQL en SQLite y cálculos IPv4; quedan pendientes revisión independiente de todas las afirmaciones, mayor diversidad conceptual y fuentes primarias por ítem. Los test de tema, bloque y acumulativos reutilizan el banco.

## Nueva tanda de redacción individual

272 preguntas de teoría redactadas individualmente (8 por tema): 170 de estudio, 85 de simulacro y 17 reservadas para futuras ampliaciones. Dos supuestos diferentes de 25 preguntas cada uno. [Seis PDF de la nueva tanda](pdf/entrenamiento/revisado/README.md). El simulacro reutiliza los dos supuestos del cuaderno independiente. No sustituye una revisión externa integral de todo el banco inicial.

## Formatos

- Markdown: una fuente editable por tema.
- Web: MkDocs Material, preparada para GitHub Pages.
- PDF: cuatro volúmenes por bloques y un volumen unificado, con portada, índice y paginación. Consulta [las descargas disponibles](pdf/README.md).

## Desarrollo local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Para construir la web: `mkdocs build --strict`. Para generar los PDF, consulta [las instrucciones](pdf/README.md).

## Fuentes y licencia

[Fuentes, atribuciones y cambios de convocatoria](docs/fuentes.md). El contenido original se distribuye bajo [CC BY-SA 4.0](LICENSE); los materiales de terceros conservan sus licencias y avisos. La edición ampliada incorpora extractos adaptados de Gabrilov / tai autorizados bajo la [licencia MIT](LICENSE-MIT-GABRILOV.txt), con atribución por tema y aviso completo en los PDF. No se incorporarán materiales de academias sin permiso de redistribución.

Material independiente, no oficial. Consulta siempre el BOE y el INAP.

