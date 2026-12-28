# Tema 1. Modelado de datos y diseño de bases de datos

**Programa:** metodología y reglas del modelado, entidades, atributos y relaciones, diseño conceptual, lógico y físico, modelo relacional y normalización.

## 1. Del problema real al modelo de información

Una base de datos no se diseña comenzando por una lista de pantallas ni por la elección de un producto comercial. Antes de decidir cómo almacenar los datos hay que entender qué hechos deben conservarse, qué restricciones se cumplen en el dominio, quién realiza cada operación y durante cuánto tiempo es necesario reconstruir la historia. Una entidad como Expediente puede cambiar de estado y órgano responsable sin dejar de ser el mismo expediente; por tanto, un identificador estable debe distinguir su identidad de sus propiedades cambiantes.

La primera etapa es la recogida de requisitos. Las entrevistas con usuarios, los reglamentos aplicables, los documentos de entrada, los informes y la observación de procedimientos permiten identificar objetos y reglas. Se registran requisitos funcionales (por ejemplo, asignar un expediente a una unidad), no funcionales (confidencialidad, tiempo de respuesta, disponibilidad) y reglas de negocio (una asignación no puede terminar antes de comenzar). El diccionario de datos documenta significado, dominio, obligatoriedad, fuente, propietario y sensibilidad de cada dato. Si dos departamentos llaman «alta» a hechos diferentes, el modelo debe distinguirlos, en lugar de mezclar semánticas.

El diseño conceptual representa la realidad con independencia de un gestor de bases de datos. El diseño lógico traduce ese modelo a estructuras del paradigma elegido, por ejemplo relaciones y claves. El diseño físico decide tipos concretos, organización de páginas, índices, particiones, tablespaces y parámetros del SGBD. No son tareas aisladas: una restricción conceptual puede descubrirse tarde al ensayar transacciones o consultar datos de prueba. En cada transición se comprueba que las reglas siguen representadas.

La arquitectura ANSI/SPARC distingue esquema externo, conceptual e interno. El externo presenta visiones adaptadas a los usuarios; el conceptual integra la estructura global; el interno se ocupa de almacenamiento. La independencia física significa que sustituir un índice no debería obligar a reescribir las consultas de la aplicación. La independencia lógica busca que una modificación del esquema global no afecte a ciertas vistas externas. No se garantiza independencia completa: cambiar el significado de un dato sí puede exigir adaptación.

## 2. Modelo entidad-relación

Una entidad es un objeto o concepto distinguible sobre el que existe información relevante. Un tipo de entidad describe características comunes; una instancia identifica un objeto particular. Una entidad fuerte dispone de identidad propia. Una débil requiere la clave de su propietaria más un discriminante parcial: una LíneaFactura puede identificarse por número de factura y número de línea si dichos números se reinician para cada factura.

Un atributo representa una propiedad. Puede ser simple (estado), compuesto (dirección desglosada), monovalorado (fecha de nacimiento), multivalorado (varios teléfonos) o derivado (antigüedad calculada desde la fecha de ingreso). No todo atributo compuesto merece descomposición: depende de las consultas y de los requisitos. Si hay que buscar por municipio, un texto de dirección libre dificulta la consulta. Si interesa conservar una antigüedad a una fecha de referencia, almacenar solo la antigüedad actual pierde información o genera inconsistencias al cambiar el tiempo.

El dominio delimita los valores admisibles, no solo el tipo técnico. Un código de estado es una cadena, pero puede restringirse a ABIERTO, EN_CURSO y CERRADO, o referenciar un catálogo. Un valor desconocido no equivale automáticamente a una cadena vacía ni a cero. La presencia de un dato puede depender de una regla: un expediente abierto no tiene necesariamente fecha de cierre. Dicha fecha puede representarse como atributo opcional, con una restricción adicional que la vincule al estado.

Una relación expresa una asociación significativa. En «funcionario atiende expediente», ambos participantes tienen roles y cardinalidades. El grado indica número de tipos de entidad participantes (unaria o recursiva, binaria, ternaria). La cardinalidad máxima expresa cuántas instancias pueden asociarse; la mínima, obligatoriedad. En notación de pata de cuervo, círculo significa mínimo cero, una barra indica uno y la bifurcación indica muchos. En Chen se emplean rectángulos para entidades, rombos para relaciones y óvalos para atributos. Los símbolos exactos cambian entre herramientas: leer siempre la leyenda.

| Asociación | Regla | Ejemplo |
|---|---|---|
| 1:1 | A lo sumo un elemento a ambos lados | Credencial y perfil auxiliar único |
| 1:N | Un elemento de A puede vincularse a muchos B | Unidad y expedientes |
| N:M | Ambos lados admiten múltiples instancias | Técnico y curso |
| 0..1 | Participación opcional, máximo uno | Expediente y resolución eventual |
| 1..N | Al menos uno, máximo muchos | Pedido y líneas obligatorias |

La participación total puede tener exigencias difíciles de expresar únicamente con claves foráneas. Si toda unidad debe contar con al menos un funcionario, una FK en Funcionario comprueba que la unidad exista, pero no garantiza que una unidad recién creada ya cuente con alguien. Hay que definir el momento en que la condición debe verificarse y utilizar un procedimiento, una restricción diferible o una unidad transaccional adecuada.

Una relación recursiva no requiere duplicar tipos de entidad. Empleado puede tener un superior que también sea Empleado, con roles distintos. Una jerarquía desbloquea consultas mediante CTE recursivas, pero una referencia a sí mismo o un ciclo indirecto exige control adicional. En una asociación ternaria, por ejemplo Proveedor suministra Material a Centro, las tres entidades identifican conjuntamente el contexto del suministro. Descomponerla sin más en tres relaciones binarias puede permitir combinaciones de proveedor, material y centro que nunca existieron.

## 3. Especialización, generalización y reglas de integridad

El modelo E-R extendido representa subtipos. Persona puede especializarse en Empleado y Ciudadano. La generalización extrae atributos y relaciones comunes; la especialización añade propiedades específicas. Una especialización disjunta impide que una instancia pertenezca a dos subtipos; una solapada lo permite. Total significa que cada instancia del supertipo pertenece a algún subtipo, parcial que puede no pertenecer a ninguno. Es una cuestión de semántica, no una preferencia estética. En una administración una persona puede ser simultáneamente empleada y solicitante; imponer disjunción eliminaría una posibilidad real.

En una jerarquía pueden coexistir reglas distintas. Un usuario autenticado puede tener varios roles y, por tanto, no conviene crear una subclase por cada permiso posible: un sistema de roles y asignaciones permite evolución independiente. La agregación conceptual trata una asociación como objeto de otra relación: una asignación de técnico a expediente puede tener supervisiones. Se suele convertir la asociación en entidad cuando tiene atributos, identidad o ciclo de vida propios.

Reglas de diseño: cada entidad debe tener una identidad clara; los nombres deben reflejar significado consistente; los atributos deben pertenecer al hecho correcto; cada relación debe documentar mínimo, máximo y rol; las restricciones temporales deben expresarse explícitamente; el modelo no debe depender de la pantalla ni contener redundancias injustificadas. Es útil contrastar el diagrama con preguntas concretas: «¿quién atendía el expediente el 12 de marzo?», «¿cuál era su estado en esa fecha?», «¿qué unidades no tienen expediente?». Si el modelo solo guarda el responsable actual no puede responder preguntas históricas.

## 4. Modelo relacional y claves

Una relación matemática es un conjunto de tuplas definidas sobre dominios. El esquema R(A,B,C) describe el nombre y los atributos; una instancia es un conjunto de tuplas que se ajusta al esquema. En una tabla SQL se representan filas y columnas, pero SQL admite duplicados en resultados y valores NULL, diferencias respecto al modelo relacional clásico. No debe inferirse orden de las filas si no existe un ORDER BY. El grado es el número de atributos y la cardinalidad de la relación es el número de tuplas (no confundir con cardinalidad E-R).

Una superclave es cualquier conjunto de atributos que identifica inequívocamente las tuplas. Una clave candidata es una superclave mínima: ningún subconjunto propio sigue identificando todas las tuplas. Entre las candidatas se selecciona una clave primaria y las restantes son alternativas. Una clave compuesta contiene varios atributos. Una clave natural procede del dominio; una sustituta es creada para identificar registros. Usar un entero generado no hace innecesaria una restricción UNIQUE sobre una clave natural que realmente deba ser única.

| Concepto | Consecuencia |
|---|---|
| Integridad de entidad | Una PK identifica una fila y no admite NULL |
| Integridad referencial | Una FK referencia una clave admisible o, si es nullable, representa ausencia según reglas |
| Integridad de dominio | Tipo, CHECK, NOT NULL y catálogos restringen valores |
| Integridad semántica | Reglas de negocio que pueden necesitar varias filas o tablas |

Consideremos Unidad(id, código, nombre) y Expediente(id, código, unidad_id, estado). Si ambos códigos son únicos, se pueden declarar claves alternativas. Una FK debe hacer referencia a una clave primaria o candidata declarada de forma compatible con el gestor. Varias filas de Expediente pueden referenciar la misma unidad. El nombre de la unidad no debería repetirse en cada expediente salvo motivo explícito, pues un cambio de nombre obligaría a modificar todos.

Una FK autorreferente relaciona una fila con otra de la misma tabla. Una FK compuesta compara todos los componentes de la clave según las reglas de tratamiento de NULL del motor. En SQL, con MATCH SIMPLE, un componente nulo normalmente evita la comprobación; MATCH FULL exige todos nulos o todos presentes. Cuando la asociación es obligatoria, declarar cada componente NOT NULL evita ambigüedad. La FK no se define solo por coincidencia de nombres: es una restricción que se crea expresamente.

La eliminación o actualización de una clave referenciada puede usar NO ACTION, RESTRICT, CASCADE, SET NULL o SET DEFAULT, según el SGBD. CASCADE propaga cambios o borrados; no implica que deba activarse siempre. Si el historial de expedientes debe conservarse, borrar una unidad en cascada sería una decisión incorrecta. Puede utilizarse un estado de inactividad, fechas de vigencia y una restricción que impida nuevas asignaciones. SET NULL requiere que la FK admita NULL; SET DEFAULT debe acabar produciendo una referencia válida o ausencia permitida.

## 5. Transformación E-R a tablas

Cada entidad fuerte se convierte normalmente en una tabla con PK. Un atributo compuesto se desglosa cuando es necesario. Un atributo multivalorado suele originar una tabla separada: Telefono(persona_id, telefono, tipo), donde se define si la misma persona puede repetir número con distinto tipo. Un atributo derivado se calcula mediante una vista o consulta cuando ello evita incoherencias; se puede almacenar si se controla actualización y la necesidad lo justifica.

Una asociación 1:N se modela colocando la FK en el lado N. Si es obligatoria, se declara NOT NULL. Una 1:1 se representa con FK UNIQUE; la dirección elegida depende de opcionalidad y ciclo de vida. Puede fusionarse si los objetos siempre existen juntos y comparten condiciones de seguridad, pero no es obligatorio. Una N:M requiere tabla intermedia con las FK y los atributos de la relación. Su clave puede ser la pareja de claves o una identidad artificial con UNIQUE sobre la combinación cuando la combinación deba ser única. Si una persona puede cursar una misma formación varias ediciones, la edición forma parte de la identidad de la matrícula.

Para subtipos cabe una tabla única con discriminador (simple, pero muchos atributos nulos y restricciones condicionales); una tabla por supertipo y tablas por subtipo que comparten su PK como FK (sin repetición de datos comunes, con joins); o una tabla concreta por clase final (consultar todos requiere UNION y hay riesgo de duplicación). Ninguna estrategia es universal. La regla de especialización total o disjunta se verifica con restricciones adicionales según el caso.

Ejemplo de diseño de un registro de soporte:

```sql
CREATE TABLE unidad (
    id INTEGER PRIMARY KEY,
    codigo VARCHAR(12) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL
);
CREATE TABLE tecnico (
    id INTEGER PRIMARY KEY,
    unidad_id INTEGER NOT NULL REFERENCES unidad(id),
    nombre VARCHAR(100) NOT NULL
);
CREATE TABLE incidencia (
    id INTEGER PRIMARY KEY,
    titulo VARCHAR(120) NOT NULL,
    fecha_alta DATE NOT NULL
);
CREATE TABLE asignacion (
    incidencia_id INTEGER REFERENCES incidencia(id),
    tecnico_id INTEGER REFERENCES tecnico(id),
    inicio TIMESTAMP NOT NULL,
    fin TIMESTAMP,
    PRIMARY KEY (incidencia_id, tecnico_id, inicio),
    CHECK (fin IS NULL OR fin >= inicio)
);
```

La tabla de asignaciones distingue las ocasiones en las que interviene el mismo técnico. Permite conservar duración y reasignaciones. Si únicamente puede haber un técnico activo por incidencia, la PK no impide intervalos simultáneos. En PostgreSQL, un índice UNIQUE parcial sobre incidencia_id donde fin IS NULL impide más de una asignación sin fecha final; impedir solapamientos históricos requiere otra restricción de rangos o un procedimiento transaccional. En otros gestores la técnica cambia. El modelo lógico comunica la regla antes de elegir el mecanismo físico.

## 6. Álgebra y cálculo relacional

El álgebra relacional describe operaciones que producen nuevas relaciones. Selección (sigma) filtra tuplas según un predicado; proyección (pi) selecciona atributos y elimina duplicados en el modelo matemático. Renombramiento permite distinguir relaciones. Unión, intersección y diferencia requieren relaciones compatibles en dominios, orden o correspondencia de atributos según la notación. Producto cartesiano genera todas las parejas. Si A y B tienen m y n tuplas, su producto tiene m por n tuplas. Join combina filas por una condición; un equijoin compara igualdad; el join natural usa atributos de nombre común, lo que puede provocar asociaciones accidentales.

La división relacional resuelve consultas de tipo «para todos». Si Participa(persona, curso) contiene (A, SQL), (A, Linux), (B, SQL) y Requisito(curso) contiene SQL y Linux, la división devuelve A. En SQL puede expresarse con dos NOT EXISTS: no existe requisito para el que no exista participación. Se distingue de «al menos un curso», que se resuelve con EXISTS simple. Si no existen requisitos, la condición universal es vacuamente verdadera para los candidatos considerados.

El cálculo relacional es declarativo: expresa propiedades que debe satisfacer el resultado, en vez de indicar secuencia de operaciones. El cálculo de tuplas usa variables sobre tuplas; el de dominios usa valores de atributos. SQL se inspira en estas ideas, aunque su semántica concreta no coincide completamente. El optimizador convierte una consulta en un plan de ejecución, no en la secuencia textual exacta de operadores. Por ejemplo puede aplicar una selección antes de un join para reducir filas.

## 7. Dependencias funcionales

Una dependencia funcional X → Y significa que, para todas las instancias válidas, dos tuplas que coinciden en X coinciden también en Y. X es determinante. No se infiere una regla mirando solo unas filas: que todos los técnicos actuales tengan distinto nombre no demuestra que nombre determine id. La regla pertenece a todos los estados posibles de la base.

Una dependencia es trivial si Y es subconjunto de X. Los axiomas de Armstrong permiten inferir otras: reflexividad (si Y está incluido en X, X determina Y), aumento (si X determina Y, XZ determina YZ) y transitividad (si X determina Y y Y determina Z, X determina Z). De ellos se deducen unión, descomposición y pseudotransitividad. El cierre X+ contiene todos los atributos deducibles a partir de X mediante las dependencias.

Ejemplo: R(A,B,C,D,E), F = {A→B, B→C, AC→D, D→E}. Empieza A+={A}; por A→B añade B; B→C añade C; AC→D añade D porque A y C están; D→E añade E. A es superclave y, al ser un único atributo, candidata si el conjunto vacío no determina todo. B+ contiene B,C, pero no A ni D, así que B no identifica una fila. Una cobertura mínima contiene dependencias equivalentes con un atributo a la derecha, determinantes sin atributos extraños y sin dependencias redundantes. Aquí AC→D puede reducirse a A→D porque A ya determina C.

La dependencia completa exige todos los atributos de X: si AB determina C pero A solo también determina C, la dependencia respecto a AB es parcial. Una dependencia transitiva puede originar anomalías si un atributo no clave determina otro no clave. La teoría de normalización utiliza los conjuntos de claves candidatas, no solo la primaria elegida.

## 8. Normalización y anomalías

Se pretende representar cada hecho en el lugar adecuado, reducir redundancia y evitar anomalías. Si datos de un curso se repiten en cada matrícula, insertar un curso sin alumnos podría resultar imposible; borrar la última matrícula podría eliminar los datos del curso; cambiar la denominación requeriría actualizar varias filas. Estas son anomalías de inserción, borrado y actualización.

Primera forma normal (1FN): cada atributo contiene un valor de su dominio y no existen grupos repetitivos. La atomicidad depende del modelo; una fecha es atómica aun cuando internamente tiene componentes. Almacenar «SQL,Linux» como texto para representar cursos rompe el uso relacional de esas asociaciones. Una fila por matrícula permite buscar, establecer claves y validar cada curso.

Segunda forma normal (2FN): está en 1FN y cada atributo no primo depende funcionalmente de la totalidad de cada clave candidata, no de un subconjunto propio. Atributo primo es el que participa en alguna clave candidata. Si todas las candidatas tienen un único atributo, no puede haber dependencia parcial de una clave compuesta. En Matrícula(alumno, curso, nombre_alumno, titulo_curso, nota), con clave (alumno,curso), alumno determina nombre_alumno y curso determina titulo_curso. La solución separa Alumno, Curso y Matrícula.

Tercera forma normal (3FN): para toda dependencia funcional no trivial X→A, X debe ser superclave o A debe ser atributo primo. Una descripción habitual elimina dependencias transitivas de no clave a no clave, pero la formulación formal cubre también claves múltiples. Supongamos Empleado(id, departamento, nombre_departamento) con id→departamento y departamento→nombre_departamento. Departamento no es superclave, nombre_departamento no es primo y viola 3FN. Crear Departamento y referenciarlo resuelve.

Forma normal de Boyce-Codd (FNBC): todo determinante de una dependencia no trivial debe ser superclave. Es más estricta que 3FN. Ejemplo Matricula(alumno, asignatura, profesor) con (alumno,asignatura)→profesor y profesor→asignatura. Las candidatas son (alumno,asignatura) y (alumno,profesor); todos los atributos son primos, por lo que satisface 3FN, pero profesor no es superclave, así que no satisface FNBC. Descomponer en ProfesorAsignatura y AlumnoProfesor elimina la infracción, aunque la dependencia original de alumno/asignatura puede requerir consultar ambas tablas.

Cuarta forma normal (4FN): para toda dependencia multivaluada no trivial X→→Y, X debe ser superclave. Si un técnico tiene idiomas y certificaciones independientes, guardarlas en una única relación implica producto cartesiano de idiomas por certificaciones. Separar TecnicoIdioma y TecnicoCertificacion evita duplicación. Si idioma y certificación no son independientes (por ejemplo certificación expedida en idioma específico), no puede aplicarse esa separación sin alterar el significado.

Quinta forma normal (5FN): las dependencias de reunión no triviales deben estar implicadas por claves candidatas. Atiende casos en los que una relación puede reconstruirse a partir de tres o más proyecciones sin añadir hechos falsos. No basta que los datos actuales reconstruyan bien: la regla debe cumplirse en cualquier instancia legal.

## 9. Descomposición correcta y caso completo

Una descomposición sin pérdida permite recomponer la relación mediante join natural obteniendo exactamente los hechos originales. Para una descomposición binaria R en R1 y R2, es suficiente y necesario respecto a dependencias funcionales que los atributos comunes determinen todos los de alguna de las dos relaciones, según el cierre de dependencias. Si R(A,B,C) con A→B se separa en AB y AC, A es intersección y determina AB, por lo que no se generan tuplas espurias.

Preservar dependencias significa poder comprobar las dependencias originales con restricciones locales en las relaciones resultantes, sin tener que reconstruir todo. Una descomposición a FNBC es sin pérdida si se aplica el algoritmo adecuado, pero puede perder preservación de dependencias. 3FN permite obtener descomposición sin pérdida y preservadora de dependencias. La elección puede depender del coste de mantener una regla interrelacional.

Caso: RegistroCompra(numero, fecha, proveedor, nombre_proveedor, articulo, descripcion, precio_catalogo, cantidad, precio_aplicado). Una compra tiene varias líneas, y se supone que no repite artículo. Clave (numero, articulo); numero→fecha,proveedor; proveedor→nombre_proveedor; articulo→descripcion,precio_catalogo; (numero,articulo)→cantidad,precio_aplicado. El precio aplicado es un hecho de la línea, no necesariamente el precio vigente de catálogo. Moverlo al artículo destruiría historia de precios.

Primero se identifican dependencias parciales de numero y articulo. Después se elimina dependencia de proveedor a nombre. Resultado: Proveedor(id,nombre), Compra(numero,fecha,proveedor), Articulo(id,descripcion,precio_catalogo) y LineaCompra(numero,articulo,cantidad,precio_aplicado). Las FK preservan relaciones y el total se calcula sumando cantidad por precio_aplicado. Si el mismo artículo puede aparecer varias veces, elegir número de línea como parte de PK y no imponer UNIQUE al artículo. La diferencia procede de requisito, no de sintaxis.

## 10. Diseño físico, rendimiento y mantenimiento

El esquema físico adapta el lógico al motor. Elegir INTEGER o BIGINT depende del rango previsto; DECIMAL/NUMERIC representa cantidades decimales exactas, mientras FLOAT aproxima en binario. CHAR reserva semántica de longitud fija cuya implementación varía; VARCHAR limita longitud variable; TEXT no equivale a cualquier capacidad ilimitada física. Fechas sin hora se almacenan DATE, instantes deben distinguir zona horaria del formato de presentación. Códigos postales e identificadores que incluyen ceros iniciales son textos, no medidas.

Los índices aceleran búsquedas a costa de espacio y mantenimiento. B-tree se usa para igualdad y rangos; hash para igualdad dependiendo del motor; índices bitmap pueden ser adecuados en cargas analíticas en motores que los ofrecen; GIN en PostgreSQL sirve para ciertos elementos múltiples y búsqueda textual. Un índice compuesto (unidad_id,fecha_alta) puede ayudar a consultas por unidad y rango temporal, pero no equivale a dos índices independientes. El orden, selectividad, volumen, distribución y estadísticas influyen. EXPLAIN describe plan estimado; EXPLAIN ANALYZE realmente ejecuta la sentencia en PostgreSQL, por lo que para cambios debe extremarse la precaución.

Particionar separa físicamente por rangos, listas o hash. Una tabla de eventos por mes facilita retirar periodos completos y podar particiones con filtros relevantes. No resuelve mágicamente consultas sin predicado de partición ni sustituye las copias de seguridad. La desnormalización introduce redundancia deliberada, como un total materializado, cuando medidas demuestran necesidad y existe mecanismo de sincronización. Una vista materializada puede acelerar agregaciones con coste de refresco y antigüedad de datos.

Al estimar tamaño no basta multiplicar longitud declarada por filas: hay cabeceras, alineación, nulos, índices, espacio libre, versiones MVCC y crecimiento. Si se estiman 2 millones de eventos de 180 bytes efectivos, son 360 MB decimales de contenido aproximado, más sobrecargas e índices. Se realiza ensayo con volumen representativo y se mide. El diseño incluye anonimización, minimización de datos, permisos, retención, backup y recuperación. El borrado normativo debe ser compatible con réplicas y copias, no solo con la tabla activa.

## 11. Autoevaluación razonada

- ¿Qué diferencia hay entre clave candidata y superclave? La candidata es minimal respecto a inclusión, la superclave puede contener atributos sobrantes.
- ¿Dónde se coloca la FK de una asociación unidad-expedientes 1:N? En Expediente, lado N; NOT NULL si participar es obligatorio.
- ¿Una PK artificial resuelve duplicados de negocio? No, establece identidad de fila; se necesita UNIQUE u otra regla de negocio.
- ¿Qué elimina 2FN? Dependencias parciales de atributos no primos respecto a claves candidatas compuestas.
- ¿Qué añade FNBC a 3FN? Exige superclave para todos los determinantes de dependencias no triviales.
- ¿Es seguro separar una relación ternaria en binarias? Solo si la semántica permite reconstrucción sin información espuria.
- ¿Puede una FK garantizar que toda unidad tenga al menos un empleado? No por sí sola, comprueba referencias en la dirección inversa.
- ¿Es siempre preferible desnormalizar para mejorar rendimiento? No; primero se mide y se valoran índices y planes, luego se controla consistencia si se desnormaliza.

## Laboratorio. Diseño de un sistema de inventario y préstamo

### Requisitos y restricciones temporales

Un organismo inventaría equipos, tipos de equipo, localización, personal autorizado y préstamos. Un tipo identifica una configuración comercial (por ejemplo portátil modelo A), no una unidad física. Cada unidad tiene etiqueta patrimonial única y eventualmente número de serie. Una localización puede contener muchos equipos; un equipo puede estar en almacén, asignado o en reparación. Debe conservarse historial de cambios de localización, préstamos y devoluciones. Solo puede existir un préstamo activo por equipo, pero una persona puede tener varios. Los datos de contacto de personal se gestionan bajo finalidad determinada, no se copian en cada préstamo.

El modelo conceptual tiene TipoEquipo, Equipo, Ubicación, Persona, Préstamo y Movimiento. La asociación TipoEquipo-Equipo es 1:N obligatoria en equipo. Persona-Equipo es N:M en la dimensión histórica; Préstamo es entidad de asociación con identidad, fecha y devolución. Equipo tiene movimientos 1:N; cada Movimiento indica destino, momento e identidad del responsable autorizado. Si interesa conservar nombre de ubicación en época histórica, podemos referenciar versión vigentada o guardar instantánea justificada, no cambiar todos los históricos al renombrar. La decisión depende de si se pregunta nombre actual de ubicación o cómo figuraba al mover equipo.

### Relaciones y restricciones

```sql
CREATE TABLE tipo_equipo (
 id INTEGER PRIMARY KEY,
 modelo VARCHAR(80) NOT NULL
);
CREATE TABLE equipo (
 id INTEGER PRIMARY KEY,
 etiqueta VARCHAR(30) UNIQUE NOT NULL,
 tipo_id INTEGER NOT NULL REFERENCES tipo_equipo(id),
 serie VARCHAR(80)
);
CREATE TABLE persona (
 id INTEGER PRIMARY KEY,
 nombre VARCHAR(80) NOT NULL
);
CREATE TABLE prestamo (
 id INTEGER PRIMARY KEY,
 equipo_id INTEGER NOT NULL REFERENCES equipo(id),
 persona_id INTEGER NOT NULL REFERENCES persona(id),
 inicio TIMESTAMP NOT NULL,
 devolucion TIMESTAMP,
 CHECK (devolucion IS NULL OR devolucion >= inicio)
);
CREATE UNIQUE INDEX prestamo_activo
ON prestamo(equipo_id) WHERE devolucion IS NULL;
```

La última sentencia es un índice parcial de PostgreSQL, no sintaxis común a todos los SGBD. Como alternativa se modela una tabla de préstamos activos con equipo_id como PK y un histórico separado; la operación de devolver debe insertar histórico y eliminar activo dentro de misma transacción. Si se conservan ambos en tabla única y se utiliza restricción parcial, cambia una sola fila al devolver. La regla de no solapamiento de préstamos incluso cerrados necesita impedir intervalos que se cortan; la unicidad parcial solo impide simultáneos activos.

Una transacción de préstamo valida existencia y condiciones de equipo, persona habilitada y ausencia de préstamo activo. Si dos peticiones leen simultáneamente que no existe préstamo, ambas podrían intentar insertarlo. La restricción UNIQUE permite que solo una tenga éxito; la otra debe tratar el conflicto. Una comprobación en aplicación sin restricción puede perder la carrera. Si la regla depende de otros estados, adquirir un bloqueo sobre equipo y comprobar condiciones dentro de misma transacción. No bloquear toda tabla cuando se puede proteger unidad de negocio individual.

### Cálculo de claves con varias dependencias

R(A,B,C,D,E,F), con AB→C, C→D, D→E, E→F. A y B no figuran a la derecha de dependencias, por lo que toda clave debe contener A y B. Cierre AB+ = {A,B,C,D,E,F}: AB candidata. C+={C,D,E,F}, no A/B. 2FN se cumple porque ni A ni B solos determinan atributos no primos; 3FN se viola en C→D, D→E y E→F, pues determinantes no son superclaves y destinos no primos. Descomponer R1(A,B,C), R2(C,D), R3(D,E), R4(E,F). Cada relación tiene como clave AB, C, D o E, respectivamente. La intersección sucesiva determina una parte, por lo que la reconstrucción es sin pérdida, y las dependencias se verifican localmente.

Ahora considérese R(A,B,C,D) con A→B, B→A, AC→D y BC→D. C no aparece determinado, así que debe estar en cada clave. AC+ incluye B,D; BC+ incluye A,D. Candidatas AC y BC. A y B son primos, por lo que dependencias A→B/B→A permiten 3FN aunque A/B no sean superclaves. D depende completamente de AC y BC. La FNBC se logra separando AB y ACD (o BCD). Puede derivarse BC→D usando B→A y AC→D, preservando dependencias mediante sus cierres. Este ejercicio enseña por qué «todo determinante es clave primaria» no es la definición de 3FN.

### Comprobación de descomposición que pierde información

Tres filas originales R(Proyecto,Tecnico,Turno): (P1,A,M), (P1,B,T), (P2,A,T). Proyectar PT y PU (proyecto-turno) da (P1,A),(P1,B),(P2,A) y (P1,M),(P1,T),(P2,T). Reunir por proyecto genera además (P1,A,T) y (P1,B,M), hechos que no existían. Proyecto no determina técnico ni turno; no se ha probado separación sin pérdida. La relación ternaria debe conservarse o justificarse por dependencias adicionales. Este error es frecuente cuando se separan dimensiones simplemente para eliminar repetición.

### Selección de índices según consultas

Si un informe lista préstamos activos por persona, un índice parcial sobre persona_id con condición devolucion IS NULL puede reducir espacio frente a uno con todo histórico; si se necesita consultar préstamos pasados por equipo y fecha, un índice (equipo_id,inicio) permite filtrar y ordenar rangos. Examinar EXPLAIN y cardinalidad real; si casi todo está activo, índice parcial podría aportar poco. Probar también el impacto de inserciones. Con 100.000 equipos y promedio 20 préstamos históricos por equipo, se esperan 2 millones de filas; la PK y FK no sustituyen índices adecuados a consultas.

El historial puede conservarse con tablas temporales disponibles en algunos gestores, relaciones con intervalos de validez o eventos de negocio. Tiempo válido indica cuándo fue verdadero el hecho; tiempo de transacción cuándo lo registró el sistema. Si el préstamo de ayer se registra hoy, ambos difieren. Un modelo bitemporal permite reconstruir ambas preguntas, pero aumenta complejidad. No confundir fecha de actualización de fila con fecha efectiva de un hecho.


**Fuentes:** [BOE, programa oficial](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839); [PostgreSQL: definición de datos](https://www.postgresql.org/docs/current/ddl.html); [PostgreSQL: índices](https://www.postgresql.org/docs/current/indexes.html); [PostgreSQL: tutorial](https://www.postgresql.org/docs/current/tutorial.html). Redacción y ejemplos propios.
