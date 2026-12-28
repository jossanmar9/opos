# Material de entrenamiento TAI Libre

Primera edición generada, 23 PDF y 2.897 páginas. Cuestionarios y soluciones separados; los marcadores PDF permiten seleccionar el test o caso.

## Banco y cuestionarios

| Bloque | Ítems | Test de tema | Test de bloque | Preguntas PDF | Soluciones PDF |
| --- | ---: | ---: | ---: | --- | --- |
| 1 | 900 | 36 | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_01_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_01_Soluciones.pdf) |
| 2 | 600 | 24 | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_02_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_02_Soluciones.pdf) |
| 3 | 900 | 36 | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_03_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_03_Soluciones.pdf) |
| 4 | 1000 | 40 | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_04_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Bloque_04_Soluciones.pdf) |

10 test acumulativos de 80: [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Acumulativos_Preguntas.pdf) · [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Acumulativos_Soluciones.pdf).

## Supuestos prácticos

| Itinerario | Casos | PDF preguntas | PDF soluciones |
| --- | ---: | --- | --- |
| II + III Desarrollo | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Casos_Desarrollo_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Casos_Desarrollo_Soluciones.pdf) |
| II + IV Sistemas | 20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Casos_Sistemas_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Casos_Sistemas_Soluciones.pdf) |

## Simulacros

| Simulacros | Cuadernillo | Solucionario |
| --- | --- | --- |
| 1–5 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_01_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_01_Soluciones.pdf) |
| 6–10 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_02_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_02_Soluciones.pdf) |
| 11–15 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_03_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_03_Soluciones.pdf) |
| 16–20 | [Cuestionarios](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_04_Preguntas.pdf) | [Solucionario](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Simulacros_04_Soluciones.pdf) |

[34 fichas de repaso en PDF (38 páginas)](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Fichas_Repaso.pdf) · [Todos los cuestionarios y soluciones en Markdown](https://github.com/jossanmar9/opos/raw/refs/heads/main/tai-2026/pdf/entrenamiento/TAI_Entrenamiento_Markdown.zip).

**Alcance de la edición generada:** 7.100 instancias de ítems con IDs diferentes, no 7.100 preguntas conceptualmente inéditas. La base consta de 680 asociaciones curadas (170 grupos de cuatro); de ellas se generan 3.400 ítems de banco y 1.700 variantes reservadas. Los casos se construyen desde dos familias de escenarios parametrizados (40 variantes por familia, 25 preguntas cada una), con ejercicios y algunos enunciados compartidos. Los simulacros usan variantes del mismo núcleo conceptual, no una colección completamente inédita. Se han comprobado recuentos, cuatro opciones distintas, claves, consultas de lectura SQL en SQLite y cálculos IPv4; quedan pendientes revisión independiente de todas las afirmaciones, mayor diversidad conceptual y fuentes primarias por ítem. Los test de tema, bloque y acumulativos reutilizan el banco.

## Generación local

Con ReportLab y fuentes DejaVu instaladas, desde raíz:

```bash
python -m scripts.build_training
python -m scripts.build_review
```

Fuentes: data/entrenamiento. Los PDF publicados llevan marcadores añadidos tras la compilación.
