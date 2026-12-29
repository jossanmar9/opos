# Tema 3. SQL, procedimientos, eventos y disparadores

**Programa:** lenguajes de consulta de bases de datos, SQL estándar ANSI/ISO, procedimientos almacenados, eventos y triggers.

## 1. Naturaleza de SQL y familias de instrucciones

SQL (Structured Query Language) permite definir, consultar y modificar bases de datos relacionales, gestionar permisos y controlar transacciones. El estándar ANSI/ISO define sintaxis y comportamiento común (familia ISO/IEC 9075). Los productos implementan subconjuntos, extensiones y dialectos propios: PostgreSQL PL/pgSQL, Oracle PL/SQL, Microsoft T-SQL y MySQL/MariaDB con sus lenguajes de rutinas. No confundir lenguaje estándar con una implementación particular. El motor puede decidir el plan físico, pero las condiciones y efectos observables están determinados por la sentencia y la transacción.

| Familia | Comandos característicos | Propósito |
|---|---|---|
| DDL | CREATE, ALTER, DROP | Definir objetos |
| DML | INSERT, UPDATE, DELETE, MERGE | Modificar datos |
| DQL (clasificación didáctica) | SELECT | Consultar datos |
| DCL | GRANT, REVOKE | Autorizar operaciones |
| TCL | COMMIT, ROLLBACK, SAVEPOINT | Controlar transacciones |

SELECT suele incluirse en DML según clasificación; la nomenclatura DQL es habitual en manuales, no una separación universal del estándar. TRUNCATE elimina todas las filas normalmente de forma más directa que DELETE sin WHERE, pero difieren disparadores, restricciones, identidad, bloqueo y transaccionalidad según motor. DROP TABLE elimina el objeto. ALTER modifica estructura, puede bloquear o reescribir datos; un despliegue debe medir impacto.

Las palabras reservadas suelen no depender de mayúsculas; los identificadores sin comillas se normalizan según motor. El estándar utiliza comillas dobles para identificadores delimitados y simples para literales de texto. MySQL admite acentos graves para identificadores; SQL Server usa también corchetes. Duplicar una comilla simple dentro de literal es forma estándar. En aplicación se deben utilizar parámetros enlazados en vez de construir literales por concatenación.

## 2. Esquema de trabajo y restricciones

Utilizaremos una base de incidencias pequeña para reproducir los ejemplos. Los tipos y sentencias siguientes son compatibles en lo esencial con PostgreSQL. Las diferencias de dialecto aparecen en procedimientos y eventos.

```sql
CREATE TABLE unidad (
    id INTEGER PRIMARY KEY,
    nombre VARCHAR(50) UNIQUE NOT NULL
);
CREATE TABLE tecnico (
    id INTEGER PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    unidad_id INTEGER REFERENCES unidad(id)
);
CREATE TABLE ticket (
    id INTEGER PRIMARY KEY,
    tecnico_id INTEGER REFERENCES tecnico(id),
    estado VARCHAR(12) NOT NULL,
    minutos INTEGER CHECK (minutos >= 0),
    alta DATE NOT NULL,
    CHECK (estado IN ('abierto','cerrado'))
);
INSERT INTO unidad VALUES
 (1,'Redes'), (2,'Aplicaciones'), (3,'Soporte');
INSERT INTO tecnico VALUES
 (10,'Ana',1), (20,'Luis',2), (30,'Eva',2);
INSERT INTO ticket VALUES
 (100,10,'abierto',30,'2026-11-01'),
 (101,10,'cerrado',60,'2026-11-02'),
 (102,20,'abierto',NULL,'2026-11-02'),
 (103,NULL,'abierto',15,'2026-11-03'),
 (104,20,'cerrado',90,'2026-11-03');
```

PRIMARY KEY combina unicidad y no nulidad. UNIQUE controla duplicados conforme a las reglas de NULL del motor. NOT NULL prohíbe ausencia. CHECK comprueba predicados: en SQL el CHECK se considera satisfecho si no es falso, así que minutos NULL está permitido en el ejemplo (la comparación es desconocida). Para exigir valor se añade NOT NULL. Una FOREIGN KEY comprueba referencia, pudiendo permitir NULL. DEFAULT proporciona valor al omitir columna, no sustituye un NULL explícito salvo mecanismos concretos.

Las columnas de identidad (GENERATED ... AS IDENTITY en SQL estándar y PostgreSQL) producen identificadores mediante una secuencia asociada; SQL Server usa IDENTITY y MySQL AUTO_INCREMENT. Un identificador generado puede presentar huecos por rollback o reserva, por lo que no debe emplearse como garantía de secuencia administrativa sin evaluar reglas. Las secuencias son objetos separados en muchos gestores y su avance no se deshace normalmente al cancelar una transacción.

## 3. SELECT, filtrado y tres valores lógicos

SELECT selecciona expresiones y filas. FROM identifica origen; WHERE filtra filas; GROUP BY agrupa; HAVING filtra grupos; SELECT genera expresiones del resultado; DISTINCT elimina duplicados del resultado; ORDER BY ordena; OFFSET y FETCH/LIMIT limitan según dialecto. Este es orden lógico simplificado, no orden físico del optimizador. Se pueden usar alias de SELECT en ORDER BY normalmente, pero no en WHERE estándar porque ese filtro se evalúa antes.

```sql
SELECT id, minutos
FROM ticket
WHERE estado = 'abierto'
ORDER BY id;
```

Resultado: (100,30), (102,NULL), (103,15). Al añadir AND minutos >= 20 queda solo (100,30). La fila 102 no se conserva porque NULL >= 20 es UNKNOWN, no TRUE. Una comparación con NULL mediante = o <> no devuelve true; IS NULL e IS NOT NULL comprueban ausencia. WHERE conserva exclusivamente TRUE. NOT UNKNOWN sigue UNKNOWN. FALSE AND UNKNOWN es FALSE, TRUE OR UNKNOWN es TRUE y TRUE AND UNKNOWN es UNKNOWN.

IN enumera valores; BETWEEN incluye extremos; LIKE utiliza % para cero o más caracteres y _ para uno. Una condición con IN y una lista que contiene NULL puede dar UNKNOWN para no coincidentes; NOT IN con subconsulta que devuelve NULL es una trampa frecuente. NOT EXISTS formula la ausencia sin ese problema, si el predicado de correlación representa correctamente la intención.

```sql
SELECT id FROM ticket
WHERE minutos IS NULL OR minutos BETWEEN 15 AND 30
ORDER BY id;
```

Devuelve 100,102,103. COALESCE devuelve el primer argumento no nulo; NULLIF(a,b) devuelve NULL si son iguales y a en caso contrario. CASE permite expresiones condicionales. COALESCE(minutos,0) supone que ausencia equivale a cero, lo cual puede ser incorrecto para medias; distinguir minutos no estimados de estimación cero.

```sql
SELECT id,
 CASE WHEN minutos IS NULL THEN 'sin estimar'
      WHEN minutos <= 30 THEN 'corto'
      ELSE 'largo' END AS categoria
FROM ticket ORDER BY id;
```

La categoría es corto para 100 y 103, largo para 101 y 104, sin estimar para 102. ORDER BY una columna con valores repetidos no garantiza orden relativo; para paginación estable añadir otra clave única. El tratamiento por defecto de NULL al ordenar varía: PostgreSQL ofrece NULLS FIRST/LAST. Para grandes offsets, paginación por cursor usando última clave puede reducir trabajo, pero debe ordenar por un criterio estable.

## 4. Combinación de tablas

INNER JOIN devuelve parejas que cumplen condición. LEFT JOIN conserva cada fila del lado izquierdo, completando con NULL si no tiene coincidencia. RIGHT JOIN simétrico; FULL OUTER JOIN conserva ambos lados. CROSS JOIN produce cartesiano. Las claves y los criterios definen multiplicidad: si un técnico tiene tres tickets aparecerá tres veces; no significa duplicación indebida. NATURAL JOIN usa columnas de nombre común, por lo que añadir un campo con mismo nombre puede alterar la consulta inadvertidamente.

```sql
SELECT t.id, t.nombre, k.id AS ticket
FROM tecnico t
JOIN ticket k ON k.tecnico_id = t.id
ORDER BY t.id, k.id;
```

Devuelve Ana-100, Ana-101, Luis-102 y Luis-104. Eva no tiene tickets; ticket 103 carece de técnico. Con LEFT JOIN desde tecnico aparece Eva-NULL, pero 103 no. FULL JOIN también conserva el ticket sin asignación.

Si se solicitan todos los técnicos y solo sus tickets abiertos, ubicar k.estado='abierto' en ON conserva técnicos sin coincidencias abiertas; en WHERE elimina filas sintéticas nulas. No es una diferencia estética:

```sql
SELECT t.nombre, k.id
FROM tecnico t
LEFT JOIN ticket k ON k.tecnico_id = t.id
                  AND k.estado = 'abierto'
ORDER BY t.id;
```

Resultado: Ana-100, Luis-102, Eva-NULL. Si se mueve el filtro a WHERE, Eva desaparece. Una condición WHERE k.estado='abierto' OR k.id IS NULL no resuelve todos los casos: si un técnico solo tiene tickets cerrados, el join encuentra filas reales y no produce fila sintética nula; el filtro lo elimina.

Un self join relaciona dos apariciones de la misma tabla mediante alias; útil para superior y subordinado. Un anti join obtiene filas sin coincidencia, frecuentemente con NOT EXISTS o LEFT JOIN ... WHERE lado_derecho.pk IS NULL, usando PK no nula. EXISTS comprueba si existe al menos una fila y no multiplica resultados por número de coincidencias.

## 5. Agregación, agrupación y conjuntos

COUNT(*) cuenta filas, COUNT(columna) solo valores no nulos, COUNT(DISTINCT columna) valores distintos no nulos. SUM y AVG ignoran NULL; MIN y MAX también. Si no existen valores, SUM normalmente devuelve NULL y COUNT cero. La suma de minutos de los tickets es 195 (30+60+15+90), COUNT(*)=5, COUNT(minutos)=4 y AVG(minutos)=48,75. Dividir por cinco habría tratado NULL como cero, lo cual cambia significado.

```sql
SELECT t.nombre, COUNT(k.id) AS cantidad,
       SUM(k.minutos) AS total
FROM tecnico t
LEFT JOIN ticket k ON k.tecnico_id = t.id
GROUP BY t.id, t.nombre
ORDER BY t.id;
```

Ana tiene 2,90; Luis 2,90 (un tiempo ausente); Eva 0,NULL. COUNT(*) para Eva daría 1 debido a la fila preservada. HAVING COUNT(k.id)>=2 conserva Ana y Luis. WHERE se usa para filtrar tickets antes de agrupar. Seleccionar columna no agregada que no pertenece a GROUP BY es incorrecto salvo dependencia funcional reconocida según estándar y motor; motores con modos permisivos pueden producir valores ambiguos. Incluir t.id además de nombre distingue técnicos homónimos.

UNION elimina duplicados y UNION ALL conserva multiplicidades. INTERSECT conserva filas comunes; EXCEPT diferencia (Oracle ofrece MINUS en versiones y contextos relevantes). Los operandos deben tener igual número de expresiones y tipos compatibles. ORDER BY global se aplica al resultado combinado. El nombre de columnas se toma usualmente del primer SELECT. UNION ALL evita deduplicación innecesaria cuando los conjuntos son disjuntos o la repetición es significativa.

Las funciones de ventana computan valores sobre grupos relacionados sin colapsar filas. ROW_NUMBER numera filas dentro de partición, RANK deja huecos en empates, DENSE_RANK no. SUM(...) OVER(PARTITION BY ...) añade un total junto a cada fila. Un ORDER BY dentro de OVER establece orden de cálculo; el ORDER BY exterior establece orden de presentación. El frame por defecto puede incluir pares empatados; para acumulado fila a fila declarar ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW.

```sql
SELECT id, tecnico_id, minutos,
 SUM(minutos) OVER (
   PARTITION BY tecnico_id
   ORDER BY alta, id
   ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
 ) AS acumulado
FROM ticket WHERE tecnico_id IS NOT NULL
ORDER BY tecnico_id, alta, id;
```

Ana: 100→30, 101→90. Luis: 102→NULL (no hay minutos conocidos hasta entonces), 104→90. El resultado conserva cuatro tickets. Para filtrar una función de ventana, puede usarse una subconsulta/CTE, no un WHERE en el mismo nivel lógico ordinario.

## 6. Subconsultas y expresiones comunes

Una subconsulta escalar debe producir como máximo una fila y una columna; ausencia equivale a NULL, varias filas generan error. Una subconsulta correlacionada referencia una fila exterior. EXISTS solo prueba existencia; ANY/SOME comprueba al menos una comparación verdadera, ALL todas; vacíos y NULL requieren considerar lógica de tres valores. La elección entre subconsulta y join se guía por semántica y plan, no por una regla de velocidad universal.

```sql
SELECT t.id, t.nombre FROM tecnico t
WHERE NOT EXISTS (
 SELECT 1 FROM ticket k
 WHERE k.tecnico_id=t.id
);
```

Devuelve Eva. Si se escribiera t.id NOT IN (SELECT tecnico_id FROM ticket), la presencia de NULL puede impedir obtener Eva. Añadir WHERE tecnico_id IS NOT NULL dentro de la subconsulta resuelve en este esquema, pero NOT EXISTS expresa con claridad el anti join.

WITH declara CTE utilizadas en una sentencia. Mejoran legibilidad y permiten recursión; el motor puede materializarlas o integrarlas según versión, opciones y comportamiento. Una CTE recursiva tiene término ancla, operador UNION/UNION ALL y término recursivo que consume nivel anterior. Para jerarquías con posibles ciclos es necesario detectar visitados y decidir profundidad máxima.

```sql
WITH medias AS (
 SELECT tecnico_id, AVG(minutos) AS media
 FROM ticket
 WHERE tecnico_id IS NOT NULL
 GROUP BY tecnico_id
)
SELECT tecnico_id, media FROM medias
WHERE media > 40 ORDER BY tecnico_id;
```

Ana media 45, Luis media 90, porque NULL se excluye. Ambos cumplen. Los nombres de CTE no son objetos persistentes. Una vista sí almacena una definición de consulta; una vista materializada almacena un resultado que debe refrescarse. Una vista puede exponer columnas limitadas pero la seguridad requiere privilegios apropiados y revisar semántica de ejecución; no asumir que por el hecho de crearla toda tabla queda protegida.

## 7. Modificación de datos y transacciones

INSERT puede indicar lista de columnas; omitirla vincula la sentencia al orden de esquema. INSERT ... SELECT inserta un conjunto de resultados. UPDATE cambia filas que satisfacen WHERE; DELETE elimina. Sin WHERE actúan sobre todas. MERGE permite acciones condicionales según coincidencia de origen y destino, con variantes y restricciones por motor. PostgreSQL ofrece además INSERT ... ON CONFLICT, MySQL ON DUPLICATE KEY UPDATE, que no son sintaxis universal.

```sql
BEGIN;
UPDATE ticket SET estado='cerrado'
WHERE id=100 AND estado='abierto';
-- Comprobar filas afectadas = 1.
COMMIT;
```

La condición de estado evita cerrar de nuevo si ya estaba cerrado. El cliente debe distinguir cero filas (no existe, transición inválida o cambio concurrente) de éxito. Si hay varias operaciones que deben ser indivisibles, agruparlas en una transacción. Atomicidad garantiza todo o nada; consistencia significa transición válida respecto a restricciones; aislamiento controla observaciones concurrentes; durabilidad conserva cambios confirmados según garantías de configuración.

En Read Committed, distintas sentencias pueden observar estados confirmados posteriores; Repeatable Read y Serializable ofrecen protecciones mayores, con implementaciones distintas. Una serialización puede abortar una transacción, por lo que la aplicación debe reintentar la operación completa cuando sea seguro. SELECT ... FOR UPDATE bloquea filas según motor y transacción; no protege necesariamente ausencia de filas. Para evitar sobreventa es preferible una actualización condicional atómica a leer cantidad y luego escribir valor calculado sin protección.

SAVEPOINT marca un punto de retroceso parcial. ROLLBACK TO SAVEPOINT deshace cambios posteriores, no confirma los anteriores; COMMIT confirma la transacción. En autocommit cada instrucción puede constituir su propia transacción. DDL es transaccional en PostgreSQL en muchos casos, no en todos los gestores, por ejemplo varias sentencias DDL producen commit implícito en MySQL. Un script de migración debe ajustarse al producto.

## 8. Procedimientos y funciones almacenados

Una rutina almacenada se define y ejecuta en el servidor de base de datos. Reduce viajes de red, centraliza reglas y puede proteger operaciones mediante concesión de EXECUTE con privilegios apropiados. Como contrapartida, acopla código al dialecto, complica depuración y pruebas si no se versiona, y puede sobrecargar el servidor. Un procedimiento se invoca mediante CALL u otra sintaxis; una función puede utilizarse como expresión o fuente de filas según la definición y restricciones del lenguaje. No confundir función definida por usuario con trigger.

Parámetros IN aportan entrada, OUT comunican salida, INOUT ambas. Las variables locales conservan estado de la llamada, no son necesariamente columnas. Los bloques procedurales ofrecen declaración, asignación, condición, iteración, cursores y control de excepciones. En PostgreSQL las funciones no controlan COMMIT/ROLLBACK como procedimientos invocados desde contextos permitidos. En Oracle las rutinas PL/SQL tienen sintaxis distinta; T-SQL crea procedimientos con CREATE PROCEDURE y ejecuta EXEC. SQL/PSM es el módulo estándar de rutinas, pero la portabilidad de detalles requiere prueba.

Ejemplo PostgreSQL: función que opera sobre el esquema anterior y deriva la cantidad de tickets pendientes de un técnico:

```sql
CREATE FUNCTION pendientes(p_id integer)
RETURNS bigint
LANGUAGE sql STABLE
AS $$
 SELECT COUNT(*) FROM ticket
 WHERE tecnico_id=p_id AND estado='abierto';
$$;
SELECT pendientes(10);
```

Devuelve 1 con el dataset inicial. STABLE indica que dentro de una sentencia devuelve resultados consistentes para los mismos argumentos bajo las garantías de PostgreSQL, no que sea constante en el tiempo. Un procedimiento que modifica datos debe comprobar transición y comunicar error. El siguiente ejemplo tiene cuerpo PL/pgSQL:

```sql
CREATE PROCEDURE cerrar(p_id integer)
LANGUAGE plpgsql AS $$
BEGIN
 UPDATE ticket SET estado='cerrado'
 WHERE id=p_id AND estado='abierto';
 IF NOT FOUND THEN
   RAISE EXCEPTION 'No hay ticket abierto';
 END IF;
END;
$$;
CALL cerrar(100);
```

No confirma explícitamente; el llamador decide transacción conforme al entorno. La comprobación FOUND evalúa si la sentencia afectó filas. Un SQL dinámico se justifica si cambian identificadores o estructura, no para datos ordinarios. Debe usar parámetros y mecanismos de quoting de identificadores del motor. Rutinas con SECURITY DEFINER requieren revisar propietario, search_path, privilegios y entradas; se prefieren permisos mínimos, no ejecutar todo como administrador.

## 9. Eventos, disparadores y automatización

Un trigger ejecuta código automáticamente al ocurrir un evento de base de datos, como INSERT, UPDATE o DELETE. Puede ser BEFORE, AFTER o INSTEAD OF según motor y objeto. BEFORE permite validar o modificar la fila propuesta; AFTER trabaja después de la operación dentro de su contexto transaccional; INSTEAD OF sustituye operación, frecuente en vistas. Los disparadores pueden actuar por fila o por sentencia. PostgreSQL distingue FOR EACH ROW y FOR EACH STATEMENT; SQL Server normalmente usa tablas lógicas inserted/deleted con conjuntos de filas, por lo que no se debe asumir una sola fila. MySQL define triggers DML por fila y proporciona NEW y OLD.

Caso de auditoría en PostgreSQL:

```sql
CREATE TABLE cambio_ticket (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 ticket_id integer NOT NULL,
 estado_anterior varchar(12),
 estado_nuevo varchar(12),
 momento timestamptz NOT NULL DEFAULT current_timestamp
);
CREATE FUNCTION auditar_estado()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF OLD.estado IS DISTINCT FROM NEW.estado THEN
   INSERT INTO cambio_ticket
     (ticket_id,estado_anterior,estado_nuevo)
   VALUES (NEW.id, OLD.estado, NEW.estado);
 END IF;
 RETURN NEW;
END;
$$;
CREATE TRIGGER ticket_estado
AFTER UPDATE OF estado ON ticket
FOR EACH ROW EXECUTE FUNCTION auditar_estado();
```

UPDATE de estado a un valor idéntico no registra cambio gracias a IS DISTINCT FROM, que trata NULL explícitamente. Si la transacción original revierte, normalmente la auditoría escrita en la misma transacción revierte también; no equivale a registro externo inalterable. En un AFTER row de PostgreSQL, el valor de retorno se ignora, pero se devuelve NEW por claridad. Una función BEFORE puede retornar NULL para cancelar esa fila según reglas del gestor.

Evitar desencadenantes con efectos ocultos muy costosos y recursión involuntaria. Un disparador que modifica su tabla puede dispararse de nuevo. Considerar actualizaciones masivas: un cambio de 100.000 filas puede generar 100.000 eventos; una solución por conjuntos puede ser mejor. Las restricciones declarativas son preferibles a triggers cuando expresan la regla (PK, FK, CHECK), porque su semántica es visible. Los triggers para sumar totales requieren cuidado frente a concurrencia, operaciones de varios tipos y cancelación.

Un evento programado ejecuta tarea por calendario, no necesariamente por DML. MySQL dispone de Event Scheduler; SQL Server Agent es externo al lenguaje SQL central; PostgreSQL no incluye un programador DML periódico equivalente en el núcleo, suele usar herramientas externas o extensiones como pg_cron. Oracle ofrece DBMS_SCHEDULER. Un ejemplo MySQL, sujeto a privilegios y activación del planificador:

```sql
CREATE EVENT purga_temporal
ON SCHEDULE EVERY 1 DAY
DO
 DELETE FROM cache_temporal
 WHERE caduca < CURRENT_TIMESTAMP;
```

Es un esquema ilustrativo que exige tabla existente y política de retención. No usarlo para datos administrativos sin reglas de conservación. Se debe monitorizar ejecución, errores, zona horaria, posibles solapamientos, reintentos y privilegios. Si un proceso se lanza dos veces, debe ser idempotente o usar exclusión mutua.

## 10. Seguridad, optimización y casos de diagnóstico

GRANT SELECT ON ticket TO lector otorga permiso de consulta a un rol; REVOKE retira ese permiso, sin afectar a permisos obtenidos de otros roles según motor. Distinguir propietario, usuario, rol y cuenta de aplicación. Aplicación no necesita permisos DDL al atender cada petición. Privilegios sobre tablas, esquemas, secuencias y rutinas pueden ser independientes. Los backups y réplicas son también datos sensibles.

Las consultas parametrizadas separan valores de código. Ejemplo con sqlite3 de Python: cursor.execute("SELECT id FROM ticket WHERE estado=?", (estado,)). Los placeholders varían por driver. Los nombres de columnas y dirección de orden no se parametrizan como valores: usar una lista permitida de identificadores predefinidos. La validación no sustituye parametrización y el escape manual es frágil.

Un índice sobre ticket(tecnico_id, estado) puede favorecer consultas de igualdad por técnico y estado. Un índice de baja selectividad aislado no necesariamente gana a un escaneo. En SQL, aplicar función sobre columna como UPPER(nombre) puede impedir uso de índice ordinario; usar índice de expresión si motor lo permite y consulta es frecuente. Un filtro por fecha usando intervalo semiabierto con alta >= inicio AND alta < fin evita extraer mes mediante una función para cada fila y distingue años.

Diagnóstico: una consulta devuelve 12 filas al unir una unidad con 3 técnicos y 4 proyectos independientes mediante unidad. El join combina 3 por 4, no 7. Contar técnicos con COUNT(*) da 12 para esa unidad; COUNT(DISTINCT tecnico.id) puede corregir conteo, pero SUM de dos listas se duplica. Agregar cada relación por separado antes de unir resulta adecuado. El proceso de diagnóstico incluye validar cardinalidades del modelo, inspeccionar datos de muestra, plan estimado/real y contrastar resultados con requisitos.

## 11. Autoevaluación razonada

- ¿COUNT(*) y COUNT(minutos) dan igual si existe NULL? No, el segundo excluye NULL.
- ¿Qué retiene LEFT JOIN? Todas las filas izquierdas, con cero o más coincidencias derechas y una fila nula cuando no hay ninguna.
- ¿Qué diferencia HAVING de WHERE? Filtra grupos después de agregar, no filas previas.
- ¿Por qué NOT IN puede fallar con NULL? La comparación universal puede resultar UNKNOWN.
- ¿ROLLBACK TO SAVEPOINT confirma cambios anteriores? No.
- ¿Un trigger AFTER garantiza auditoría independiente del rollback? No si escribe dentro de la misma transacción.
- ¿Cuándo se usa un evento de planificación? Para tareas por calendario; no para reaccionar a cada modificación.
- ¿SQL estándar y PL/pgSQL son lo mismo? No; PL/pgSQL es un lenguaje procedural específico.
- ¿Por qué no unir texto recibido para construir SQL? Confunde código con valores; emplear parámetros y lista permitida para identificadores.

## Laboratorio. Batería de consultas sobre el conjunto de tickets

Cada consulta parte del conjunto inicial del apartado 2, sin aplicar previamente las modificaciones demostrativas. Se explica el resultado para comprobar comprensión del orden lógico y de la cardinalidad.

### Consultas razonadas

**Caso A: unidades sin técnico.** Una unidad puede no tener técnico; Redes tiene Ana, Aplicaciones Luis/Eva, Soporte ninguno. Buscar por NOT EXISTS evita multiplicación.

```sql
SELECT u.id, u.nombre FROM unidad u
WHERE NOT EXISTS (
 SELECT 1 FROM tecnico t WHERE t.unidad_id=u.id
);
```

Resultado (3,Soporte). Si se pide unidades sin tickets, condición debe atravesar técnico y ticket: una unidad con técnicos sin incidencias también debe incluirse. No basta preguntar si existen técnicos. El caso actual coincide para Soporte, pero semántica distinta.

**Caso B: porcentaje y calidad de datos.** Se necesita porcentaje de tickets con tiempo estimado y media exclusivamente de los estimados.

```sql
SELECT COUNT(*) AS tickets,
 COUNT(minutos) AS estimados,
 100.0 * COUNT(minutos) / NULLIF(COUNT(*),0)
     AS porcentaje,
 AVG(minutos) AS media
FROM ticket;
```

Resultado cinco, cuatro, 80%, 48,75. NULLIF protege división si no hay filas: porcentaje NULL como «sin población». No usar división entera 4/5 si se desea decimal. Si se pide media por ticket incluyendo no estimados como cero, sería 39; esa medida difiere de media de estimaciones y debe etiquetarse.

**Caso C: técnicos con ticket abierto.** Se desean técnicos como entidad, no una fila por ticket.

```sql
SELECT t.id, t.nombre
FROM tecnico t
WHERE EXISTS (
 SELECT 1 FROM ticket k
 WHERE k.tecnico_id=t.id AND k.estado='abierto'
);
```

Resultado Ana y Luis. JOIN directo también puede funcionar pero multiplica filas si tienen varios abiertos; DISTINCT oculta multiplicidad al seleccionar solo técnico. EXISTS expresa intención de existencia.

**Caso D: comparar con media global.** Se piden tickets de duración estimada superior a la media de todas las estimaciones. AVG=48,75; 60 y 90 la superan. La ausencia no se incluye.

```sql
SELECT id,minutos FROM ticket
WHERE minutos > (SELECT AVG(minutos) FROM ticket)
ORDER BY minutos DESC;
```

Resultado 104,101. Si la media debe calcularse por unidad, correlacionar por unidad o calcular agregados en CTE y unir con unidad. Una subconsulta que devuelve una fila por técnico no puede tratarse como valor escalar sin agregación adicional.

**Caso E: último ticket de cada técnico.** En caso de misma fecha, mayor id. Usar ROW_NUMBER y ordenar de manera determinista.

```sql
WITH ordenados AS (
 SELECT id,tecnico_id,alta,
  ROW_NUMBER() OVER (
   PARTITION BY tecnico_id ORDER BY alta DESC,id DESC
  ) AS rn
 FROM ticket WHERE tecnico_id IS NOT NULL
)
SELECT tecnico_id,id FROM ordenados
WHERE rn=1 ORDER BY tecnico_id;
```

Resultado (10,101), (20,104). Si también se quiere Eva con NULL, partir de tecnico y LEFT JOIN al CTE filtrado por rn=1 en ON. MAX(alta) por técnico no identifica id si hay varios en fecha máxima; seleccionar MAX(id) independientemente de MAX(alta) puede combinar valores de distintas filas.

**Caso F: agregación condicional.**

```sql
SELECT tecnico_id,
 SUM(CASE WHEN estado='abierto' THEN 1 ELSE 0 END)
 AS abiertos,
 SUM(CASE WHEN estado='cerrado' THEN 1 ELSE 0 END)
 AS cerrados
FROM ticket GROUP BY tecnico_id;
```

Para 10:1,1; 20:1,1; NULL:1,0. GROUP BY agrupa nulos juntos en este contexto. No significa que NULL = NULL sea TRUE. PostgreSQL ofrece FILTER (WHERE ...) sobre agregados: COUNT(*) FILTER (WHERE estado='abierto'), pero compatibilidad depende de motor. CASE es solución ampliamente soportada.

### Diseño de actualización y transacciones

Una unidad decide transferir todos los tickets abiertos de Ana a Luis. La sentencia UPDATE ticket SET tecnico_id=20 WHERE tecnico_id=10 AND estado='abierto' modifica 100 únicamente. Si se requiere confirmar que ambos técnicos pertenecen a misma unidad, en dataset no se cumple: Ana está en 1, Luis en 2. La regla debe verificarse dentro de transacción mediante relación y bloqueo o procedimiento apropiado, no ejecutarse solo porque FK garantiza que Luis existe. La FK protege existencia, no capacidad funcional.

Si se realiza actualización y se detecta que filas afectadas exceden cantidad esperada, rollback. La comprobación de filas afectadas debe hacerse antes de confirmar. Ensayar cambios en una copia de pruebas y utilizar condiciones precisas. Un SAVEPOINT puede servir para deshacer parte de una operación sin perder todo trabajo anterior cuando protocolo lo permite; una excepción en PostgreSQL puede dejar la transacción abortada hasta rollback o recuperación mediante savepoint.

### Cursores, operaciones por conjuntos y dialectos

Un cursor permite recorrer resultado fila a fila. En aplicaciones se usa para consumir filas de manera incremental; en rutinas se puede declarar, abrir, FETCH y cerrar según lenguaje. Para sumar minutos de todos los tickets, un SELECT SUM es más claro y suele optimizarse mejor que recorrer cursor y acumular uno a uno. Los cursores son útiles cuando lógica secuencial no puede representarse adecuadamente por conjuntos, pero mantienen recursos abiertos y requieren delimitar transacción. No confundir cursor del driver con un cursor explícito del servidor; configuración de fetch puede cambiar materialización y uso de memoria.

| Aspecto | PostgreSQL | MySQL | SQL Server |
|---|---|---|---|
| Limitar filas | LIMIT / FETCH | LIMIT | TOP / OFFSET FETCH |
| Identidad típica | IDENTITY | AUTO_INCREMENT | IDENTITY |
| Rutina procedural | PL/pgSQL | Stored programs | T-SQL |
| Disparador DML | Fila o sentencia | Fila | Sentencia, inserted/deleted |
| Evento programado | Extensión o externo | Event Scheduler | SQL Server Agent |

Las diferencias dependen de versión y configuración. Un script SQL portátil usa tipos estándar, nombres no reservados, lista explícita de columnas, semántica clara de NULL, transacciones verificadas y pruebas en motores objetivos. No basta con pasar la sintaxis por un formateador.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_3](https://github.com/gabrilov/tai/blob/main/md/b3_3.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### El ciclo de vida de una consulta: Parseo, optimización y ejecución

**Análisis y Parseo (Parsing)**

Es la primera etapa del ciclo. Cuando el motor de base de datos recibe una sentencia SQL, realiza las siguientes validaciones:

1.  **Análisis Sintáctico**: Verifica que la sentencia cumpla con las reglas gramaticales del lenguaje SQL (palabras clave correctas, estructura válida).
2.  **Análisis Semántico**: Comprueba que los objetos referenciados (tablas, columnas, vistas) existan realmente en el diccionario de datos y que la operación tenga sentido (por ejemplo, no sumar un campo de texto).
3.  **Verificación de Permisos**: Asegura que el usuario tenga los privilegios necesarios para acceder a los objetos solicitados.

El resultado de esta fase suele ser una representación interna de la consulta, a menudo en forma de árbol de consulta o árbol algebraico.

**Optimización de consultas**

Esta es la fase crítica para el rendimiento. El **optimizador de consultas** analiza los posibles planes de ejecución para determinar cuál es el más eficiente en términos de coste (tiempo de CPU, E/S de disco).

El optimizador utiliza información estadística almacenada en el catálogo del sistema para tomar decisiones. Estas estadísticas se recolectan mediante comandos como `ANALYZE`.

**Factores que evalúa el optimizador:**
- **Índices disponibles**: Decide si es más rápido utilizar un índice (acceso directo o rango) o realizar un escaneo completo de la tabla (Full Table Scan).
- **Orden de los JOINs**: Si hay múltiples tablas, determina en qué orden deben unirse para reducir el conjunto de resultados intermedios lo antes posible.
- **Algoritmos de unión**: Elige entre diferentes métodos (Nested Loops, Hash Join, Merge Join) según el volumen de datos.

El resultado de esta fase es el **Plan de Ejecución** (Query Plan). Herramientas como `EXPLAIN` (en PostgreSQL o MySQL) o `EXPLAIN PLAN` (en Oracle) permiten visualizar este plan para tareas de tunning.

### Evolución y versiones clave

**SQL-86 y SQL-89: La base del estándar**

La primera estandarización formal del lenguaje ocurrió en **1986** por parte de ANSI (SQL-86), siendo ratificada por la ISO en **1987**. Esta versión inicial definió la estructura básica del lenguaje que persiste hoy en día.
- **SQL-86**: Estableció la sintaxis fundamental para las operaciones de manipulación de datos (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) y definición básica.
- **SQL-89**: Fue una revisión menor publicada tres años después (también conocida como FIPS 127-1). Su aporte más significativo fue la introducción de la **integridad referencial** (claves foráneas) y una mayor rigurosidad en la definición de los tipos de datos.

**SQL-92 (SQL2): Consolidación y niveles de conformidad**

La revisión de **1992**, conocida como **SQL-92** o **SQL2**, supuso una ampliación mayor del lenguaje y es, a día de hoy, la base de compatibilidad mínima que soportan la mayoría de los SGBD comerciales.

**Características principales:**
- Introducción de nuevos tipos de datos como `DATE`, `TIME` y `TIMESTAMP`.
- Estandarización del esquema de información (**Information Schema**) para el acceso a metadatos.
- Soporte para la expresión `CASE` y nuevas operaciones de conjunto como `UNION JOIN`, `INTERSECT` y `EXCEPT`.

**Niveles de conformidad:**
Una novedad crítica de SQL-92 fue la definición de niveles de cumplimiento para certificar a los fabricantes:
1.  **Entry Level (Nivel de entrada)**: El mínimo requerido.
2.  **Intermediate Level (Nivel intermedio)**.
3.  **Full Level (Nivel completo)**.

**SQL:1999 (SQL3): El salto a Objeto-Relacional**

Publicado a finales de 1999, este estándar (originalmente llamado SQL3) marcó la transición del modelo puramente relacional al modelo **objeto-relacional**.

**Innovaciones clave:**
- **Soporte de Objetos**: Introducción de tipos de datos abstractos (ADTs), tipos definidos por el usuario (UDTs), y estructuras como arreglos.
- **Procedimientos y Disparadores**: Se estandarizaron los **Triggers** y el módulo SQL/PSM (Persistent Stored Modules) para lógica procedimental.
- **Consultas Recursivas**: Capacidad de realizar consultas sobre estructuras jerárquicas.
- **Cambio en la conformidad**: Se abandonó el sistema de niveles (Entry/Intermediate/Full) en favor de un "Core SQL" obligatorio y paquetes de características opcionales.

**Revisiones del siglo XXI: XML, JSON y Temporalidad**

Las revisiones posteriores se han centrado en integrar el lenguaje SQL con nuevas tecnologías y formatos de datos emergentes.
- **SQL:2003**:
- Introdujo características relacionadas con **XML** (SQL/XML) para importar y guardar datos XML en la base de datos.
- Estandarización de las **secuencias** (generadores de valores) y columnas autonuméricas.
- Introducción de **funciones de ventana** (cláusula `OVER`).
- **SQL:2006**:
- Se centró casi exclusivamente en ampliar la funcionalidad **XML**, definiendo cómo SQL interactúa con XQuery y permitiendo el acceso concurrente a datos SQL y documentos XML.
- **SQL:2008**:
- Añadió la sentencia **`TRUNCATE TABLE`** al estándar.
- Incorporó los disparadores de tipo **`INSTEAD OF`**.
- Mejoras en la sentencia `MERGE` y en el diagnóstico de errores.
- **SQL:2011**:
- Introducción de **bases de datos temporales**: soporte para gestionar versiones históricas de los datos mediante `PERIOD FOR` y tablas bitemporales (tiempo de sistema y tiempo de aplicación).
- **SQL:2016**:
- Soporte nativo para **JSON**: Funciones para ingestar, consultar y generar datos en formato JSON, reconociendo su importancia en el desarrollo web moderno.
- Funciones de tabla polimórficas (PTF).

### Niveles de conformidad del estándar (Core, Enhanced)

**El modelo jerárquico (SQL-92)**

En la norma **SQL-92** (ISO/IEC 9075:1992), la conformidad se definía mediante una escala jerárquica estricta. Un nivel superior incluía todas las funcionalidades de los niveles inferiores (era un superconjunto).

Los niveles definidos eran:

1.  **Entry Level (Nivel de Entrada)**:
- Era el requisito mínimo para declarar conformidad con el estándar.
- Incluía la definición de esquemas básica, DML (SELECT, INSERT, UPDATE, DELETE), integridad referencial básica y restricciones `CHECK`.
- Corregía defectos de la versión de 1989 y añadía identificadores delimitados.

2.  **Intermediate Level (Nivel Intermedio)**:
- Incluía todo el nivel de entrada más características importantes como: cambio de esquemas (`ALTER`), niveles de aislamiento de transacciones, integridad referencial en cascada, uniones (`JOIN`), expresiones `CASE` y funciones de cadenas.

3.  **Full Level (Nivel Completo)**:
- Incluía todo el nivel intermedio más características avanzadas como: restricciones de comprobación diferida (deferred constraint checking), cursores desplazables (scrolled cursors), subconsultas en restricciones `CHECK` y tablas temporales.

**Nivel Transicional (NIST):**
Es importante notar que el **NIST** (National Institute of Standards and Technology) de EE.UU. definió un nivel adicional llamado **Transitional SQL** entre el Entry y el Intermediate para facilitar la certificación de productos en compras gubernamentales, aunque este no era parte de la norma ISO original.

**El modelo modular (SQL:1999 y posteriores)**

A partir de **SQL:1999** (SQL3), el comité de estandarización abandonó el modelo jerárquico estricto (Entry/Intermediate/Full) debido a que la norma se había vuelto demasiado grande para que un solo vendedor la implementara en su totalidad de manera monolítica.

Se adoptó un nuevo modelo basado en un núcleo obligatorio y paquetes opcionales:

1.  **SQL Core (Núcleo)**:
- Es el nivel mínimo obligatorio. Para que un fabricante pueda afirmar que su producto es "compatible con SQL:1999" (o posteriores), debe implementar **todas** las características del Core.
- Incluye el antiguo nivel Entry de SQL-92, elementos del nivel Intermediate y Full, y algunas características nuevas introducidas en 1999.

2.  **Enhanced / Optional Packages (Paquetes de características)**:
- Son módulos adicionales que los fabricantes pueden decidir implementar o no. El estándar divide estas funcionalidades en partes (Parts) o paquetes.
- No es necesario implementar todos los paquetes para cumplir con el estándar, pero si se implementa una característica (ej. XML), debe hacerse conforme a la norma.

**Clasificación de las partes del estándar (Enhanced Features):**

El estándar moderno se divide en documentos o "Partes" que agrupan estas funcionalidades extendidas:

| Parte | Nombre | Descripción |
| --- | --- | --- |
| **Part 1** | **SQL/Framework** | Define conceptos, terminología y reglas de conformidad. |
| **Part 2** | **SQL/Foundation** | Contiene el **Core** (núcleo) del lenguaje, tipos básicos, y sintaxis esencial. Es la parte más crítica. |
| **Part 3** | **SQL/CLI** | Call-Level Interface. Define la interfaz para invocar SQL desde programas externos sin precompilación (base de ODBC). |
| **Part 4** | **SQL/PSM** | Persistent Stored Modules. Estandariza los **procedimientos almacenados**, funciones y control de flujo procedimental (IF, LOOP), similar a PL/SQL. |
| **Part 9** | **SQL/MED** | Management of External Data. Gestiona datos fuera de la base de datos (datalinks, wrappers). |
| **Part 11** | **SQL/Schemata** | Define el **Information Schema** (vistas de metadatos del sistema). |
| **Part 13** | **SQL/JRT** | Rutinas y tipos usando el lenguaje **Java** (SQLJ). |
| **Part 14** | **SQL/XML** | Define tipos de datos XML y funciones para publicar/consultar XML desde SQL. |

**El mecanismo de "Flagger" (Marcador)**

Para garantizar la portabilidad del código, el estándar (especialmente en SQL-92 y requisitos FIPS) exige la presencia de un **SQL Flagger**.
- **Definición**: Es una facilidad que debe proveer la implementación para identificar sentencias SQL que son extensiones propietarias o que violan el nivel de conformidad estándar declarado.
- **Función**: Permite al programador verificar si su código es portable ("conforme al estándar") o si está utilizando comandos específicos del fabricante que fallarán en otro sistema.
- **Opciones**: El Flagger debe permitir seleccionar qué nivel se desea comprobar (ej. "Avísame si uso algo que no sea Entry Level").

### Portabilidad vs. Rendimiento: Extensiones propietarias (Oracle, SQL Server, PostgreSQL, MySQL)

**El mito de la portabilidad**

Aunque SQL es un estándar, la portabilidad total del código entre diferentes SGBD es difícil de alcanzar en aplicaciones complejas. Las diferencias, conocidas como **dialectos**, surgen porque el estándar a menudo deja comportamientos como "definidos por la implementación" y porque los vendedores añaden características para competir en el mercado.

Los principales obstáculos para la portabilidad incluyen:
- **Tipos de datos**: Diferencias en el manejo de fechas, horas y tipos binarios.
- **Códigos de error**: Cada fabricante devuelve códigos distintos ante fallos.
- **Funciones internas**: Nombres distintos para funciones idénticas (ej. manejo de nulos o cadenas).
- **Secuenciación y paginación**: La forma de limitar resultados (`TOP`, `LIMIT`, `ROWNUM`) varía drásticamente.

### Extensiones propietarias y rendimiento

**C. PostgreSQL (PL/pgSQL)**

PostgreSQL se caracteriza por su fuerte adherencia al estándar ANSI, aunque incluye potentes extensiones, especialmente en tipos de datos.
- **Lenguaje Procedimental**: Utiliza **PL/pgSQL**, muy similar al PL/SQL de Oracle.
- **Tipos de datos avanzados**: Destaca por soporte nativo de tipos geométricos/espaciales (`POINT`, `POLYGON`), direcciones de red (`INET`, `CIDR`) y arrays, que no siempre tienen equivalente directo en el estándar.
- **Paginación**: Utiliza la sintaxis **`LIMIT`** y **`OFFSET`**, que se ha convertido en un estándar de facto en el mundo del código abierto, aunque el estándar ANSI SQL:2008 introdujo `FETCH FIRST`.
- **Autonuméricos**: Tradicionalmente usa el pseudotipo **`SERIAL`** (o `BIGSERIAL`), que crea implícitamente una secuencia asociada.

### Gestión de parámetros: Entrada (IN), Salida (OUT) y Entrada/Salida (INOUT)

**Parámetros de Entrada (IN)**

Es el mecanismo estándar para pasar información a la rutina. Se utiliza para proporcionar los valores necesarios para filtros `WHERE`, cálculos o inserciones.
- **Protección de datos**: Garantiza que el procedimiento no altere accidentalmente los datos de la aplicación cliente. Aunque se modifique la variable dentro del procedimiento, el cambio es local y se pierde al terminar la ejecución.
- **Sintaxis**: `CREATE PROCEDURE Nombre(IN nombre_parametro TipoDato) ...`

**Ejemplo:**
Un procedimiento que recibe una marca de coche (IN) para listar vehículos. El procedimiento lee `Parametro_marca` pero no necesita modificarlo.

```sql
CREATE PROCEDURE Listar_vehiculos(IN Parametro_marca VARCHAR(8))
BEGIN
    SELECT Matricula, Marca, Modelo
    FROM VEHICULOS
    WHERE marca = Parametro_marca;
END
```

### Gestión de cursores: Procesamiento fila a fila

**Recuperación (FETCH) y Cierre (CLOSE)**

Estas son las operaciones que ocurren durante el procesamiento y finalización.

**3. Recuperación (`FETCH`)**
Extrae los valores de la fila a la que apunta el cursor y los carga en variables locales previamente declaradas, avanzando el puntero a la siguiente fila.
- **Sintaxis**: `FETCH NombreCursor INTO lista_variables;`.
- **Correspondencia**: Debe haber una correspondencia exacta (en número y tipo de datos) entre las columnas del `SELECT` del cursor y la lista de variables del `FETCH`.

**4. Cierre (`CLOSE`)**
Finaliza el uso del cursor y libera la memoria asociada.
- **Sintaxis**: `CLOSE NombreCursor;`.
- **Importancia**: Todo cursor abierto debe cerrarse. Si no se cierra explícitamente, el SGBD lo cerrará automáticamente al finalizar el bloque (`END`) donde se declaró, pero es mala práctica no hacerlo manualmente.

**Control del flujo y manejo de fin de fichero**

Dado que el `FETCH` avanza fila a fila, debe colocarse dentro de una estructura repetitiva (`LOOP`, `WHILE`, `REPEAT`). El desafío técnico es saber cuándo detener el bucle (cuando se acaban las filas).

Para esto, se utiliza un **Manipulador de Error (Handler)** asociado al evento "No hay más datos".
- **Condición de salida**: Cuando `FETCH` intenta leer y no hay más filas, MySQL lanza un error o advertencia con el **SQLSTATE '02000'** o la condición **NOT FOUND**.
- **Implementación**: Se declara una variable bandera (ej. `v_finalizado`) y un handler que la modifica cuando ocurre el evento `NOT FOUND`.

**Ejemplo de estructura completa:**

```sql
CREATE PROCEDURE ProcesarFilas()
BEGIN
    -- 1. Declarar variables
    DECLARE v_nombre VARCHAR(50);
    DECLARE v_fin INT DEFAULT 0;

    -- 2. Declarar Cursor (DESPUÉS de variables)
    DECLARE cursor_clientes CURSOR FOR SELECT nombre FROM clientes;

    -- 3. Declarar Handler (DESPUÉS de cursores)
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_fin = 1;

    -- 4. Abrir
    OPEN cursor_clientes;

    -- 5. Bucle
    bucle_lectura: LOOP
        FETCH cursor_clientes INTO v_nombre;
        
        IF v_fin = 1 THEN
            LEAVE bucle_lectura;
        END IF;

        -- Lógica de negocio con v_nombre
    END LOOP;

    -- 6. Cerrar
    CLOSE cursor_clientes;
END
```
[Fuente: Basado en estructura descrita en 333, 334]

### Definición y sintaxis del Manejador (DECLARE HANDLER)

**Tipos de Manejador (handler_action)**

El `tipo_manejador` determina el comportamiento del flujo de ejecución una vez que se ha disparado el error y se ha ejecutado la sentencia del manejador. Existen principalmente dos tipos:

| Tipo | Comportamiento | Descripción |
| --- | --- | --- |
| **CONTINUE** | Continuar | Tras ejecutar la sentencia del manejador, el programa **continúa** su ejecución en la línea siguiente a la que provocó el error. |
| **EXIT** | Salir | Tras ejecutar la sentencia del manejador, el programa **termina** la ejecución del bloque `BEGIN ... END` actual (donde se declaró el manejador). |
| **UNDO** | Deshacer | (Teórico en el estándar, no soportado en MySQL). Desharía los cambios de la transacción actual y saldría. |

**Condiciones del Manejador (condition_value)**

La `condición_valor` especifica qué tipo de evento activará el manejador. Puede ser un código específico o una clase general de errores:

1.  **`SQLSTATE 'valor'`**: Un código estándar de 5 caracteres (ej. `'23000'` para violación de integridad).
2.  **`Códigos de error del fabricante`**: Un número entero específico del SGBD (ej. `1062` en MySQL para clave duplicada).
3.  **Condiciones con nombre**: Definidas previamente con `DECLARE nombre CONDITION FOR...`.
4.  **Clases genéricas** (Mnemotécnicos):
- **`SQLEXCEPTION`**: Captura cualquier error SQL (códigos `SQLSTATE` que no empiezan por '00', '01' o '02').
- **`SQLWARNING`**: Captura advertencias (códigos `SQLSTATE` que empiezan por '01').
- **`NOT FOUND`**: Captura eventos donde no se encuentran filas (cursores o `SELECT INTO`). Corresponde a códigos `SQLSTATE` que empiezan por '02'.

### Manejo de excepciones y errores (DECLARE HANDLER, SQLSTATE)

**El estándar SQLSTATE**

El `SQLSTATE` es un código alfanumérico de 5 caracteres definido por el estándar ANSI/ISO SQL para comunicar el resultado de una operación. Es preferible usar `SQLSTATE` frente a códigos numéricos propietarios (como SQLCODE) para maximizar la portabilidad.

**Estructura del SQLSTATE:**
- **Clase (primeros 2 caracteres)**: Indica la categoría general del resultado.
- **Subclase (últimos 3 caracteres)**: Indica el detalle específico del error.

**Clases principales de SQLSTATE:**

| Clase SQLSTATE | Categoría | Significado | Ejemplo |
| --- | --- | --- | --- |
| **'00'** | Éxito | Ejecución correcta (Successful completion). | `'00000'` |
| **'01'** | Advertencia | Ejecución correcta pero con avisos (Warning). | `'01003'` (Nulos eliminados en agregado) |
| **'02'** | Sin datos | No se encontraron filas (No Data). | `'02000'` (Fin de cursor o Select vacío) |
| **'23'** | Integridad | Violación de restricción de integridad. | `'23000'` (Clave duplicada o FK fallida) |
| **'22'** | Datos | Excepción de datos. | `'22001'` (Cadena truncada / dato muy largo) |
| **'42'** | Sintaxis | Error de sintaxis o violación de acceso. | `'42000'` |

**Ejemplo práctico de estructura de manejo de error**

A continuación se muestra un ejemplo de un procedimiento que intenta insertar un registro y maneja el error de clave duplicada (SQLSTATE '23000') para no detenerse abruptamente.

```sql
CREATE PROCEDURE InsertarSeguro(IN p_id INT, IN p_dato VARCHAR(50))
BEGIN
    -- Declaración del manejador para clave duplicada (Integridad)
    DECLARE EXIT HANDLER FOR SQLSTATE '23000'
    BEGIN
        -- Acción: Si falla, devolvemos un mensaje o log
        SELECT 'Error: Clave duplicada intentando insertar' AS Mensaje;
    END;

    -- Intento de inserción
    INSERT INTO Tabla (id, dato) VALUES (p_id, p_dato);
    
    -- Si la inserción es correcta, el código llega aquí.
    -- Si falla por duplicado, salta al HANDLER y luego hace EXIT (sale del proc).
END;
```

### Tipos de funciones: Escalares vs. Tabulares (*Table-Valued*)

**Funciones Escalares (*Scalar Functions*)**

Las funciones escalares son aquellas que devuelven un **único valor** (un dato atómico) por cada invocación. Operan sobre una sola fila o un conjunto de parámetros de entrada y producen un resultado singular para cada fila del conjunto de resultados procesado.

**Características principales:**
- **Retorno:** Devuelven un tipo de dato simple (como `INTEGER`, `VARCHAR`, `DATE`, `DECIMAL`).
- **Uso:** Pueden utilizarse en cualquier lugar donde sea válida una expresión o constante dentro de una sentencia SQL, como en la lista de selección (`SELECT`), en la cláusula `WHERE`, o en asignaciones `SET`.
- **Comportamiento:** Operan fila por fila (row-by-row). Si se aplican a una consulta que devuelve 1.000 filas, la función se ejecutará 1.000 veces.

**Tipología común de funciones escalares:**
- **De conversión:** Transforman datos de un tipo a otro (ej. `CAST`, `CONVERT`).
- **De fecha y hora:** Manipulan valores temporales (ej. `GETDATE`, `DATEDIFF`).
- **Matemáticas:** Realizan cálculos numéricos (ej. `ABS`, `POWER`, `SQRT`).
- **De cadena:** Operan sobre texto (ej. `SUBSTRING`, `UPPER`, `LEN`).
- **De metadatos:** Devuelven información sobre la base de datos o el entorno (ej. `USER`, `DATABASE`).

**Funciones Tabulares (*Table-Valued Functions - TVF*)**

Las funciones tabulares son aquellas que devuelven un **conjunto de resultados** completo (una tabla) en lugar de un único valor. Conceptualmente, actúan como "vistas parametrizadas".

**Características principales:**
- **Retorno:** Devuelven un tipo de dato `TABLE` o un conjunto de registros (`SETOF` en PostgreSQL). El resultado tiene una estructura definida de columnas y filas.
- **Uso:** Se invocan principalmente en la cláusula **`FROM`** de una sentencia `SELECT`, como si fueran una tabla física o una vista.
- **Potencia:** Permiten encapsular lógica compleja que genera múltiples filas (por ejemplo, descomponer una cadena de texto en filas o realizar cálculos complejos que requieren devolver varios registros asociados a un parámetro).

**Variantes de implementación:**
Dependiendo del SGBD (como SQL Server o PostgreSQL), pueden clasificarse en:
1.  **En línea (Inline):** Contienen una única sentencia `SELECT` y el SGBD trata el cuerpo de la función como una vista, optimizándola fácilmente.
2.  **Multisentencia:** Contienen un bloque `BEGIN...END` con lógica procedimental compleja que va llenando una variable de tipo tabla que finalmente se retorna.

### Sintaxis de creación y planificación (EVERY, AT)

**Planificación de ejecución recurrente (EVERY)**

Se utiliza la cláusula **`EVERY`** para eventos que deben repetirse periódicamente a intervalos regulares.
- **Sintaxis**: `ON SCHEDULE EVERY cantidad unidad [STARTS timestamp] [ENDS timestamp]`.
- **Intervalo**: Se define mediante un número y una palabra clave de unidad de tiempo.
- **Unidades válidas**: `YEAR`, `QUARTER`, `MONTH`, `DAY`, `HOUR`, `MINUTE`, `WEEK`, y `SECOND` [Fuente: 880].

**Componentes adicionales de la recurrencia:**
1.  **`STARTS`**: Define la fecha y hora de la primera ejecución. Si no se especifica, empieza inmediatamente (al crearse el evento) [Fuente: 878].
2.  **`ENDS`**: Define cuándo dejará de ejecutarse el evento. Si se omite, el evento se ejecutará indefinidamente.

**Ejemplo de evento diario:**
```sql
CREATE EVENT paxarchive
ON SCHEDULE EVERY 1 DAY  -- Se repite cada día
STARTS '2009-01-01 00:00:00'
DO
    -- Lógica del evento (ej. limpieza de tablas)
    CALL ArchivarPasajeros();
```
[Fuente: 878]

### Estado del planificador y gestión de eventos

**Eliminación y Persistencia (DROP, ON COMPLETION)**

La gestión del ciclo de vida del evento incluye su eliminación manual o automática.

1.  **Eliminación Manual (`DROP`)**:
    Para borrar un evento permanentemente del servidor:
    ```sql
    DROP EVENT nombre_evento;
    ```
   .

2.  **Comportamiento al finalizar (`ON COMPLETION`)**:
- **Borrado Automático (Por defecto)**: Cuando un evento de ejecución única (`AT`) o un evento recurrente (`EVERY`) que ha alcanzado su fecha fin (`ENDS`) termina su ejecución, el servidor lo borra automáticamente del esquema.
- **Preservación (`PRESERVE`)**: Si se desea mantener la definición del evento en el sistema (por ejemplo, para auditoría o para reactivarlo manualmente en el futuro) después de que haya expirado, se debe incluir la cláusula **`ON COMPLETION PRESERVE`** en su creación o modificación.

**Fuentes:** [PostgreSQL: lenguaje SQL](https://www.postgresql.org/docs/current/sql.html); [rutinas y triggers](https://www.postgresql.org/docs/current/triggers.html); [PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql.html); [MySQL: eventos](https://dev.mysql.com/doc/refman/en/events.html); [Microsoft: Transact-SQL](https://learn.microsoft.com/sql/t-sql/). Dataset, consultas y explicaciones originales.
