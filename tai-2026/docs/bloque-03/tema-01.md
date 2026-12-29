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

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_1](https://github.com/gabrilov/tai/blob/main/md/b3_1.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Dominios de atributos: Concepto lógico frente a tipo de dato físico

**Definición técnica de dominio**

El dominio de un atributo se define como el conjunto de todos los posibles valores válidos que dicho atributo puede poseer. 
- **Propósito**: Define los límites semánticos de los datos, asegurando que la información guardada tenga sentido dentro del contexto de la organización.
- **Identificación**: Durante la fase de diseño conceptual, es una tarea obligatoria determinar los dominios para acotar los valores, su tamaño, el formato y las operaciones permitidas sobre ellos.
- **Ejemplos de dominios lógicos**:
- **Sexo**: El dominio está restringido exclusivamente a los valores {M, F}.
- **Nota media**: El dominio es el intervalo numérico.
- **DNI**: El conjunto de combinaciones de 8 cifras y una letra que cumplen el algoritmo de validación oficial.

**Comparativa: Dominio (Lógico) vs. Tipo de dato (Físico)**

La siguiente tabla compara las diferencias fundamentales:

| Característica | Dominio (Concepto Lógico) | Tipo de dato (Concepto Físico) |
| --- | --- | --- |
| **Nivel de abstracción** | Alto (Conceptual / Vistas de usuario). | Bajo (Interno / Implementación). |
| **Definición** | ¿Qué valores son válidos para el negocio?. | ¿Cómo se guarda el dato en el disco?. |
| **Independencia** | Independiente del SGBD y del hardware. | Dependiente de las capacidades del SGBD (ej. MySQL, Oracle). |
| **Ejemplo** | "Código de provincia" (debe ser un número entre 01 y 52). | `CHAR(2)` o `SMALLINT`. |
| **Restricción** | Actúa como una regla de integridad semántica. | Actúa como una limitación de formato y almacenamiento. |

### Agregación: Composición de entidades y relaciones en un nivel superior

**Necesidad técnica en el modelado**

El uso de la agregación se justifica principalmente bajo los siguientes supuestos técnicos:
- **Limitaciones del modelo E/R básico**: En el modelo original de Chen, las líneas de relación solo pueden unir rectángulos (entidades). Si necesitamos que una relación (rombo) se asocie con otra entidad, debemos "envolver" esa relación previa en una caja de agregación para que el sistema la perciba como una entidad.
- **Representación Todo/Parte**: La agregación denota relaciones de jerarquía donde una entidad actúa como el "todo" y gobierna a las entidades que actúan como "partes".
- **Sincronización y control**: El paso de mensajes o la existencia de vínculos entre los objetos agregados permite una sincronización de sus estados.

**Diferencia entre Agregación y Asociación simple**

Para el examen TAI, es vital distinguir que mientras una **asociación** describe una conexión estructural bidireccional entre elementos, la **agregación** es un refinamiento de dicha asociación que añade semántica de jerarquía y gobierno.
- **Asociación**: Indica relaciones de mandato bidireccionales y conlleva dependencia semántica.
- **Agregación**: Es conveniente cuando el **encapsulamiento de las partes es prioritario**, permitiendo que el objeto "todo" oculte la instrumentación interna de sus "partes" al resto del sistema.

**Nota para el opositor**: Recuerda que en el diagrama UML de clases, la agregación se representa con un diamante vacío en el extremo del "todo", mientras que la composición (agregación por valor) se representa con un diamante relleno.

### Fundamentos matemáticos: Teoría de conjuntos y lógica de predicados

**La Teoría de Conjuntos**

En el modelo relacional, una **relación** (que el usuario percibe como una tabla) se define matemáticamente como un conjunto de tuplas. La aplicación de esta teoría implica varias características fundamentales en el diseño:
- **Unicidad de los elementos**: En un conjunto no existen elementos duplicados; por tanto, en una tabla relacional no se admiten filas duplicadas. Para garantizar esto, cada tabla debe tener una **clave primaria**.
- **Ausencia de orden**: El orden de los elementos en un conjunto es irrelevante. En consecuencia, el orden de las filas (tuplas) y de las columnas (atributos) en una tabla no tiene importancia semántica para el modelo.
- **Operaciones de conjunto**: La manipulación de los datos se basa en operaciones matemáticas de conjuntos, como la unión, intersección y diferencia, que permiten generar nuevas relaciones a partir de las existentes.

**Lógica de Predicados de Primer Orden**

La lógica de predicados proporciona el lenguaje formal para describir las relaciones y para realizar consultas sobre ellas.
- **La tupla como predicado**: Cada fila de una tabla representa una instancia de un predicado que es "verdadero" en el contexto de la base de datos. Por ejemplo, en una tabla "EMPLEADOS", una tupla `(001, 'García')` es la afirmación lógica: "Existe un empleado con código 001 y apellido García".
- **Lenguajes de consulta**: El cálculo relacional (que dio origen a lenguajes como SQL) se basa en la lógica de predicados para extraer información de la base de datos de manera declarativa, es decir, indicando qué se desea obtener sin detallar cómo obtenerlo.

**Objetivos de los fundamentos matemáticos**

Codd utilizó estos cimientos para asegurar que el modelo cumpliera con objetivos críticos para la gestión profesional de la información:

| Objetivo | Descripción Didáctica |
| --- | --- |
| **Independencia física** | El modo de almacenamiento de los datos no influye en su manipulación lógica. |
| **Independencia lógica** | Los cambios en los objetos de la base de datos no repercuten en los programas ni en los usuarios. |
| **Uniformidad** | Toda la estructura lógica se presenta de forma única mediante tablas, facilitando su comprensión. |
| **Flexibilidad** | Los datos pueden presentarse a los usuarios de la forma más adecuada a sus necesidades particulares. |
| **Sencillez** | La base matemática permite lenguajes de usuario fáciles de entender y utilizar. |

**Nota para el opositor**: Es fundamental recordar para el examen que el eje del modelo relacional son las **relaciones que se dan entre los atributos**, las cuales dan origen a las tablas que forman la base de datos. Esta estructura "plana" y bidimensional es lo que permite la aplicación directa de los conceptos matemáticos de Codd.

### Regla 0: Regla fundamental

**Definición técnica de la Regla 0**

La **Regla 0**, denominada técnicamente como la **Regla Fundamental**, establece que para que un sistema se considere un Sistema de Gestión de Bases de Datos Relacionales (SGBDR), dicho sistema debe ser capaz de gestionar sus bases de datos exclusivamente mediante sus capacidades relacionales.
- **Alcance**: Esto implica que cualquier operación de definición, consulta o manipulación de datos debe poder realizarse sin necesidad de recurrir a características o lenguajes que no sigan el modelo relacional.
- **Independencia**: El sistema debe garantizar que el usuario perciba y gestione la información como un conjunto de tablas relacionadas entre sí, manteniendo la abstracción respecto al almacenamiento físico.

**Estructura de las Reglas de Codd (Esquema TAI)**

El esquema siguiente muestra algunas de las reglas de Codd:

```text
Jerarquía de las Reglas de Codd
│
├── Regla 0: Regla Fundamental (Base de la calificación relacional)
│
├── Regla 1: Regla de la información (Datos en tablas)
│
├── Regla 2: Regla del acceso garantizado (Tabla + Columna + PK)
│
├── Regla 3: Tratamiento sistemático de valores nulos
│
├── Regla 4: Catálogo dinámico en línea basado en el modelo relacional
│
└── Regla 12: Regla de la no subversión (Integridad intocable)
```

### Regla 1: Regla de la información

**Definición técnica de la regla**

La Regla de la Información exige que toda la información contenida en una base de datos relacional debe representarse explícitamente en el nivel lógico y exactamente de una sola forma: mediante **valores en posiciones de columnas dentro de las filas de las tablas**.
- **Representación explícita**: No puede haber información oculta o accesible solo a través de punteros físicos o mecanismos internos del motor que no sean visibles como datos en una tabla.
- **Uniformidad**: Todos los datos, incluidos los metadatos (la información sobre la propia estructura de la base de datos), deben residir en tablas y ser consultables de la misma manera.

**Implicaciones en el diseño de sistemas**

Para el opositor a TAI, es esencial comprender que esta regla obliga a que el usuario perciba la base de datos como un conjunto de tablas bidimensionales. Esto conlleva varias consecuencias directas:

1.  **Tablas como única estructura**: El eje del modelo son las relaciones (tablas) que se dan entre los atributos. No existen jerarquías de punteros, listas ligadas o redes de datos a nivel lógico.
 
2.  **Acceso por contenido**: Para encontrar un dato, no se navega por una ruta física, sino que se busca por el valor del dato en una columna específica (normalmente apoyándose en la clave primaria).
 
3.  **Metadatos en tablas**: La descripción de las tablas, columnas y restricciones también debe almacenarse en tablas (el Catálogo del Sistema o Diccionario de Datos), cumpliendo así con la Regla 4 de Codd.

### Regla 2: Regla del acceso garantizado

**Implicaciones y fundamentos técnicos**

Esta regla es una extensión de la Regla 1 (Regla de la Información) y tiene consecuencias directas en la operativa del Sistema de Gestión de Bases de Datos (SGBD):
- **Eliminación de punteros físicos**: Al nivel lógico del usuario, no es necesario conocer direcciones de memoria, punteros a disco ni posiciones físicas. [5.2 contexto]
- **Necesidad de Clave Primaria**: Para que el acceso esté "garantizado", es obligatorio que cada tabla posea una clave primaria. Si una fila no fuera identificable unívocamente, el SGBD no podría cumplir esta regla.
- **Relación con la Integridad de Entidad**: Esta regla justifica técnicamente la restricción de que las claves primarias no puedan ser nulas. Si se permitieran nulos en la clave principal, se perdería la capacidad de acceso garantizado a esa tupla específica.

### Regla 3: Tratamiento sistemático de valores nulos

**Definición y concepto de "Nulo"**

Un valor nulo (**NULL**) representa una marca especial que indica la ausencia de un valor de dato para un atributo en una tupla específica. Según el modelo de Codd, el SGBD debe soportar estos valores de forma sistemática y distinguirlos claramente de otros valores convencionales.
- **Lo que NO es un nulo**: Un valor nulo es técnicamente distinto de una cadena de caracteres vacía, de una cadena de espacios en blanco o del valor numérico cero.
- **Significado semántico**: Un nulo puede significar dos cosas en el mundo real:
    1.  **Información desconocida**: El dato existe pero no se conoce en el momento de la inserción (ej. el teléfono de un cliente que no lo ha facilitado).
    2.  **Información no aplicable**: El atributo no tiene sentido para esa instancia concreta (ej. el atributo "Fecha de carnet de conducir" para un empleado que no sabe conducir).

**Requisitos técnicos de la regla**

Para cumplir con esta regla, el SGBDR debe garantizar los siguientes puntos:

1.  **Independencia del tipo de dato**: El tratamiento de los nulos debe ser el mismo independientemente de si el atributo es de tipo numérico, carácter o fecha.
 
2.  **Representación uniforme**: El sistema debe proporcionar una forma única de representar la ausencia de información en todo el esquema lógico.
 
3.  **Lógica trivalente**: El sistema debe ser capaz de gestionar comparaciones lógicas donde intervengan nulos, lo que da lugar a una lógica de tres valores: Verdadero, Falso y Desconocido (Unknown).

### Regla 12: Regla de la no subversión

**Explicación didáctica para el opositor**

Para que lo comprendas fácilmente: un SGBD relacional moderno permite interactuar con los datos mediante lenguajes de alto nivel como **SQL**, que operan sobre conjuntos de datos y respetan todas las restricciones (claves primarias, integridad referencial, etc.). Sin embargo, algunos sistemas también permiten lenguajes de bajo nivel para operaciones más directas. [6.1]

La Regla 12 prohíbe taxativamente que un programador use ese lenguaje de bajo nivel para realizar cambios que el lenguaje de alto nivel no permitiría (por ejemplo, borrar un registro "padre" que tiene "hijos" ignorando la integridad referencial). [6.1, 1739]

### Forma Normal de Boyce-Codd (BCFN)

**Diferencias clave entre 3FN y BCFN**

Para el opositor TAI, es fundamental entender que mientras la 3FN se centra en eliminar dependencias transitivas de atributos **no clave**, la BCFN exige que **absolutamente todos** los determinantes sean claves.

| Característica | Tercera Forma Normal (3FN) | Forma Normal Boyce-Codd (BCFN) |
| --- | --- | --- |
| **Requisito Base** | Debe estar en 2FN. | Debe estar en 3FN. |
| **Enfoque** | Atributos no primarios (no clave). | Todos los determinantes de la tabla. |
| **Atributos Primos** | Permite que un atributo de una clave sea determinado por atributos que no son clave. | Prohíbe que cualquier atributo sea determinado por algo que no sea clave candidata. |
| **Fortaleza** | Nivel estándar suficiente para la mayoría de BBDD. | Nivel más fuerte; toda relación en BCFN está en 3FN. |

**Ejemplo didáctico de descomposición**

Imagina una tabla que almacena tutorías: `(Alumno, Asignatura, Tutor)`.
Si un Alumno puede tener varios tutores pero solo uno por asignatura, y cada tutor solo imparte una asignatura:
- Las claves candidatas son `(Alumno, Asignatura)` y `(Alumno, Tutor)`.
- Sin embargo, existe la dependencia `Tutor → Asignatura`.
- Como `Tutor` no es una clave candidata por sí solo (un tutor tiene muchos alumnos), la tabla viola la BCFN.

La **solución** es la descomposición sin pérdida en dos tablas:
1.  `TUTORES (Tutor, Asignatura)` donde `Tutor` es la PK.
2.  `ALUMNOS_TUTORES (Alumno, Tutor)` donde la combinación es la PK.

### Concepto y componentes: Entidades externas, procesos, almacenes y flujos

**Componentes fundamentales del DFD**

Según la metodología empleada habitualmente en el examen TAI, los componentes se definen de la siguiente manera:

**1. Entidades externas**
- **Definición**: Son otros sistemas, organizaciones o personas ajenas al sistema que interactúan con él, ya sea recibiendo o aportando información.
- **Función**: Proporcionan la conexión del sistema con el mundo exterior.
- **Representación**: Se simbolizan mediante rectángulos o elipses, identificadas por su nombre.

**2. Procesos**
- **Definición**: Son las actividades que suponen una transformación o manipulación de los datos.
- **Regla crítica**: Un proceso no puede ser ni fuente ni sumidero de datos; por tanto, **siempre** debe tener al menos un flujo de datos de entrada y uno de salida.
- **Representación**: Se representan mediante rectángulos que encierran la identificación del proceso.

**3. Almacenes de datos**
- **Definición**: Depósitos de información dentro del sistema, de carácter permanente o transitorio.
- **Vínculo con el diseño de datos**: Sirven de enlace con el modelo lógico de datos. Cada almacén principal representa un conjunto completo de entidades.
- **Representación**: Se simbolizan mediante dos líneas paralelas con un identificador entre ellas.

**4. Flujos de datos**
- **Definición**: Representan la comunicación entre procesos, almacenes y entidades externas.
- **Función**: Solo portan información; su paso no activa procesos.
- **Representación**: Se simbolizan mediante flechas que indican la dirección y la identificación de la información transportada.

### Descomposición en niveles: Nivel 0 (Diagrama de contexto) y niveles de expansión

**Nivel 0: Diagrama de contexto**

El Nivel 0 es el punto de partida del modelado y se denomina técnicamente **Diagrama de Contexto**. Representa la visión más general y abstracta de la aplicación.

Sus características principales son,,:
- **Proceso Único**: El sistema se representa como un único proceso global que engloba toda la funcionalidad.
- **Entidades Externas**: Muestra todas las entidades ajenas al sistema con las que este interactúa (personas, departamentos u otros sistemas).
- **Interfaces**: Define claramente el alcance o frontera del sistema a través de los flujos de datos que entran y salen hacia las entidades externas.
- **Sin Almacenes**: Por regla general, en este nivel no se muestran los almacenes de datos, ya que estos se consideran internos al proceso único.

**Niveles de expansión (Detalle progresivo)**

A medida que el analista profundiza, el proceso único del Nivel 0 se desglosa en diagramas de niveles superiores y de detalle.
- **Nivel 1 (Diagrama de nivel superior)**: Muestra los subsistemas principales en los que se divide el sistema global. Aquí ya empiezan a aparecer los almacenes de datos comunes a los subsistemas.
- **Nivel 2 (Diagrama de detalle o expansión)**: Se crea un diagrama por cada subsistema definido en el Nivel 1, mostrando las funciones específicas que lo componen.
- **Nivel 3**: Muestra las subfunciones asociadas a los eventos detectados en el sistema.
- **Nivel 4**: Representa los procesos necesarios para el tratamiento de cada función elemental.

### Reglas de balanceo de diagramas

**Regla fundamental de conservación de flujos**

Para el opositor TAI, esta es la regla de oro que suele aparecer en los casos prácticos y preguntas de test:

1.  **Entradas**: Todas las entradas del proceso padre deben aparecer como entradas en el diagrama hijo (ya sea entrando a un proceso, a un almacén o a ambos).
 
2.  **Salidas**: Todas las salidas del proceso padre deben generarse dentro del diagrama hijo y salir hacia los mismos destinos (entidades externas u otros procesos del nivel superior).

**Excepción de refinamiento**: Es posible descomponer un flujo de datos compuesto en sus elementos individuales en el nivel inferior (por ejemplo, un flujo "Datos Cliente" en el nivel 1 puede aparecer como "DNI" y "Nombre" en el nivel 2). Esto sigue considerándose balanceado siempre que la suma de las partes equivalga al todo.

**Balanceo de almacenes de datos**

El tratamiento de los almacenes es un punto crítico en el balanceo y sigue reglas específicas según el nivel de abstracción:
- **Almacenes Locales (Internos)**: Si un almacén de datos es utilizado exclusivamente por los subprocesos de una explosión, no debe figurar en el nivel superior. Aparece "por primera vez" en el nivel donde es compartido por dos o más subprocesos.
- **Almacenes Globales (Externos)**: Si un almacén ya figuraba en el nivel superior porque era compartido con otros procesos ajenos a la explosión actual, debe aparecer obligatoriamente en el diagrama hijo para mantener la consistencia de la interfaz.

**Tabla de consistencia para el examen**

| Elemento en Nivel N (Padre) | Requisito en Nivel N+1 (Hijo) | Estado de Balanceo |
| --- | --- | --- |
| Flujo de entrada "E" | Debe entrar al menos a un subproceso del hijo. | **Correcto** |
| Flujo de salida "S" | Debe ser generado por al menos un subproceso del hijo. | **Correcto** |
| Almacén interno al proceso | No se muestra en Nivel N; aparece en el Nivel N+1. | **Correcto** |
| Nueva entrada "X" no en el padre | No puede aparecer en el hijo (flujo "inventado"). | **Error** |
| Nueva salida "Y" no en el padre | No puede aparecer en el hijo (flujo "fantasma"). | **Error** |

**Fuentes:** [BOE, programa oficial](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839); [PostgreSQL: definición de datos](https://www.postgresql.org/docs/current/ddl.html); [PostgreSQL: índices](https://www.postgresql.org/docs/current/indexes.html); [PostgreSQL: tutorial](https://www.postgresql.org/docs/current/tutorial.html). Redacción y ejemplos propios.
