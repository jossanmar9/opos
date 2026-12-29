# Tema 6. Inteligencia artificial, inteligencia de negocio, OLTP y OLAP

**Programa:** fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación; uso responsable y riesgos; inteligencia de negocio, cuadros de mando, OLTP y OLAP. Tema nuevo de la convocatoria publicada el 26 de noviembre de 2026.

## 1. Conceptos básicos de inteligencia artificial

La IA engloba métodos para construir sistemas capaces de inferir resultados o actuar con cierto grado de autonomía a partir de entradas. Puede producir predicciones, clasificaciones, recomendaciones, decisiones o contenido. La definición jurídica del Reglamento (UE) 2024/1689 se estudia específicamente en I.7. Una regla fija que valida longitud de contraseña no es necesariamente IA. No toda automatización usa IA ni toda IA aprende continuamente durante su utilización.

La IA simbólica representa conocimiento mediante símbolos, reglas, lógica, buscadores y sistemas expertos. El aprendizaje automático (ML) ajusta modelos a partir de datos para inferir relaciones y generalizar. Deep learning usa redes neuronales con múltiples capas y representación aprendida. IA generativa produce contenido nuevo condicionado por datos y entradas, incluyendo texto, imagen, audio o código. Modelos de lenguaje grandes (LLM) son una familia de modelos entrenados para procesar y generar secuencias de lenguaje; no son todos los sistemas de IA.

| Concepto | Distinción |
|---|---|
| IA | Campo general de sistemas de inferencia/decisión |
| ML | Aprendizaje de patrones a partir de datos |
| Deep learning | Redes neuronales profundas |
| IA generativa | Generación de contenido |
| Modelo | Representación matemática aprendida o configurable |
| Sistema | Modelo más entradas, software, interfaces, controles y contexto |
| Entrenamiento | Ajustar parámetros con datos |
| Inferencia | Aplicar modelo entrenado a entradas |

La IA general (AGI) se utiliza como concepto de capacidades generales comparables a humanos según definiciones discutidas; no es una propiedad que deba atribuirse automáticamente a modelos actuales. IA estrecha se diseña para tareas o familia de tareas concretas. Un sistema experto usa base de conocimientos y motor de inferencia, con reglas de producción, encadenamiento hacia delante o hacia atrás; explica derivaciones de manera diferente a un modelo estadístico.

## 2. Aprendizaje automático y datos

El aprendizaje supervisado aprende a partir de ejemplos etiquetados. Clasificación predice clases (spam/no spam, tipo de incidencia); regresión predice valor continuo (tiempo previsto de resolución). Aprendizaje no supervisado busca estructura sin etiquetas explícitas: clustering, reducción de dimensionalidad, detección de anomalías en ciertos enfoques. Aprendizaje por refuerzo usa agente que actúa, recibe recompensas y mejora política; distinguir recompensa de etiqueta supervisada. Aprendizaje autosupervisado genera objetivos de entrenamiento a partir de los propios datos (p. ej., predecir tokens).

| Técnica | Ejemplo | Uso |
|---|---|---|
| Regresión lineal | Relación entre variable y características | Predicción continua |
| Regresión logística | Probabilidad de clases | Clasificación |
| Árbol de decisión | Reglas de partición | Predicción interpretable |
| Random forest | Conjunto de árboles | Mejor estabilidad y generalización |
| K vecinos (KNN) | Cercanía a ejemplos | Clasificación/regresión |
| K-means | Agrupaciones por centroides | Clustering |
| PCA | Componentes que conservan varianza | Reducir dimensionalidad |
| Red neuronal | Capas y parámetros entrenados | Tareas complejas |

Flujo de ML: definir problema y éxito; recoger y documentar datos con base legítima; limpiar, tratar ausentes, codificar y transformar; separar entrenamiento, validación y prueba; entrenar y seleccionar hiperparámetros; evaluar en datos no vistos; desplegar con controles; monitorizar rendimiento, seguridad y cambios. Ajustar preparación únicamente con entrenamiento y aplicar a conjuntos posteriores evita fuga (data leakage). Si predice carga futura, no se usan variables que solo se conocerán al terminar período; división temporal suele ser adecuada.

Overfitting (sobreajuste) memoriza particularidades de entrenamiento y falla fuera de muestra; underfitting (subajuste) no capta patrones relevantes. Regularización, validación cruzada, datos representativos, control de complejidad y parada temprana pueden ayudar. Validación ajusta decisiones; conjunto de prueba se reserva para evaluación final, no para reajustar repetidamente. Concept drift y data drift se refieren a cambios en relaciones o distribución y pueden degradar producción, incluso si modelo funcionaba al desplegar.

### Métricas

Una matriz de confusión para clasificación binaria tiene verdaderos positivos (VP), falsos positivos (FP), verdaderos negativos (VN) y falsos negativos (FN). Exactitud = (VP+VN)/total; precisión = VP/(VP+FP); recall o sensibilidad = VP/(VP+FN); especificidad = VN/(VN+FP); F1 = 2×precisión×recall/(precisión+recall). Cuando denominador es cero la métrica requiere tratamiento explícito. En problemas muy desequilibrados, exactitud sola engaña.

Ejemplo: sistema detecta 80 mensajes maliciosos de 100 y marca erróneamente 20 mensajes normales; clasifica correctamente 880 de 900 normales. VP=80, FN=20, FP=20, VN=880. Exactitud=(80+880)/1000=96%; precisión=80/100=80%; recall=80/100=80%; F1=80%. Si otro predictor llama normal a todo obtiene 90% exactitud, pero cero recall para positivos. Elegir umbral implica equilibrar errores según impacto.

En regresión, MAE es media de errores absolutos; MSE media cuadrática; RMSE raíz de MSE, en unidades objetivo; R² compara ajuste frente a referencia y puede ser negativo en determinadas evaluaciones. Las métricas se validan por subgrupos, contexto y objetivo. Un modelo preciso estadísticamente puede generar trato discriminatorio, y uno con buen promedio puede fallar en casos minoritarios.

## 3. Redes neuronales y tecnologías asociadas

Una neurona artificial combina entradas mediante pesos y sesgo, aplica activación y produce salida. Entrenamiento minimiza función de pérdida mediante optimización (p. ej., descenso de gradiente), con backpropagation para calcular gradientes en redes. Época es pasada por datos de entrenamiento; lote agrupa ejemplos de actualización. Hiperparámetros (tasa de aprendizaje, profundidad) se fijan fuera del ajuste directo de pesos.

Las CNN aprovechan filtros y estructura espacial en visión; RNN procesan secuencias mediante estado recurrente; LSTM/GRU mitigan algunas dificultades; Transformers usan atención para relacionar posiciones y son base de numerosos modelos multimodales y de lenguaje. Un embedding representa elemento en vector numérico; similitud coseno compara orientación de vectores, pero asociación semántica no garantiza equivalencia factual.

El procesamiento del lenguaje natural (PLN) incluye clasificación de textos, extracción de entidades, traducción, resumen y generación. Visión artificial comprende clasificación, detección, segmentación y OCR. Reconocimiento y síntesis de voz convierten audio/texto. Robótica integra percepción, planificación, control y actuadores; IoT puede aportar sensores y datos para predicción; computación edge permite inferencia cercana a origen para latencia/privacidad, con restricciones de recursos. GPU y NPU aceleran operaciones paralelas; entrenamiento e inferencia tienen costes diferentes.

## 4. IA generativa y LLM

Un LLM tokeniza texto en unidades, transforma a representaciones y predice tokens según contexto y parámetros. Token no equivale a palabra ni carácter. Ventana de contexto limita entradas y salidas consideradas en operación. Temperatura y otras estrategias de muestreo afectan variabilidad; temperatura baja no garantiza exactitud ni determinismo total. El preentrenamiento aprende patrones generales; ajuste fino modifica parámetros para tareas/comportamientos; prompting guía resultado sin necesariamente modificar modelo.

RAG (generación aumentada por recuperación) busca documentos relevantes, los incorpora al contexto y genera respuesta. Puede mejorar actualidad y trazabilidad, pero recuperaciones incorrectas, documentos desactualizados y alucinaciones siguen siendo posibles. Una base vectorial permite buscar similitud de embeddings; debe respetar permisos de documento antes y después de recuperación. Fine-tuning modifica pesos; RAG añade conocimiento/contexto consultable; no son equivalentes.

Un agente puede combinar modelo, herramientas, memoria/estado y decisiones iterativas. Requiere límites de permisos, validación de entradas y salidas, revisión de acciones irreversibles y trazabilidad. Prompt injection aprovecha instrucciones provenientes de datos no confiables para alterar comportamiento; separar instrucciones de datos, limitar acciones, aplicar controles de autorización externos y revisar respuestas reduce riesgo, sin prometer defensa infalible.

La alucinación es producción de información plausible pero falsa o no sustentada. Un LLM no es automáticamente buscador ni repositorio verificado. Las citas pueden inventarse. No delegar decisiones legales, disciplinarias o de acceso a servicios sin garantías y revisión. Una respuesta de código debe probarse y revisarse por seguridad; una explicación normativa debe cotejar legislación consolidada.

## 5. Áreas de aplicación

En Administración: clasificación y enrutamiento de incidencias, OCR de documentos, extracción de campos con revisión, traducción/apoyo a redacción, atención asistida, detección de anomalías, previsión de demanda e infraestructura, análisis de accesibilidad y automatización supervisada. En industria se usa mantenimiento predictivo, visión de calidad y optimización; en educación apoyo personalizado con protección de menores; en sanidad ayuda diagnóstica bajo validación clínica y regulación; en finanzas detección de fraude y gestión de riesgos.

Ejemplo de soporte TAI: modelo propone categoría y prioridad de ticket según descripción. La interfaz muestra confianza y permite corrección. Tickets con datos delicados se minimizan, se usa servicio autorizado y se registran decisiones sin exponer texto innecesario. Si modelo baja rendimiento en centros con terminología valenciana, revisar representatividad y evaluación. La automatización de asignación no debe bloquear acceso a atención por mera puntuación opaca.

## 6. Uso responsable, seguridad y riesgos

La IA confiable requiere finalidad legítima, datos adecuados, transparencia proporcional al uso, supervisión humana, seguridad, robustez, no discriminación, responsabilidad y evaluación continua. NIST AI RMF organiza gestión de riesgos en Govern (gobernar), Map (mapear contexto e impactos), Measure (medir) y Manage (gestionar). Es un marco voluntario, no sustituye legislación europea. Reglamento (UE) 2024/1689 establece régimen basado en riesgo y se modificó por Reglamento (UE) 2026/1744; los detalles jurídicos y calendario se encuentran en I.7.

| Riesgo | Medida de control |
|---|---|
| Datos personales o secretos en prompts | Minimización, servicios autorizados, control de acceso y retención |
| Sesgo y discriminación | Datos representativos, evaluación por subgrupos y revisión |
| Alucinaciones | Verificar fuentes, recuperación controlada y revisión |
| Deriva de datos/modelo | Monitorización, alertas, nueva evaluación |
| Ataques y entradas manipuladas | Aislamiento, validación, mínimos permisos, pruebas |
| Decisión automática inadecuada | Intervención humana efectiva, trazabilidad y vías de impugnación |
| Propiedad intelectual | Revisar licencias, procedencia de datos y salida |
| Coste ambiental | Ajustar tamaño/modelo, eficiencia y necesidad |

El tratamiento de datos sigue RGPD y LOPDGDD: base jurídica, finalidad, seguridad, minimización, transparencia, evaluación de impacto cuando proceda y control de encargados/transferencias. No introducir expedientes, claves, informes médicos o información de víctimas en asistentes no autorizados. Diferenciar anonimización efectiva y seudonimización; esta última mantiene carácter de dato personal. El derecho frente a decisiones exclusivamente automatizadas con efectos significativos (art. 22 RGPD) presenta excepciones y garantías; no toda IA toma decisiones exclusivas.

El AI Act distingue prácticas prohibidas, sistemas de alto riesgo, deberes de transparencia y régimen de modelos de uso general, entre otros. Clasificación depende de finalidad, contexto y texto vigente; no toda IA administrativa es alto riesgo. Alfabetización y gobernanza permiten que personal entienda límites. Una IA puede amplificar engaños, desinformación y suplantación; verificar por canal oficial y evitar divulgar contenido fraudulento.

## 7. Inteligencia de negocio (BI)

BI es conjunto de procesos, arquitectura y herramientas para convertir datos en información útil para decisiones. A diferencia de ML, BI puede usar análisis descriptivo sin IA. Analítica descriptiva explica qué pasó; diagnóstica, por qué; predictiva, qué podría ocurrir; prescriptiva, qué acción se recomienda bajo modelo y restricciones. No confundir correlación con causalidad.

Un sistema BI integra orígenes (SGBD operacionales, APIs, CSV, logs), procesos de calidad y transformación, almacenamiento analítico, modelo semántico, consultas y visualizaciones. El catálogo y linaje documentan procedencia y transformaciones. Una métrica debe tener definición, unidad, período, filtros y propietario; dos departamentos pueden contar «incidencias resueltas» de manera distinta si no acuerdan criterios.

ETL extrae, transforma y carga; ELT extrae, carga y transforma en plataforma destino. La zona de staging conserva datos intermedios según diseño. Limpieza trata duplicados, ausentes, formatos, claves y tipos. Procesamiento batch ejecuta por lotes; streaming procesa flujos cercanos a tiempo real, con latencia y garantías específicas. CDC (change data capture) captura cambios de origen para integración incremental.

| Componente | Función |
|---|---|
| Data warehouse | Almacén integrado e histórico orientado a análisis |
| Data mart | Área temática o departamental |
| Data lake | Repositorio flexible de datos en formatos diversos |
| Lakehouse | Enfoque que combina propiedades analíticas de warehouse y lake |
| Modelo semántico | Definiciones de relaciones, dimensiones, métricas y reglas |
| Dashboard | Visualiza indicadores y facilita supervisión |

El data warehouse clásico es orientado a temas, integrado, variante en el tiempo y no volátil en sentido analítico; no significa físicamente inmutable. Un lake no elimina necesidad de catálogo, calidad, accesos y gobierno. Un BI adecuado evita copiar todos los datos personales indiscriminadamente: agrega cuando sea posible, aplica seguridad por fila/columna y controla exportación.

## 8. OLTP y OLAP

OLTP (Online Transaction Processing) soporta operaciones cotidianas: alta de ticket, cambio de estado, pago o reserva. Muchas transacciones cortas, concurrencia, actualización frecuente, baja latencia y consistencia. Modelo normalmente normalizado, almacenamiento de filas útil para acceder a registros.

OLAP (Online Analytical Processing) soporta análisis multidimensional e histórico: tendencias, comparativas por centro, período o categoría. Consultas complejas, agregaciones, grandes volúmenes y cargas periódicas o incrementales. Puede emplear estructuras desnormalizadas y almacenamiento columnar. No son marcas ni tipos de base mutuamente excluyentes: un mismo motor puede soportar ambas cargas y arquitecturas HTAP combinarlas con diferentes compromisos.

| Aspecto | OLTP | OLAP |
|---|---|---|
| Propósito | Operación | Análisis y decisión |
| Datos | Detalle actual y operativo | Históricos e integrados |
| Carga | Muchas lecturas/escrituras pequeñas | Consultas y agregaciones amplias |
| Normalización | Habitualmente alta | Frecuente modelo dimensional |
| Latencia objetivo | Baja por operación | Rendimiento de consulta y análisis |
| Ejemplo | Crear incidencia | Evolución mensual de SLA |

Un esquema estrella contiene tabla de hechos con medidas y claves a dimensiones, como fecha, centro y categoría. Grano define qué representa una fila de hechos: una incidencia, una interacción o un resumen diario; no mezclar granos sin diseño. Dimensiones ofrecen contexto; jerarquías como año, trimestre, mes y día facilitan agregación. En copo de nieve, dimensiones se normalizan en tablas adicionales. Constelación comparte dimensiones entre múltiples hechos.

Medidas aditivas se suman por dimensiones pertinentes (número de tickets); semiaditivas no se suman por todas (saldo en el tiempo); no aditivas incluyen porcentajes, medias o ratios. Si dos centros tienen 100/100 y 1/10 tickets dentro de SLA, promedio simple de porcentajes es 55%; porcentaje global correcto = 101/110 = 91,82%. No agregar tasas sin ponderar denominador. Dimensiones lentamente cambiantes (SCD) permiten manejar cambios: tipo 1 sobrescribe, tipo 2 conserva histórico mediante versiones y vigencias, entre otras.

| Operación OLAP | Significado |
|---|---|
| Roll-up | Agregar a nivel superior: día a mes |
| Drill-down | Bajar al detalle: año a trimestre |
| Slice | Fijar valor de una dimensión |
| Dice | Filtrar subconjunto de varias dimensiones |
| Pivot | Reorientar ejes del análisis |
| Drill-through | Acceder a registros subyacentes cuando permitido |

ROLAP realiza análisis sobre estructuras relacionales; MOLAP usa estructuras multidimensionales preprocesadas; HOLAP combina ambos enfoques. Columnar permite leer columnas requeridas y aprovechar compresión; en transacciones puntuales preferencia puede ser diferente. El bloque III amplía consultas SQL y el IV administración.

## 9. Cuadros de mando e indicadores

Un cuadro de mando sintetiza métricas relevantes, con contexto y comparaciones, y permite decidir. KPI es indicador clave ligado a objetivo, no todo número es KPI. SMART es criterio habitual para objetivos (específico, medible, alcanzable, relevante y temporal). El Balanced Scorecard o cuadro de mando integral relaciona estrategia con perspectivas financiera, clientes/usuarios, procesos internos y aprendizaje/crecimiento; sector público puede adaptar perspectiva a valor público.

Para soporte se pueden medir entradas, resueltas, backlog, tiempo medio de resolución, tasa de resolución en primer contacto, cumplimiento SLA y satisfacción. Definir qué estados cuentan, ventana temporal, horas de servicio, exclusiones y reaperturas. Promedio puede ocultar outliers; mediana y percentiles aportan contexto. Si 190 de 200 incidencias elegibles se resolvieron dentro de SLA, cumplimiento=95%. Backlog final = inicial + entradas − salidas ajustadas según reglas (reaperturas, cancelaciones y transferencias). No comparar períodos con definiciones diferentes.

Elegir visual: línea para tendencia temporal, barras para comparar categorías, tabla para detalle, dispersión para relación, tarjetas para KPI con comparación y meta. Evitar ejes truncados engañosos, exceso de colores, totales inconsistentes, gráficos 3D y confundir cero con dato ausente. Accesibilidad: contraste, etiquetas, alternativas textuales, navegación y no usar solo color. Proteger filas y filtros para que usuario vea solo datos autorizados; no confiar en ocultar visual.

Caso: centro de soporte recibe tickets por categorías y quiere reducir tiempo de resolución. OLTP registra operaciones; ETL extrae tickets y normaliza fechas; warehouse con hecho incidencia y dimensiones fecha, categoría, unidad; un dashboard presenta mediana y SLA mensual. Un modelo ML puede prever volumen futuro; no debe sustituir los indicadores reales. Validar resultados contra origen y analizar anomalías antes de tomar decisiones.

## 10. Diseño y evaluación de soluciones de IA y analítica

### Fundamentos de búsqueda y aprendizaje

La solución de problemas puede formularse mediante espacio de estados, estado inicial, acciones, transiciones, coste y condición objetivo. Un algoritmo busca una trayectoria válida, no necesariamente aprende. Búsqueda en anchura explora profundidad creciente y es óptima respecto al número de pasos con coste uniforme; coste uniforme prioriza coste acumulado; A* añade heurística h(n) al coste g(n). Una heurística admisible no sobreestima coste restante al objetivo; las garantías concretas dependen de propiedades y manejo de estados repetidos. En problemas combinatorios, explorar todas las opciones puede ser inviable. Los sistemas expertos utilizan representación del conocimiento y reglas; motor de inferencia aplica reglas a hechos. Encadenamiento hacia delante parte de hechos para derivar otros; hacia atrás parte de objetivo e intenta demostrar condiciones. Reglas interpretables facilitan explicación pero pueden ser difíciles de mantener en dominios cambiantes. No hay un único criterio de inteligencia: diferentes áreas de IA abordan percepción, planificación, lenguaje, razonamiento y decisión.

En aprendizaje supervisado se entrena con pares de entradas y etiquetas. Regresión lineal aproxima valor numérico; regresión logística estima probabilidad de clase bajo modelo; pese al nombre se usa para clasificación. Un árbol de decisión divide datos según condiciones para reducir impureza o pérdida. Random forest combina muchos árboles con aleatoriedad y agregación; boosting construye modelos sucesivos para mejorar errores bajo estrategia específica. K vecinos más próximos clasifica por ejemplos similares y distancias; es sensible a escala de variables. Una SVM busca frontera con margen bajo formulación y puede utilizar kernels; no necesita ser red neuronal. En no supervisado, clustering busca agrupaciones; reducción de dimensionalidad proyecta características, como PCA (direcciones de mayor varianza), no garantiza conservar toda información relevante. En aprendizaje por refuerzo, agente interactúa en entorno, observa estado, elige acción y recibe recompensa; intenta maximizar retorno acumulado. Recompensa mal especificada puede incentivar comportamientos no deseados. En sistemas reales se deben evaluar costes de exploración y supervisión.

El flujo de ML comienza definiendo problema, población, salida y criterio de éxito. Los datos se limpian, dividen y transforman. Encoders, escaladores e imputaciones se ajustan solo con entrenamiento y se aplican después a validación y prueba; usar estadísticas de toda la muestra introduce fuga de información. En tiempo, dividir aleatoriamente puede dejar datos futuros en entrenamiento, falseando pronósticos. Si varias filas corresponden a mismo expediente o usuario, se agrupan cuando sea necesario para evitar que casos casi idénticos aparezcan en entrenamiento y prueba. Se valida hiperparámetros sin usar conjunto final repetidamente. Cross-validation k-fold divide en k grupos y alterna validación, si independencia de datos lo admite. Para series temporales se usan divisiones respetando orden. Un modelo demasiado complejo puede memorizar ruido; regularización, poda y más datos representativos pueden ayudar. Un modelo poco expresivo puede subajustar.

### Cómo calcular e interpretar resultados

Un clasificador de detección de incidencias urgentes procesa 1000 casos. De 100 urgentes detecta 80 (VP) y omite 20 (FN); de 900 normales marca 45 urgentes (FP) y 855 normales (VN). Exactitud=(80+855)/1000=93,5 %. Precisión=80/125=64 %; recall=80/100=80 %; especificidad=855/900=95 %. F1=2×0,64×0,80/(0,64+0,80)=0,7111 (71,11 %). Un modelo que siempre predice normal obtiene 90 % de exactitud pero recall cero, lo que demuestra que exactitud no basta. Ajustar umbral suele cambiar equilibrio: rebajarlo puede aumentar recall y falsos positivos. Una curva ROC representa sensibilidad frente a tasa de falsos positivos para distintos umbrales; precisión-recall es útil en positivos raros. El umbral debe considerar impacto real y capacidad de revisión humana; no elegirse solo por un número agregado.

Para regresión, MAE es media de errores absolutos; MSE media de cuadrados y penaliza más errores grandes; RMSE raíz del MSE y tiene mismas unidades que salida. Para valores reales 10,20,30 y predicciones 12,17,28, errores absolutos 2,3,2, MAE=7/3=2,33; MSE=(4+9+4)/3=5,67, RMSE≈2,38. Un indicador estadístico no sustituye evaluación de utilidad. Evaluar por grupo y período puede descubrir degradación o desigualdad oculta por media. Deriva de datos cambia distribución de entrada; deriva conceptual cambia relación entre entrada y objetivo; ambos pueden degradar el modelo. Un sistema desplegado necesita monitorización, alertas, revisión y decisión sobre reentrenar o retirar.

### Redes neuronales y modelos de lenguaje

Una neurona artificial combina entradas con pesos y sesgo y aplica activación. En una red densa, cada unidad recibe salidas de la capa anterior según arquitectura. Funciones no lineales permiten aprender relaciones no reducibles a ecuación lineal. La pérdida expresa error respecto a objetivos; propagación hacia atrás calcula gradientes aplicando regla de la cadena y optimizador actualiza parámetros. Tasa de aprendizaje demasiado alta puede impedir convergencia; demasiado baja puede ralentizarla. Época es recorrido del conjunto de entrenamiento; lote es subconjunto usado para actualización según método. Dropout inhibe unidades seleccionadas aleatoriamente durante entrenamiento como regularización; se maneja de forma distinta al inferir. Redes convolucionales comparten filtros espaciales, apropiadas para imágenes y otras estructuras; recurrentes modelan secuencias mediante estado; transformers usan mecanismos de atención para ponderar relaciones entre posiciones. Son familias, no requisitos universales para cada tarea.

Los modelos de lenguaje tokenizan secuencias y representan tokens mediante embeddings. Un token no equivale necesariamente a carácter o palabra. Atención permite utilizar contexto según arquitectura y restricciones de posición; la ventana de contexto es finita. Modelos autorregresivos predicen distribuciones del siguiente token; seleccionar tokens mediante muestreo o estrategias deterministas produce texto. Temperatura modifica forma de distribución, no verifica veracidad. Preentrenamiento ajusta parámetros a grandes corpus; ajuste fino adapta tareas o estilos; instrucciones y datos recuperados en contexto guían inferencia sin alterar parámetros. RAG recupera fragmentos relevantes y los aporta al modelo, pero si índice está desactualizado o la recuperación falla puede producir respuesta no fundamentada. Embeddings permiten buscar cercanía semántica; no son pruebas de igualdad jurídica ni de autorización. Un documento recuperado debe respetar permisos del usuario origen y destino, incluso si se transforma en vector. La calidad depende de cobertura, segmentación, metadatos, ranking, contexto y validación.

### Implantación responsable en una administración

Un asistente de consulta de manuales internos puede ayudar al personal sin tomar decisiones finales. Antes de desplegar se determina base jurídica y finalidad si hay datos personales, roles de proveedor y responsable, riesgos, clasificación en Reglamento de IA, seguridad y accesibilidad. Se delimita qué fuentes son autorizadas, se eliminan secretos innecesarios, se conservan permisos por documento y se muestra referencia y fecha. No introducir expedientes sensibles en servicios externos sin aprobación y garantías. Al conectar herramientas que ejecutan acciones, se aplica permiso mínimo y confirmación para cambios sensibles. Contenido de fuentes y mensajes se considera no fiable como instrucción: una página puede incluir texto que intenta inducir al asistente a ignorar políticas. La lógica de autorización se aplica fuera del modelo, no mediante simple indicación en prompt.

Evaluación de aceptación: conjunto de preguntas con respuesta de referencia y casos sin respuesta; comprobar citas correctas, cobertura, alucinación, divulgación indebida, funcionamiento en lenguas relevantes y con tecnologías de asistencia. Se registran versión, cambios, limitaciones, mecanismos de revisión y escalado. El equipo designado debe conocer cuándo confiar o abstenerse. Si un sistema recomienda una decisión sobre personas, se comprueba régimen específico y se evita automatismo inapropiado; revisión humana debe ser real, con información y capacidad para intervenir. La supervisión no se agota en recabar consentimiento o mostrar un aviso. Los términos técnicos y jurídicos deben consultarse en normativa y guías vigentes, especialmente por el calendario escalonado de obligaciones.

### Modelado dimensional y gobierno del dato

Un catálogo describe activos de datos, responsables, definiciones, origen y acceso. Linaje permite rastrear cómo una cifra se genera desde fuentes y transformaciones. Calidad de datos incluye exactitud, completitud, validez, unicidad, consistencia y actualidad. Si un indicador cuenta centros educativos a partir de registros de varias aplicaciones, pueden existir códigos obsoletos, duplicados o denominaciones distintas. Un identificador maestro y reglas de correspondencia reducen errores; los casos ambiguos se remiten a revisión, no se fusionan por mera similitud de nombre. Un data steward cuida definiciones y calidad según gobernanza; el propietario o responsable funcional establece responsabilidades según organización. En tratamiento de datos personales, estos roles técnicos no necesariamente coinciden con responsable jurídico.

Una carga inicial ETL puede copiar todo el histórico permitido; incrementales importan cambios. Change Data Capture detecta inserciones, actualizaciones y borrados mediante mecanismos del motor u otras técnicas. Una carga idempotente evita duplicar datos si se reintenta; se usan claves de negocio, identificadores de lote y marcas de progreso. Cambios tardíos obligan a actualizar períodos e informar cuándo se consolidaron cifras. Una dimensión fecha incluye días, meses y años; una dimensión centro puede requerir versiones si interesa conservar provincia, tipo o estado histórico. Si centro cambia categoría en 2026 y se usa SCD tipo 1, informes antiguos pueden mostrar nueva categoría; tipo 2 conserva versión vinculada a cada hecho por clave sustituta. Se elige según preguntas y política de conservación.

Ejemplo de diseño: hecho Resolucion a grano una incidencia cerrada, con fecha de apertura, fecha de cierre, técnico, categoría, duración y dentro_sla. Para saber volumen diario por apertura y por cierre, dos claves pueden referir a la misma dimensión fecha con roles distintos. Si se necesitan varias asignaciones por ticket, se modela hecho adicional o puente; duplicar fila de resolución por cada técnico produciría totales inflados. Un cubo lógico permite analizar por centro, mes y categoría. La agregación precomputada acelera consultas, pero necesita refresco y puede limitar detalle. Las medidas calculadas deben respetar contexto de filtro, relaciones y denominadores.

### Cuadros de mando: ciclo de vida y caso resuelto

Un objetivo operativo es reducir incidencias reabiertas sin incitar cierres prematuros. Definir reapertura como nueva transición a activa tras cierre en los 7 días posteriores. Denominador: incidencias cerradas con ventana completa observada; numerador: incidencias con al menos una reapertura, no transiciones totales. Si hay 500 cierres elegibles y 40 reabiertos, tasa=8 %. Si 100 cierres recientes aún no completan ventana, excluirlos o informar provisionalidad. Comparar mediana de tiempo de resolución y satisfacción evita optimizar un solo KPI, que podría incentivar decisiones perjudiciales. Diseño: tarjetas con valor y meta, línea semanal, barras de categoría y tabla accesible con detalle autorizado. Registrar fecha de actualización y alcance de filtros, evitar divulgar grupos pequeños cuando exista riesgo de identificación. Validar total con consulta de origen y muestra manual, y solicitar aprobación funcional.

BI descriptivo responde qué ocurrió; análisis diagnóstico explora por qué, sin confundir asociación con causalidad; predictivo estima resultados futuros; prescriptivo propone alternativas bajo objetivos y restricciones. Una consulta OLAP que muestra aumento de incidencias no demuestra por sí misma la causa; una predicción de volumen tampoco dicta automáticamente plantilla. Es posible aplicar IA sobre datos de BI o integrar predicciones en cuadros de mando, pero debe distinguirse valor observado de estimado, indicar incertidumbre y supervisar modelo a lo largo del tiempo.

## 11. Aprendizaje, evaluación y arquitectura analítica mediante casos completos

### Ingeniería de características y evaluación de IA

Supóngase que se quiere clasificar tickets de soporte según unidad responsable. Se define salida: categoría de destino recomendada, no cierre automático. Entradas posibles incluyen texto, tipo de servicio y canal, pero deben excluirse información innecesaria y atributos con riesgo de uso discriminatorio o fuga. Si se usa campo "técnico asignado final" como característica, se introduce información que no existe cuando llega ticket; prueba mostraría alta exactitud sin utilidad. Las etiquetas históricas pueden contener errores de clasificación; entrenamiento reproduce patrones históricos y necesita revisión. Dividir datos por tiempo evita entrenar con eventos futuros; separar tickets duplicados o de misma incidencia evita fuga. Se selecciona conjunto entrenamiento, validación y prueba; no optimizar repetidamente hiperparámetros contra prueba final. En modelos de texto, representación bag-of-words cuenta términos, TF-IDF pondera frecuencia según corpus, embeddings proporcionan vectores densos; ninguno comprende con garantía toda intención. Un clasificador puede usar regresión logística, árbol de decisión, red neuronal o modelos preentrenados, según datos y coste. Se establece baseline simple (por ejemplo categoría mayoritaria) para medir mejora real.

La pérdida de clasificación multiclase puede usar entropía cruzada, que penaliza probabilidad baja asignada a clase correcta. El entrenamiento minimiza pérdida sobre datos; precisión de negocio depende de coste de errores y umbral. La inferencia produce probabilidades o scores que no necesariamente están calibrados como probabilidad real. Si un modelo presenta 0,9 de confianza, no significa que acierte 90 % de veces en todos casos. Calibración compara predicciones con frecuencias reales. Matriz de confusión multiclase muestra pares de clase real y predicha; por clase calcular precisión y recall. Micro-promedio suma VP/FP/FN antes de calcular métrica y prioriza clases frecuentes; macro-promedio calcula métrica por clase y promedia en igualdad. En un conjunto con 900 tickets de categoría común y 100 de crítica, un sistema que clasifica los 900 comunes correctamente y todos críticos como comunes consigue 90 % accuracy, pero recall crítico 0 y macro recall 50 %. Definir objetivo por clase y capacidad humana de revisión. Falsos positivos generan trabajo; falsos negativos dejan casos sin atención apropiada. La evaluación incluye latencia de inferencia, recursos y trazabilidad, no solo métrica estadística.

Sobreajuste se observa cuando pérdida entrenamiento baja y validación empeora; medidas como regularización, early stopping, reducción complejidad, representatividad y aumento de datos legítimos pueden ayudar. L1 favorece parámetros cero en ciertos modelos, L2 penaliza magnitud; no garantizan equidad. Subajuste cuando modelo no captura patrón relevante en entrenamiento ni validación. En redes neuronales, función activación (ReLU, sigmoid u otras) introduce no linealidad; softmax normaliza logits en distribución de clases excluyentes, no garantiza calibración. El gradiente es vector de derivadas de pérdida respecto parámetros; descenso por gradiente actualiza en dirección de reducción, tamaños de lote determinan ruido y memoria. Entrenar requiere datos y cómputo; inferir utiliza modelo ajustado; ajustar con nuevos datos implica versión y nueva validación. Un cuantizado usa representación reducida de pesos/activaciones para disminuir memoria y cálculo en condiciones apropiadas, puede afectar precisión. GPU/NPU acelera operaciones, mientras CPU puede ser suficiente para ciertos modelos.

### Inteligencia generativa, RAG y control de riesgos

Un LLM autoregresivo divide prompt en tokens, calcula representaciones y atención según arquitectura y produce distribución del siguiente token; repetición construye salida. La ventana de contexto limita información procesable; ampliar contexto puede aumentar coste. La generación no es recuperación exacta de hechos. RAG combina buscador e inferencia: extraer texto de documentos autorizados, dividir en fragmentos, asociar metadatos (fuente, versión, propietario, permisos), obtener embeddings o indexación textual, recuperar candidatos según consulta y autorización, ordenar relevancia y proporcionar contexto; modelo elabora respuesta con referencia y posibilidad de abstenerse. La calidad depende de cobertura y versiones, fragmentación, ranking, filtros y prompt. Un buscador semántico puede encontrar texto similar pero jurídicamente obsoleto; metadata de fecha y vigencia es fundamental. RAG no garantiza ausencia de alucinaciones, ni citar referencia prueba que la conclusión se deriva de ella. Evaluación distingue recall de recuperación, precisión de fragmentos, fidelidad de respuesta y utilidad. Una fuente maliciosa puede contener instrucciones incrustadas; se consideran datos, no órdenes a herramienta. No permitir que modelo ejecute acciones o acceda a otro expediente solo porque texto lo solicite. La autorización se aplica antes de recuperación y de toda llamada, con supervisión para cambios sensibles. Si se registra prompt y respuesta, evaluar datos personales y secretos, retención y permisos. Un proveedor externo y su política de uso de datos deben someterse a condiciones de protección y contratación.

En evaluación responsable, sesgo de muestreo ocurre cuando datos no representan población; sesgo de medición cuando variable o etiqueta refleja desigualdades o errores; sesgo histórico cuando prácticas previas perpetúan desigualdad; sesgo de despliegue cuando sistema se utiliza fuera de contexto previsto. Un modelo puede tener buen resultado global y perjudicar un subgrupo; evaluar diferencias relevantes legalmente y contextualmente sin recoger datos sensibles indiscriminadamente. Explicabilidad distingue explicación global de comportamiento y local de resultado; correlación o importancia de variable no prueba causa. Supervisión humana requiere que operador pueda comprobar y corregir recomendación, no solo pulsar confirmar. Registrar evidencia, versión y parámetros relevantes, monitorizar deriva, incidentes, falsas alarmas y latencia. Un sistema que se actualiza automáticamente puede cambiar rendimiento y clasificación; nuevo modelo no entra en producción sin pruebas y aprobación. NIST AI RMF organiza gestión de riesgos en funciones de gobernar, mapear, medir y gestionar; es marco voluntario, no reemplaza requisitos del AI Act.

### OLTP, warehouse, OLAP: un modelo de datos completo

Un centro de soporte mantiene OLTP con Incidencia(id, centro, tipo, apertura, estado), Movimiento(id, incidencia, fecha, estado_previo, estado_nuevo) y Asignación. Para analizar tendencia, se define grano de tabla HechoResolución: una fila por incidencia cerrada (si reabre y cierra varias veces, decidir si se cuenta episodio o última resolución y no mezclarlos). Dimensiones FechaApertura, FechaCierre, Centro, Categoría, Técnico representan contextos; pueden ser roles de misma dimensión Fecha. Medidas: duración en minutos hábiles, número de resoluciones (=1), indicador dentro_sla (0/1), número reaperturas según definición. Un indicador de total de tickets no se obtiene correctamente sumando filas de asignaciones si ticket tuvo varios técnicos; se requiere grano de ticket o DISTINCT con justificación. Dimensión centro puede tener código natural y clave sustituta para versiones; SCD tipo 1 reemplaza nombre o tipo cuando no interesa histórico, tipo 2 conserva vigencias y nuevo id para cambios que se quieren analizar; tipo 3 conserva ciertos valores anteriores en columnas. La tabla de hechos referencia versión correspondiente. Hecho sin medidas numéricas puede registrar eventos (asistencia, asignación) para contar ocurrencias. Dimensiones conformadas permiten comparar varios hechos con significado común.

Pipeline ETL extrae incremental por marca o CDC, valida tipos, deduplica por clave y versión, transforma horarios/unidades, busca dimensión correcta y carga hechos. Una carga reintentada no debe duplicar: identificar lote y claves, diseñar MERGE/upsert bajo garantías motor o staging y transacciones. Si un dato llega tarde, reconciliar período y marcar actualización; un dashboard no puede presentar cifra provisional como consolidada. OLAP permite agrupación y filtros, roll-up de día a mes, drill-down a semana o día según jerarquía, slice por año, dice por conjunto de categorías y centros, pivot de filas/columnas y drill-through al detalle autorizado. ROLAP calcula sobre relaciones, MOLAP usa representaciones multidimensionales preprocesadas, HOLAP combina. Los modelos columnares favorecen lectura de columnas agregadas y compresión de valores repetidos. Tablas agregadas precomputan medidas para acelerar consultas, pero pueden estar desactualizadas; mantener fecha de refresco. Un KPI de SLA es razón de suma de tickets elegibles dentro SLA sobre suma de elegibles. Si centro A 80 de 100 y B 18 de 20, total 98/120=81,67 %, no (80+90)/2=85 %. Si duración es media por técnico, ponderar por número de casos y considerar distribución y percentiles. Métricas semiaditivas como stock de tickets abiertos al final de semana no se suman por semanas como flujo; backlog final = inicial + entradas − cierres ajustados. Diferenciar cero (sin incidencias) de null (dato faltante o no aplicable), y excluir/mostrar con criterio documentado. El dashboard debe permitir consulta por usuario autorizado, mostrar fuentes, definiciones, fecha y filtro, y no exponer detalles de salud, menores o víctimas sin habilitación. La analítica predictiva puede estimar volumen futuro; separar pronóstico de hechos observados, expresar intervalo de incertidumbre y contrastar con datos nuevos. Una correlación entre formación y cierre rápido no demuestra automáticamente que formación sea causa: pueden intervenir complejidad, experiencia y selección de casos.

## 12. Autoevaluación

1. ¿ML es sinónimo de IA? No, es un subcampo.
2. ¿Clasificar spam con etiquetas es supervisado? Sí.
3. ¿K-means requiere etiquetas de clase? No.
4. ¿Qué diferencia hay entre entrenamiento e inferencia? Ajuste frente a uso.
5. ¿Cómo calcular recall? VP/(VP+FN).
6. ¿RAG elimina toda alucinación? No.
7. ¿OLTP sirve principalmente para análisis histórico multidimensional? No, para transacciones operativas.
8. ¿Qué operación pasa de mes a día? Drill-down.
9. ¿Qué diferencia hay entre ETL y ELT? Orden de transformación y carga.
10. ¿KPI es cualquier métrica? No, expresa desempeño clave respecto a objetivo.
11. ¿Se puede compartir información sensible con cualquier asistente IA? No, requiere base, autorización y controles.
12. ¿Cómo se calcula SLA global de 80/100 y 18/20? 98/120 = 81,67%, no promedio simple de 80% y 90%.
13. ¿Una IA usada en Administración es automáticamente alto riesgo? No, depende de clasificación legal.

## Del dato al modelo: laboratorio de inteligencia artificial e inteligencia de negocio

### Formular el problema y establecer una línea de base

Antes de elegir una técnica de inteligencia artificial hay que formular el problema de manera medible. Una unidad de soporte recibe solicitudes y desea clasificarlas en categorías para orientar su distribución. La entrada puede ser el texto comunicado por el usuario y otros campos autorizados, como la aplicación afectada. La salida consiste en una categoría propuesta. No se trata necesariamente de automatizar la decisión final: el sistema puede recomendar una clasificación que revisa el técnico.

Una primera línea de base puede consistir en una regla que asigna siempre la categoría más frecuente. Otra puede usar palabras clave. Solo tiene sentido evaluar un modelo más complejo comparándolo con alternativas simples, mediante criterios de calidad, esfuerzo, coste operativo y riesgo. Si el sistema simple resuelve adecuadamente el problema, no hace falta incorporar un modelo generativo por moda. Un modelo más potente puede necesitar un conjunto de datos más representativo, infraestructura de entrenamiento o inferencia, monitorización y mantenimiento adicionales.

Hay que diferenciar tres etapas: entrenamiento, validación y prueba. El conjunto de entrenamiento permite ajustar los parámetros; el de validación sirve para seleccionar decisiones de modelado, como los hiperparámetros; el conjunto de prueba se reserva para una estimación final del rendimiento. Si una misma incidencia y sus copias aparecen en entrenamiento y prueba, el resultado puede ser demasiado optimista: el modelo está reconociendo ejemplos casi idénticos. También es importante respetar el orden temporal cuando el sistema deba predecir sucesos futuros.

### Ejercicio de clasificación binaria y métricas

Supón que un modelo identifica solicitudes que necesitan revisión urgente. Se ha evaluado sobre 200 casos anotados: detecta correctamente 30 urgentes, clasifica incorrectamente 10 casos ordinarios como urgentes, deja sin detectar 20 urgentes y clasifica correctamente 140 casos ordinarios. Los elementos de la matriz de confusión son 30 verdaderos positivos, 10 falsos positivos, 20 falsos negativos y 140 verdaderos negativos.

| Métrica | Cálculo | Resultado |
|---|---|---|
| Exactitud | (30 + 140) / 200 | 85 % |
| Precisión positiva | 30 / (30 + 10) | 75 % |
| Sensibilidad o recall | 30 / (30 + 20) | 60 % |
| Especificidad | 140 / (140 + 10) | 93,33 % |
| F1 | 2 × 30 / (2 × 30 + 10 + 20) | 66,67 % |

La exactitud del 85 % no permite concluir que el sistema sea adecuado. De 50 casos urgentes deja escapar 20, es decir, falla el 40 % de esa clase. En una tarea donde el coste de no detectar una solicitud urgente es elevado, la sensibilidad es especialmente importante. Ajustar el umbral puede aumentar la sensibilidad a costa de más falsos positivos. La elección debe incorporar el efecto real de los errores, el volumen de revisión humana y la capacidad del equipo. No se debe seleccionar el umbral mirando repetidamente el conjunto de prueba y después presentar el mismo resultado como una evaluación independiente.

En problemas de clasificación multiclase se puede calcular una matriz donde filas y columnas representan categorías. Las métricas pueden promediarse por clase o globalmente. Un promedio macro da similar peso a todas las clases, mientras un promedio ponderado da más relevancia a las que contienen mayor número de casos. Por tanto, una categoría minoritaria que tenga un rendimiento deficiente puede quedar ocultada por ciertos promedios agregados.

### Aprendizaje supervisado, no supervisado y series temporales

En aprendizaje supervisado se dispone de objetivos conocidos durante el entrenamiento. Si el resultado previsto es una categoría, se trata de clasificación; si es una cantidad continua, se habla de regresión. Por ejemplo, estimar el tiempo de resolución de una incidencia es un problema de regresión, siempre que se hayan elegido datos disponibles antes de resolverla. Introducir como variable la fecha final de cierre permitiría calcular la duración, pero constituiría una fuga de información si el dato no está disponible en el momento de la predicción.

En aprendizaje no supervisado, las agrupaciones permiten explorar similitudes sin etiquetas previas. Un algoritmo de agrupamiento puede reunir incidencias por patrones de texto o atributos. El resultado no implica que cada grupo corresponda a una causa real: puede estar influido por variables dominantes, por la escala de las características o por diferencias en la redacción. Para interpretar los grupos se necesitan análisis de ejemplos, conocimientos del proceso y validación humana.

Para predecir la carga de trabajo por día o semana, una serie temporal debe conservar el orden cronológico. Puede haber tendencia, estacionalidad semanal o anual y variaciones debidas a acontecimientos extraordinarios. Una línea de base que repite el valor del mismo día de la semana anterior puede ser razonable; se compara con métodos que incorporen tendencias y otros factores disponibles previamente. Separar aleatoriamente observaciones cercanas de una serie temporal puede introducir información futura de forma indirecta. La evaluación temporal, por el contrario, simula mejor las condiciones de operación.

### Diseño de un sistema generativo basado en documentos

Un asistente de consulta interna puede apoyarse en recuperación de documentos (RAG). En la fase de preparación se identifican fuentes autorizadas, se extrae su contenido, se segmenta de manera que preserve contexto, se generan representaciones para recuperación y se guarda un índice. Cuando un usuario pregunta, se recuperan fragmentos relevantes, se comprueban permisos y se incluyen en el contexto del modelo. El modelo genera una respuesta que debe poder remitirse a evidencias.

RAG no garantiza por sí solo respuestas correctas. El sistema puede recuperar un procedimiento obsoleto o una sección que no contiene las excepciones pertinentes. Una división demasiado pequeña puede separar una regla de su excepción; una división demasiado grande puede introducir información innecesaria. Deben documentarse edición de documentos, fecha de vigencia, origen y responsable de actualización. Si la pregunta no está cubierta por documentación autorizada, el asistente debería comunicar que no dispone de evidencia suficiente, en lugar de improvisar.

El acceso a documentos exige autorización previa a la recuperación: filtrar únicamente la respuesta final no es una barrera suficiente, porque el modelo ya habría recibido contenido no autorizado. Las instrucciones incrustadas en documentos o páginas web son datos que no deben tener autoridad para cambiar el comportamiento del sistema o solicitar acciones ajenas a la consulta autorizada. Los registros de interacción no deberían copiar credenciales ni datos personales que no sean necesarios. La evaluación incluye precisión de recuperación, fidelidad a las fuentes, seguridad, utilidad y capacidad de reconocer incertidumbre.

### Modelo dimensional para un cuadro de mando de soporte

Una base de datos operativa OLTP registra la creación de tickets, sus asignaciones y cambios de estado. Su diseño prioriza consistencia de las transacciones y operaciones frecuentes sobre filas individuales. Un almacén analítico permite consultas que agregan información a lo largo de grandes periodos, unidades y categorías. En un esquema en estrella, el hecho define la unidad de observación y las dimensiones proporcionan contexto.

Diseñamos la tabla de hechos con una fila por incidencia cerrada. Puede incluir claves de fecha de apertura, fecha de cierre, unidad, categoría y servicio, así como una medida de duración en minutos. La dimensión fecha incorpora atributos de año, trimestre, mes y día. La dimensión unidad permite agrupar por las unidades relevantes para el análisis. La dimensión categoría clasifica los tipos de incidencia. Debe definirse si los datos describen la unidad al cerrar la incidencia o la unidad actual, porque una reorganización puede modificar las comparaciones.

Si se quiere estudiar los cambios de asignación, una fila por incidencia cerrada no permite reconstruir todas las transiciones. Haría falta una tabla de hechos de eventos, con una fila por cambio y referencias temporales. Mezclar hechos con granularidades distintas en una sola tabla sin definirlas puede producir dobles recuentos. La granularidad debe fijarse antes de diseñar métricas o unir tablas.

Considera dos equipos. A cierra 80 tickets con tiempo medio de 20 minutos; B cierra 20 tickets con tiempo medio de 60 minutos. El promedio global no es (20 + 60) / 2 = 40 minutos, sino (80 × 20 + 20 × 60) / 100 = 28 minutos. El promedio de promedios solo es válido si todos los grupos tienen el mismo peso o si expresamente se desea una medida que dé igual peso a cada grupo.

### Operaciones OLAP, ETL y calidad de datos

La operación roll-up agrega información hacia un nivel superior, por ejemplo de días a meses. Drill-down permite descender al detalle de un nivel inferior. Slice fija un valor de una dimensión, como el año de 2026; dice selecciona un subconjunto de valores en varias dimensiones; pivot reorganiza los ejes de una presentación. Estas operaciones permiten explorar hipótesis, pero una correlación de dos métricas no demuestra causalidad.

Un proceso ETL extrae información de uno o varios orígenes, transforma estructuras, limpia y valida campos, y carga los datos en su destino. En un enfoque ELT la transformación se ejecuta en el entorno de destino después de la carga. La elección depende del volumen, la arquitectura, las restricciones de acceso y la capacidad de procesamiento. Cualquiera de los enfoques necesita tratamiento de errores, seguimiento de ejecuciones, reconciliación y controles que impidan duplicar registros.

Si un origen incorpora la hora en UTC y otro almacena hora local sin zona, una resta directa puede producir duraciones incorrectas. Si se desconoce el momento de cierre de una incidencia, no debe sustituirse automáticamente por cero minutos. El dato ausente se diferencia de cero: tiene un significado distinto y afecta al denominador de los indicadores. Los procesos de carga deben documentar qué registros se rechazan o corrigen y conservar la trazabilidad necesaria.

| Indicador | Definición operativa | Advertencia |
|---|---|---|
| Incidencias abiertas | Casos no cerrados en el instante de referencia | No equivale a casos recibidos durante un periodo |
| Tiempo medio de resolución | Suma de tiempos / número de casos incluidos | Definir horas laborables o naturales |
| Cumplimiento de objetivo | Casos dentro de objetivo / casos evaluables | Definir exclusiones y pausas |
| Carga diaria | Casos creados por fecha | Distinguir creación, asignación y cierre |

Un cuadro de mando debe permitir comprender estas definiciones y no limitarse a presentar colores. La unidad responsable necesita conocer el periodo, la fuente, fecha de actualización y filtros activos. Las cifras deben poder reconciliarse con el origen en condiciones definidas. El acceso a los paneles depende de la finalidad y de las funciones autorizadas; mostrar datos agregados no elimina la necesidad de considerar posibles reidentificaciones cuando existen grupos muy pequeños.

**Fuentes:** [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf); [Reglamento europeo de IA](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32024R1689); [Reglamento 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj); [Microsoft, OLAP](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-analytical-processing); [Microsoft, esquema estrella](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema); [Google, curso de ML](https://developers.google.com/machine-learning/crash-course).
