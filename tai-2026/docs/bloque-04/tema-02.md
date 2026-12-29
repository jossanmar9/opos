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

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_2](https://github.com/gabrilov/tai/blob/main/md/b4_2.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Almacenamiento directo (DAS - Direct Attached Storage)

**Tecnologías de Interfaz en DAS**

Para el examen, es crucial distinguir las interfaces que se utilizan típicamente en entornos DAS. Las preguntas suelen centrarse en las características de estos buses:

**1. PATA (Parallel ATA) / IDE**
- **Concepto**: Es una tecnología tradicional (actualmente en desuso en servidores modernos) que utiliza transmisión paralela.
- **Características clave para examen**:
- Un cable PATA puede conectar un máximo de **dos dispositivos** (Maestro y Esclavo).
- Utiliza cables anchos de 40 u 80 hilos.
- Velocidades teóricas máximas: hasta **133 MBps** (ATA/133).

**2. SATA (Serial ATA)**
- **Concepto**: Evolución de PATA que utiliza un bus serie. Es la interfaz estándar para almacenamiento de bajo coste y alta capacidad.
- **Características clave**:
- Conexión **punto a punto**: cada dispositivo tiene su propio cable y puerto (no hay maestro/esclavo).
- Comunicación **Half-Duplex** (no puede leer y escribir simultáneamente con la misma eficiencia que SAS).
- Soporta **Hot-Swap** (intercambio en caliente).
- Velocidades típicas: SATA I (1.5 Gbps), SATA II (3 Gbps), SATA III (**6 Gbps**).

**3. SCSI (Small Computer System Interface)**
- **Concepto**: Históricamente el estándar para servidores por su inteligencia, capacidad de encadenamiento y rendimiento.
- **Características clave**:
- Permite conectar múltiples dispositivos (típicamente 8 o 16) en un solo bus (daisy-chain).
- Interfaz paralela en sus versiones clásicas (SPI - SCSI Parallel Interface).
- Requiere terminadores en el bus.

**4. SAS (Serial Attached SCSI)**
- **Concepto**: Es el estándar empresarial actual para DAS, reemplazando al SCSI paralelo. Mantiene el conjunto de comandos robusto de SCSI pero utiliza transmisión serie.
- **Características clave para examen**:
- Comunicación **Full-Duplex** (lectura y escritura simultánea).
- **Retrocompatibilidad con SATA**: Se pueden conectar discos SATA en una controladora SAS (pero NO al revés).
- Soporta direccionamiento de hasta 65.535 dispositivos mediante expansores.
- Velocidades: 3 Gbps, 6 Gbps, 12 Gbps (SAS-3), 24 Gbps (SAS-4).

**5. NVMe (Non-Volatile Memory Express)**
- Aunque a menudo se asocia con el interior del servidor, NVMe es técnicamente una conexión directa a través del bus PCIe, eliminando los cuellos de botella de los controladores SATA/SAS tradicionales. Ofrece **paralelismo masivo** (64K colas con 64K comandos cada una).

**Comparativa con el concepto "Islas de Datos"**

Un concepto recurrente en la teoría de almacenamiento es el problema de las **"Islas de Información"** o "Islas de Datos" generado por DAS.
- En un entorno con 10 servidores DAS, tienes 10 puntos de gestión independientes.
- Si el Servidor A se queda sin espacio y al Servidor B le sobra el 50%, **no se puede reasignar** el espacio de B hacia A de forma dinámica.
- Esto provoca ineficiencia en el uso de recursos y complica las políticas de backup centralizado (hay que instalar agentes de backup en cada servidor individualmente).

### Protocolos de bloque: SCSI, iSCSI, Fibre Channel (FC) y FCoE

**Fibre Channel over Ethernet (FCoE)**

**FCoE** es un protocolo de convergencia diseñado para reducir la cantidad de cables y adaptadores en el centro de datos.

**Funcionamiento:**
- **Encapsulamiento directo**: Empaqueta las tramas de Fibre Channel directamente dentro de tramas **Ethernet**. A diferencia de iSCSI, **NO utiliza la capa IP (TCP/IP)**; es un protocolo de capa 2.
- **Requisito de red (DCB)**: Para funcionar, FCoE requiere una red Ethernet mejorada llamada **Data Center Bridging (DCB)** o "Ethernet sin pérdidas". DCB añade mecanismos de control de flujo (PFC) para evitar la pérdida de paquetes, algo que el Ethernet estándar no garantiza.
- **Objetivo**: Permite usar un solo cable (Converged Network Adapter - CNA) para transportar tanto tráfico de red (LAN) como de almacenamiento (SAN).

**Cuadro Comparativo de Protocolos**

Esta tabla resume las diferencias clave que suelen ser objeto de preguntas tipo test:

| Característica | iSCSI | Fibre Channel (FC) | FCoE |
| --- | --- | --- | --- |
| **Transporte** | TCP/IP sobre Ethernet | Protocolo FCP nativo | Ethernet (sin IP) |
| **Infraestructura** | Switches Ethernet estándar | Switches FC dedicados | Switches Ethernet DCB |
| **Direccionamiento** | IQN (iSCSI Qualified Name) | WWN (World Wide Name) | WWN (sobre MAC) |
| **Fiabilidad** | Depende de TCP (retransmisión) | Garantizada por hardware | Garantizada por DCB |
| **Coste** | Bajo (usa red existente) | Alto (red dedicada) | Medio (hardware convergente) |
| **Uso principal** | Pymes, Virtualización, Secundario | Bases de datos críticas, Alto I/O | Convergencia de I/O en racks |

### Virtualización basada en Host: Gestores de volúmenes lógicos (LVM) y sistemas de archivos

**Arquitectura de LVM (Logical Volume Manager)**

El LVM introduce una capa de abstracción entre el dispositivo físico y el sistema de archivos. Su función principal es agrupar múltiples dispositivos físicos en un único "pool" de almacenamiento y luego dividir ese pool en volúmenes lógicos flexibles.

La jerarquía de objetos en LVM es fundamental para el examen y se estructura de la siguiente manera:

| Entidad LVM | Descripción Técnica | Función |
| --- | --- | --- |
| **Physical Volume (PV)** | Dispositivo de bloque físico (disco entero, partición o LUN de una SAN) inicializado para uso de LVM. | Proporciona la capacidad bruta al sistema. Se crea con `pvcreate`. |
| **Volume Group (VG)** | Agrupación de uno o más PVs que forman un pool de almacenamiento unificado. | Actúa como el disco duro virtual gigante del que se extrae espacio. |
| **Logical Volume (LV)** | Dispositivo de bloque virtual creado a partir del espacio libre del VG. | Es la unidad que el sistema operativo formatea (ext4, xfs, ntfs) y monta. Equivale a una partición tradicional. |
| **Physical Extent (PE)** | La unidad más pequeña de espacio en un PV (típicamente 4 MB). | Bloque básico para la asignación de espacio. Un LV es una colección de PEs mapeados. |

**Sistemas de Archivos y Montaje**

Una vez creado el Volumen Lógico (LV), el sistema operativo lo trata como un dispositivo de bloque estándar (ej. `/dev/vg_datos/lv_contabilidad`).

El proceso final para su uso implica:

1.  **Formateo**: Crear un sistema de archivos sobre el LV (ej. `mkfs.ext4 /dev/vg_datos/lv_contabilidad`).
2.  **Montaje**: Asignar el dispositivo a un directorio del árbol de directorios.
3.  **Persistencia**: Configurar el fichero `/etc/fstab` para que el montaje sea automático tras el reinicio.
- Ejercicio de repaso: ¿Qué archivo contiene la configuración de los puntos de montaje de los sistemas de ficheros? Respuesta: `/etc/fstab`.

### Virtualización basada en Array: Controladoras inteligentes (El estándar en SAN modernas)

**Estandarización y Gestión (SMI-S)**

Uno de los retos históricos de la virtualización basada en array ha sido la dependencia del fabricante (Vendor Lock-in), ya que las herramientas de gestión solían ser propietarias. Para solucionar esto, la industria adoptó estándares abiertos:
- **SMI-S (Storage Management Initiative Specification)**: Es una especificación desarrollada por la **SNIA** (Storage Networking Industry Association). Utiliza el modelo **CIM** (Common Information Model) para definir perfiles de gestión estandarizados.
- **Objetivo**: SMI-S permite la interoperabilidad entre proveedores, facilitando que una única consola de software administre cabinas, switches y virtualizadores de distintos fabricantes de forma unificada.

### Políticas de retención y rotación: Esquema Abuelo-Padre-Hijo (GFS) y Torres de Hanói

**Esquema Torres de Hanói**

Este método es más complejo y se basa en las matemáticas del rompecabezas de las Torres de Hanói. Utiliza un algoritmo recursivo para optimizar el ciclo de copias, maximizando el periodo de retención histórica con el mínimo número de cintas posible.

En este esquema, cada conjunto de cintas (o medios) se comporta como un "disco" del rompecabezas. La frecuencia de uso de cada cinta sigue potencias de 2 (2^n):
- **Cinta A**: Se utiliza cada **2** días (sesiones 1, 3, 5, 7, 9...).
- **Cinta B**: Se utiliza cada **4** días (sesiones 2, 6, 10...).
- **Cinta C**: Se utiliza cada **8** días (sesiones 4, 12, 20...).
- **Cinta D**: Se utiliza cada **16** días, y así sucesivamente.

**Fórmula de movimientos:**
El número de movimientos (o sesiones de backup) necesarios para completar un ciclo con n cintas viene dado por la fórmula 2^n - 1. Esto significa que añadiendo una sola cinta más al conjunto, se duplica el historial de tiempo que se puede cubrir.

**Programación de ejemplo (Ciclo de 3 cintas):**

| Día del Ciclo | Cinta a Usar | Frecuencia |
| --- | --- | --- |
| 1 | A | Cada 2 días |
| 2 | B | Cada 4 días |
| 3 | A | Cada 2 días |
| 4 | C | Cada 8 días |
| 5 | A | Cada 2 días |
| 6 | B | Cada 4 días |
| 7 | A | Cada 2 días |
| 8 | D (o reinicio) | ... |

**Características Clave:**
- **Eficiencia:** Permite mantener copias muy antiguas sin necesidad de un archivo enorme de cintas. La cobertura se vuelve más dispersa cuanto más atrás se mira en el tiempo (guardamos muchas copias recientes y pocas muy antiguas), lo cual se alinea con la probabilidad real de necesitar restauraciones.
- **Desgaste desigual:** La principal desventaja técnica es que la "Cinta A" se utiliza con muchísima más frecuencia que la "Cinta E", lo que provoca un desgaste físico desigual de los soportes magnéticos.

**Tabla Comparativa de Estrategias**

| Característica | GFS (Abuelo-Padre-Hijo) | Torres de Hanói |
| --- | --- | --- |
| **Complejidad** | Baja (Intuitiva, basada en calendario) | Alta (Basada en algoritmo matemático) |
| **Uso de Medios** | Alto (Requiere más cintas para largo plazo) | Bajo (Optimiza la cantidad de cintas) |
| **Retención** | Estándar (Semanal/Mensual/Anual) | Exponencial (Duplica historial por cada cinta) |
| **Desgaste** | Relativamente uniforme por grupo | Muy desigual (Cintas recientes sufren más) |
| **Uso Típico** | Estándar corporativo, Pymes | Entornos con presupuesto limitado de medios |

***

**Probables Focos de Examen:**
- **Identificación de roles GFS:** Es muy común la pregunta: "¿En una rotación GFS, a qué corresponde la copia mensual?". Respuesta: Al **Abuelo**.
- **Fórmula de Hanói:** Pueden preguntar por la fórmula matemática que rige el movimiento o la cantidad de backups en Hanói: **2^n - 1**.
- **Concepto de Rotación:** Entender que el objetivo de estos esquemas es minimizar el número de medios utilizados mediante su reutilización sistemática.
- **Cálculo de cintas:** Un caso práctico simple tipo: "En un GFS con 4 cintas diarias, 4 semanales y 12 mensuales, ¿cuántas cintas necesitas?". Suma directa: 20 cintas.

### Medios de almacenamiento: Librerías de cintas (LTO), Backup a disco (D2D) y Almacenamiento de obj...

**Librerías de cintas (LTO - Linear Tape-Open)**

A pesar de la prevalencia del disco y la nube, la cinta magnética sigue siendo el estándar para el **archivado a largo plazo** y la última línea de defensa contra el Ransomware debido a su naturaleza "offline" (Air-Gap).

**Características Técnicas y Estándares:**
El estándar dominante es **LTO Ultrium**, desarrollado por un consorcio (HPE, IBM, Quantum).
- **Capacidad y Rendimiento:** Las generaciones modernas ofrecen capacidades masivas. Por ejemplo, **LTO-9** ofrece hasta 18 TB nativos (45 TB comprimidos) con tasas de transferencia de hasta 400 MB/s nativos. **LTO-10** proyecta capacidades aún mayores (hasta 100 TB comprimidos).
- **Tecnología de Cabezales:** A partir de LTO-8, se introdujeron cabezales **TMR (Tunneling Magnetoresistive)** para aumentar la densidad de grabación, sustituyendo a los anteriores GMR.
- **Compatibilidad (Generational Compatibility):**
- Históricamente (hasta LTO-7), una unidad LTO podía **leer** cintas de dos generaciones anteriores y **escribir** en la generación anterior.
- Desde **LTO-8 en adelante**, la compatibilidad se redujo a **leer y escribir solo una generación anterior** (n-1) debido a cambios físicos en la tecnología de grabación.

**Funcionalidades Críticas para el Examen:**

1.  **WORM (Write Once, Read Many):** Permite escribir datos una sola vez e impide su modificación o borrado. Es fundamental para el cumplimiento normativo y legal, garantizando la inmutabilidad de los datos.
2.  **Air-Gap (Brecha de Aire):** Una cinta extraída de la librería está físicamente desconectada de la red. Esto la hace invulnerable a ataques de cifrado (Ransomware) que se propagan por la red.
3.  **LTFS (Linear Tape File System):** Introducido en LTO-5, permite particionar la cinta. Una partición guarda el índice y la otra los datos. Esto permite ver y acceder a los archivos de la cinta en el sistema operativo como si fuera una memoria USB o disco duro (arrastrar y soltar), sin depender de software de backup complejo para la lectura básica.

### Retos y técnicas del backup en entornos físicos

**Recuperación física: Limitaciones frente a la abstracción del hardware**

La recuperación ante desastres en el mundo físico es intrínsecamente compleja debido a la **falta de separación entre el software (Sistema Operativo) y el hardware**. A diferencia de los entornos virtuales, donde el hipervisor abstrae los componentes físicos presentando un hardware estandarizado a la máquina virtual, en los entornos físicos el sistema operativo está estrechamente vinculado a los componentes específicos de la máquina donde se instaló.

Esta vinculación directa genera una rigidez técnica que dificulta la movilidad de las cargas de trabajo y la recuperación rápida en caso de fallo catastrófico del servidor.

### Optimización del almacenamiento: Deduplicación global en origen vs. destino

**El concepto de Deduplicación Global**

La deduplicación global es una capacidad arquitectónica que permite eliminar la redundancia de datos no solo dentro de un mismo trabajo de backup o un mismo nodo, sino **a través de múltiples fuentes, nodos y sitios geográficos** que comparten un repositorio común.

**Importancia:**
En los sistemas tradicionales sin deduplicación global, si el Cliente A y el Cliente B tienen el mismo archivo adjunto de correo electrónico, se almacenan dos veces (una por cada cliente). Con la deduplicación global, el sistema reconoce que el bloque de datos ya fue almacenado por el Cliente A, por lo que el Cliente B solo genera un puntero, independientemente de que sean servidores distintos.
- **Eficiencia en entornos distribuidos:** Es fundamental para empresas con múltiples sucursales (ROBO - Remote Office/Branch Office). Solo se replican datos únicos al centro de datos principal o a la nube, evitando la rehidratación de datos intermedios.
- **Escalabilidad:** Permite añadir más nodos al clúster de almacenamiento manteniendo una única tabla de índices global, lo que maximiza las tasas de deduplicación.

**Tabla comparativa: Origen vs. Destino**

Esta tabla resume los conceptos clave para el examen, contrastando el impacto en recursos:

| Característica | Deduplicación en Origen (Source-Side) | Deduplicación en Destino (Target-Side) |
| --- | --- | --- |
| **Punto de procesamiento** | Agente en el servidor/cliente de producción. | Dispositivo de Backup (Appliance) o Servidor de Medios. |
| **Uso de Ancho de Banda (Red)** | **Bajo / Óptimo**. Solo viajan datos únicos. Ideal para WAN. | **Alto**. Viajan todos los datos. Requiere LAN rápida. |
| **Carga de CPU en Producción** | **Alta**. El cliente calcula los hashes. | **Nula/Baja**. El procesamiento es off-host. |
| **Hardware necesario** | Utiliza el hardware existente del cliente. | Requiere hardware especializado (Appliance con CPU potente). |
| **Escenario Ideal** | Oficinas remotas, portátiles, conexiones lentas, nubes híbridas. | Datacenters con LAN rápida, aplicaciones de misión crítica sensibles a latencia de CPU. |

### Técnicas de "Quiescing": Cómo congelar la BD momentáneamente para el snapshot

**Orquestación del proceso en entornos VMware y Windows**

La técnica de quiescing no es una acción aislada, sino un procedimiento sincronizado entre tres capas lógicas: la solución de backup, el hipervisor y el sistema operativo invitado.

El flujo de trabajo estándar para una base de datos como SQL Server sobre VMware vSphere sigue estos pasos secuenciales, que son frecuentemente objeto de preguntas de ordenación en exámenes:

1.  **Solicitud**: El software de backup envía una orden al hipervisor (vSphere) para crear una instantánea con la opción de quiescing habilitada.

2.  **Inyección en el invitado**: El hipervisor se comunica con el Sistema Operativo invitado a través de las **VMware Tools** (o Integration Services en Hyper-V).

3.  **Invocación VSS**: Dentro del sistema operativo invitado, el proveedor VSS (Volume Shadow Copy Service) interactúa con el componente específico de la base de datos, conocido como **VSS Writer** (por ejemplo, SQL Server VSS Writer).

4.  **Congelación (Freeze)**: El VSS Writer instruye a la base de datos para que detenga momentáneamente las operaciones de entrada/salida (I/O) y vacíe los buffers de memoria al disco. En este momento, la base de datos está "congelada" y el disco es consistente.

5.  **Toma del Snapshot**: Con la I/O detenida, el hipervisor crea la instantánea del disco virtual. Al estar la base de datos en pausa, el archivo delta que se genera comienza desde un estado limpio.

6.  **Deshielo (Thaw)**: Inmediatamente después de crear el snapshot (cuestión de milisegundos), se envía una señal de "deshielo". La base de datos reanuda las operaciones normales de escritura y las transacciones que estaban en cola se procesan.

### Hipervisores Tipo 1 (Bare Metal) vs. Tipo 2 (Hosted): Diferencias de rendimiento y casos de uso

**Diferencias de Rendimiento**

El rendimiento es el factor diferenciador crítico. En un entorno de **Tipo 1**, la sobrecarga (overhead) es mínima, a menudo situada entre el **2% y el 5%** respecto a la ejecución nativa, debido a la ausencia de un sistema operativo de propósito general intermediario.

Por el contrario, en los hipervisores de **Tipo 2**, cada operación de Entrada/Salida (I/O) debe atravesar el sistema operativo anfitrión, lo que genera cuellos de botella, especialmente en operaciones intensivas de disco y red.

**Tabla Comparativa de Rendimiento y Arquitectura**

| Característica | Tipo 1 (Bare Metal) | Tipo 2 (Hosted) |
| --- | --- | --- |
| **Ubicación** | Directamente sobre el Hardware | Sobre un SO Anfitrión (App) |
| **Control de HW** | Directo y exclusivo | Mediado por el SO Anfitrión |
| **Rendimiento** | Muy alto (Casi nativo) | Medio (Sobrecarga por el SO Host) |
| **Seguridad** | Alta (Superficie de ataque mínima) | Media (Vulnerable a fallos del Host OS) |
| **Gestión** | Consola remota o CLI | Interfaz gráfica local (GUI) |

### Técnicas: Virtualización completa, Emulación y Paravirtualización (Concepto de drivers optimizados)

**Paravirtualización**

La **paravirtualización** modifica el núcleo (kernel) del sistema operativo huésped para que sea consciente de que se está ejecutando en un entorno virtualizado.
- **Hiperllamadas (Hypercalls)**: En lugar de intentar ejecutar instrucciones privilegiadas directamente (lo que causaría un error o una intercepción costosa), el sistema operativo modificado coopera con el hipervisor enviándole comandos explícitos llamados hypercalls para realizar operaciones críticas (como gestión de memoria o interrupciones).
- **Ventaja**: Reduce drásticamente la sobrecarga de virtualización (overhead) al eliminar la necesidad de emular hardware complejo o realizar traducciones binarias continuas.
- **Desventaja**: Requiere acceso al código fuente del sistema operativo para modificarlo (común en Linux/Unix), lo cual históricamente limitaba su uso en sistemas propietarios como Windows (hasta la llegada de los drivers paravirtualizados).

**Tabla Comparativa de Técnicas**

| Característica | Emulación | Virtualización Completa | Paravirtualización |
| --- | --- | --- | --- |
| **SO Huésped** | Sin modificar | Sin modificar | **Modificado** (sabe que es VM) |
| **Arquitectura** | Cruzada (ej. ARM en x86) | Misma que el Host | Misma que el Host |
| **Mecanismo** | Traducción de instrucciones | Trap & Emulate / HW Assist | **Hypercalls** |
| **Rendimiento** | Muy bajo | Alto (con VT-x/AMD-V) | Muy Alto |

### Protocolos y Plataformas

**Protocolos de visualización remota: RDP, ICA/HDX, PCoIP y Blast Extreme**

Los protocolos de visualización remota constituyen el "lenguaje" mediante el cual el servidor (donde se ejecuta el escritorio virtual) y el dispositivo cliente se comunican. Su función principal es transmitir la interfaz gráfica (píxeles o primitivas gráficas) desde el centro de datos al usuario y devolver las interacciones de los periféricos (teclado, ratón, dispositivos USB) al servidor.

La evolución de estos protocolos ha sido crítica para el éxito de VDI, pasando de simples transmisiones de pantalla a algoritmos inteligentes capaces de detectar el tipo de contenido (texto, vídeo, gráficos 3D) para aplicar la compresión más adecuada y garantizar una experiencia de usuario fluida incluso en redes con latencia o ancho de banda limitado.

### Protocolos de visualización remota: RDP, ICA/HDX, PCoIP y Blast Extreme

**RDP (Remote Desktop Protocol)**

Es el protocolo nativo desarrollado por Microsoft para sus servicios de Terminal Services y Escritorio Remoto.
- **Funcionamiento:** Originalmente diseñado para transmitir comandos gráficos de bajo nivel (GDI), ha evolucionado significativamente con extensiones como **RemoteFX** para soportar la redirección de GPU y contenido multimedia avanzado.
- **Uso:** Es el estándar "de facto" en entornos Windows debido a su ubicuidad y coste cero (incluido en el SO). Es ideal para redes locales (LAN) o entornos donde el ancho de banda no es una restricción crítica.
- **Limitaciones:** Históricamente ha mostrado un rendimiento inferior frente a sus competidores en redes WAN (Internet) con alta latencia o pérdida de paquetes, aunque versiones recientes han mejorado mediante el uso de transporte UDP y codificación H.264.

**ICA (Independent Computing Architecture) y HDX**

**ICA** es el protocolo propietario de Citrix, diseñado específicamente para separar la lógica de procesamiento de la interfaz de usuario. Sobre este protocolo se construye la tecnología **HDX** (High Definition Experience).
- **Eficiencia:** Es reconocido en el mercado por su extrema eficiencia en el consumo de ancho de banda, permitiendo conexiones funcionales incluso en redes muy lentas (optimizaciones para 14 Kbps en el pasado) o con alta latencia.
- **HDX:** Es un conjunto de tecnologías que optimizan la experiencia multimedia. Incluye capacidades como "Flash Redirection" o la optimización para comunicaciones unificadas (Teams, Skype), donde el procesamiento del vídeo se descarga al dispositivo cliente para no saturar el servidor.
- **Puertos:** Opera tradicionalmente sobre el puerto TCP 1494 o el 2598 cuando se utiliza Session Reliability.

**PCoIP (PC-over-IP)**

Desarrollado originalmente por Teradici y adoptado ampliamente por VMware Horizon (hasta la llegada de Blast) y Amazon Workspaces.
- **Enfoque:** Es un protocolo basado en píxeles que comprime, cifra y codifica la pantalla completa como imágenes de mapa de bits. Utiliza predominantemente el protocolo de transporte UDP para garantizar la entrega rápida de imágenes en tiempo real.
- **Calidad de imagen:** Destaca por su capacidad para ofrecer "Build-to-Lossless" (construcción hasta sin pérdida), lo que lo hace ideal para diseñadores gráficos, radiología o edición de vídeo donde la fidelidad del píxel es crítica.
- **Hardware:** Está muy ligado al concepto de **Zero Client**, existiendo chips de hardware dedicados (como el TERA2) que decodifican PCoIP nativamente, ofreciendo una seguridad máxima y latencia mínima.

**Blast Extreme**

Es el protocolo moderno desarrollado por VMware (ahora parte de la plataforma Omnissa) diseñado específicamente para la era de la nube móvil.
- **Códecs modernos:** Se basa en estándares de compresión de vídeo de la industria como **H.264** (AVC) y **H.265** (HEVC). Esto permite aprovechar la decodificación por hardware presente en la gran mayoría de dispositivos modernos (smartphones, tablets, portátiles básicos), reduciendo drásticamente el consumo de batería en el cliente.
- **Transporte adaptativo (BEAT):** Incorpora una tecnología llamada Blast Extreme Adaptive Transport, que alterna dinámicamente entre TCP y UDP. Esto le permite mantener una experiencia fluida incluso en redes públicas con alta pérdida de paquetes (hasta un 20%), superando las limitaciones tradicionales de TCP en entornos inestables.

**Tabla comparativa de protocolos**

- Característica: **Fabricante**; RDP / RemoteFX: Microsoft; ICA / HDX: Citrix; PCoIP: Teradici / HP; Blast Extreme: VMware / Omnissa
- Característica: **Base tecnológica**; RDP / RemoteFX: Primitivas gráficas / H.264; ICA / HDX: Canales virtuales optimizados; PCoIP: Streaming de píxeles (UDP); Blast Extreme: H.264 / HEVC
- Característica: **Fortaleza principal**; RDP / RemoteFX: Integración nativa Windows; ICA / HDX: Rendimiento en redes lentas (WAN); PCoIP: Fidelidad gráfica (Lossless); Blast Extreme: Movilidad y redes inestables
- Característica: **Uso de ancho de banda**; RDP / RemoteFX: Medio/Alto; ICA / HDX: Muy Bajo/Eficiente; PCoIP: Variable (Alto en multimedia); Blast Extreme: Optimizado (H.264)

### Consideraciones de seguridad y backup en entornos de escritorio

**Seguridad de la Infraestructura: Micro-segmentación y Antivirus**

Dentro del centro de datos, la seguridad debe evitar que una amenaza que comprometa un escritorio virtual se propague lateralmente a otros escritorios o a los servidores backend.
- **Micro-segmentación:** A diferencia de las VLANs tradicionales, la micro-segmentación (implementada por soluciones como VMware NSX) aplica reglas de firewall a nivel de la tarjeta de red virtual (vNIC) de cada escritorio. Esto permite aislar completamente un escritorio de otro, impidiendo que un malware o ransomware salte entre máquinas virtuales dentro de la misma red.
- **Antivirus sin Agentes (Agentless):** En entornos VDI, ejecutar un agente antivirus tradicional en cada máquina virtual consume excesivos recursos (IOPS y CPU), provocando "tormentas de antivirus". La mejor práctica es utilizar soluciones de seguridad optimizadas para virtualización (como Bitdefender GravityZone o VMware Carbon Black) que descargan el procesamiento del escaneo a un appliance de seguridad dedicado en el hipervisor (Offloading), evitando la duplicidad de firmas y escaneos.
- **Parcheo Centralizado:** En entornos no persistentes, la seguridad del sistema operativo se gestiona actualizando una única "Imagen Maestra" (Golden Image). Una vez parcheada la imagen base, todos los escritorios generados a partir de ella nacen actualizados y seguros en el siguiente reinicio, eliminando la brecha de cumplimiento típica de los PCs físicos.

**Fuentes:** [PostgreSQL: Backup and Restore](https://www.postgresql.org/docs/current/backup.html); [PostgreSQL: mantenimiento](https://www.postgresql.org/docs/current/maintenance.html); [Microsoft SQL Server: backup y restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/); [Microsoft Hyper-V](https://learn.microsoft.com/windows-server/virtualization/hyper-v/); [Red Hat: almacenamiento](https://docs.redhat.com/); [NIST SP 800-34: contingencia](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final). Ejemplos y casos propios.
