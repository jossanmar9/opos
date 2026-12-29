# SQL: teoría y ejercicios resueltos
## Entorno de trabajo
Los ejercicios siguientes se ejecutan sobre una base de datos SQLite ficticia, sin datos personales. Algunas funciones y tipos varían entre gestores. Las consultas son de lectura.
### Tablas de ejemplo
```sql
CREATE TABLE unidad(id INTEGER PRIMARY KEY,
 nombre TEXT NOT NULL);
CREATE TABLE ticket(id INTEGER PRIMARY KEY,
 unidad_id INTEGER REFERENCES unidad(id),
 estado TEXT, dias INTEGER);
INSERT INTO unidad VALUES
 (1,'Soporte'),(2,'Redes'),(3,'Desarrollo');
INSERT INTO ticket VALUES
 (1,1,'Abierto',2),(2,1,'Cerrado',6),
 (3,2,'Abierto',9),(4,2,'Abierto',1),
 (5,NULL,'Abierto',4);
```
## Conceptos
SELECT consulta columnas; WHERE filtra filas; GROUP BY agrupa; HAVING filtra grupos; ORDER BY ordena. INNER JOIN devuelve coincidencias; LEFT JOIN conserva las filas de la tabla izquierda incluso sin coincidencia. NULL representa ausencia de valor conocido: se compara con IS NULL, no con = NULL. COUNT(*) cuenta filas; COUNT(columna) solo valores no nulos. DISTINCT elimina duplicados del resultado seleccionado.
Las claves primarias identifican filas y las foráneas referencian claves de otra tabla. La normalización limita redundancia y anomalías. Las transacciones permiten delimitar operaciones; verifica aislamiento y comportamiento según el gestor. No interpolar entradas en SQL; utilizar parámetros.
## Consultas con solución comprobada
