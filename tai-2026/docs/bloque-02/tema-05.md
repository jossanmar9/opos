# Tema 5. SGBD relacionales, orientados a objetos y NoSQL

**Programa:** sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL; características y componentes.

## 1. Datos, bases de datos y SGBD

Una base de datos (BD) es conjunto organizado de datos persistentes y relacionados según un modelo. El sistema gestor de bases de datos (SGBD, DBMS) es software que permite definir, manipular, consultar, controlar y administrar esas bases. Una hoja de cálculo o archivos CSV pueden almacenar datos, pero no ofrecen necesariamente transacciones, concurrencia, integridad referencial, recuperación y seguridad de un SGBD.

Un SGBD proporciona abstracción e independencia, acceso concurrente, control de integridad, gestión del catálogo, recuperación ante fallos, autoridad de acceso y optimización de consultas. La redundancia controlada puede mejorar disponibilidad/rendimiento, pero redundancia sin control genera inconsistencias. Los datos pueden ser estructurados, semiestructurados (JSON, XML) y no estructurados (textos, imágenes en sentido lógico). El modelo elegido depende de relaciones, consultas, consistencia, volumen y operación.

## 2. Arquitectura y componentes

La arquitectura ANSI/SPARC distingue nivel externo (vistas de usuarios), conceptual (estructura lógica global) e interno (organización física). Independencia lógica permite modificar esquema conceptual minimizando impacto a vistas/aplicaciones; independencia física cambiar almacenamiento e índices sin alterar esquema lógico visible. No son absolutas: migraciones pueden exigir adaptación.

| Componente | Función |
|---|---|
| Catálogo/diccionario | Metadatos de tablas, columnas, permisos, restricciones y estadísticas |
| Procesador de consultas | Analiza sintaxis, valida, reescribe, optimiza y ejecuta |
| Optimizador | Elige plan según costes estimados, índices y estadísticas |
| Gestor de almacenamiento | Páginas, archivos, buffers y métodos de acceso |
| Gestor de transacciones | Atomicidad, consistencia y aislamiento según garantías |
| Control de concurrencia | Bloqueos, versiones, detección de conflictos |
| Recuperación | Registro de cambios, checkpoints, restauración |
| Seguridad | Autenticación, roles, permisos, auditoría |
| Interfaces/controladores | Conexiones de clientes y API (JDBC, ODBC, drivers nativos) |

Un cliente se conecta a servidor mediante protocolo de base de datos, autentica y envía consulta. El analizador comprueba gramática y referencias; el optimizador compara planes (lectura secuencial, índice, tipos de join); el ejecutor procesa operadores y gestor de buffers recupera páginas. El plan óptimo depende de volumen, distribución, estadísticas y recursos. No todo índice resulta útil: si se lee gran parte de tabla, recorrido secuencial puede ser mejor.

Una BD embebida puede compartir proceso con aplicación (SQLite); un SGBD cliente-servidor opera como servicio independiente (PostgreSQL, MariaDB, MySQL, SQL Server, Oracle). Una instancia ejecuta motor y recursos; la relación instancia/base/esquema depende de producto. JDBC es API Java para acceso a datos; ODBC es interfaz estándar de conectividad, no lenguajes de consultas.

## 3. Modelo relacional

El modelo de E. F. Codd organiza información en relaciones (tablas en aproximación práctica), tuplas (filas), atributos (columnas) y dominios. Una relación matemática no tiene filas duplicadas ni orden intrínseco; una consulta SQL puede producir duplicados y no garantiza orden sin ORDER BY. El grado es número de atributos, cardinalidad número de tuplas; no confundir con cardinalidad de relaciones del modelado ER.

| Clave o restricción | Concepto |
|---|---|
| Superclave | Conjunto de atributos que identifica unívocamente tupla |
| Candidata | Superclave mínima |
| Primaria | Candidata elegida como identificador |
| Alternativa | Candidata no elegida |
| Ajena/foránea | Referencia a clave admitida de otra relación o misma |
| Compuesta | Formada por más de un atributo |
| NOT NULL | Impide valor nulo |
| UNIQUE | Restringe unicidad según semántica del SGBD |
| CHECK | Comprueba condición según lógica SQL |
| DEFAULT | Valor por defecto si procede |

La clave primaria es única y no nula; puede ser natural (DNI válido en contexto, con precaución) o artificial (identificador interno). Una clave foránea puede admitir nulos si no se restringe y referencia valor existente cuando corresponde. Integridad de entidad protege identificación; referencial mantiene relaciones; de dominio restringe valores. Acciones ante borrado/actualización incluyen RESTRICT, NO ACTION, CASCADE, SET NULL y SET DEFAULT según motor. CASCADE no debe activarse sin analizar efectos.

Ejemplo: CENTRO(id, nombre) e INCIDENCIA(id, centro_id, fecha, estado). Clave de INCIDENCIA es id y centro_id referencia CENTRO. Una incidencia sin centro válido no debe insertarse si existe restricción. Para consultar centros sin tickets, LEFT JOIN permite incluirlos. En relación muchos a muchos entre USUARIO y GRUPO se crea tabla de enlace con claves foráneas y combinación única.

### Álgebra relacional y SQL

Selección filtra filas; proyección elige columnas; producto cartesiano combina todas las parejas; unión, diferencia e intersección requieren compatibilidad; join combina filas por condición; renombrado cambia identificadores. SQL es declarativo: expresa qué resultado se desea, motor decide cómo obtenerlo. DDL define objetos (CREATE, ALTER, DROP); DML manipula (INSERT, UPDATE, DELETE); DQL se usa didácticamente para SELECT; DCL gestiona derechos (GRANT, REVOKE); TCL controla transacciones (COMMIT, ROLLBACK, SAVEPOINT). Clasificación puede variar por fuente.

```sql
CREATE TABLE centro (
  id INTEGER PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL
);
CREATE TABLE incidencia (
  id INTEGER PRIMARY KEY,
  centro_id INTEGER REFERENCES centro(id),
  estado VARCHAR(20) NOT NULL
);
SELECT c.nombre, COUNT(i.id) AS tickets
FROM centro c LEFT JOIN incidencia i
  ON i.centro_id = c.id
GROUP BY c.id, c.nombre;
```

COUNT(i.id) cuenta incidencias existentes, a diferencia de COUNT(*) que cuenta también fila extendida con nulos del LEFT JOIN. NULL expresa valor desconocido/no aplicable, no cero ni cadena vacía; IS NULL comprueba nulos y comparaciones ordinarias con NULL producen UNKNOWN en lógica SQL. Vistas encapsulan consulta; vistas materializadas conservan resultado y requieren actualización según motor. El diseño y SQL avanzado se desarrollarán en bloque III.

## 4. Normalización y diseño

Normalizar reduce anomalías. Si cada fila de ticket repite nombre y teléfono de centro, cambiar datos de centro obliga modificar múltiples filas; borrar último ticket puede eliminar información del centro. Separar relaciones según dependencias mejora integridad. Una dependencia funcional X → Y significa que igual X determina igual Y.

Primera forma normal: atributos con valores atómicos respecto al modelo. Segunda: 1FN y ningún atributo no primo depende parcialmente de una clave candidata compuesta. Tercera: para dependencias funcionales no triviales X → A, X es superclave o A es atributo primo (forma formal simplificada). BCNF exige determinante superclave. El tema III.1 profundizará en normalización, dependencias y descomposición sin pérdida.

La desnormalización introduce redundancia deliberada para facilitar cierto acceso con medidas de consistencia. No es necesariamente error si existe justificación y control. Los modelos analíticos suelen usar dimensiones y hechos para rendimiento y comprensión, no el mismo diseño transaccional.

## 5. Transacciones y concurrencia

Una transacción es unidad lógica de trabajo. ACID: atomicidad (todo o nada), consistencia (mantiene invariantes si operaciones/reglas son correctas), aislamiento (control de interferencias concurrentes), durabilidad (commit persiste según garantías y configuración). Un traspaso entre cuentas exige débito y crédito juntos; si una parte falla, rollback evita estado intermedio inconsistente.

COMMIT confirma; ROLLBACK deshace cambios no confirmados; SAVEPOINT permite rollback parcial. Autocommit confirma sentencias según configuración. No asumir que todas las DDL son transaccionales en todos los gestores. Los registros de escritura anticipada (WAL/redo) guardan cambios antes de páginas según diseño; checkpoints acotan recuperación; undo permite revertir o mantener versiones según motor. Replicación no equivale a backup.

| Anomalía | Descripción |
|---|---|
| Lectura sucia | Leer cambio no confirmado |
| Lectura no repetible | Una fila cambia entre dos lecturas |
| Fantasma | Cambia conjunto de filas de una consulta por predicado |
| Actualización perdida | Cambio de una transacción sobrescribe otro indebidamente |
| Write skew | Transacciones modifican filas distintas violando una regla conjunta |

Los niveles estándar SQL incluyen READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ y SERIALIZABLE. A mayor aislamiento suele aumentar coordinación o posibilidad de conflicto/reintento. Los motores no implementan exactamente igual cada nivel: PostgreSQL trata Read Uncommitted como Read Committed y su Repeatable Read evita fantasmas en su implementación MVCC, pero aún puede permitir anomalías de serialización. Serializable exige resultado equivalente a alguna ejecución serial, aunque transacciones deben poder reintentarse ante abortos.

Bloqueo compartido permite lecturas compatibles según motor; exclusivo impide operaciones incompatibles. Interbloqueo aparece cuando transacciones esperan circularmente. El gestor puede detectar y abortar víctima; aplicar orden consistente y transacciones breves reduce conflictos. MVCC (control multiversión) permite que transacciones vean versiones apropiadas a sus snapshots y reduce contención de lecturas/escrituras. No elimina todos los bloqueos ni todos los conflictos.

## 6. Índices, rendimiento y administración básica

Un índice es estructura adicional que permite localizar datos sin recorrer todo conjunto. B-tree/B+ son útiles para igualdad, rango y ordenación según condiciones; hash favorece igualdad; índices espaciales o de texto se especializan. Un índice compuesto (a,b) suele ser más eficaz si condiciones aprovechan columnas iniciales, con variantes y optimizaciones específicas de motor. Índices únicos imponen unicidad en términos concretos; índices parciales cubren subconjunto; índices de expresión operan sobre resultado calculado.

Un índice acelera ciertas lecturas pero consume almacenamiento y mantenimiento en INSERT, UPDATE, DELETE. EXPLAIN describe plan; EXPLAIN ANALYZE en motores como PostgreSQL ejecuta consulta para medir, por lo que cuidado con operaciones que modifican datos. Revisar estadísticas, tipos compatibles, selectividad, consultas y joins. No indexar todas las columnas indiscriminadamente. Un recorrido de índices con baja selectividad puede ser peor que uno secuencial.

Seguridad exige autenticación, permisos según roles, cifrado en tránsito y en reposo cuando procede, auditoría, minimización y gestión de secretos. Inyección SQL surge al introducir entrada no confiable como estructura de sentencia. Consultas parametrizadas separan valores de código; validación y mínimo privilegio complementan. No usar cuenta administradora para aplicación habitual.

Tipos de copia lógica (exporta objetos/datos) y física (archivos/bloques según motor) difieren en restauración y compatibilidad. Copia consistente requiere coordinación con motor, especialmente si está activo. Réplicas síncronas/asíncronas difieren en confirmación y tolerancia a pérdida; réplica no elimina necesidad de copias históricas. Recuperación a punto temporal (PITR) usa copia base y logs según producto. La administración detallada se trata en bloque IV.

## 7. SGBD orientados a objetos

Un modelo orientado a objetos persiste objetos con identidad, estado y comportamiento asociado a tipos/clases; admite relaciones por referencias, encapsulación, herencia y objetos complejos según sistema. El identificador de objeto (OID) no tiene por qué equivaler a clave natural. Un objeto puede conservar identidad aunque cambien atributos. Resulta atractivo en dominios con estructuras complejas y navegación por referencias (CAD, modelos científicos, objetos de aplicaciones), con limitaciones de ecosistema, estándares, consultas ad hoc y portabilidad según producto.

Un SGBD objeto-relacional amplía modelo relacional con tipos definidos por usuario, colecciones, herencia o capacidades de objetos según motor; PostgreSQL se describe como objeto-relacional. ORM (Object-Relational Mapping) transforma objetos de aplicación a tablas (Hibernate, Entity Framework, SQLAlchemy como ejemplos); no convierte motor relacional en base nativamente orientada a objetos. La impedancia objeto-relacional se refiere a diferencias entre grafos de objetos y relaciones. ORM puede simplificar acceso, pero ocultar consultas costosas (problema N+1) y requerir diseño transaccional explícito.

## 8. NoSQL: familias y características

NoSQL agrupa modelos no exclusivamente relacionales. No significa ausencia de lenguaje de consulta, de esquema o de transacciones. Muchos sistemas admiten validación, índices, transacciones y distintos niveles de consistencia. La elección depende de patrón de acceso y garantías, no de moda.

| Familia | Organización | Aplicaciones y ejemplos |
|---|---|---|
| Clave-valor | Clave a valor opaco o estructura | Caché y sesiones; Redis |
| Documental | Documentos JSON/BSON y otros | Catálogos, perfiles; MongoDB |
| Columnas anchas | Filas/claves y familias o columnas dispersas | Ingesta distribuida; Cassandra |
| Grafos | Nodos, aristas, propiedades | Relaciones, rutas; Neo4j |
| Especializada | Temporal, búsqueda, vectorial, etc. | Métricas; búsquedas; similitud |

Una base documental puede incrustar datos relacionados para lectura conjunta o referenciarlos para independencia y actualización. Un documento de incidencia puede contener categoría y lista de comentarios; si se repiten datos de centros, existe riesgo de desactualización. Diseñar según patrones de consulta y cardinalidades; tamaño de documentos y operaciones atómicas dependen de producto. Una tienda clave-valor facilita obtener sesión por ID; una de grafos facilita explorar conexiones multilaterales.

El término columnas anchas no equivale a almacenamiento columnar analítico. Cassandra usa modelo de particiones y clustering; Parquet y almacenes columnar analíticos optimizan lectura de columnas, con otros objetivos. Una base vectorial almacena embeddings y realiza búsqueda por similitud, que puede combinarse con filtros y otras consultas; la similitud matemática no garantiza verdad ni autorización de acceso.

## 9. Distribución, CAP y consistencia

Escalado vertical amplía recursos; horizontal añade nodos. Replicación mantiene copias; particionado divide datos por criterio/rango/hash, sharding distribuye fragmentos entre nodos. Una mala clave de partición puede generar hotspots. Consistencia de réplica define qué valores se observan; no confundir C de CAP con consistencia ACID de invariantes.

El teorema CAP indica que, ante partición de red, un sistema distribuido no puede garantizar simultáneamente consistencia fuerte en el sentido de CAP y disponibilidad de todas las solicitudes a nodos no fallidos. No es elegir dos de tres permanentemente. Sin partición hay compromisos de latencia y coordinación; bajo partición se decide rechazar/esperar para consistencia o responder con potencial divergencia.

Consistencia eventual significa que, sin nuevas actualizaciones y bajo condiciones del sistema, réplicas convergen. Garantías adicionales incluyen lectura de tus propias escrituras, consistencia causal y consistencia linealizable. BASE (Basically Available, Soft state, Eventually consistent) es descripción histórica de enfoques relajados, no requisito universal NoSQL. Un quórum de lectura/escritura puede mejorar garantías: si N=3, R=2, W=2, R+W>N asegura intersección en modelo de quórums, pero no garantiza por sí solo linealizabilidad (dependen protocolo, versiones y fallos).

## 10. Diseño, ejecución y protección de datos: desarrollo práctico

### Del modelo conceptual al lógico y físico

El modelo entidad-relación abstrae objetos, atributos y relaciones antes de elegir tecnología. Una entidad representa un tipo de objeto del dominio; una instancia es un ejemplar. Una entidad fuerte se identifica por atributos propios; una débil depende de entidad propietaria para identificación. Un atributo puede ser compuesto (dirección con campos), multivaluado (varios teléfonos) o derivado (edad calculada desde fecha de nacimiento). No toda noción del modelo conceptual debe convertirse en una columna; almacenar un dato derivable puede introducir incoherencias si no se controla actualización.

La cardinalidad máxima expresa cuántas instancias pueden relacionarse, y participación mínima si relación es opcional u obligatoria. En relación 1:N entre Centro e Incidencia, cada incidencia pertenece a un centro y cada centro puede tener cero o muchas incidencias. Se traslada una clave del centro como FK a Incidencia; si relación es obligatoria, no admite null. En N:M entre Incidencia y Técnico, una tabla Asignación contiene claves de ambas, y atributos propios como fecha y rol. Para relación 1:1, una FK con UNIQUE asegura que no se repite al otro lado; elegir lado depende de opcionalidad y modelo. Una FK no tiene por qué apuntar solo a clave primaria, sino también a clave candidata sujeta a restricciones admitidas por el SGBD. En relación ternaria no siempre basta con descomponer en relaciones binarias: pueden perderse restricciones y significado de combinación.

Una superclave es conjunto de atributos que identifica inequívocamente tupla, aunque sobren atributos. Una clave candidata es superclave mínima; la primaria es una candidata elegida, otras se definen como alternativas. Claves naturales llevan significado de negocio; artificiales o sustitutas se generan para identificar sin depender de datos variables. Un identificador sintético no elimina necesidad de unicidad de negocio (por ejemplo código único de centro). Una FK compuesta referencia combinación, no implica que cada componente exista independientemente. Acciones referenciales como RESTRICT/NO ACTION, CASCADE, SET NULL o SET DEFAULT requieren diseño del efecto: eliminar centro no debe borrar automáticamente miles de incidencias históricas salvo razón y autorización. Un sistema puede usar borrado lógico con estado, pero debe gestionar integridad y reglas de retención.

### La teoría relacional aplicada a consultas

Una relación matemática es conjunto de tuplas, sin orden inherente ni duplicados. SQL opera frecuentemente con semántica multiconjunto; SELECT DISTINCT elimina duplicados de proyección. SELECT sin ORDER BY no garantiza orden aun cuando ejecuciones parezcan iguales. Selección de álgebra relacional filtra filas, proyección elige atributos; unión, intersección y diferencia operan sobre relaciones compatibles. Producto cartesiano combina cada tupla izquierda con cada derecha; en ausencia de filtro, 100 centros por 200 técnicos dan 20 000 combinaciones. Join combina bajo condición. Inner join descarta no coincidentes; left join conserva filas de izquierda con null para columnas derechas sin coincidencia. Una condición sobre tabla derecha situada en WHERE puede eliminar las filas extendidas con null y cambiar el efecto buscado.

Supóngase Centro(id,nombre) e Incidencia(id,centro_id,estado). Para contar incluidas entidades sin incidencias, se parte de Centro LEFT JOIN Incidencia ON Centro.id=Incidencia.centro_id y agrupa por centro. COUNT(Incidencia.id) cuenta incidencias realmente asociadas; COUNT(*) podría devolver 1 para centros sin coincidencia debido a fila extendida. Para calcular centros con más de diez incidencias, HAVING COUNT(Incidencia.id)>10 filtra grupos; WHERE filtra filas de entrada. SQL usa lógica de tres valores ante NULL: estado = NULL no expresa correctamente comprobación de ausencia, se utiliza IS NULL. NOT IN con valores nulos puede producir resultado inesperado; NOT EXISTS suele expresar explícitamente ausencia correlacionada. Un CHECK puede permitir resultado desconocido según SQL, por lo que NOT NULL se combina para obligatoriedad.

### Dependencias funcionales y normalización avanzada

Se dice que X determina Y (X → Y) si en toda instancia válida, dos filas que coinciden en X coinciden en Y. No basta observar un fichero de prueba; depende de semántica. En Matricula(alumno_id,curso_id,nombre_alumno,titulo_curso,nota), clave compuesta alumno_id+curso_id; alumno_id determina nombre, curso_id determina título. Hay dependencias parciales y el diseño viola 2FN. Se separan Alumno, Curso y Matricula(alumno_id,curso_id,nota). Si Alumno tiene localidad_id y nombre_localidad, y localidad_id determina nombre_localidad, aparece dependencia transitiva desde alumno_id a nombre_localidad; separar Localidad reduce anomalías. No se debe conservar nombre de localidad como redundancia sin justificación.

3FN, en formulación general, exige que para toda dependencia funcional no trivial X → A, X sea superclave o A atributo primo (pertenece a alguna clave candidata). BCNF elimina la segunda excepción: todo determinante no trivial debe ser superclave. Una descomposición debe buscar reunión sin pérdida (natural join recupera información válida sin generar filas espurias) y preservación de dependencias cuando posible. BCNF puede exigir sacrificar preservación local de alguna dependencia; no aplicar transformaciones de manera mecánica. 4FN trata dependencias multivaluadas independientes: si persona tiene varios idiomas y aficiones sin relación entre ambos, guardar combinaciones multiplica filas; se crean relaciones PersonaIdioma y PersonaAficion. 5FN aborda ciertas dependencias de reunión. La desnormalización intencionada para informes o latencia exige mecanismo de actualización y verificación, coste de espacio y análisis de anomalías.

### De una sentencia a su plan de ejecución

El motor analiza sintaxis y resuelve entidades, permisos y tipos; reescribe consultas según reglas y genera plan mediante optimizador. Estima cardinalidades con estadísticas, selectividad y distribución. Un índice B-tree puede acelerar igualdad y rango, y puede satisfacer orden; un hash se orienta a igualdad. El índice compuesto (centro_id,fecha) facilita búsquedas cuyo predicado y orden aprovechan estructura del motor; no asumir que es igual que (fecha,centro_id). Un índice con columnas suficientes puede permitir resolver consulta sin acceder a filas base en ciertas condiciones. Cada índice tiene coste de escritura, memoria y almacenamiento. Si se recupera gran parte de tabla, lectura secuencial puede resultar más barata que numerosas visitas dispersas por índice.

En join de bucles anidados, por cada fila izquierda se localizan filas derechas; índices favorecen búsquedas pequeñas. Hash join construye tabla hash de un lado y sondea con otro, apropiado para igualdad; merge join combina entradas ordenadas y puede evitar gran cantidad de comparaciones. Cada motor elige variantes. EXPLAIN describe plan estimado; EXPLAIN ANALYZE en motores que lo soportan puede ejecutar la consulta, de modo que usar con prudencia especialmente si modifica datos. Si tiempos elevados coinciden con bloqueos, añadir un índice no necesariamente resuelve espera. Revisar estadísticas, plan, E/S, filas estimadas frente a reales, presión de memoria y concurrencia.

### Transacciones, recuperación y copias

Una transacción que mueve 100 unidades entre dos cuentas debe actualizar débito y crédito como unidad atómica junto a controles de saldo. No basta leer saldo, calcular y escribir sin estrategia concurrente: dos sesiones pueden leer mismo valor y sobrescribir (actualización perdida). Bloqueo, control optimista con versión o actualización atómica son enfoques según motor. Lectura sucia consulta cambio no confirmado; lectura no repetible observa diferente resultado para la misma fila; fantasma introduce o elimina filas que satisfacen predicado. En MVCC cada transacción obtiene vistas apropiadas de versiones de datos; operaciones de escritura pueden bloquear o detectar conflictos. La definición de niveles estándar no obliga a que todos los motores permitan las mismas anomalías adicionales en cada nivel. Aislamiento serializable aproxima ejecución como algún orden serial, no necesariamente evita reintentos; una aplicación contempla abortos y recuperación.

El gestor de recuperación puede usar log de escritura anticipada (WAL): el registro necesario para recuperar cambios se vuelve durable antes de escribir las páginas correspondientes. Checkpoint reduce trabajo de recuperación; no equivale a copia de seguridad. Tras caída puede ser necesario rehacer operaciones confirmadas y deshacer no confirmadas según diseño. Una copia lógica exporta estructuras y datos mediante herramientas; una física conserva páginas y archivos con procedimiento consistente. Recuperación a punto en el tiempo combina copia base y registros posteriores cuando la plataforma lo admite. RPO estima pérdida máxima de datos tolerada; RTO tiempo objetivo de recuperación. Réplica puede replicar borrados o corrupción, y lag implica divergencia temporal. Probar restauración y verificar integridad, cuentas y permisos es esencial.

### Bases de objetos, documentos y distribución

Las bases orientadas a objetos pueden representar identidad persistente, tipos complejos, composición y herencia; la identidad no se confunde con igualdad de valores de atributos. Persistencia por alcance puede conservar objetos referenciados según diseño. Un modelo objeto-relacional añade tipos o estructuras complejas a un sistema relacional; un ORM traduce objetos a tablas, no transforma por sí solo un SGBD en base orientada a objetos. Un ORM puede causar consultas N+1 si por cada una de N entidades ejecuta consulta adicional para relaciones; revisar carga, joins y límites de memoria.

Un documento NoSQL puede incluir líneas de una incidencia o pedido de forma embebida si se consultan juntas y tienen tamaño acotado. Una referencia separada evita duplicar datos compartidos o crecer ilimitadamente. Las bases clave-valor ofrecen operaciones centradas en clave; familias de columnas agrupan datos por claves de partición y diseños de consulta; grafos modelan nodos, aristas y propiedades y favorecen travesías. NoSQL no significa ausencia de esquema, índices ni transacciones; las garantías dependen de tecnología y configuración. Diseñar por patrones de consulta no elimina necesidad de validación y migración de esquemas.

Fragmentación horizontal o sharding reparte filas; vertical divide columnas o conjuntos de funciones. Una clave de partición debe equilibrar carga y servir consultas; usar una clave que crece de forma monótona puede crear punto caliente en ciertas estrategias. Replicación primaria-réplicas usa líder para determinadas escrituras; replicación sin líder emplea otras reglas de coordinación. En un esquema de quórums, N réplicas, W confirmaciones de escritura y R lecturas, R+W>N puede asegurar solapamiento si se cumplen supuestos, pero no garantiza automáticamente consistencia linealizable. Particiones de red obligan al sistema a elegir comportamiento: rechazar o esperar operaciones que no pueden satisfacerse consistentemente, o seguir ofreciendo respuestas que podrían divergir. CAP se refiere a consistencia linealizable, disponibilidad en sentido técnico y tolerancia a particiones, no a cualquier significado coloquial de esos términos.

### Control de acceso, operación y auditoría

Se asignan cuentas individuales o identidades de servicio y privilegios mínimos. Una aplicación de consulta no necesita DDL ni permisos de superusuario. Vistas y seguridad por fila pueden limitar exposición; exportaciones, consultas ad hoc y logs también se protegen. Las consultas parametrizadas separan código de datos y evitan concatenar entrada como SQL. No confundir parametrizar valores con permitir cualquier nombre de columna: identificadores dinámicos deben validarse y controlarse por otros medios. El cifrado en tránsito reduce exposición en red y el de disco protege medios en ciertas situaciones; no impiden que una cuenta autorizada lea indebidamente datos. Auditoría registra operaciones pertinentes con identidad, instante y resultado, con retención y acceso controlados. La administración incluye catálogo e inventario, versiones soportadas, copias, mantenimiento de estadísticas, supervisión de espacio, bloqueos y consultas, y cambios probados con posibilidad de reversión.

### Ejemplo integrado de elección de persistencia

Una administración requiere registrar solicitudes con identificador, solicitante, clase, estado y movimientos históricos. Un SGBD relacional permite declarar claves y restricciones, relacionar tablas y garantizar transacciones al cambiar estado y registrar evento. Los adjuntos grandes pueden quedar en almacenamiento de objetos autorizado con metadatos y referencias controladas en base de datos. El sistema ha de coordinar creación y borrado para evitar referencias a objetos ausentes o archivos huérfanos. Que existan dos servicios persistentes no implica transacción atómica entre ambos: se diseñan estados intermedios, reintentos, reconciliación y controles de integridad.

Para búsqueda de texto completo puede utilizarse un índice especializado alimentado desde fuente de verdad. Una actualización confirmada en base relacional no implica disponibilidad inmediata en índice secundario; debe evaluarse cuánto retraso admite el proceso. Las estadísticas mensuales se pueden extraer a un sistema analítico sin sobrecargar transacciones. Si el mismo centro figura en varios documentos con nombre variable, mantener referencia a un maestro reduce duplicación incoherente. Una caché clave-valor facilita recuperar información frecuente, pero necesita caducidad e invalidación cuando se actualiza fuente; almacenar autorizaciones en caché requiere evaluar revocaciones y seguridad.

La decisión no depende del volumen por sí solo. Hay sistemas relacionales distribuidos y sistemas NoSQL de pequeña escala. Preguntas de diseño: ¿qué restricciones deben cumplirse de inmediato?, ¿qué consultas son prioritarias?, ¿cómo se relacionan los datos?, ¿qué ocurre si se interrumpe comunicación?, ¿cómo se ajusta capacidad?, ¿puede restaurarse a una hora concreta?, ¿qué tecnología domina el equipo? Para evaluar una alternativa se prepara carga representativa con lecturas y escrituras, datos de prueba sin información real innecesaria, condiciones de error y tareas de administración. Se comparan latencias de percentiles, integridad, coste operativo, recuperación, permisos y documentación; una cifra de rendimiento obtenida en una prueba aislada no demuestra superioridad general.

## 11. Lenguaje de datos, integridad, concurrencia y arquitectura de almacenamiento

### Diseño y SQL con restricciones verificables

Consideremos base de datos de soporte con tablas Centro, Técnico, Incidencia y Asignación. Un centro tiene código único, nombre y localidad; un técnico puede atender varios tickets y un ticket varios técnicos; la fecha y rol de asignación pertenecen a relación N:M. Un identificador sintético para incidencia facilita referencias estables, pero el código externo de ticket puede requerir UNIQUE. Conviene usar tipos adecuados: TIMESTAMP con convención de zona horaria, DECIMAL para cantidades exactas, INT para identificadores bajo capacidad y CHAR/VARCHAR según semántica. Evitar almacenar fecha como texto si se requiere ordenar y validar. Una tabla básica podría declararse (SQL ilustrativo general, algunos detalles varían por motor):

```sql
CREATE TABLE centro (
  id INTEGER PRIMARY KEY,
  codigo VARCHAR(20) NOT NULL UNIQUE,
  nombre VARCHAR(150) NOT NULL
);
CREATE TABLE incidencia (
  id INTEGER PRIMARY KEY,
  centro_id INTEGER NOT NULL,
  estado VARCHAR(20) NOT NULL,
  FOREIGN KEY (centro_id) REFERENCES centro(id),
  CHECK (estado IN ('abierta','cerrada'))
);
```

La clave primaria identifica fila y no admite null; UNIQUE define unicidad y manejo de null depende de semántica y motor. CHECK valida dominio; NOT NULL impide valor desconocido para campo requerido. FK impide centro inexistente, salvo configuraciones o métodos especiales legalmente soportados. La integridad referencial no garantiza que centro sea el correcto para solicitante; la aplicación debe verificar reglas de negocio y autorización. DDL (CREATE, ALTER, DROP) define estructuras; DML (INSERT, UPDATE, DELETE y, según clasificación, consultas) manipula datos, DQL se usa pedagógicamente para SELECT, DCL (GRANT, REVOKE) gestiona privilegios y TCL (COMMIT, ROLLBACK, SAVEPOINT) control transaccional. En DELETE se eliminan filas que cumplan condición, DROP elimina objeto; TRUNCATE tiene semántica y comportamiento transaccional específico de motor y no se confunde con DELETE fila a fila. No ejecutar órdenes destructivas como prueba en producción; revisar alcance, transacción, permisos y respaldos.

Ejemplo de consulta de centros con tickets abiertos, incluidos centros sin ellos:

```sql
SELECT c.id, c.nombre, COUNT(i.id) AS abiertas
FROM centro c
LEFT JOIN incidencia i
  ON i.centro_id = c.id AND i.estado = 'abierta'
GROUP BY c.id, c.nombre
ORDER BY abiertas DESC;
```

Si movemos i.estado='abierta' a WHERE, los centros sin coincidencia se descartan porque condición sobre null no es verdadera. COUNT(i.id) obtiene cero para filas sin incidencia, COUNT(*) daría uno. GROUP BY agrega filas; HAVING filtra grupos; ORDER BY determina orden final. SQL tiene lógica de tres valores: NULL no es cero ni cadena vacía; IS NULL comprueba ausencia, COALESCE devuelve primer valor no nulo, y expresiones con NULL suelen producir desconocido. Una consulta con NOT IN y lista que contiene NULL puede no devolver lo esperado; NOT EXISTS correlacionado permite expresar ausencia según condición. Las vistas encapsulan consulta y pueden limitar exposición según privilegios; una vista materializada almacena resultado y requiere refresco, no necesariamente actualización inmediata. Procedimientos y funciones permiten ejecución en servidor según motor; triggers se disparan en eventos definidos y pueden imponer reglas o auditoría, pero introducen efectos implícitos y deben documentarse.

### Concurrencia y recuperación: casos numéricos

Dos transacciones T1 y T2 actualizan saldo inicial 100. T1 lee 100 y calcula +20; T2 lee 100 y calcula −10. Si escriben resultados 120 y 90 sin control, la última escritura deja 90 en vez de 110. Esto es actualización perdida. Una actualización atómica del tipo saldo=saldo+20 y saldo=saldo−10 bajo garantías del motor, o bloqueo de fila/aislamiento apropiado, evita patrón. En lectura sucia, T1 escribe 120 no confirmado y T2 lo lee; T1 revierte, T2 tomó decisión sobre dato inexistente. En lectura no repetible, T2 lee 100; T1 confirma 120, T2 repite y observa 120. Fantasma afecta conjunto filtrado: T2 busca tickets abiertos; T1 inserta ticket abierto y confirma; repetir consulta muestra fila adicional según nivel. SQL define niveles y anomalías mínimas; motores implementan garantías y excepciones distintas. Por ejemplo, PostgreSQL interpreta Read Uncommitted como Read Committed bajo su modelo, y Repeatable Read usa instantánea con garantías superiores a mínimo estándar en ciertos aspectos, pero puede haber anomalías de serialización. No memorizar nivel como idéntico en todos los productos; contrastar documentación de cada gestor. Serialización puede abortar transacciones conflictivas, responsabilidad de aplicación es reintentar de manera segura, no ignorar error.

El control por bloqueo maneja modos compartido/exclusivo según recurso y motor; muchos lectores pueden coexistir, escritura exige condiciones de exclusividad. Granularidad fila reduce conflictos frente a tabla pero aumenta gestión; escalamiento depende del producto. En interbloqueo T1 bloquea fila A y espera B, T2 bloquea B y espera A; el motor puede detectar ciclo y abortar víctima. Adquirir recursos en orden establecido y mantener transacciones breves reduce riesgo. Control optimista utiliza versión o condición de actualización y detecta si otro cambió fila; no consiste en no verificar concurrencia. MVCC conserva versiones, lectores obtienen vista conforme a aislamiento y escrituras se coordinan; versiones antiguas requieren limpieza (vacuum u otro mecanismo). Un long-running transaction puede retrasar limpieza y consumir almacenamiento. Write-ahead log garantiza que registro de recuperación precede escritura relevante de páginas; un checkpoint reduce trabajo al reinicio. Copia de base en ejecución requiere protocolo de consistencia, no copiar archivos cualquiera mientras cambian. Restore a punto temporal utiliza backup base y logs según motor. Replicación síncrona puede aumentar durabilidad con coste de latencia, asíncrona reduce espera pero posible pérdida reciente tras failover; no se presupone que cualquier réplica sea respaldo. Una recuperación se prueba con validación de datos, roles, índices y servicios dependientes.

### Motores relacionales, orientados a objetos y NoSQL: modelado comparado

En un modelo relacional, una incidencia y sus comentarios pueden almacenarse en tablas con FK y consultas de unión; actualizar comentarios individualmente y obtener integridad relacional es natural. En documento, incidencia contiene array de comentarios para lectura conjunta; si hay miles sin límite, documento puede crecer excesivamente y generar contención o límites, por lo que referencias separadas pueden convenir. En clave-valor, cache de configuración por id facilita recuperación directa pero no consulta relacional arbitraria. En familia de columnas, claves de partición y ordenación diseñadas por patrón de consulta permiten distribuciones y acceso de alto volumen; un sistema wide-column no equivale a almacenamiento columnar analítico relacional, aunque ambos usan término columna. En grafo, nodos Usuario, Grupo y Recurso con aristas pertenece, puede acceder, permite explorar relaciones de autorización; una consulta debe distinguir relación efectiva de mera conectividad y aplicar controles. En objeto persistente, el identificador de objeto puede mantenerse tras cambiar atributos y referencias apuntan a otros objetos; encapsulación/herencia son propias del modelo, y lenguajes y herramientas de consulta varían. Un ORM traduce objetos a relacional y puede optimizar o degradar consultas; no es una BDOO. La elección se basa en restricciones, patrones de acceso, disponibilidad, consistencia, administración, portabilidad, equipo y coste, no solo etiqueta de tecnología.

La partición horizontal reparte filas; la vertical separa columnas/cargas. Replicación mantiene copias y requiere política de coherencia. Una base con líder y seguidores puede enviar lecturas a réplicas atrasadas; read-after-write debe asegurar visibilidad cuando se requiere. Consistencia eventual permite convergencia si se detienen actualizaciones bajo condiciones, no significa que datos sean arbitrarios ni que actualización se pierda por definición. CAP analiza comportamiento en presencia de partición de red; un diseño puede sacrificar disponibilidad de ciertas operaciones para conservar consistencia o responder con posible divergencia, según política. El teorema no dice que en condiciones normales deba escoger solo dos para siempre. La consistencia de ACID (preservación de invariantes si transacciones correctas) no es idéntica a consistencia linealizable de CAP. BASE describe enfoque pedagógico de disponibilidad básica, estado blando y consistencia eventual, no reemplaza garantías especificadas de cada motor.

## 12. Criterios de elección y autoevaluación

Para expedientes con integridad referencial, transacciones y consultas cruzadas, un relacional es buen punto de partida. Para caché de tokens de sesión con expiración puede convenir clave-valor. Para análisis de relaciones complejas, grafo. En muchos sistemas coexisten motores (persistencia políglota), con coste de sincronización, seguridad y operación. Antes de decidir, comprobar requisitos de recuperación, soporte, coste, licencia, interoperabilidad y competencias.

1. ¿Una fila de SQL tiene orden garantizado sin ORDER BY? No.
2. ¿Clave primaria puede incluir varios campos? Sí.
3. ¿Qué diferencia hay entre DDL y DML? Definición versus manipulación.
4. ¿Qué propiedad ACID asegura todo o nada? Atomicidad.
5. ¿MVCC elimina todos los bloqueos? No.
6. ¿Qué diferencia hay entre ORM y SGBD orientado a objetos? Capa de mapeo frente a motor con persistencia de objetos.
7. ¿Qué modelo es apropiado para consultas de conexiones entre nodos? Grafo.
8. ¿CAP impone escoger dos propiedades en todo momento? No, la restricción se manifiesta ante partición.
9. ¿Replicar equivale a copiar respaldo? No.
10. ¿Un índice siempre mejora todas las consultas? No.

**Fuentes:** [PostgreSQL, documentación](https://www.postgresql.org/docs/); [PostgreSQL, aislamiento de transacciones](https://www.postgresql.org/docs/current/transaction-iso.html); [SQLite, documentación](https://sqlite.org/docs.html); [MongoDB, modelado de datos](https://www.mongodb.com/docs/manual/data-modeling/); [Apache Cassandra](https://cassandra.apache.org/doc/latest/); [Neo4j, documentación](https://neo4j.com/docs/).
