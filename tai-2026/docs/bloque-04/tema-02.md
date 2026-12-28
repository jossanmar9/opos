# Tema 2. Bases de datos, almacenamiento, copias de seguridad y virtualización

**Programa:** administración de bases de datos; almacenamiento y su virtualización; políticas y procedimientos de backup y recuperación de sistemas físicos y virtuales; virtualización de sistemas y puestos de usuario.

## 1. Administración de un SGBD

El administrador de bases de datos (DBA) mantiene datos disponibles, coherentes, protegidos y recuperables. Instala y configura instancias, gestiona usuarios/roles, espacio, conexiones, transacciones, índices, estadísticas, replicación, actualización y copias. Una instancia es conjunto de procesos y memoria de motor en ejecución según arquitectura; una base organiza datos y catálogos; un esquema agrupa objetos. PostgreSQL llama clúster al conjunto de bases gestionado por una instancia (no necesariamente clúster de varios nodos). SQL Server instancia contiene varias bases; Oracle distingue instancia y base y puede utilizar arquitectura multitenant. No intercambiar terminología sin contexto.

Los datos se organizan en páginas/bloques, ficheros, segmentos y espacios según motor. Buffer pool/cache mantiene páginas en memoria. El log de transacciones registra cambios de manera que permiten recuperar coherencia: write-ahead logging (WAL) exige que información de log necesaria se persista antes de páginas de datos correspondientes. Un checkpoint reduce trabajo de recuperación sincronizando estado conforme a motor, no es backup ni implica que toda transacción de usuario esté confirmada. En crash recovery se rehacen cambios necesarios y se descartan/revierten efectos no confirmados según arquitectura. La durabilidad depende de política de fsync/confirmación y almacenamiento fiable; desactivar sincronización para ganar rendimiento puede perder coherencia o transacciones.

La configuración inicial define ubicación de datos y logs, puerto (p. ej. PostgreSQL 5432, MySQL 3306, SQL Server 1433 para instancia predeterminada típica, no garantía), memoria, conexiones, auditoría, locale/collation y método de acceso. Evitar exponer SGBD a Internet sin justificación; permitir redes y roles necesarios, TLS cuando procede, administración por canal controlado. Las contraseñas no se escriben en comandos visibles o repositorios. Aplicaciones con cuenta específica y mínimos privilegios; separar roles lectura, escritura, operación, backup y DBA. En PostgreSQL pg_hba.conf controla reglas de autenticación por tipo de conexión, base, usuario y dirección; la primera regla aplicable importa. postgresql.conf contiene parámetros del servidor. Algunos requieren reload, otros restart; revisar contexto por documentación y verificar estado.

```sql
CREATE ROLE lector_tai NOLOGIN;
GRANT CONNECT ON DATABASE ejemplo TO lector_tai;
GRANT USAGE ON SCHEMA public TO lector_tai;
GRANT SELECT ON ALL TABLES IN SCHEMA public
TO lector_tai;
```

Ejemplo de laboratorio PostgreSQL (base ejemplo existente, ejecutar como propietario según contexto). El último grant se refiere a tablas existentes, no automáticamente futuras; ALTER DEFAULT PRIVILEGES por creador adecuado configura futuros objetos. Crear rol no login permite agrupar privilegios; usuarios con LOGIN y autenticación asignados mediante políticas. Diferenciar permisos de esquema, tabla, secuencia y función. En SQL Server login sirve nivel instancia, user de base vinculado según configuración; roles de servidor/base difieren. MySQL usa cuenta usuario@host; los grants especifican alcance. No conceder superusuario a aplicación para solucionar error de permiso.

## 2. Concurrencia, mantenimiento y diagnóstico

Las transacciones protegen unidad de trabajo (ACID). Un aislamiento pobre puede permitir lecturas no repetibles, fantasmas u otras anomalías; la implementación depende de SGBD. PostgreSQL MVCC mantiene versiones de filas; sesiones observan instantáneas según aislamiento. Una transacción larga puede impedir limpieza de versiones antiguas y aumentar tamaño. SQL Server utiliza locks y opciones de row versioning; InnoDB combina MVCC y bloqueo. Un deadlock ocurre si dos transacciones esperan mutuamente recursos: T1 posee A y espera B, T2 posee B y espera A; el motor detecta o resuelve según sistema y aborta víctima. La aplicación debe reintentar transacción segura, y ordenar adquisición de recursos reduce riesgo.

En PostgreSQL VACUUM recupera espacio reutilizable y gestiona versiones muertas; autovacuum automatiza según umbrales, ayuda evitar wraparound y mantiene estadísticas con ANALYZE. VACUUM ordinario normalmente no devuelve todo espacio al sistema de archivos ni bloquea toda operación; VACUUM FULL reescribe tabla y requiere bloqueo fuerte/espacio adicional. REINDEX reconstruye índices según opciones; ANALYZE actualiza estadísticas para optimizador. No ejecutar mantenimiento pesado durante pico sin plan. En MySQL OPTIMIZE TABLE puede reconstruir según motor; SQL Server mantiene estadísticas e índices con estrategias según fragmentación y carga; no aplicar regla rígida de porcentaje sin medir.

```sql
SELECT datname, numbackends, xact_commit, xact_rollback
FROM pg_stat_database;
SELECT pid, state, wait_event_type, wait_event
FROM pg_stat_activity
WHERE datname = current_database();
```

Las vistas son diagnóstico de PostgreSQL, permisos pueden limitar detalle y algunas columnas/estadísticas depender de versión. Las consultas y logs pueden contener información sensible; no exportarlos sin control. EXPLAIN describe plan estimado; EXPLAIN ANALYZE ejecuta consulta: para UPDATE/DELETE efectos reales si no se controla transacción y efectos externos. Un índice B-tree facilita igualdad y rango; hash, GIN, GiST, BRIN sirven patrones específicos según motor. Añadir índice a toda columna aumenta escrituras, almacenamiento y mantenimiento. Examinar selectividad, consultas frecuentes y estadísticas. Una tabla de millones de filas con filtro poco selectivo puede ser más rápida usando secuencial.

Pool de conexiones reduce coste de abrir conexiones pero no permite número infinito. Si motor admite 100 y aplicación tiene 8 réplicas con pool máximo 20 cada una, demanda potencial 160 más tareas DBA. Ajustar límites y timeouts, reservar administración y monitorizar conexiones idle in transaction. Un pool no soluciona consultas bloqueadas. En una emergencia, antes de cancelar sesión verificar usuario, transacción, impacto y si acción puede revertir operación crítica. Cancelar consulta suele distinto de terminar sesión. Revisar crecimiento del WAL/binlog, disco disponible, réplicas y slots abandonados; no borrar log manualmente.

Replicación física copia cambios a nivel de almacenamiento/log; lógica replica operaciones/filas según publicación y suscripción. Síncrona espera confirmaciones según configuración, reduce cierta pérdida ante fallo pero puede aumentar latencia y afectar disponibilidad. Asíncrona permite retraso y pérdida reciente al promover réplica. Una réplica puede servir lectura, pero retraso rompe lectura inmediata de propia escritura. Failover promueve nodo, requiere evitar split-brain y redirigir clientes de manera coordinada. Failback devuelve operación a topología deseada tras recuperación. Una réplica replica también borrados y cambios maliciosos: no sustituye backup histórico.

## 3. Almacenamiento físico y lógico

Un HDD utiliza platos/cabezas, su rendimiento depende de búsqueda y rotación; SSD usa memoria flash y controlador, con bloques de borrado y gestión de desgaste. NVMe es protocolo diseñado para almacenamiento no volátil sobre PCIe en usos comunes; SATA interfaz con AHCI habitual, SAS orientada a entornos empresariales. M.2 es formato/conector, no garantía de NVMe ni velocidad. En SSD TRIM/deallocate comunica bloques que ya no se necesitan; wear leveling reparte desgaste y over-provisioning reserva capacidad. TBW/DWPD son indicadores de resistencia según condiciones del fabricante, no fecha exacta de falla. SMART y telemetría NVMe aportan alertas, pero ausencia de error no garantiza salud.

Capacidades decimales (1 TB=10^12 bytes) y binarias (1 TiB=2^40 bytes) difieren. Disco 4 TB contiene aproximadamente 3,64 TiB antes de formato/sobreaprovisionamiento. Rendimiento: throughput MB/s, IOPS operaciones/s, latencia tiempo por operación, profundidad cola solicitudes pendientes. 1.000 IOPS de 4 KiB equivalen a 4.096.000 B/s, unos 4,096 MB/s, aunque latencia y patrón importan. En tareas aleatorias pequeñas IOPS/latencia pesan; en copia secuencial throughput. Un enlace 10 Gbit/s tiene límite teórico 1,25 GB/s antes de overhead. No confundir bit/s con byte/s.

DAS (Direct Attached Storage) conectado directamente a servidor, como discos internos/SAS; NAS presenta archivos por red (NFS/SMB); SAN presenta dispositivos de bloques por red, comúnmente Fibre Channel o iSCSI. Un LUN es unidad lógica presentada a iniciador, no necesariamente disco físico. Multipath ofrece rutas redundantes hacia almacenamiento, no duplica datos por sí solo. iSCSI encapsula SCSI sobre TCP/IP; Fibre Channel usa red y protocolo específico. NVMe-oF lleva comandos NVMe sobre fabrics compatibles. Almacenamiento de objetos usa objetos, metadatos e identificadores/buckets accesibles por API (p. ej. S3 compatible); no es exactamente sistema POSIX ni disco de bloques. Adecuado para copias, documentos y grandes datos; requerimientos de consistencia, permisos y coste por operación dependen de servicio.

| Modalidad | Unidad de acceso | Uso típico |
|---|---|---|
| DAS | Bloques locales | Host, VM local |
| NAS | Ficheros/directorios | Compartidos y backup |
| SAN | Bloques/LUN | Clúster y bases empresariales |
| Objeto | Objetos mediante API | Archivo, copias y recursos web |

## 4. RAID y virtualización del almacenamiento

RAID combina discos para disponibilidad/rendimiento según nivel. RAID 0 distribuye bloques (striping), sin tolerancia; RAID 1 refleja datos (mirroring); RAID 5 usa paridad distribuida y tolera fallo de uno; RAID 6 doble paridad, tolera dos; RAID 10 combina espejos y striping, tolerancia depende de qué discos fallen. Con discos iguales de capacidad C y N unidades, fórmulas aproximadas (antes de formato y reserva):

| RAID | Mínimo típico | Capacidad útil | Tolerancia |
|---|---:|---|---|
| 0 | 2 | N por C | Ninguna |
| 1 (espejo de 2) | 2 | C | Un disco del par |
| 5 | 3 | (N-1) por C | 1 disco |
| 6 | 4 | (N-2) por C | 2 discos |
| 10 | 4 (pares) | N/2 por C | 1 o más si en pares distintos |

Con 6 discos de 4 TB, RAID 5=20 TB, RAID 6=16 TB, RAID 10=12 TB, RAID 0=24 TB. Si tamaños distintos, normalmente tamaño efectivo limitado por menor según implementación. Un hot spare espera para reconstrucción y no aporta capacidad útil; no confundir con hot swap, capacidad física de sustituir en caliente. La reconstrucción consume I/O y estresa restantes; un segundo fallo durante RAID5 puede causar pérdida. RAID6 reduce riesgo frente a dos fallos, pero no protege contra borrado, ransomware, incendio, corrupción lógica propagada, fallo controlador o errores simultáneos superiores a tolerancia. RAID no es backup.

En RAID de paridad, escritura pequeña clásica puede requerir leer dato/paridad anteriores y escribir nuevos datos/paridad (penalización read-modify-write), RAID6 incrementa operaciones; controladores con caché protegida, full-stripe writes y algoritmos cambian comportamiento. No tomar multiplicador rígido como rendimiento universal. RAID por hardware usa controlador y caché; por software (mdadm, Storage Spaces y otras) usa recursos host. Una caché write-back sin protección ante pérdida energía puede comprometer durabilidad; write-through confirma tras escritura conforme a diseño. Verificar batería/supercondensador y política de flush. No retirar disco sano sin identificar slot correcto.

Virtualizar almacenamiento abstrae dispositivos físicos en pools y volúmenes lógicos. LVM: PV → VG → LV → filesystem. Thin provisioning asigna bloques reales según uso; puede prometer más capacidad lógica que física, exige alertas y límites. Thick provisioning reserva capacidad según modalidad. Ejemplo: pool 10 TB, LUN A 8 TB y B 8 TB thin con ocupación real 2+3=5 TB. Si crecen a 7 y 5 TB, demanda real 12 TB supera pool; se necesitan expansión/limpieza antes. Eliminar archivo no siempre devuelve capacidad al pool sin discard/TRIM/unmap compatible. Snapshot copy-on-write o redirect-on-write conserva versiones mediante referencias y cambios; consume espacio al divergir, no es copia independiente si comparte pool. Dedupe elimina bloques repetidos; compresión reduce tamaño, ambos tienen coste y ratio variable; cifrado previo suele dificultar deduplicación/compresión.

Tiering mueve datos según uso entre niveles (SSD rápido/HDD capacidad); caché mantiene copias rápidas, no sustituye redundancia. QoS limita IOPS y throughput para evitar vecino ruidoso. Sistemas distribuidos como Ceph abstraen almacenamiento de bloques, archivos u objetos; replicación conserva copias, erasure coding divide datos y paridad según perfil. En esquema 4+2, por 4 fragmentos de datos hay 2 de paridad, eficiencia ideal 4/6=66,7%, tolera dos fragmentos perdidos bajo dominios correctos; no igualar fragmento a servidor sin diseño. Separar dominios de fallo, monitorizar rebalanceo y reservar capacidad.

## 5. Política de backup: objetivos y clases

Backup es copia recuperable de datos/configuración a un punto o periodo, independiente según política. RPO (Recovery Point Objective) es pérdida máxima de datos tolerada medida en tiempo; RTO (Recovery Time Objective) tiempo objetivo hasta recuperar servicio. RPO=30 minutos exige que datos recuperables no queden a más de 30 min del incidente, no garantiza restauración rápida. RTO=2 h exige recuperar funcionamiento en dos horas incluyendo detección/coordinación y validación según definición. MTPD/MAO se refiere a máxima interrupción tolerable de negocio; objetivos se fijan en análisis de impacto. RTO debe ser compatible con dependencias y tolerancia. RPO cero requiere diseño y garantías específicas, no se afirma por réplica nominal.

| Tipo | Qué copia | Para restaurar |
|---|---|---|
| Completa | Todo ámbito definido | Última completa válida |
| Incremental | Cambios desde última copia pertinente | Completa y cadena de incrementales |
| Diferencial | Cambios desde última completa | Completa y última diferencial |
| Sintética completa | Reconstrucción desde completas/incrementales en repositorio | Cadena consolidada según herramienta |
| Continua / log | Cambios o registros de transacción | Base y registros hasta objetivo |

Ejemplo: domingo completa 500 GB; lunes cambia 20 GB; martes 30 GB (de los que 10 GB ya cambiaron lunes). Incrementales 500+20+30=550 GB; diferenciales 20 lunes y 40 martes (unión de bloques), total guardado 560 GB si se mantienen dos. Restaurar martes: incremental 500+20+30; diferencial 500+40. Cálculo ideal, compresión, dedup y granularidad cambian tamaño. Un esquema incremental puede tener menor transferencia diaria, pero mayor dependencia de cadena en restauración. Diferencial crece hasta próxima completa.

Regla 3-2-1: tres copias (producción y dos adicionales), al menos dos medios/tecnologías o dominios de almacenamiento diferenciados, una fuera de sitio. Extensión 3-2-1-1-0 añade copia offline/inmutable y cero errores verificados, como práctica de resiliencia. No es ley universal ni garantía automática. Una copia en otro directorio del mismo disco no aporta independencia. Usar mínimo privilegio, separación de identidades, inmutabilidad cuando proceda, cifrado en tránsito/reposo, custodia de claves y ubicación conforme a clasificación. Si atacante tiene credenciales de producción y backup con capacidad de borrar todo, redundancia nominal falla. Copias de datos personales requieren retención y acceso conforme a finalidad.

Políticas: qué sistemas, dependencias, frecuencia, ventanas, retención, ubicación, cifrado, responsable, alarmas, restauración probada y eliminación segura. GFS (abuelo-padre-hijo) rota diarios, semanales, mensuales; ajustar según normativa/negocio. No confundir archivado (retención de largo plazo y consulta conforme a necesidad) con backup (recuperación). Registrar exclusiones y por qué (cachés reconstruibles, archivos temporales), incluir configuración, secretos recuperables bajo custodia, catálogos, certificados, jobs, licencias y documentación. Un backup con contraseña perdida no se restaura. Pruebas deben verificar integridad, completitud, permisos y coherencia de aplicación, no solo botón «successful».

## 6. Copias y recuperación de bases de datos

Copias lógicas extraen definiciones y datos en formato SQL/archivo lógico; permiten restaurar objetos selectivos y cierta portabilidad/versiones según compatibilidad. Copias físicas conservan archivos/páginas y log conforme al mecanismo, suelen ser eficientes para grandes instancias y recuperación exacta dentro de compatibilidad. Copiar directorio de una BD activa sin protocolo puede capturar páginas inconsistentes y no recuperables. Cold backup con motor detenido y todos datos necesarios; hot backup usa herramientas que coordinan snapshot/log y permiten servicio activo. Consistencia de crash vs aplicación: la primera equivale a corte abrupto recuperable si log correcto; la segunda coordina aplicación para consistencia semántica. En bases con transacciones entre servicios, snapshot aislado no garantiza coherencia global.

PostgreSQL pg_dump crea copia lógica consistente de una base; pg_dumpall incluye objetos globales como roles y definiciones de bases, con capacidades y permisos según comando; pg_restore recupera formatos custom/directory/tar. Archivo plain se restaura con psql, no pg_restore. Los roles, tablespaces, extensiones y permisos deben considerarse. Ejemplo laboratorio con conexión autorizada, base destino separada:

```bash
pg_dump -Fc -d ejemplo -f ejemplo.dump
pg_restore --list ejemplo.dump
createdb ejemplo_prueba
pg_restore --exit-on-error -d ejemplo_prueba ejemplo.dump
```

No ejecutar restauración sobre producción sin plan, revisar efectos y objetos globales. pg_dump no es WAL backup ni permite PITR arbitrario por sí solo. Para PITR PostgreSQL combina base backup (p. ej. pg_basebackup) y archivo continuo de WAL, y restaura hasta fecha/hora/LSN/transacción objetivo según opciones. Asegurar que segmentos necesarios se archivan íntegros, y monitorizar fallos y capacidad. En versiones modernas se usa recovery.signal y restore_command con recuperación configurada; versiones antiguas tienen recovery.conf. No borrar pg_wal manualmente. El log retenido por réplica/slot o archivo fallido puede llenar disco. Probar restauración aislada, verificar timeline y objetivo, no permitir que réplica recuperada se conecte accidentalmente a producción durante ensayo.

MySQL mysqldump produce copia lógica; --single-transaction para tablas transaccionales como InnoDB con limitaciones, cambios DDL durante copia y tablas no transaccionales requieren consideración. Binlog permite recuperación a un punto tras restaurar base con posición/GTID adecuados. Herramientas físicas específicas por versión y motor ofrecen hot backup. SQL Server define modelos de recuperación Simple, Full y Bulk-logged; Full permite copias de log y PITR en condiciones, necesita cadena de log; Simple no permite backups de log convencionales para PITR. Backup full incluye log necesario para coherencia, no todos los logs posteriores. Restaurar full con NORECOVERY, diferencial compatible si existe, después logs en orden y RECOVERY final; STOPAT según objetivo/modelo. Una diferencial depende de su base full, no de cualquier full (considerar copy-only). Oracle RMAN gestiona copias físicas y archived redo para recuperación conforme a configuración; Data Pump exporta/importa objetos lógicos.

Caso: pérdida a las 16:40, full 00:00, logs cada 15 min, último log válido 16:30. RPO real aproximado 10 min si se restaura 16:30; puede haber tail log recuperable si almacenamiento permite, no asumir. Si el incidente fue DELETE indebido a 16:05 y se conserva WAL/binlog/log suficiente, restaurar a justo antes de operación en entorno separado, extraer filas o promover recuperación según estrategia, evitando eliminar cambios legítimos posteriores sin análisis. No reescribir producción directamente para rescatar una tabla si puede hacerse recuperación aislada.

## 7. Sistemas físicos y virtuales: estrategias

Backup basado en archivo conserva datos y metadatos seleccionados: ACL, propietario, timestamps, enlaces según herramienta. Backup de imagen/bare metal conserva particiones, sistema, cargador, configuración y datos según alcance para restaurar a disco/equipo compatible. Recuperación bare-metal necesita medio de arranque, drivers y opciones de cifrado. VSS de Windows coordina requester, writers y providers para copia consistente; no todo software tiene writer correcto. Linux herramientas filesystem/volumen pueden tomar snapshot, pero para aplicaciones deben coordinar flush/quiesce según documentación. Una copia de archivos abiertos puede no ser consistente. Comprobar aplicaciones y datos de usuario, no solo que equipo arranca.

Backup agente en VM opera dentro de huésped y entiende aplicaciones; a nivel hipervisor puede copiar discos/configuración completos eficientemente mediante snapshot/CBT (changed block tracking) según producto. Crash-consistent no garantiza que aplicaciones distribuidas estén sincronizadas; application-consistent usa VSS u otros agentes, y puede fallar en quiesce aunque snapshot exista. Snapshot o checkpoint en mismo datastore no es backup independiente; huella delta crece y cadenas largas degradan rendimiento/espacio. Una restauración granular extrae archivo, VM completa reconstruye discos/estado según copia. Instant recovery ejecuta VM desde repositorio temporalmente, requiere rendimiento y migración posterior; no elimina validación.

Caso: backup de servidor virtual incluye VMDK/VHDX pero no configuración de red, identidad, secretos de acceso ni requisitos de base externa. VM restaura y arranca, pero servicio no funciona. Plan de recuperación enumera dependencias: DNS, identidad, base, almacenamiento, certificados, firewall y secretos. Restaurar en secuencia, aislar IP/nombre duplicados de producción, comprobar aplicaciones y usuarios de prueba, registrar tiempos. Si copia es antigua, aplicar parches/controles antes de exponerla. Restaurar punto anterior puede reintroducir credenciales revocadas, considerar remediación.

Estimación: 1,2 TB a rendimiento efectivo 150 MB/s requiere 1.200.000 MB /150=8.000 s (2 h 13 min), más preparación y verificación. Si RTO 1 h, copia correcta no basta; réplica recuperable, recuperación instantánea o throughput mayor, recuperación por prioridades según impacto. Enlace 1 Gbit/s teórico 125 MB/s, efectivo menor; mover 1 TB supera 2 h 13 min teóricas. Medir pruebas reales con cifrado, compresión, latencia, pequeños archivos y saturación.

## 8. Virtualización de sistemas

Un hipervisor (VMM) permite ejecutar máquinas virtuales aisladas con hardware virtual. Tipo 1 se ejecuta directamente sobre hardware (ESXi, Hyper-V en su arquitectura, Xen; KVM se integra en kernel Linux y suele clasificarse tipo 1 junto a QEMU/host); tipo 2 funciona sobre OS anfitrión (VirtualBox, VMware Workstation según arquitectura clásica). La clasificación explica posición del VMM, no implica que tipo 1 carezca de sistema de gestión. Hyper-V tiene partición padre. Virtualización completa ejecuta huésped sin modificaciones especiales mediante virtualización de CPU; paravirtualización utiliza interfaces/drivers cooperativos, como virtio, para reducir overhead; emulación reproduce arquitectura distinta con coste. Extensiones Intel VT-x/AMD-V, SLAT EPT/NPT e IOMMU facilitan CPU/memoria/dispositivos.

Una VM recibe vCPU, RAM, discos y NIC virtual. Overcommit asigna recursos nominales superiores a físicos, basado en no uso simultáneo; significa riesgo de competencia. Ballooning permite recuperar memoria del huésped cooperando con driver; swapping del hipervisor puede penalizar latencia. CPU scheduling y ready time indican espera de vCPU por CPU física según hipervisor. Reservas garantizan mínimos bajo condiciones; límites restringen máximo; shares prioridades relativas. Una VM con demasiadas vCPU puede empeorar scheduling. Dimensionar según métricas, no asignar todos recursos «por si acaso». NUMA afecta acceso a memorias de diferentes nodos; grandes VMs requieren diseño apropiado.

Discos virtuales fixed/thick o dinámicos/thin: un virtual de 100 GB puede ocupar menos físicamente; snapshots añaden discos delta. NIC en bridge/external se conecta a red según vSwitch, NAT traduce/sale con host, host-only/internal delimita comunicación según producto. Una red virtual no garantiza aislamiento si se puentea sin firewall o VLAN incorrecta. Migración en vivo mueve ejecución/memoria entre hosts compatibles, requiere red, almacenamiento o migración de storage, CPU compatible y controles. Alta disponibilidad reinicia VM en otro host tras fallo; no significa cero interrupción. Fault tolerance replica ejecución según producto y limitaciones. Clúster necesita quórum/fencing para evitar dos propietarios activos del mismo recurso. DRS/balanceo dinámico distribuye carga según capacidades.

## 9. Virtualización de puestos de usuario y aplicaciones

VDI ofrece escritorios virtuales en infraestructura central, cada usuario accede por protocolo de presentación remota. Persistente conserva escritorio personalizado; no persistente se reconstruye desde imagen maestra, perfiles/datos deben conservarse separadamente. Un broker autentica/asigna sesión a pool o escritorio; gateway protege acceso externo; hosts e imágenes suministran capacidad. RDS/session-based comparte OS servidor entre sesiones de usuarios aisladas según controles, distinto de VM por usuario. Publicación de aplicaciones (RemoteApp u otros) muestra ventana remota sin escritorio completo. DaaS ofrece escritorio como servicio, responsabilidades según contrato. Virtualización de aplicaciones entrega aplicaciones aisladas o transmitidas según tecnología, no necesariamente VM completa.

Ventajas: gestión central, acceso flexible, reducir datos locales, provisión y actualización homogénea. Riesgos: dependencia de red, latencia, concentración de impacto, licencias, capacidad CPU/RAM/GPU y almacenamiento, periféricos y experiencia usuario. Durante logon storm muchos perfiles inician a la vez, elevan IOPS y autenticación; dimensionar por pico. Redirección de portapapeles/discos/impresoras debe limitarse por política. Thin clients prolongan vida de terminales, pero accesibilidad, videoconferencia y multimedia pueden requerir optimización. No afirmar que VDI cifra todo ni impide captura de pantalla.

## 10. Autoevaluación razonada

- ¿WAL es backup independiente? No, requiere base y archivo adecuado para recuperación.
- ¿Replicación sustituye backup? No, propaga cambios/borrados.
- ¿RAID6 de 6 discos de 4 TB ofrece 16 TB útiles teóricos? Sí.
- ¿NAS presenta ficheros y SAN bloques? Habitualmente sí.
- ¿Qué significa thin provisioning? Asignar espacio real a demanda, vigilar pool.
- ¿Para restaurar incremental se necesitan anteriores? Sí, cadena válida y completa.
- ¿RPO es objetivo de tiempo de recuperación? No, pérdida tolerada.
- ¿pg_dump permite PITR arbitrario? No.
- ¿Snapshot independiente del datastore? No normalmente.
- ¿VDI y RDS por sesiones son idénticos? No, escritorios VM frente a sesiones compartidas según modelo.

**Fuentes:** [PostgreSQL: Backup and Restore](https://www.postgresql.org/docs/current/backup.html); [PostgreSQL: mantenimiento](https://www.postgresql.org/docs/current/maintenance.html); [Microsoft SQL Server: backup y restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/); [Microsoft Hyper-V](https://learn.microsoft.com/windows-server/virtualization/hyper-v/); [Red Hat: almacenamiento](https://docs.redhat.com/); [NIST SP 800-34: contingencia](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final). Ejemplos y casos propios.
