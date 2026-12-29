# Tema 4. Sistemas operativos: Windows, Unix, Linux y móviles

**Programa:** características y elementos constitutivos de sistemas operativos; Windows; Unix y Linux; sistemas operativos para dispositivos móviles.

## 1. Funciones del sistema operativo

El sistema operativo (SO) es software de base que administra recursos y proporciona servicios a aplicaciones y usuarios. Abstrae hardware mediante interfaces, gestiona procesos, memoria, archivos, E/S, dispositivos, seguridad, redes y errores. El kernel es núcleo privilegiado; bibliotecas, servicios, herramientas y escritorio forman parte del entorno operativo, pero no todos residen en kernel. Shell es intérprete/interfaz de órdenes; GUI interfaz gráfica; ambas acceden a servicios del SO.

Pueden clasificarse según concurrencia (monotarea/multitarea), usuarios (mono/multiusuario), procesamiento (lotes, interactivo, tiempo real), despliegue (escritorio, servidor, móvil, embebido o distribuido). Tiempo real significa responder dentro de límites temporales; hard real-time requiere plazos estrictos, soft real-time tolera incumplimientos con degradación. No equivale simplemente a mayor velocidad.

Los kernels monolíticos integran muchos servicios en espacio privilegiado, pudiendo usar módulos (Linux). Microkernel mantiene funciones esenciales en kernel y servicios en espacio usuario cuando procede. Arquitecturas híbridas combinan enfoques (Windows NT, XNU de Apple). Estas clasificaciones simplifican diseños complejos.

La CPU ofrece modos de ejecución y protección, típicamente usuario y kernel. Una llamada al sistema solicita servicio privilegiado controladamente. La interrupción notifica evento externo; una excepción deriva de ejecución (por ejemplo, fallo de página); una trampa puede ser mecanismo intencionado para transferir control. Un programa usuario no debe acceder directamente a memoria ajena o dispositivos privilegiados sin autorización.

## 2. Procesos, hilos y planificación

Programa es código almacenado; proceso es instancia en ejecución con espacio de direcciones, recursos, credenciales y estado. Hilos comparten espacio de proceso y suelen poseer contador de programa, registros y pila propios. Múltiples hilos permiten concurrencia; paralelismo real requiere ejecución simultánea (p. ej., varios núcleos). La concurrencia puede existir en un solo núcleo mediante alternancia.

El PCB (bloque de control de proceso) es abstracción que reúne información como identificador, estado, registros, prioridad y recursos. Cambio de contexto guarda estado y restaura otro, con sobrecoste. Estados básicos: nuevo, preparado, ejecución, bloqueado/espera y terminado. Un proceso listo espera CPU; bloqueado espera evento (E/S), no compite por CPU hasta desbloquearse. Un planificador decide qué tarea pasa a ejecutarse.

| Algoritmo didáctico | Propiedad |
|---|---|
| FCFS | Primero en llegar, primero en ser atendido; efecto convoy |
| SJF | Menor ráfaga estimada; no preventivo típico |
| SRTF | Menor tiempo restante; preventivo |
| Round Robin | Reparte cuantum de CPU |
| Prioridades | Puede provocar inanición; envejecimiento puede reducirla |
| Multinivel | Varias colas y políticas según clase |

El rendimiento se evalúa con tiempo de respuesta, espera, retorno, utilización y throughput. Supongamos tres procesos A=5 ms, B=3 ms, C=1 ms, todos llegan a 0 y FCFS A-B-C. Esperan 0,5,8 ms: media 13/3=4,33 ms. SJF C-B-A esperan 0,1,4: media 1,67 ms. Round Robin con cuantum 2 alterna ráfagas; cuantum pequeño mejora interacción pero aumenta cambios de contexto. SO reales usan políticas más complejas, prioridades, afinidad y clases.

La comunicación entre procesos IPC puede usar pipes, colas, memoria compartida, sockets y RPC. Memoria compartida requiere sincronización. Una condición de carrera se produce cuando resultado depende de intercalación no controlada de operaciones. Sección crítica accede a recurso compartido; mutex ofrece exclusión, semáforo controla recursos mediante contador. Interbloqueo requiere simultáneamente exclusión mutua, retención y espera, no expropiación y espera circular; prevención rompe condiciones, evitación analiza estados, detección/recuperación trata bloqueos. Inanición no equivale a interbloqueo.

## 3. Gestión de memoria

Memoria lógica/virtual se distingue de memoria física. La MMU traduce direcciones según tablas y protección; TLB cachea traducciones. Paginación divide virtual en páginas y física en marcos de tamaño fijo; segmentación usa unidades lógicas de tamaño variable. Paginación reduce fragmentación externa en asignación de marcos, pero puede introducir interna; segmentación puede sufrir externa.

Con tamaño de página de 4 KiB (2^12), desplazamiento ocupa 12 bits. En espacio virtual conceptual de 32 bits, número de página máximo usa 20 bits (sin considerar mecanismos adicionales). Si dirección 0x1234 con páginas de 4096, página 1 y desplazamiento 0x234. La traducción sustituye número de página por marco cuando existe asignación válida.

Memoria virtual permite administrar espacios de procesos y políticas de demanda: un fallo de página puede requerir cargar página desde respaldo o inicialización de página, o señalar acceso no válido. Swap o pagefile respaldan ciertos datos de memoria, no son equivalentes a RAM en rendimiento. Algoritmos de reemplazo FIFO, LRU aproximado y reloj seleccionan páginas; FIFO puede exhibir anomalía de Belady. Thrashing ocurre cuando sistema dedica excesivo tiempo a paginar frente a trabajo útil.

La protección separa procesos; permisos lectura/escritura/ejecución y mecanismos como ASLR y DEP/NX reducen riesgos. ASLR aleatoriza ubicaciones; DEP/NX impide ejecutar regiones no autorizadas, no garantiza seguridad absoluta. Memoria compartida y copy-on-write permiten optimizar cuando se aplican. Un proceso con fuga retiene memoria innecesaria; diagnosticar tendencias, límites y carga antes de concluir avería de RAM.

## 4. Archivos, E/S y seguridad

El sistema de archivos organiza directorios, metadatos, permisos y datos. Un archivo abierto se representa por descriptor/handle; el SO mantiene información de acceso, desplazamiento y recursos. La caché acelera E/S y requiere sincronización para persistencia; flush y fsync tienen semánticas específicas. Memoria mapeada permite acceder a archivos a través de direcciones, sujeto a políticas.

| Formato | Característica |
|---|---|
| NTFS | Permisos ACL, journaling de metadatos, funciones avanzadas |
| FAT32 | Compatibilidad; límite de archivo 4 GiB menos un byte |
| exFAT | Archivos grandes y portabilidad |
| ext4 | Journaling, permisos POSIX, extents |
| XFS | Sistema Linux orientado a escalabilidad |
| Btrfs | Copy-on-write, checksums y snapshots según uso |
| APFS | Sistema de archivos Apple con mecanismos modernos de gestión y cifrado |

Una ACL especifica permisos más granulares; propietario, grupo y otros son modelo UNIX básico. Autenticación verifica identidad, autorización controla operaciones, auditoría registra. Principio de mínimo privilegio limita derechos; separación usuario/administrador reduce impacto de aplicaciones. Actualización, registro, bloqueo de sesión y cifrado de disco protegen; no sustituyen copias y otras medidas.

Los drivers traducen operaciones genéricas a dispositivo. E/S programada usa CPU directamente; mediante interrupciones se notifica disponibilidad; DMA reduce intervención de CPU. Buffer almacena datos temporalmente para compensar ritmos; caché guarda copias para acelerar; spool organiza trabajos (por ejemplo, impresión).

## 5. Windows

Windows modernos pertenecen a la familia NT y se usan en cliente y servidor. Arquitectura incluye kernel y Executive, HAL de abstracción de hardware, drivers y subsistemas/servicios. En modo usuario corren aplicaciones y muchos servicios; modo kernel ejecuta componentes privilegiados. Win32 es API histórica y vigente; PowerShell y CMD son intérpretes con distintos modelos. Un ejecutable PE (.exe/.dll) no equivale a servicio necesariamente.

Un proceso tiene token de acceso con identidad, grupos y privilegios. SID identifica principio de seguridad; ACL incluye entradas ACE. DACL determina acceso permitido/denegado y SACL controla auditoría según configuración. UAC controla elevación de privilegios administrativos, no separa por completo riesgos cuando usuario autoriza acción. En NTFS, permisos efectivos dependen de entradas, herencia, identidad y contexto; acceso a carpeta compartida por red combina permisos de recurso compartido y NTFS, debiendo cumplir ambos. Denegaciones explícitas y orden/caso concreto importan, no memorizar regla simplista de que siempre domina toda denegación.

El Registro de Windows es base jerárquica de configuración, con hives y claves como HKLM (equipo), HKCU (usuario actual), HKCR, HKU y HKCC. No confundir registro con Visor de eventos ni editar sin respaldo/autorización. Servicios se gestionan por Service Control Manager; tareas programadas automatizan ejecución según disparadores.

| Herramienta | Uso |
|---|---|
| Administrador de tareas | Procesos, rendimiento, inicio |
| Visor de eventos | Eventos de sistema, aplicación, seguridad |
| Monitor de recursos | Consumo de CPU, memoria, disco y red |
| Administración de discos | Particiones y volúmenes |
| Administrador de dispositivos | Hardware y controladores |
| services.msc | Servicios |
| PowerShell | Automatización y administración por objetos |
| gpedit.msc / GPMC | Políticas según edición y entorno |
| msinfo32 | Información del sistema |

Active Directory Domain Services permite identidad y administración centralizada de dominios, objetos, OU, grupos y directivas. DNS es fundamental para localizar controladores; Kerberos es protocolo habitual de autenticación en dominio con escenarios adicionales. En grupo de trabajo predominan cuentas locales. Microsoft Entra ID es servicio de identidad en nube distinto de AD DS, aunque pueden integrarse. Una cuenta de Microsoft o Entra no es lo mismo que cuenta local.

NTFS usa MFT (Master File Table) y metadatos; conserva ACL; ReFS ofrece características orientadas a resiliencia y escalabilidad, con diferencias de soporte según edición y funciones. BitLocker cifra volúmenes, suele integrarse con TPM y requiere gestión de recuperación. EFS cifra archivos en NTFS ligado a certificados y no reemplaza cifrado de volumen. Defender Antivirus y firewall son componentes de seguridad; no desactivarlos indiscriminadamente.

### Comandos de consulta habituales

| Comando | Función |
|---|---|
| ipconfig /all | Configuración IP detallada |
| ping host | Comprueba respuesta ICMP si permitida |
| tracert host | Observa ruta aproximada |
| nslookup nombre | Consulta DNS |
| whoami /groups | Información de grupos del usuario |
| tasklist | Lista procesos |
| Get-Process | Objetos de procesos PowerShell |
| Get-Service | Objetos de servicios |
| Get-Volume | Volúmenes |

SFC comprueba/repara archivos protegidos; DISM gestiona imágenes y componentes según opciones. En mantenimiento verificar copia, políticas y diagnóstico antes de comandos invasivos. Windows Update distribuye actualizaciones; en empresa se gestionan anillos, compatibilidad y reinicios. No confundir versión, edición, arquitectura y compilación; soporte cambia con ciclo de vida oficial.

## 6. Unix y Linux

Unix designa familia histórica y especificaciones; UNIX certificado responde a criterios de The Open Group. Linux es kernel libre compatible con muchas interfaces POSIX, no equivale a toda distribución. GNU/Linux combina kernel con bibliotecas, utilidades, paquetes y otros componentes. Debian, Ubuntu, Fedora y derivados tienen modelos y herramientas distintos; Android usa kernel Linux con entorno diferente.

La raíz del árbol es /. Directorios típicos: /etc configuración, /home usuarios, /root directorio del superusuario, /var datos variables, /tmp temporales, /usr programas y recursos, /dev dispositivos, /proc y /sys interfaces virtuales del kernel, /boot arranque, /mnt y /media montajes. En sistemas con usrmerge, /bin y /sbin pueden ser enlaces hacia /usr. Una ruta absoluta empieza por /; relativa parte de directorio actual. Las rutas distinguen mayúsculas normalmente; nombres de archivo y políticas pueden variar según sistemas montados.

Los usuarios tienen UID y grupos GID; root suele UID 0. /etc/passwd almacena información de cuentas, /etc/shadow hashes/estado cuando se usa mecanismo local y con acceso restringido, /etc/group grupos. sudo permite ejecutar órdenes con privilegios autorizados, no exige siempre iniciar sesión como root. Permisos rwx por propietario, grupo y otros se representan octal: r=4, w=2, x=1. chmod 640 asigna rw- r-- ---; chmod 755 rwx r-x r-x. En directorio, x permite atravesar/buscar; r leer listado; w crear/eliminar entradas condicionado a otros permisos. Sticky bit en directorios compartidos como /tmp limita eliminación según reglas; setuid/setgid tienen semántica especial; ACL ampliadas permiten reglas específicas.

| Comando | Uso |
|---|---|
| pwd, cd, ls | Ubicación y navegación |
| cp, mv, rm | Copiar, mover y eliminar (con precaución) |
| cat, less, head, tail | Leer contenido |
| find, grep | Buscar archivos y patrones |
| df -h / du -h | Espacio en sistemas / uso de archivos |
| lsblk | Dispositivos de bloque |
| ps, top | Procesos y carga |
| id, whoami | Identidad y grupos |
| ip addr, ip route | Interfaces y rutas |
| systemctl status servicio | Estado de servicio en systemd |
| journalctl | Registros del journal |

Shell Bash interpreta órdenes; redirección > reemplaza salida, >> añade, 2> redirige stderr y | conecta salida a entrada. Ejemplo: ps aux | grep sshd filtra líneas que incluyen texto, pudiendo incluir grep mismo; pgrep permite localizar procesos según patrón. Comillas simples evitan expansión de shell; dobles permiten algunas expansiones, importantes al tratar espacios y variables. El código de salida 0 suele indicar éxito; los demás valores dependen del comando.

Paquetes se gestionan con herramientas de distribución: apt/dpkg en Debian y Ubuntu; dnf/rpm en Fedora/RHEL y afines; pacman en Arch. Repositorios firmados ayudan a asegurar procedencia. systemd es gestor común, no universal; servicios pueden ejecutarse como unidades. El arranque Linux típico consiste en firmware, cargador, kernel e initramfs si corresponde, montaje raíz y proceso init/PID 1. La diferencia entre kernel, shell y gestor de arranque es esencial.

## 7. Sistemas móviles

Android (AOSP) usa kernel Linux, capa de abstracción de hardware (HAL), bibliotecas nativas, Android Runtime (ART), framework y aplicaciones. Las aplicaciones normalmente se distribuyen en paquetes APK; Android App Bundle (AAB) es formato de publicación del que pueden generarse APK adecuados. Cada app se ejecuta con aislamiento basado en UID y sandbox; permisos controlan recursos (micro, cámara, ubicación). SELinux aplica control obligatorio según políticas; Verified Boot verifica integridad de cadena de arranque. Actualizaciones de seguridad dependen del fabricante, dispositivo y soporte.

iOS usa XNU/Darwin y capas de frameworks (Cocoa Touch y otros); aislamiento de apps, firma de código, permisos, arranque seguro y protección de datos. iPadOS comparte base con características específicas. Las diferencias de distribución, permisos y perfiles MDM evolucionan según versión y región; consultar documentación oficial. Biométricos suelen desbloquear acceso a material de autenticación bajo mecanismos del dispositivo; no son sinónimo de contraseña ni infalibles.

MDM permite inventariar, aplicar perfiles de configuración, políticas de seguridad, distribuir apps y realizar acciones de gestión según modalidad. En BYOD se equilibra control de recursos corporativos con privacidad personal; Android Enterprise contempla perfil de trabajo. No borrar datos personales de un equipo sin autorización y procedimiento. Cifrado en reposo y bloqueo, actualizaciones, instalación confiable y permisos mínimos son esenciales.

## 8. Gestión detallada y administración del sistema operativo

### Interfaces y arquitectura del núcleo

Una llamada al sistema es interfaz controlada desde programa a núcleo para solicitar operación privilegiada. Una función de biblioteca puede calcular sin entrar al núcleo o envolver una llamada. Un proceso en modo usuario no puede acceder libremente a memoria y dispositivos; MMU y niveles de privilegio lo impiden. El núcleo valida parámetros, permisos y punteros. Una llamada al sistema puede cambiar modo de ejecución, pero no necesariamente causar cambio a otro proceso. El cambio de contexto conserva registros, contador, pila y demás estado; también puede afectar a caché y TLB.

En un núcleo monolítico gran parte de servicios básicos se ejecuta en espacio privilegiado; Linux emplea arquitectura monolítica modular, con módulos cargables. En micronúcleo se intenta limitar lo privilegiado y trasladar servicios a procesos separados comunicados mediante mensajes; aparecen compromisos de aislamiento, complejidad y coste de comunicación. Windows NT suele describirse como híbrido, con componentes ejecutivos, kernel y controladores. Las denominaciones son categorías de diseño, no garantías automáticas de seguridad ni de rendimiento.

### Ejecución concurrente y planificación

Un proceso dispone de espacio de direcciones y recursos; sus hilos comparten espacio y ciertos recursos, pero cada uno mantiene su contexto, pila y registros. Un hilo que modifica una estructura compartida puede competir con otro. Una región crítica debe protegerse; un mutex ofrece exclusión mutua, un semáforo controla un contador de recursos, y una variable de condición permite esperar a un cambio de estado junto a un bloqueo. La espera activa consume CPU y puede ser adecuada para intervalos breves en ciertas condiciones; el bloqueo permite planificar otros trabajos.

El interbloqueo requiere simultáneamente exclusión mutua, retención y espera, no expropiación y espera circular. Ejemplo: proceso A tiene R1 y espera R2, proceso B tiene R2 y espera R1. Adquirir siempre recursos en orden global evita una forma de espera circular; no es válido finalizar procesos sin considerar pérdida de estado. Inanición (starvation) significa espera indefinida por políticas o competencia, y livelock actividad sin avanzar. La inversión de prioridad aparece cuando tarea alta espera un recurso retenido por baja mientras otras impiden avanzar a esta; algunos sistemas usan herencia de prioridad.

Para calcular resultados de planificación se distinguen llegada, ráfagas de CPU, inicio y final. Con procesos A(entrada 0, CPU 6), B(1,2), C(2,3) y FCFS sin interrupción: A 0–6, B 6–8, C 8–11; retorno A=6, B=7, C=9; espera A=0, B=5, C=6. Espera media=11/3. Con SRTF (menor tiempo restante) A ejecuta 0–1, B 1–3, C 3–6, A 6–11; suponiendo elecciones indicadas, retorno A=11, B=2, C=4; espera A=5, B=0, C=1, media=2. Round Robin emplea cuanto; si es extremadamente grande se aproxima a FCFS, demasiado corto aumenta cambios de contexto. Prioridad y equidad no son iguales. Sistemas de tiempo real se evalúan respecto a plazos, no solo rapidez media: incumplir plazo en tiempo real duro puede ser inaceptable.

### Traducción de direcciones, memoria y ficheros

En paginación, una dirección virtual se divide en número de página y desplazamiento. Con páginas de 4096 B, 12 bits corresponden a desplazamiento. Dirección virtual 0x12345 tiene página 0x12 y desplazamiento 0x345. Si tabla asigna esa página a marco físico 0x8, dirección física=0x8345. TLB almacena traducciones recientes. Un fallo de TLB requiere obtener traducción; no implica que página esté en disco. Un fallo de página puede indicar página no residente, violación de protección u otra condición que debe tratarse. En demanda, el SO carga páginas cuando son necesarias, y si la memoria escasea puede liberar páginas recuperables o escribir modificadas al almacenamiento. FIFO puede mostrar anomalía de Belady; LRU intenta aprovechar localidad; aproximaciones a LRU reducen coste de seguimiento. Con presión intensa de memoria, el sistema puede dedicar gran parte de su tiempo a mover páginas (thrashing). El tamaño de memoria virtual disponible no equivale a RAM física ni swap.

Segmentación divide espacio lógico en regiones de longitud variable; paginación usa bloques fijos. Fragmentación interna es espacio desperdiciado dentro de asignación, externa espacio libre separado en huecos difíciles de aprovechar. Paginación evita gran parte de fragmentación externa para páginas físicas pero puede causar interna; tamaños de página grandes reducen tablas y fallos TLB, a costa de granularidad y posibles desperdicios.

Un sistema de archivos asocia nombres con objetos y bloques. En Unix, un inode almacena metadatos y referencias a datos, no el nombre ordinario de una entrada; el directorio relaciona nombre e inode. Un enlace duro apunta al mismo inode y el borrado de un nombre no elimina contenido si quedan enlaces o referencias abiertas. Un enlace simbólico contiene una ruta y puede quedar colgante. Los descriptores de archivo identifican recursos abiertos dentro de proceso; stdin, stdout y stderr suelen ocupar 0, 1, 2. Redirección permite que stdout vaya a fichero y stderr por separado; tubería conecta salida a entrada de otro proceso. Journaling ayuda a recuperar coherencia después de apagados, no protege de todos los daños ni garantiza contenido completo de cada aplicación. Un montaje oculta temporalmente entradas en directorio de montaje mientras está activo; no borra los ficheros subyacentes.

### Windows: organización y resolución de incidencias

Windows separa servicios, componentes del sistema y aplicaciones; un servicio puede iniciarse de forma automática, manual o quedar deshabilitado. Service Control Manager gestiona servicios; el registro organiza configuración en claves y valores. HKEY_LOCAL_MACHINE agrupa configuración de equipo; HKEY_CURRENT_USER la del usuario activo; editar registro afecta al funcionamiento, por lo que se exportan configuraciones y se siguen procedimientos soportados. Los perfiles de usuario contienen configuración y datos específicos. La identidad puede ser local, de dominio o gestionada en servicios de identidad según entorno; autenticación no implica autorización para todos los recursos.

En NTFS, DACL determina permisos y SACL configura auditoría bajo condiciones. Permisos efectivos derivan de identidad, grupos, reglas heredadas y explícitas y otros controles; acceso remoto a carpeta compartida también se limita mediante permisos de recurso compartido. Ser propietario permite ejercer determinadas facultades sobre seguridad, no necesariamente leer todo en cualquier circunstancia. UAC controla elevación administrativa; no desactiva principio de mínimo privilegio ni sustituye separación de cuentas.

Para investigar incidencia, Visor de eventos diferencia registros de sistema, aplicación, seguridad y otros. Administrador de tareas muestra utilización y procesos; Monitor de recursos aporta actividad por componente. Performance Monitor registra contadores y permite observar evolución. Get-Service enumera servicios; Get-WinEvent consulta eventos; Get-Process muestra procesos; Get-Volume y Get-Disk consultan almacenamiento. Se documenta fecha y hora, código y evento relevante, impacto y cambio reciente. No asumir que cada evento de error es causa: correlacionar cronológicamente y reproducir. Si una aplicación falla solo con un usuario, probar perfil y permisos con procedimiento adecuado, sin borrar datos ni deshabilitar protección de equipo.

### Unix/Linux: arranque, permisos y servicios

En arranque habitual, UEFI ejecuta cargador; este carga kernel e initramfs si se usa. Kernel inicializa componentes, monta raíz y crea proceso de espacio de usuario inicial; en muchas distribuciones PID 1 es systemd. Las unidades systemd pueden representar servicios, sockets, montajes y temporizadores. Un servicio enabled se configura para iniciarse según dependencias en arranque; active significa estado actual en ejecución o activo según tipo; uno habilitado puede fallar. systemctl status y journalctl -u permiten diagnóstico. El árbol de directorios suele incluir /etc para configuración, /var para datos variables, /home para usuarios, /dev para dispositivos, /proc para información de procesos y kernel, /sys para interfaces de dispositivos/atributos. Las distribuciones pueden aplicar unificación /usr y otros detalles.

Los permisos r,w,x se expresan para propietario, grupo y otros: 750 significa rwx r-x ---; 644 rw- r-- r--. En directorio r lista nombres, x permite atravesar y w permite modificar entradas sujeto a otras condiciones. Eliminar archivo depende de permisos sobre directorio y otros controles, no meramente del bit w del archivo. umask 022 elimina escritura para grupo y otros de permisos iniciales solicitados; sobre 666 da 644 y sobre 777 da 755. El bit sticky en directorios compartidos como /tmp restringe borrado por usuarios no propietarios según reglas. ACL amplían permisos tradicionales. sudo permite operaciones autorizadas con identidad distinta y registra actividad según configuración. No es conveniente iniciar todos servicios como root.

Una señal SIGTERM solicita terminación controlada y puede tratarse; SIGKILL no puede capturarse ni ignorarse por proceso ordinario. SIGSTOP suspende; SIGCONT continúa; SIGHUP tiene significado dependiente de programa. Un proceso zombie ya terminó, conserva información de salida hasta recolección por padre; no está ejecutando código. Un proceso huérfano pierde padre y puede ser adoptado por un reaper. Para diagnóstico, ps, top, free, df, du, ip y ss muestran información distinta: df espacio de sistema de archivos, du uso de archivos visibles; pueden diferir por archivos borrados aún abiertos. Los logs se consultan respetando permisos y privacidad.

### Seguridad y administración móvil

Android combina núcleo Linux con entorno de ejecución, bibliotecas y framework de aplicaciones; iOS utiliza núcleo XNU y frameworks de Apple. Ambos aíslan aplicaciones con sandbox, permisos y mecanismos de firma, y emplean políticas de actualización y distribución. Los permisos pueden concederse según capacidad y contexto; una app autorizada para cámara no recibe por ello acceso ilimitado al resto de archivos. MDM/UEM permite aplicar perfiles, inventario, mínimos de versión, políticas de bloqueo y acceso a recursos; BYOD exige separar datos personales y corporativos con condiciones de privacidad. Ante pérdida de dispositivo, se sigue procedimiento de aviso, bloqueo y revocación de credenciales; borrado remoto exige autorización y evaluación de impacto. Las copias y restauración en móviles dependen de configuración y no siempre conservan cada aplicación o credencial.

## 9. Administración de procesos, almacenamiento y seguridad de sistemas

### Procesos y modos de ejecución: del arranque a la aplicación

Al encender un equipo el firmware inicializa hardware y selecciona dispositivo de arranque. En UEFI se carga gestor o aplicación EFI, que localiza núcleo o cargador según entradas de arranque. En Windows, Boot Manager y BCD seleccionan configuración y cargan componentes iniciales; el kernel y gestores inicializan controladores y procesos de sistema, servicios y sesión. En Unix/Linux, cargador como GRUB o systemd-boot según plataforma selecciona núcleo e initramfs si corresponde; kernel inicia drivers necesarios, monta raíz y lanza proceso de inicio. UEFI, Secure Boot, GPT y cargador son elementos relacionados pero independientes: una partición EFI contiene ejecutables de arranque en formato admitido, GPT describe particiones y Secure Boot verifica firmas conforme a configuración. El núcleo no se ejecuta directamente desde una aplicación de usuario; establece aislamiento mediante MMU y modos privilegiados. Si el equipo ni siquiera supera POST, no es razonable atribuir fallo a servicio Windows sin comprobar hardware/firmware. Si llega al cargador y no encuentra volumen raíz, revisar configuración, controlador y disponibilidad de unidad; preservando datos y evidencias antes de reparar.

La representación interna de un proceso (PCB o estructuras equivalentes) contiene identificadores, estado, información de planificación, contexto, espacio de direcciones, recursos, credenciales y relaciones. Los estados de modelo habitual son nuevo, listo, ejecución, bloqueado y terminado; un proceso listo puede usar CPU, uno bloqueado espera E/S o evento. Un proceso en ejecución que agota cuanto pasa a listo, uno que solicita lectura bloqueante pasa a espera y vuelve a listo cuando se completa. Los sistemas reales añaden estados. Creación de procesos Unix mediante fork crea un proceso hijo con estado inicialmente derivado; exec reemplaza imagen del proceso, y wait permite recoger estado de terminación. Copy-on-write evita copiar todas páginas inmediatamente: comparten mientras no se escriban y se duplican al modificar conforme a reglas. Windows crea procesos mediante interfaces como CreateProcess, con espacio y recursos propios; no se supone que use fork. Hilos comparten espacio de proceso, pero conservan pila y contexto. La creación de hilos no garantiza paralelismo efectivo si hardware, bloqueos y runtime limitan. En multiprogramación se aprovecha espera de E/S para ejecutar otros trabajos; multitarea reparte CPU, multiprocesamiento utiliza más de un procesador o núcleo.

### Planificación, sincronización y memoria: ejercicios

Round Robin con cuanto 2 y procesos A(0,5), B(0,3), C(0,1), orden inicial A,B,C. Secuencia temporal: A 0–2 (queda 3), B 2–4 (queda 1), C 4–5 (termina), A 5–7 (queda 1), B 7–8 (termina), A 8–9 (termina). Retorno (fin−llegada): A9, B8, C5; espera (retorno−ráfaga): A4, B5, C4; respuesta (primer inicio−llegada): A0, B2, C4. La respuesta no es igual a tiempo total de espera ni retorno. Un quantum menor puede mejorar latencia de respuesta de tareas interactivas, pero aumenta cambios de contexto. Prioridades estáticas pueden causar inanición; envejecimiento aumenta prioridad a tareas que esperan. Un sistema de tiempo real se centra en cumplimiento de plazos, no en máxima utilización: se analizan ráfagas máximas, períodos, prioridades e inversión de prioridad. Mutex, semáforo y monitor tienen semánticas distintas; un mutex suele tener propietario, un semáforo modela número de permisos y una condición permite esperar a predicado liberando/reobteniendo bloqueo. La espera debe comprobar predicado en bucle según semántica y posibles despertares. Interbloqueo, inanición y carrera son fenómenos diferentes. Una condición de carrera se produce si resultado depende de intercalación no controlada, incluso sin deadlock. Si dos hilos leen contador 10, suman uno y escriben 11, se pierde actualización; operación atómica o bloqueo adecuado evita ese patrón.

Con 32 bits de dirección virtual y páginas de 4 KiB, desplazamiento 12 bits y número de página virtual 20 bits; 2^20 páginas virtuales. Una tabla plana con entrada de 4 bytes requeriría 4 MiB por espacio de direcciones completo; en diseños multinivel se asignan tablas de regiones usadas y arquitectura real puede variar campos. TLB guarda traducciones y permisos; fallo de TLB no implica acceso a almacenamiento, puede resolverse con tablas de página residentes. Fallo de página se produce al acceder a traducción no presente o protección según arquitectura; SO puede traer página, realizar copy-on-write o terminar acceso si no es válido. En reemplazo FIFO con tres marcos y referencias 1,2,3,1,4,2: fallos iniciales 1,2,3, acierto 1, fallo 4 reemplaza 1 por orden de entrada, acierto 2; total cuatro fallos. LRU reemplazaría 2 al acceder 4 porque 1 fue referenciado recientemente, y al siguiente 2 habría otro fallo; este ejemplo no implica FIFO superior en general. Los algoritmos se comparan por localidad y carga. Memoria reservada virtual, comprometida, residente y caché de página tienen significados distintos según SO. RAM usada por caché puede ser recuperable; un valor de memoria libre bajo no es necesariamente problema. Se analiza presión, fallos mayores, actividad swap y latencia. Un programa que usa más memoria virtual que RAM puede funcionar si conjunto activo cabe; thrashing surge cuando el trabajo de paginación domina. La memoria compartida, mapeo de archivos y DLL/bibliotecas mapeadas reducen duplicación, con permisos y coherencia.

### Sistemas de archivos, permisos y resolución práctica

En NTFS, MFT contiene registros de archivos y metadatos; directorios organizan nombres. Permisos DACL incluyen entradas de control asociadas a identidades SID y derechos; SACL define auditoría bajo políticas. Herencia facilita permisos por árbol, pero grupos anidados, denegaciones, reglas explícitas y permisos de compartición afectan acceso efectivo. Ejemplo: usuario pertenece a grupo Lectura y grupo Edición; se revisan permisos efectivos de carpeta y archivo, identidad con la que se conecta y políticas, no asumir que por pertenecer a un grupo puede cambiar cualquier recurso. Un servicio que ejecuta bajo cuenta de equipo, cuenta virtual o identidad específica tiene permisos distintos del administrador interactivo. Las cuentas de servicio requieren mínimo privilegio y gestión de credenciales en mecanismos soportados. UAC controla elevación, no es frontera universal de seguridad ni sustituye ACL. En dominio, directivas de grupo afectan configuración y acceso; aplicar gpresult permite analizar resultado con permisos. No cambiar una GPO global para solucionar solo un usuario sin evaluar alcance.

En Unix/Linux, UID/GID identifican usuarios y grupos; sudo puede permitir comando como otro usuario conforme a configuración. Un directorio con permisos 755 permite a propietario escritura y a otros lectura/travesía; para crear archivo se requiere escritura y ejecución en directorio. Un enlace duro comparte inode; un enlace simbólico referencia ruta y puede apuntar a otro sistema de archivos. ACL POSIX permiten derechos específicos adicionales y máscara efectiva. Un archivo borrado todavía abierto puede consumir bloques aunque du no lo refleje; lsof cuando disponible ayuda a localizar. df informa bloques libres de sistema de archivos y también puede consultar inodos: muchos archivos diminutos agotan inodos sin llenar espacio. En distribución con systemd, systemctl status servicio muestra estado, journalctl -u servicio registra eventos filtrados; reiniciar sin analizar puede ocultar causa y afectar usuarios. /etc/fstab define montajes persistentes, UUID ayuda a evitar dependencia de orden de dispositivos. Antes de modificar configuración de arranque o permisos, conservar copia, verificar sintaxis, documentar cambios y preparar reversión. Un técnico debe separar error de resolución DNS, red, autenticación, permisos de archivo y aplicación; diagnóstico por capas evita cambios innecesarios.

### Diagnóstico de una aplicación de gestión que se detiene

Un servidor Linux presenta respuesta lenta en aplicación web y usuarios Windows informan de errores intermitentes. Primero definir alcance: ¿falla una red, el cliente, un servicio o todo el sistema? ¿Desde cuándo y qué cambios hubo? Comprobar si nombre resuelve a IP esperada, conexión al puerto del servicio y respuesta de aplicación; conectividad TCP no demuestra funcionamiento de lógica ni base de datos. En servidor, top o herramientas equivalentes permiten observar estado de CPU, ejecución y espera; free muestra RAM y swap, vmstat observa tendencias de procesos, memoria y E/S, df espacio y inodos, journalctl y logs de aplicación contienen eventos. Si un proceso ocupa CPU de un núcleo constantemente en máquina de ocho núcleos, utilización total podría ser aproximadamente 12,5 % pese a que ese hilo es cuello de botella. Si hay altas esperas de E/S, comprobar disco y colas; si el SO usa swap intensivamente y páginas mayores aumentan, revisar carga de memoria. Una partición llena puede impedir escribir logs o temporales aunque CPU libre. No borrar logs indiscriminadamente: aplicar retención y preservar evidencia. Si proceso aparentemente detenido espera recurso compartido, analizar bloqueos y dependencias, no terminar a la fuerza sin evaluar transacciones.

En cliente Windows, comprobar eventos, versión, perfil, certificados, configuración proxy y permisos. Test-NetConnection de PowerShell permite comprobar conexión TCP a destino, no permiso de aplicación ni integridad de datos; Get-WinEvent consulta eventos cuando se dispone de autorización. En servidor systemd, un servicio enabled puede no estar active; una unidad active puede tener estado "exited" previsto por tipo y no necesariamente proceso atendiendo puerto. Se revisan dependencias y estado conforme a arquitectura. Si hay que reiniciar, coordinar ventana o contingencia y comprobar recuperación: no basta que systemctl devuelva éxito, validar una operación funcional no destructiva, logs, dependencias y ausencia de pérdida de datos. Registrar causa, decisión, pruebas y seguimiento. El objetivo del soporte es restaurar servicio y prevenir repetición con el menor impacto, no solo cambiar el estado visible de un proceso.

## 10. Autoevaluación

1. ¿Proceso e hilo son idénticos? No; hilos comparten recursos de proceso.
2. ¿Un proceso bloqueado espera necesariamente CPU? No, espera un evento.
3. ¿Qué diferencia hay entre TLB y caché de datos? TLB almacena traducciones de direcciones.
4. ¿Cuánto espacio ocupa offset con páginas de 8 KiB? 13 bits.
5. ¿Qué representa chmod 750? rwx r-x ---.
6. ¿Qué registro Windows representa configuración de usuario actual? HKCU.
7. ¿AD DS y Entra ID son la misma tecnología? No.
8. ¿Linux es una distribución concreta? No, es kernel.
9. ¿Qué comando informa espacio de sistemas de archivos Linux? df.
10. ¿Un AAB equivale necesariamente a APK instalado? No, es formato de publicación.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b2_4](https://github.com/gabrilov/tai/blob/main/md/b2_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### ReFS (Resilient File System)

**Arquitectura y características de resiliencia**

A diferencia de NTFS, que basa la integridad de sus metadatos en un registro de transacciones (journaling), la arquitectura de ReFS organiza sus metadatos y archivos en tablas, operando con un enfoque similar al de una base de datos relacional. 

Las bases tecnológicas que dotan a ReFS de su alta tolerancia a fallos son:
- **Sumas de verificación (Checksums / Integrity-streams)**: ReFS emplea sumas de verificación de forma predeterminada e inherente para todos sus metadatos, y ofrece la opción de activarlas también para los datos de los archivos. Esto le permite detectar corrupciones silenciosas de forma fiable e inmediata.
- **Integración con Espacios de Almacenamiento (Storage Spaces)**: Cuando ReFS detecta una corrupción mediante un checksum defectuoso en un volumen configurado con paridad o espejo (RAID por software), se comunica automáticamente con el proveedor de almacenamiento subyacente para reparar la corrupción en línea, utilizando una copia alternativa e intacta de los datos sin requerir tiempo de inactividad.
- **Escáner de integridad proactivo (Scrubber)**: ReFS introduce una rutina en segundo plano que analiza periódicamente el volumen validando los datos para identificar corrupciones latentes y desencadenar su reparación preventiva antes de que ocurra un fallo de lectura crítico.
- **Salvamento de datos (Salvaging data)**: En caso extremo de que un volumen se corrompa y no exista una copia alternativa para su reparación, ReFS encapsula y aísla la parte dañada, eliminándola del espacio de nombres pero manteniendo el resto del volumen montado y en línea.

### Shell y utilidades

**Utilidades y herramientas del sistema**

El entorno UNIX se apoya en el principio de disponer de pequeñas herramientas especializadas. Algunas de las más relevantes para la manipulación de texto y flujos son:

| **Herramienta** | **Descripción y función principal** |
| --- | --- |
| `grep` | Busca un patrón o expresión regular en el contenido de uno o más archivos. |
| `fgrep` | Busca cadenas literales (varios patrones). Es más rápida y no admite regex. |
| `egrep` | Incorpora las ventajas de grep y fgrep soportando expresiones extendidas. |
| `tee` | Descompone la entrada en dos flujos: la salida estándar y hacia un fichero. |
| `wc` | Cuenta el número de caracteres (`-m`), líneas (`-l`), o palabras (`-w`). |
| `vi` / `vim` | Editor de texto de consola, compacto, universal y altamente versátil. |

Además de `vi` o su versión mejorada `vim`, la consola de UNIX/Linux cuenta con otros editores de texto como `nano` (basado en Curses, minimalista), `pico`, `joe`, `ed` (de gran utilidad en equipos con muy pocos recursos) o entornos complejos como `emacs`.

### Gestión de energía

**El estándar ACPI y los estados del sistema**

Para orquestar estas políticas, el sistema operativo depende de una capa de hardware que cumpla con la especificación **ACPI** (Advanced Configuration and Power Interface), la cual forma parte integral del estándar moderno UEFI. ACPI define jerárquicamente distintos niveles de energía tanto para los dispositivos individuales (estados de D0, totalmente encendido, a D3, totalmente apagado) como para el sistema global.

Los estados del sistema global se codifican desde S0 hasta S5, presentando el siguiente comportamiento operativo:

| **Estado ACPI** | **Consumo y características principales** | **Proceso de reanudación de software** |
| --- | --- | --- |
| S0 (Totalmente encendido) | Consumo máximo. Operación normal. (Incluye la variante Modern Standby o S0 Low Power Idle). | No aplicable. |
| S1 - S3 (Suspensión / Sleep) | Consumo reducido (en S3 la CPU está apagada). Mantiene energía para preservar la memoria RAM. | El sistema se reanuda exactamente donde se dejó (retorna a S0). |
| S4 (Hibernación) | Corriente mínima. El administrador de energía guarda la memoria comprimida en el disco duro. | El sistema se reinicia desde el archivo de hibernación y retorna a S0. |
| S5 (Totalmente apagado / Off) | Corriente mínima de mantenimiento para el botón de encendido y circuitos de reactivación. | Requiere un arranque completo del sistema (System boot). |

**Estrategias de optimización energética en el núcleo**

Para evitar que el procesador desperdicie ciclos de reloj y consuma energía innecesariamente durante los periodos de inactividad humana o lógica, los sistemas operativos implementan estrategias avanzadas:
- **Agrupación de temporizadores y suspensión de tics**: Arquitecturas modernas, a partir de Windows 7, logran extender los tiempos de inactividad de la CPU omitiendo los tics regulares del reloj del sistema (skipping clock ticks) y agrupando múltiples temporizadores de software (coalescing software timers) para procesarlos en bloque. Adicionalmente, el núcleo puede "aparcar" lógicamente (parking) núcleos de CPU completos cuando la carga del sistema no requiere su uso.
- **Standby Conectado (Modern Standby)**: Consiste en una variante de bajo consumo del estado operativo S0 (S0 Low Power Idle). Substituye a la suspensión tradicional (Legacy Standby, S3) permitiendo que el equipo mantenga la conectividad de red y procese tareas críticas en segundo plano, imitando el comportamiento de los teléfonos inteligentes.
- **Optimizaciones nativas en movilidad (Android)**: El ecosistema Android aborda la eficiencia mediante la integración profunda del modo **Doze** (para forzar la inactividad de la plataforma de manera estricta) y gestores limitadores para procesos en segundo plano (App background behavior trackers).
- **Cambio de paradigma en la compilación (ART)**: En sistemas Android, el reemplazo de la máquina virtual Dalvik por **ART (Android Runtime)** introdujo la compilación **AOT (Ahead-Of-Time)**. Al traducir el bytecode de la aplicación a instrucciones de máquina nativas de forma persistente durante el proceso de instalación, se elimina la pesada carga de traducción en tiempo de ejecución (JIT), reduciendo notablemente el trabajo sostenido de la CPU y mejorando drásticamente la duración de la batería.

### Interfaz táctil

**El cambio de paradigma y la simulación de entrada**

En un entorno de sistema operativo móvil, el usuario ya no introduce órdenes mediante periféricos externos, sino que interactúa directamente ejecutando gestos táctiles sobre la propia pantalla, tales como presionar (pressing) y deslizar los dedos (swiping). 

A nivel de hardware y software, esta evolución provocó la paulatina desaparición de los teclados físicos integrados (propios de las primeras generaciones de teléfonos inteligentes), delegando al sistema operativo la tarea de **simular un teclado virtual** directamente sobre la pantalla táctil. La introducción del soporte **multi-táctil** supuso otro avance crítico, permitiendo al núcleo del sistema operativo interpretar la entrada de datos a través de gestos simultáneos realizados con uno o más dedos.

**Implementación en los principales Sistemas Operativos**

La integración de la interfaz táctil requirió que los desarrolladores de sistemas operativos adaptaran sus arquitecturas internas y proporcionaran nuevas bibliotecas o frameworks de desarrollo:
- **iOS (Apple)**: Para dotar a su ecosistema de capacidades táctiles, Apple desarrolló **Cocoa Touch**. Se trata de una Interfaz de Programación de Aplicaciones (API) basada en el lenguaje Objective-C, que proporciona los frameworks necesarios para el desarrollo de aplicaciones nativas. Su principal diferencia funcional respecto a la API de escritorio tradicional (Cocoa) radica en que Cocoa Touch está construida explícitamente para soportar las características de hardware exclusivas de la movilidad, destacando el control exhaustivo de la pantalla táctil.
- **Microsoft Windows**: El soporte para hardware multi-táctil se introdujo de manera oficial en la arquitectura de **Windows 7**, sentando las bases para una interacción mediante gestos complejos. Posteriormente, con **Windows 8**, Microsoft implementó una arquitectura de aplicaciones universales e introdujo la interfaz **Modern UI**, diseñada desde cero para optimizar el espacio de trabajo y ofrecer una experiencia fluida tanto mediante el uso del ratón tradicional como con pantallas táctiles.
- **BlackBerry OS**: Aunque la compañía RIM (Research In Motion) destacó por periféricos físicos propios como el trackwheel, trackball o touchpad, su sistema operativo móvil evolucionó para ofrecer soporte integral a pantallas táctiles, combinando la entrada táctil con sus herramientas clásicas de navegación.

### Conectividad

**Tecnologías de redes inalámbricas (Wi-Fi)**

Para garantizar un acceso seguro a Internet y a recursos internos, los sistemas operativos móviles implementan de forma nativa estándares avanzados de la industria en sus pilas de red:
- **Entornos Empresariales**: Se proporciona soporte integral para el protocolo **WPA2-Enterprise** (basado en el estándar 802.11i), el cual se integra con servidores de autenticación RADIUS y emplea cifrado autenticado **AES-128-CCM**. Adicionalmente, sistemas como iOS admiten implementaciones robustas de autenticación inalámbrica 802.1X, incluyendo EAP-TLS, EAP-TTLS y PEAP.
- **WPA3 y evolución criptográfica**: En arquitecturas modernas (como Android 10 y superiores), se integra el estándar WPA3. En su variante personal, reemplaza la obsoleta clave precompartida (PSK) por la **Autenticación Simultánea de Iguales (SAE)**, previniendo los ataques de diccionario offline. En su variante empresarial, ofrece un modo de seguridad superior de 192 bits.
- **Redes Públicas**: Para proteger la privacidad en entornos abiertos (como redes de cafeterías o aeropuertos) donde no hay contraseñas, los sistemas operativos móviles implementan el estándar **Wi-Fi Enhanced Open**, fundamentado tecnológicamente en **OWE** (Opportunistic Wireless Encryption o Cifrado Inalámbrico Oportunista).

**Privacidad y mitigación de rastreo**

Un desafío arquitectónico crítico en la conectividad móvil es evitar el rastreo persistente del usuario mediante la interceptación pasiva de las señales emitidas por sus antenas inalámbricas. 
- **Aleatorización de direcciones MAC**: Cuando un dispositivo móvil sondea el aire buscando redes conocidas, no transmite la dirección física (MAC) real grabada en su hardware. En su lugar, el sistema operativo genera y transmite direcciones MAC aleatorias. En el ecosistema iOS, estos sondeos se categorizan técnicamente como **PNO** (Preferred Network Offload, ejecutados cuando el procesador duerme) y **ePNO** (enhanced PNO, relacionados con servicios de localización). En plataformas Android recientes, esta aleatorización se aplica por defecto tanto en las solicitudes de sondeo (probe requests) como al mantener la conexión.
- **Privacidad DNS**: Para evitar la filtración de consultas de dominio por parte de la red celular o Wi-Fi local (DNS query leakage), el sistema operativo incorpora soporte estructurado para **DNS sobre TLS** (DNS over TLS), permitiendo a los administradores forzar su uso e impedir alteraciones manuales.

**Interconexión local, celular y provisión**

La interacción del dispositivo móvil con su entorno cercano y remoto exige la gestión de múltiples protocolos inalámbricos integrados:
- **Bluetooth y ecosistemas locales (AirDrop)**: La especificación **Bluetooth Low Energy (BLE)** se utiliza para mantener un descubrimiento eficiente de dispositivos con un impacto energético casi nulo. En funciones como AirDrop de Apple, la arquitectura utiliza BLE para emitir anuncios cifrados y realizar el emparejamiento out-of-band, pero delega la transmisión pesada de archivos estableciendo una red **Wi-Fi peer-to-peer** directa entre ambos equipos, prescindiendo totalmente de puntos de acceso externos.
- **Conectividad Celular**: Frente a amenazas como las Estaciones Base Falsas (FBS o Stingrays), el núcleo de red del sistema implementa barreras lógicas para asegurar que el tráfico tradicional de voz y SMS permanezca siempre cifrado en el aire frente a interceptaciones.
- **Provisión automatizada mediante NFC**: Ampliamente utilizado en sincronizaciones de pago, el chip NFC (Near Field Communication) permite en entornos empresariales el alta automatizada (MDM) de terminales. Al escanear una etiqueta NFC, el sistema operativo inyecta directamente credenciales de Extensible Authentication Protocol (EAP) y certificados para conectarse a redes protegidas sin ninguna intervención manual del empleado.

### Android

**Kernel Linux modificado**

El sistema operativo Android no emplea un núcleo desarrollado desde cero, sino que está construido y fundamentado sobre el **núcleo Linux**, operando bajo una arquitectura de tipo **monolítico**. Sin embargo, para adaptar este sistema diseñado originalmente para servidores y equipos de escritorio a las estrictas limitaciones de los dispositivos móviles (batería finita, escasez de memoria RAM y procesadores menos potentes), Google implementó una serie de modificaciones estructurales profundas en su código.

(Nota académica: Para proporcionar una visión didáctica, rigurosa y exhaustiva orientada a la preparación del examen sobre las alteraciones específicas de Android, se incluye a continuación información sobre componentes arquitectónicos propios —como Wakelocks, Ashmem y el Low Memory Killer—. Esta información tecnológica fundamental en el ámbito de la movilidad es ajena a las fuentes documentales proporcionadas, las cuales se centran en el Linux estándar y sólo mencionan de forma oficial el sistema de archivos `binderfs` integrado. Se indica para que el candidato pueda verificar estos conceptos independientes si lo desea).

### Historia y versiones de Android

**Orígenes y la Open Handset Alliance**

El ecosistema Android fue concebido originalmente por Android Inc., una compañía fundada en el año 2003 en Palo Alto, California, por Andy Rubin, Rich Miner, Nick Sears y Chris White. Su propósito fundacional era el desarrollo de software flexible y actualizable orientado inicialmente a dispositivos móviles.

El hito que determinó su expansión global se produjo en julio de 2005, cuando la multinacional Google adquirió Android Inc.. Durante esta etapa temprana, la diseñadora Irina Blok creó el célebre logotipo del sistema, protagonizado por un androide verde apodado comercialmente "Andy".

La presentación en sociedad del sistema operativo se formalizó el 5 de noviembre de 2007, anuncio que coincidió con la fundación de la **Open Handset Alliance (OHA)**. Este consorcio, integrado por 78 compañías del sector del hardware, software y telecomunicaciones (incluyendo a fabricantes clave como HTC, Motorola, Samsung y LG), estableció como objetivo primordial el desarrollo de estándares abiertos para dispositivos móviles.

El primer teléfono móvil disponible en el mercado equipado con el sistema operativo Android fue el **HTC Dream**, lanzado oficialmente el 22 de octubre de 2008.

**Fuentes:** [Microsoft Learn, documentación Windows](https://learn.microsoft.com/en-us/windows/); [Microsoft, NTFS](https://learn.microsoft.com/en-us/windows-server/storage/file-server/ntfs-overview); [Linux Kernel Documentation](https://docs.kernel.org/); [The Open Group, UNIX](https://www.opengroup.org/openbrand/register/); [Android Open Source Project](https://source.android.com/docs/core/architecture); [Apple Platform Security](https://support.apple.com/guide/security/welcome/web).
