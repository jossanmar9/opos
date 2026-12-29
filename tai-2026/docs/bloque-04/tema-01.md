# Tema 1. Administración y mantenimiento de sistemas operativos

**Programa:** administración del sistema operativo y software de base; actualización, mantenimiento y reparación del sistema operativo.

## 1. Funciones del administrador y ciclo de vida

Administrar un sistema operativo consiste en mantener un entorno fiable y seguro para aplicaciones y personas. Incluye instalación, inventario, configuración, gestión de identidades y privilegios, almacenamiento, servicios, red, actualización, diagnóstico, recuperación y retirada. No equivale a ser usuario con permisos elevados. Un administrador debe conocer dependencias, documentar cambios, limitar acceso, guardar evidencias y comprobar resultados antes y después de actuar.

El software de base comprende núcleo del sistema operativo, cargador, controladores, bibliotecas y runtimes, utilidades de administración, intérpretes de comandos y servicios esenciales. El firmware (UEFI/BIOS y firmware de dispositivos) se sitúa debajo del sistema operativo; su actualización tiene requisitos propios. Las aplicaciones de usuario dependen de capas inferiores: una actualización de controlador de almacenamiento puede afectar a arranque aunque las aplicaciones no hayan cambiado.

La gestión distingue provisión inicial, operación diaria, mantenimiento y retirada. En una infraestructura pública se mantiene inventario de activos, propietario y función, versiones, soporte, criticidad, ubicación, dependencias, requisitos de disponibilidad y clasificación de información. Una configuración de referencia o baseline define estado esperado: servicios activos, firewall, cuentas autorizadas, versiones y políticas. La gestión de configuración detecta desviaciones y registra cambios. Infraestructura como código y herramientas de automatización permiten aplicar estado deseado reproducible, pero no sustituyen autorización ni comprobación posterior.

Tipos de mantenimiento: preventivo reduce probabilidad de avería antes de manifestarse (actualización programada, limpieza de espacio, pruebas de backup); correctivo resuelve fallo presente; adaptativo ajusta sistema a nuevo entorno, versión o requisito; perfectivo mejora rendimiento o funcionalidad. También se habla de predictivo, basado en tendencias y señales. La nomenclatura puede variar, pero distinguir actuar antes de fallo, reparar fallo y adaptar a cambio. Una actualización de seguridad urgente puede ser preventiva y correctiva de una vulnerabilidad, sin que exista incidente explotado.

## 2. Arranque, instalación y recuperación básica

Un sistema moderno inicia firmware UEFI, que inicializa hardware y selecciona una entrada de arranque. En discos GPT existe una partición de sistema EFI (ESP) con cargadores UEFI, normalmente FAT. Secure Boot verifica que componentes de arranque cumplen política de firmas; no cifra disco ni garantiza ausencia total de malware. BIOS heredada utiliza un proceso distinto, habitualmente asociado a MBR. GPT usa identificadores y estructuras redundantes; MBR clásico tiene limitaciones de particiones primarias y capacidad bajo supuestos habituales. No confundir esquema de partición con sistema de archivos ni UEFI con GPT obligatorio en cualquier hardware.

En Windows Boot Manager lee BCD (Boot Configuration Data), selecciona cargador e inicia núcleo y controladores esenciales, continúa servicios y sesión. En Linux es habitual GRUB o systemd-boot, carga kernel e initramfs (sistema de archivos inicial en RAM), que prepara almacenamiento, cifrado, controladores y montaje de raíz; systemd u otro init gestiona espacio de usuario. PID 1 en Linux tiene responsabilidades de inicialización y gestión de procesos. Una raíz cifrada puede requerir desbloqueo en initramfs. Si arranque falla, identificar etapa: firmware no detecta disco, cargador no encuentra entrada, kernel no monta raíz, o espacio de usuario no completa servicios.

Una instalación limpia requiere medio oficial/verificado, confirmar arquitectura y edición, esquema de disco, compatibilidad de hardware, licencia, red y copia de datos. No destruir particiones por desconocer su función. En despliegue masivo se utilizan imágenes, PXE/arranque por red, respuestas desatendidas (Windows unattend, autoinstall/preseed según distribución), aprovisionamiento y gestión central. Una imagen maestra debe generalizarse según producto, no duplicar identidad/certificados de máquina. Sysprep prepara Windows para reutilización en condiciones soportadas; no es herramienta universal de respaldo. Registrar versión de imagen, drivers, aplicaciones, actualizaciones, hashes y pruebas.

En Linux la jerarquía FHS orienta ubicaciones: /etc configuración del sistema; /var datos variables, logs y colas; /home datos de usuarios; /usr programas y bibliotecas distribuidos; /tmp temporales; /run estado volátil; /dev nodos de dispositivos; /proc y /sys información virtual de núcleo/objetos. Según distribución /bin y /sbin pueden ser enlaces hacia /usr. En Windows, %SystemRoot% normalmente C:\Windows, System32 biblioteca y ejecutables de sistema (en Windows de 64 bits contiene los nativos de 64 bits; SysWOW64 relacionados con compatibilidad de 32 bits), Program Files aplicaciones, ProgramData datos comunes y Users perfiles. No usar rutas fijas si variables de entorno y redirección proporcionan ubicación real.

## 3. Identidades, grupos y permisos

Un usuario tiene identidad local o central. En Windows una SID identifica principal; nombres pueden cambiar sin cambiar SID. Un grupo agrupa permisos. Cuentas locales se gestionan por equipo; Active Directory Domain Services permite dominio, cuentas, equipos, OU, grupos y directivas. Microsoft Entra ID es servicio de identidad cloud distinto de AD DS, aunque pueden integrarse. Autenticación verifica identidad; autorización evalúa operaciones. UAC controla elevación, no es frontera completa de seguridad, y una cuenta administrativa debería usar contexto ordinario cuando no necesita privilegios.

En Unix/Linux UID y GID identifican usuario/grupo. root suele UID 0; /etc/passwd guarda información de cuentas, /etc/shadow hashes y datos de caducidad protegidos, /etc/group grupos. getent consulta bases configuradas vía NSS, no solo archivos locales. PAM separa políticas de autenticación, sesiones y cuenta; NSS resuelve identidades. sudo ejecuta operaciones permitidas por política, registra uso y evita compartir contraseña root. /etc/sudoers y fragmentos se editan mediante visudo para verificar sintaxis. No dar sudo ilimitado para resolver necesidad puntual de reiniciar un servicio.

Permisos Unix ordinarios se expresan r=4, w=2, x=1 para propietario, grupo y otros. chmod 640 significa propietario lectura/escritura, grupo lectura, otros ningún permiso. Para directorio r lista nombres, w permite crear/eliminar entradas condicionado a x y otras reglas, x permite atravesar. Borrar archivo depende de permisos en directorio y sticky bit, no solo del permiso w del archivo. umask retira permisos iniciales: archivo creado desde modo base 666 con umask 027 queda 640; directorio base 777 queda 750. setgid en directorio facilita heredar grupo; sticky bit en /tmp limita borrado por usuarios según reglas. ACL POSIX amplían permisos con usuarios/grupos nombrados y máscara efectiva. SELinux/AppArmor aplican controles adicionales: tener chmod correcto no asegura acceso si política de seguridad lo deniega.

```bash
id
getent passwd tecnico
getent group soporte
ls -ld /srv/documentos
stat /srv/documentos
getfacl /srv/documentos
```

En NTFS, DACL contiene ACE de permitir/denegar; SACL indica auditoría conforme a políticas. La herencia de ACL reduce gestión manual, pero revisar permisos efectivos y grupos. El permiso de recurso compartido SMB se combina con NTFS para acceso por red; normalmente se aplican restricciones de ambos. Por ejemplo recurso permite Change y NTFS solo lectura: acceso efectivo de escritura no se concede. Para acceso local no interviene permiso de compartición. Grupos de seguridad frente a distribución, ámbito local de dominio/global/universal, y combinación AGDLP (cuentas a grupos globales, grupos globales a locales de dominio, permisos a locales) en AD DS ayudan a delegar. Los GPO se vinculan a sitio/dominio/OU y su procesamiento y filtrado dependen de alcance y precedencia. No suponer que un usuario está en OU de equipo.

```powershell
Get-LocalUser
Get-LocalGroup
Get-Acl C:\Datos
whoami /groups
gpresult /r
```

Gestionar alta/cambio/baja de cuentas: autorización, grupo adecuado, MFA donde proceda, caducidad, bloqueo, revisión y revocación. Cambiar nombre no elimina sesión ni tokens; una baja reclama política de cierre y revocación de accesos. Las cuentas de servicio requieren identidad gestionada o credenciales rotadas, permisos específicos y prohibición de uso interactivo si procede. Revisar cuentas huérfanas, tareas programadas y claves SSH. Evitar contraseñas en scripts y tickets.

## 4. Servicios, procesos y automatización

Proceso es instancia de programa con espacio de memoria, recursos y contexto; hilo unidad de ejecución dentro de proceso. El núcleo planifica, asigna memoria y gestiona I/O. Un servicio (daemon) proporciona función en segundo plano, no depende de escritorio de usuario. Windows Service Control Manager gestiona servicios; systemd usa unidades, como service, socket, timer, mount y target. Enable configura activación futura según dependencia; start inicia ahora; restart reinicia; reload solicita recarga según implementación. Un servicio enabled puede no estar running y uno disabled puede estar activo. Systemctl daemon-reload relee definiciones de unidades, no reinicia servicio.

```bash
systemctl status nginx
systemctl is-enabled nginx
systemctl list-units --type=service --state=failed
journalctl -u nginx --since "1 hour ago"
systemctl cat nginx
```

```powershell
Get-Service -Name Spooler
Get-CimInstance Win32_Service |
  Select-Object Name,State,StartMode
Get-Process | Sort-Object CPU -Descending |
  Select-Object -First 10
Get-WinEvent -LogName System -MaxEvents 20
```

No reiniciar ante cualquier alerta: recuperar logs, comprobar dependencias, impacto y autorización. Un sistema de impresión bloqueado puede recuperarse reiniciando cola, pero hay trabajos en curso; documentar. En Linux señal SIGTERM (15) solicita finalizar ordenadamente; SIGKILL (9) no puede capturarse y termina sin limpieza de usuario, usar solo si necesario. SIGHUP puede recargar configuración si programa lo define; no universal. Un zombi es proceso finalizado cuyo padre no recogió estado; no se elimina como proceso activo con SIGKILL, debe recogerlo padre. Un huérfano puede continuar y ser adoptado. Nice altera prioridad relativa de CPU según planificador, no reserva recursos; cgroups limitan y contabilizan recursos. En Windows prioridades de proceso/hilo son distintas y elevarlas indiscriminadamente puede perjudicar sistema.

Cron ejecuta comandos por calendario (cinco campos tradicionales minuto, hora, día mes, mes, día semana y comando; crontab del sistema puede añadir usuario). systemd timers integran unidades y persistencia según configuración. Windows Task Scheduler ejecuta tareas con triggers, condiciones y cuentas. Automatizar con Bash, PowerShell, Python o Ansible: control de versión, idempotencia, salida/códigos, logs sin secretos, dry-run cuando disponible, variables de entorno y control de concurrencia. No confundir script que repite comandos con automatización segura. Una tarea de respaldo no debe lanzar dos copias simultáneas sin evaluar consistencia.

## 5. Almacenamiento y sistemas de archivos

Un disco físico se presenta como dispositivo de bloques; una partición delimita región; un volumen lógico puede agrupar almacenamiento; un sistema de archivos organiza nombres, metadatos y datos. En Linux lsblk muestra dispositivos, blkid identificadores, df uso de bloques montados y du tamaño de directorios (distintas mediciones). El uso de inodos puede agotarse aunque queden GB. Un archivo borrado todavía abierto consume bloques hasta cerrar descriptor; du deja de verlo, df sigue contabilizando. lsof +L1 ayuda a localizar archivos eliminados abiertos. Los puntos de montaje forman árbol; montar sobre directorio oculta temporalmente su contenido previo, no lo elimina.

Ext4 y XFS tienen journaling, características y herramientas distintas; Btrfs y ZFS ofrecen técnicas copy-on-write y snapshots con características específicas. NTFS soporta ACL, journaling de metadatos, compresión, cuotas y EFS según edición/configuración; FAT32 tiene límite de archivo de 4 GiB menos un byte, exFAT sirve para intercambio de archivos grandes, no ofrece mismas ACL de NTFS. ReFS orientado a resiliencia y escenarios compatibles; no afirmar que arranque o todas funcionalidades estén soportadas en toda edición. Un sistema de archivos con journal no sustituye backup, recupera coherencia estructural en ciertos fallos.

Linux /etc/fstab define montajes persistentes, conviene UUID/LABEL estables; editar mal puede romper arranque. Comprobar cambios antes de reiniciar. LVM separa PV físicos, VG grupos y LV volúmenes lógicos; ampliar LV no amplía automáticamente sistema de archivos salvo uso de herramientas/opciones que integren ambos. Reducir exige que sistema de archivos soporte reducción y orden correcto, XFS generalmente no se reduce de forma directa soportada. Windows Disk Management y PowerShell gestionan discos, volúmenes y particiones; Storage Spaces puede agrupar discos con resiliencia.

```bash
lsblk -f
df -h
df -i
du -sh /var/log
findmnt
```

```powershell
Get-Disk
Get-Partition
Get-Volume
Get-PhysicalDisk
```

Antes de tocar disco identificar origen, destino, backup y estado. Nunca ejecutar formateo, reparación de filesystem desmontado incorrectamente o particionado en producción sin verificación. chkdsk en Windows inspecciona sistema de archivos; /scan permite comprobación en línea en escenarios NTFS soportados; /f repara y puede requerir bloqueo/reinicio; /r incluye búsqueda de sectores problemáticos y recuperación legible según caso, puede ser largo. fsck es envoltorio de comprobadores específicos; normalmente no reparar raíz montada lectura/escritura. xfs_repair exige condiciones específicas y copia previa. Si hardware muestra fallos, primero preservar datos; reparar estructura no arregla medio defectuoso.

## 6. Gestión de paquetes, actualización y parches

En Linux gestores de paquetes resuelven dependencias y repositorios firmados. Debian/Ubuntu apt update refresca índices, apt upgrade instala actualizaciones compatibles según política, apt full-upgrade permite cambios de dependencias incluyendo retirada de paquetes; revisar propuesta. dpkg consulta/instala paquetes .deb de bajo nivel, no resuelve automáticamente dependencias como apt. RHEL derivados DNF/RPM gestionan paquetes .rpm; pacman en Arch; zypper en SUSE. No mezclar repositorios de distribuciones/versiones sin verificar compatibilidad. Un paquete del proveedor puede instalar servicio y modificar configuración; no solo copiar ejecutable.

```bash
apt list --upgradable
apt-cache policy openssh-server
dpkg -l | grep linux-image
journalctl -p err -b
```

Un cambio de kernel suele requerir reinicio para usar kernel nuevo aunque paquete instalado. Algunas técnicas live patch cubren ciertos cambios, no todas actualizaciones. Un servicio actualizado puede necesitar reinicio o recarga; herramientas como needrestart según distribución detectan procesos con bibliotecas anteriores. Comprobar uname -r, versión desplegada y estado del servicio tras ventana. Mantener kernel de recuperación compatible cuando política permita. Firmware y microcódigo requieren revisión de avisos y reinicio; no actualizar UEFI desde fuente no verificada.

Windows Update gestiona parches; WSUS, políticas de grupo y soluciones MDM/Intune/gestión empresarial permiten control según entorno y versión. Tipos de actualización incluyen calidad/acumulativas, características, drivers y seguridad según catálogo. Una actualización acumulativa incluye correcciones anteriores dentro de rama aplicable, pero no se infiere que equipos sin soporte reciban todos los parches. Diferenciar versión/edición, canal y ciclo de vida. Microsoft publica información de actualización y compatibilidad; revisar KB, estado y problemas conocidos. No habilitar ni instalar componentes heredados inseguros solo por compatibilidad sin plan de mitigación.

Política de parcheado: inventario y criticidad, identificación de aviso/CVE, priorizar exposición, valorar incompatibilidad, pruebas en grupo piloto, copia/rollback, autorización y ventana, despliegue escalonado, verificación y medición de cobertura. Excepción temporal documenta motivo, mitigación compensatoria, responsable y caducidad. Un parche «instalado» no equivale a «mitigación confirmada»: se requiere versión efectiva, reinicio si procede y verificación de vulnerabilidad. Un fallo de actualización puede deberse a falta espacio, dependencia, repositorio/proxy, firma, tiempo incorrecto o corrupción.

## 7. Observabilidad, registros y rendimiento

Monitorear CPU, memoria, I/O, espacio, latencia y red según carga. En Linux top/htop, ps, free, vmstat, iostat (paquete sysstat), ss y sar según instalación; en Windows Administrador de tareas, Monitor de recursos, Performance Monitor, contadores y eventos. CPU 100% sostenida puede ser normal durante lote o indicar saturación. Load average Linux contabiliza tareas ejecutables y en sueño ininterrumpible según semántica, no porcentaje CPU. En 8 CPUs, load 8 puede indicar ocupación o espera I/O; no medir solo load. Memoria «free» baja no necesariamente falta RAM: caché liberable cuenta como uso, observar MemAvailable y presión/swap. Swap in/out continuo con fallos de página mayores y latencia puede indicar thrashing. En Windows distinguir working set, memoria comprometida y límite de commit.

```bash
uptime
free -h
vmstat 1 5
iostat -xz 1 5
ps -eo pid,user,comm,%cpu,%mem --sort=-%cpu | head
ss -lntup
```

Los campos de iostat varían por versión; await refleja latencia media de solicitudes según métrica, util porcentaje de tiempo ocupado con matices en dispositivos paralelos. No concluir saturación solo por un número sin contexto. Si CPU baja y operaciones lentas, comprobar espera disco/red, pool de conexiones y locks. Si proceso crece en memoria durante días, diferenciar fuga de caché esperada. Comparar baseline y picos con carga, no matar proceso al verlo primero.

Windows Event Viewer organiza registros Application, System, Security y otros. Linux journalctl permite filtro por unidad, boot, prioridad, intervalo; syslog puede persistir en /var/log según distribución. Los logs se rotan (logrotate u otras políticas); borrar masivamente registros elimina evidencias y puede no liberar espacio si descriptor abierto. Sincronizar hora mediante NTP/servicio y almacenar timestamps con contexto facilita correlación. No introducir contraseñas/tokens en registros. La gestión central correlaciona incidentes y retención bajo política, no sustituye copia de datos. Para comprobar hora usar timedatectl o w32tm /query /status según entorno.

## 8. Reparación y diagnóstico por capas

En Windows SFC verifica archivos protegidos; DISM gestiona imágenes y almacén de componentes. En Windows moderno, ante corrupción y errores de actualización, Microsoft recomienda reparar almacén de componentes con DISM /Online /Cleanup-Image /RestoreHealth y después sfc /scannow, con privilegios y fuente válida. /Online indica sistema en ejecución, no significa Internet requerido siempre; /Source permite fuente compatible según procedimiento. No utilizar estos comandos indiscriminadamente ante fallo de hardware. WinRE ofrece reparación de inicio, restauración del sistema, opciones avanzadas y consola. BitLocker puede pedir clave de recuperación; custodiarla según política. Un punto de restauración no es copia de documentos. Reinstalación preservando datos depende de versión, opción y estado; comprobar respaldo.

```text
DISM /Online /Cleanup-Image /CheckHealth
DISM /Online /Cleanup-Image /ScanHealth
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```

CheckHealth consulta si imagen está marcada como dañada; ScanHealth realiza análisis; RestoreHealth repara si procede. Revisar logs CBS/DISM y código de salida. Si Windows no arranca, las rutas de unidad en WinRE pueden diferir, identificar volumen antes de operar. No ejecutar reparación de arranque destinada a BIOS en instalación UEFI sin entender BCD/ESP.

Linux: seleccionar kernel anterior o modo recovery si actualización impide arranque, consultar journalctl -b -1 si hay registro persistente, revisar mensajes de kernel (dmesg, acceso según permisos), fstab, espacio y estado de discos. systemctl list-units --failed lista unidades fallidas. Si un paquete quedó a medias, investigar dpkg --audit y estado del gestor; dpkg --configure -a puede completar configuraciones pendientes previa evaluación; apt --fix-broken install propone solución de dependencias, revisar cambios. El modo rescate con medio externo permite montar disco de forma controlada y chroot según procedimiento; no realizar fsck en volumen montado de escritura. Si dispositivo degradado, preservar primero datos, no forzar múltiples ciclos de reparación.

Caso: después de parche, nginx no inicia. systemctl status indica error de configuración; journalctl muestra ruta y línea. nginx -t verifica sintaxis antes de reload. Comparar diff de configuración contra baseline, dependencias y permisos. Si puerto en uso, ss -lntp identifica proceso autorizado, no cerrar arbitrariamente. Si función funciona localmente pero no remoto, comprobar firewall/ruta/DNS y proxy. Si TLS falla por certificado caducado o nombre, renovar conforme a procedimiento, no desactivar verificación. Tras corregir, probar endpoint, logs y monitorización, registrar causa y acción preventiva.

## 9. Mantenimiento planificado, continuidad y casos prácticos

Una organización administra 150 equipos y 20 servidores. Prioriza servidores de autenticación y almacenamiento por impacto. Prepara piloto con hardware y aplicaciones representativas, programa parches de forma escalonada, confirma respaldo y acceso de recuperación, aplica, reinicia y verifica. Si piloto tiene 2 de 10 fallos, no desplegar automáticamente al resto; registrar patrón, hardware, KB y causa. Un rollback no debe restituir vulnerabilidad sin compensación. Actualizar inventario de firmware, drivers, agente protección y software de base. La gestión del ciclo de vida retira equipos sin soporte y borra almacenamiento según procedimiento, revoca identidad y certificados.

Caso de disco lleno: df -h indica /var al 99%, du muestra 2 GiB de logs pero df informa 30 GiB ocupados. Comprobar montajes, inodos, archivos borrados abiertos (lsof +L1), snapshots y directorios inaccesibles. Si un daemon abrió log borrado grande, rotación adecuada/reapertura del archivo o reinicio controlado libera bloques. No aplicar rm -rf indiscriminado ni eliminar archivos de base. Ajustar política de retención con dueño de datos, monitorizar crecimiento, ampliar si requisito exige más espacio. Si df -i al 100%, buscar millones de archivos pequeños; añadir GB no necesariamente libera inodos en sistemas con asignación fija.

Caso acceso denegado: usuario miembro grupo soporte, directorio modo 750 propietario root:soporte, archivo 640. Puede atravesar/leer si identidad efectiva incluye grupo y rutas padre permiten x; no escribir si grupo carece w. Si alta en grupo se hizo después de login, sesión puede no reflejar aún nuevos grupos. Consultar id en contexto real, ACL y máscara, SELinux/AppArmor y montaje de solo lectura. En Windows revisar token de sesión, grupos anidados, herencia DACL, share y acceso efectivo. No resolver con chmod 777 o Everyone Full Control.

Caso servidor lento: 4 núcleos, load 12, CPU user 10%, I/O wait elevado, df 80%, iostat latencia alta. Se sospecha I/O, revisar procesos y dispositivo, cola, RAID, backup en curso, consultas. Load alto no equivale a 1200% CPU. Si CPU user 95% y colas persistentes, perfilar proceso y uso, decidir escalado o optimización. Si memoria disponible muy baja y swap alta sostenida, revisar consumo y límite cgroups. No aumentar recursos sin medir tendencia.

## 10. Autoevaluación razonada

- ¿apt update instala parches? No, actualiza índices.
- ¿systemctl enable garantiza servicio iniciado ahora? No.
- ¿Qué significa chmod 640? rw para propietario, r grupo, nada otros.
- ¿Por qué df y du difieren con archivo eliminado abierto? Bloques no liberados hasta cerrar descriptor.
- ¿Puede un GPO de dominio afectar a equipo/usuario por OU y filtrado? Sí, según alcance y precedencia.
- ¿DISM y SFC cumplen misma función? No, almacén de componentes/imagen y comprobación de archivos protegidos.
- ¿RAID o journal sustituyen backup? No.
- ¿Secure Boot cifra disco? No, verifica componentes según confianza.
- ¿SIGKILL permite finalizar limpiamente? No, no se captura.
- ¿Load average igual a uso de CPU? No.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_1](https://github.com/gabrilov/tai/blob/main/md/b4_1.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Servicios de Actualización en Windows (WSUS)

**Requisitos y Arquitectura del Servicio**

Para un Técnico Auxiliar de Informática (TAI), es fundamental conocer los requisitos técnicos y los componentes de almacenamiento de este servicio:
- **Requisitos del Sistema (Windows Server 2022)**:
- Al menos Microsoft Internet Information Services (IIS) 6.0.
- Al menos Microsoft .Net Framework 2.0.
- 1 GB de espacio libre en la partición del sistema.
- Al menos **200 GB de espacio libre** en el volumen donde se almacenarán las actualizaciones localmente.
- **Almacenamiento de la Base de Datos**:
- **Windows Internal Database (WID)**: Recomendada para infraestructuras pequeñas o medianas.
- **Microsoft SQL Server**: Recomendada para redes con miles de clientes para garantizar el rendimiento de consultas e informes.

**Segmentación y Métodos de Asignación (Targeting)**

WSUS permite segmentar los equipos en "Grupos de Equipos" para realizar despliegues controlados, como un grupo de "Pruebas/Pilotaje" antes de pasar a "Producción". Existen dos métodos para mover equipos a estos grupos:

| Método de Asignación | Mecanismo de Funcionamiento | Ventajas |
| --- | --- | --- |
| **Server-Side Targeting** | El administrador mueve manualmente los equipos a los grupos en la consola de WSUS. | Útil para redes pequeñas o cambios de urgencia. |
| **Client-Side Targeting** | Se utiliza una Directiva de Grupo (GPO) para que el cliente informe a qué grupo pertenece. | Escalabilidad total y automatización mediante OUs de Directorio Activo. |

**Configuración mediante Directivas de Grupo (GPO)**

Para que los equipos de un dominio busquen las actualizaciones en el servidor WSUS local en lugar de en Internet, se debe configurar una GPO en la siguiente ruta:

`Configuración del equipo` > `Directivas` > `Plantillas administrativas` > `Componentes de Windows` > `Windows Update`.

Las directivas clave son:
- **Especificar la ubicación del servicio Microsoft Update en la intranet**: Debe configurarse con la URL del servidor (ej. `http://ServidorWSUS:8530`).
- **Configurar Actualizaciones Automáticas**: Permite elegir entre descarga automática, notificación de instalación o programación horaria.
- **Frecuencia de detección de actualizaciones automáticas**: Intervalo en el que el cliente consulta al servidor.

### Actualización de Firmware y Software de Base

**Gestión y Actualización de Controladores (Drivers)**

Los controladores son componentes de software que permiten al sistema operativo controlar el hardware correspondiente.

**A. Entorno Windows**
En la administración profesional, la gestión de controladores presenta particularidades importantes para el examen:
- **Exclusión en WSUS**: Aunque Windows Update puede gestionar controladores, una práctica de excelencia en servidores (WSUS) es seleccionar todas las clasificaciones de actualización **excepto los controladores** para evitar que una actualización genérica desestabilice el hardware crítico.
- **Identificación**: El comando `DriverQuery` permite listar todos los controladores instalados en el sistema desde la línea de comandos.
- **HAL (Hardware Abstraction Layer)**: Es una librería dinámica (`hal.dll`) que maneja las diferencias de hardware entre máquinas. Un cambio drástico de hardware de base (como pasar de un procesador simple a uno multiprocesador) puede requerir la actualización manual de este componente para evitar errores de compatibilidad.

**B. Entorno Linux**
En Linux, la mayoría de los controladores se gestionan como **módulos del kernel**.
- **Inspección y carga**: Se utilizan comandos del paquete `kmod` como `lsmod` para listar módulos cargados y `modprobe` para cargar o descargar componentes de software de base de forma dinámica.
- **Control de versiones**: Al actualizar el software de base, es fundamental conocer la arquitectura (`uname -m`) y la versión exacta del kernel cargado (`uname -r`), siendo esta una de las preguntas más frecuentes en los exámenes oficiales de TAI.

**Actualización de Firmware: Del BIOS al UEFI**

El firmware es el programa que se ejecuta cada vez que se enciende la computadora. En las últimas décadas, la industria ha migrado del antiguo BIOS al estándar UEFI debido a su mayor versatilidad.
- **BIOS (Basic Input/Output System)**: Estándar para firmware en placas base x86 hasta mediados de los 2000. Se basa en el código de arranque almacenado en el primer sector del disco (MBR).
- **UEFI (Unified Extensible Firmware Interface)**: Implementación moderna que permite actualizaciones de firmware más sofisticadas, pruebas de hardware y el uso de la tabla de particiones GPT. A diferencia del BIOS, el UEFI lee configuraciones almacenadas en su propia memoria no volátil (NVRAM).
- **Proceso de actualización**: La actualización del firmware (frecuentemente llamada "flashear") debe realizarse utilizando utilidades proporcionadas por el fabricante para asegurar la estabilidad del sistema antes de cargar el sistema operativo. Es crítico mantener el firmware actualizado para garantizar la compatibilidad con nuevos procesadores y corregir errores conocidos de la CPU.
- **Secure Boot**: Característica de UEFI que solo permite la ejecución de aplicaciones de arranque firmadas por el fabricante, protegiendo al sistema contra malware de nivel de carga (bootkits).

### Administración de Almacenamiento y Sistemas de Ficheros

**Estándares de Particionado: MBR y GPT**

Antes de utilizar un disco, este debe ser particionado para compartimentar la información. Existen dos esquemas principales para almacenar la tabla de particiones:
- **MBR (Master Boot Record):** Es el estándar heredado de MS-DOS. Almacena la tabla en el primer sector del disco. Presenta limitaciones críticas: máximo 4 particiones primarias (o 3 primarias y 1 extendida con unidades lógicas) y un tamaño máximo de disco de 2 TB.
- **GPT (GUID Partition Table):** Parte del estándar UEFI. No tiene un límite práctico de tamaño de disco y permite hasta 128 particiones en Windows. Utiliza identificadores únicos globales (GUID) para cada disco y partición.

**Comparativa Técnica para el Examen:**

| Característica | MBR (Master Boot Record) | GPT (GUID Partition Table) |
| --- | --- | --- |
| **Firmware compatible** | BIOS tradicional / Heredado | UEFI (Recomendado) |
| **Límite de capacidad** | Hasta 2 TB | Superior a 2 TB (Zettabytes) |
| **Nº de particiones** | 4 primarias (o 3 primarias + 1 extendida) | Hasta 128 (en Windows) |
| **Seguridad** | Un solo punto de fallo (primer sector) | Copias de seguridad de la tabla en el disco |

**Administración de Almacenamiento en Linux**

En Linux, las particiones se representan como archivos en `/dev/` (ej. `/dev/sda1`).

**A. Herramientas de Gestión:**
- `fdisk`: Utilidad interactiva para gestionar particiones MBR.
- `gdisk`: Equivalente a fdisk para discos GPT.
- `parted`: Editor potente que soporta ambos esquemas y aplica cambios de forma inmediata.
- `lsblk`: Lista información sobre dispositivos de bloque, incluyendo UUID y puntos de montaje.

**B. Sistemas de Ficheros Nativos:**
- **Familia ext (ext2, ext3, ext4):** ext4 es el estándar actual. ext3 y ext4 utilizan journaling para prevenir la corrupción de datos ante fallos de energía.
- **XFS:** Sistema de alto rendimiento diseñado para grandes volúmenes de datos y ancho de banda garantizado.
- **Btrfs (B-Tree FS):** Sistema de archivos copy-on-write que soporta instantáneas (snapshots), compresión y subvolúmenes.

**C. Gestión de Volúmenes Lógicos (LVM):**

LVM es una forma de virtualización de almacenamiento que ofrece flexibilidad para redimensionar espacios sin las limitaciones de las particiones físicas.

```text
Jerarquía LVM
│
├── Physical Volume (PV): Dispositivo físico o partición (ej. /dev/sdb1).
│
├── Volume Group (VG): Grupo de PVs que actúan como un pool de almacenamiento único.
│
└── Logical Volume (LV): Unidades lógicas creadas desde el VG, vistas por el S.O. como discos.
```

**Administración de Almacenamiento en Windows Server**

Windows utiliza herramientas gráficas y de comandos para gestionar el ciclo de vida del dato.

**A. Herramientas Principales:**
- **Administrador de Discos (`diskmgmt.msc`):** Interfaz gráfica para inicializar discos y crear volúmenes.
- **Diskpart:** Utilidad de línea de comandos para la administración avanzada de discos y particiones.
- **Espacios de Almacenamiento (Storage Spaces):** Permite agrupar discos físicos en pools y crear discos virtuales con distintos niveles de resiliencia.

**B. Sistemas de Ficheros en Windows:**
- **NTFS:** Sistema de archivos habitual de la partición donde está instalado Windows. Soporta permisos granulares, cuotas y compresión. En equipos UEFI, la partición del sistema EFI es distinta y normalmente utiliza FAT32.
- **ReFS (Resilient File System):** Diseñado para maximizar la disponibilidad y la integridad mediante sumas de comprobación. Ideal para grandes cargas de trabajo de virtualización.

**Teoría de RAID y Alta Disponibilidad**

La tecnología RAID (Redundant Array of Independent Disks) combina discos físicos para mejorar el rendimiento, la redundancia o ambos.

- Nivel RAID: **RAID 0**; Técnica: Striping (Seccionamiento); Ventaja: Máximo rendimiento.; Desventaja: Sin tolerancia a fallos.; Mín. Discos: 2
- Nivel RAID: **RAID 1**; Técnica: Mirroring (Espejo); Ventaja: Alta redundancia.; Desventaja: Pérdida del 50% de capacidad.; Mín. Discos: 2
- Nivel RAID: **RAID 5**; Técnica: Paridad distribuida; Ventaja: Equilibrio coste/seguridad.; Desventaja: Penalización en escritura XOR.; Mín. Discos: 3
- Nivel RAID: **RAID 6**; Técnica: Doble paridad; Ventaja: Tolera el fallo de 2 discos.; Desventaja: Reconstrucción lenta.; Mín. Discos: 4
- Nivel RAID: **RAID 10**; Técnica: Mirror + Stripe; Ventaja: Rendimiento y seguridad.; Desventaja: Coste elevado (50% capacidad).; Mín. Discos: 4

- **Hot Spare:** Disco en reposo que se activa automáticamente para reemplazar a una unidad fallida, reduciendo el tiempo de vulnerabilidad del arreglo.

### Monitorización de Rendimiento y Recursos

La monitorización constante es una de las tareas críticas para un **Técnico Auxiliar de Informática (TAI)**, ya que permite identificar cuellos de botella, asegurar la disponibilidad de los servicios y realizar un mantenimiento proactivo del sistema operativo. Este apartado aborda las herramientas y comandos esenciales tanto en Linux como en Windows para evaluar el estado de la CPU, la memoria, el almacenamiento y la red.

```text
Monitorización de Recursos
│
├── 2.3.1 Herramientas de diagnóstico en Linux
│   ├── Monitorización en tiempo real (top, htop, watch)
│   ├── Instantáneas de procesos (ps, pgrep)
│   └── Estado de memoria y carga (free, uptime)
│
├── 2.3.2 Herramientas de diagnóstico en Windows
│   ├── Consolas gráficas (PerfMon, ResMon, TaskMgr)
│   └── Línea de comandos (tasklist, systeminfo, PowerShell)
│
└── 2.3.3 Gestión de prioridades y señales
    ├── Concepto de "Niceness" en Linux
    └── Finalización de procesos (kill, taskkill)
```

**Monitorización de Recursos en Linux**

En sistemas Linux, la monitorización se realiza principalmente mediante comandos que leen información de sistemas de archivos virtuales como `/proc`.

**A. Comandos de monitorización en tiempo real e instantáneas:**
- **`top`**: Es la utilidad de referencia para la monitorización dinámica. Su salida se divide en el **Área de Resumen** (estadísticas de carga, procesos y memoria) y el **Área de Tareas** (detalles individuales de procesos como PID, USER, %CPU y %MEM).
- **`ps`**: A diferencia de `top`, muestra una instantánea estática de los procesos actuales. El comando más utilizado en el examen TAI es `ps aux`, donde:
- `a`: Muestra procesos vinculados a una terminal.
- `u`: Muestra un formato orientado al usuario.
- `x`: Incluye procesos no vinculados a terminales.
- **`watch`**: Permite ejecutar un comando periódicamente (por defecto cada 2 segundos) para observar cambios en su salida, como en `watch free`.

**B. Estado del Sistema y Memoria:**

| Comando | Función Principal | Información Clave |
| --- | --- | --- |
| **`uptime`** | Tiempo de actividad y carga. | Hora actual, tiempo encendido, número de usuarios y load average (1, 5 y 15 min). |
| **`free`** | Uso de memoria RAM. | Memoria total, usada, libre, compartida y espacio de intercambio (swap). |
| **`vmstat`** | Estadísticas de memoria virtual. | Procesos, memoria, paginación, E/S de bloque y actividad de la CPU. |

**C. Estados de los procesos en Linux:**
- **R (Running/Runnable)**: En ejecución o listo para entrar en la CPU.
- **S (Sleeping)**: Interrupción suspendida esperando que finalice un evento.
- **Z (Zombie)**: Proceso terminado pero que aún figura en la tabla de procesos esperando que el padre lo elimine.
- **T (Stopped)**: Detenido, normalmente por una señal de control de trabajos.
- **D (Uninterruptible sleep)**: Generalmente esperando operaciones de E/S.

**Monitorización de Recursos en Windows**

Windows Server 2022 ofrece tanto herramientas gráficas centralizadas como una potente interfaz de comandos.

**A. Herramientas Gráficas Centralizadas:**
- **Monitor de Rendimiento (`perfmon.msc`)**: Permite supervisar el sistema en tiempo real mediante contadores específicos (ej. `% de tiempo de procesador`, `MBytes disponibles de memoria`) y crear conjuntos de recopiladores de datos para análisis históricos.
- **Monitor de Recursos (`resmon.exe`)**: Ofrece una visión granular del uso de CPU, Memoria, Disco y Red, permitiendo identificar qué procesos están consumiendo recursos excesivos de forma específica.
- **Administrador de Tareas (`taskmgr.exe`)**: Proporciona una visión general rápida del rendimiento y permite la gestión básica de aplicaciones y servicios.

**B. Línea de Comandos (CMD y PowerShell):**
- **`systeminfo`**: Muestra detalles completos de la configuración del sistema operativo y del hardware, incluyendo la memoria física total y disponible.
- **`tasklist`**: Lista los procesos en ejecución con su identificador de proceso (PID) y el uso de memoria de la sesión.
- **`Get-Process`**: Cmdlet de PowerShell que obtiene los procesos que se ejecutan en el equipo local.
- **`Get-Service`**: Muestra el estado de todos los servicios del sistema.

**Gestión de Procesos y Prioridades**

Un administrador TAI no solo debe observar, sino también intervenir para optimizar el rendimiento.

**A. Prioridades en Linux (Concepto de "Nice"):**
Los procesos normales tienen una prioridad de programación influenciada por el **valor nice**, que oscila entre **-20** (máxima prioridad, "menos agradable" con los demás) y **19** (mínima prioridad, "más agradable").
- **`nice`**: Ejecuta un comando con una prioridad específica (por defecto cambia el valor a 10).
- **`renice`**: Cambia la prioridad de un proceso que ya está en ejecución (ej. `renice -10 -p [PID]`). Solo el superusuario puede asignar valores negativos.

**B. Finalización de procesos:**
- **En Linux**: Se utiliza `kill` para enviar señales (por defecto `SIGTERM` o 15). La señal 9 (`SIGKILL`) fuerza el cierre inmediato. También existen `pkill` (por nombre) y `killall` (múltiples instancias).
- **En Windows**: Se emplea `taskkill`. El parámetro `/F` es necesario para la finalización forzada de aplicaciones bloqueadas.

**Diagnóstico de Puertos y Sockets Abiertos**

La monitorización de recursos de red es vital para la seguridad y el rendimiento.
- **`lsof`**: Lista archivos abiertos y los procesos que los utilizan. Es útil para identificar qué proceso ocupa un puerto de red (ej. `lsof -i`).
- **`fuser`**: Identifica los PIDs de los procesos que acceden a archivos o sockets específicos (ej. `fuser -vn tcp 80`).
- **`netstat`**: Utilidad clásica para imprimir conexiones de red y tablas de enrutamiento. En Windows 10, `netstat -an` permite visualizar conexiones TCP activas.
- **`nmap`**: Herramienta avanzada para el escaneo de puertos y descubrimiento de servicios en la red.

### Gestión de Registros (Logs) y Auditoría

La gestión de registros es el pilar de la monitorización reactiva y el diagnóstico de sistemas. Como técnico TAI, debes dominar tanto los sistemas tradicionales de archivos de texto (`rsyslog`) y diarios binarios (`journald`) en Linux, como la infraestructura del Visor de Eventos en Windows, incluyendo las políticas de auditoría para el cumplimiento normativo.

```text
Gestión de Registros y Auditoría
│
├── 2.4.1 Infraestructura de Logs en Linux
│   ├── rsyslog: Facilidades, Prioridades y Acciones
│   ├── systemd-journald: El diario binario e indexado
│   └── logrotate: Ciclo de vida y rotación de archivos
│
├── 2.4.2 Infraestructura de Logs en Windows
│   ├── Visor de Eventos (eventvwr.msc) y Categorías
│   ├── Configuración de retención y tamaño vía GPO
│   └── Canales de registros de aplicaciones y servicios
│
└── 2.4.3 Auditoría de Seguridad y Cumplimiento
    ├── SACL (System Access Control Lists) y ACEs de auditoría
    ├── Políticas de auditoría de inicio de sesión y acceso a objetos
    └── Identificación de Event IDs críticos (Windows)
```

**Auditoría de Seguridad y Cumplimiento**

La auditoría permite rastrear "quién hizo qué y cuándo". Se basa en las **SACL** (System Access Control Lists).

**A. Configuración de Políticas de Auditoría (Windows)**
Se activan mediante GPO en `Configuración de seguridad` > `Directivas locales` > `Directiva de auditoría`.
- **Auditoría de inicio de sesión**: Registra éxitos y fracasos de logon.
- **Auditoría de acceso a objetos**: Necesaria para vigilar carpetas o archivos específicos (requiere habilitar la auditoría en la pestaña "Seguridad" > "Opciones avanzadas" del objeto).

**B. Event IDs Críticos para el examen TAI**
Es frecuente que en el examen se pregunte por códigos específicos de Windows Server 2008 y superiores:

| Event ID | Tipo de Cambio | Descripción |
| --- | --- | --- |
| **5136** | Modificación | Se cambió un atributo de un objeto en el Directorio Activo. |
| **5137** | Creación | Se creó un nuevo objeto. |
| **5141** | Eliminación | Se eliminó un objeto. |
| **4662** | Acceso | Acceso a un objeto del servicio de directorio (sucede al antiguo 566). |

**C. Auditoría en Active Directory**
- **AdminSDHolder**: Proceso que protege objetos sensibles aplicando una ACL especial cada 60 minutos.
- **Bit de Confidencialidad**: Bit 7 de `searchFlags`. Permite marcar atributos (como el teléfono móvil de un directivo) para que solo sean visibles si se tiene el permiso explícito de "Control de acceso".

**Gestión de Logs en Linux**

En Linux, el registro se gestiona principalmente a través de dos servicios concurrentes: `rsyslog` (archivos de texto en `/var/log`) y `systemd-journald` (diario binario).

**A. Rsyslog: Facilidades y Prioridades**
Los mensajes se clasifican por su origen (**facilidad**) y su severidad (**prioridad**). Esta clasificación se define en `/etc/rsyslog.conf`.

| Nivel | Prioridad (Keyword) | Descripción |
| --- | --- | --- |
| 0 | **emerg / panic** | El sistema es inutilizable. |
| 1 | **alert** | Acción inmediata necesaria. |
| 2 | **crit** | Condiciones críticas de hardware/software. |
| 3 | **err / error** | Condiciones de error. |
| 4 | **warn / warning** | Advertencias. |
| 5 | **notice** | Situación normal pero significativa. |
| 6 | **info** | Mensajes informativos. |
| 7 | **debug** | Mensajes de depuración. |

- **Comando `logger`**: Permite añadir entradas manualmente a los registros desde la línea de comandos o scripts.
- **Archivos clave**: `/var/log/syslog` (general), `/var/log/auth.log` (seguridad), `/var/log/kern.log` (núcleo).

**B. Systemd-journald y journalctl**
El diario de systemd es binario, indexado y permite búsquedas rápidas mediante `journalctl`.
- `journalctl -u ssh.service`: Filtra por unidad específica.
- `journalctl --since "today"`: Filtra por tiempo.
- `journalctl -k`: Muestra mensajes del kernel (equivalente a `dmesg`).
- **Persistencia**: Se configura en `/etc/systemd/journald.conf`. Si el directorio `/var/log/journal/` existe, los logs son persistentes; si no, son volátiles en `/run/log/journal/`.

**C. Rotación de Logs: logrotate**

Utilidad que evita que los archivos de log saturen el disco. Se ejecuta diariamente vía cron (`/etc/cron.daily/logrotate`).
- **Directivas comunes**: `rotate 4` (mantiene 4 archivados), `weekly` (rotación semanal), `compress` (comprime con gzip).

### Automatización de Tareas y Gestión de Servicios

La automatización de tareas y la gestión de servicios constituyen el núcleo operativo de la administración de sistemas. Un Técnico Auxiliar de Informática (TAI) debe dominar estas herramientas para garantizar la eficiencia y disponibilidad de los recursos de la Administración Pública, minimizando la intervención manual y los errores humanos.

A continuación, se desglosa la estructura técnica para el control de trabajos programados y servicios en entornos híbridos:

```text
Automatización y Gestión (TAI)
│
├── 2.5.1 Automatización en Linux
│   ├── Planificación Periódica: Cron (Crontabs de usuario y sistema)
│   ├── Ejecución Única: At y Batch
│   └── Modernización: Systemd Timers
│
├── 2.5.2 Automatización en Windows
│   ├── Programador de Tareas (Task Scheduler)
│   └── Scripting con PowerShell (.ps1)
│
├── 2.5.3 Gestión de Servicios en Linux
│   ├── Estándar Moderno: Systemctl (systemd)
│   └── Estándar Heredado: SysVinit y Runlevels
│
└── 2.5.4 Gestión de Servicios en Windows
    ├── PowerShell: Cmdlets de servicio
    └── CMD: Comando SC (Service Control)
```

**Automatización en Linux: Cron, At y Timers**

**A. Planificación Periódica con Cron**
`cron` es un demonio que se activa cada minuto para comprobar las tablas de tareas (`crontabs`).

| Campo | Rango / Valor | Descripción |
| --- | --- | --- |
| **Minuto** | 0 - 59 | Minuto de la hora. |
| **Hora** | 0 - 23 | Hora del día. |
| **Día del mes** | 1 - 31 | Día del mes. |
| **Mes** | 1 - 12 (o jan-dec) | Mes del año. |
| **Día de la semana** | 0 - 7 (0 o 7 es domingo) | Día de la semana. |
| **Comando** | Ruta o script | Instrucción a ejecutar. |

- **Comandos clave para el examen**:
- `crontab -e`: Edita el archivo crontab del usuario actual.
- `crontab -l`: Lista las tareas programadas.
- `crontab -r`: Elimina el crontab actual.
- **Archivos de sistema**: Las tareas globales se ubican en `/etc/crontab` y directorios como `/etc/cron.daily` o `/etc/cron.weekly`.

**B. Ejecución única con At**

El comando `at` programa tareas para ejecutarse una sola vez en el futuro.
- `atq`: Lista los trabajos pendientes.
- `atrm [ID]`: Borra un trabajo basado en su identificador.

**C. Alternativa moderna: Systemd Timers**

Utilizan archivos de unidad `.timer` para activar servicios `.service` basándose en eventos de calendario (`OnCalendar`).

### Gestión del Proceso de Arranque

**Estándares de Firmware: BIOS frente a UEFI**

Hasta mediados de los años 2000, el estándar dominante era el **BIOS** (Basic Input/Output System), sustituido actualmente por **UEFI** (Unified Extensible Firmware Interface), que ofrece características más sofisticadas de seguridad y compatibilidad.

| Característica | BIOS (Heredado) | UEFI (Moderno) |
| --- | --- | --- |
| **Ubicación código** | Chip de memoria no volátil en placa base. | Almacenado en NVRAM y partición ESP. |
| **Tabla de Particiones** | MBR (Límite 2 TB, 4 particiones primarias). | GPT (Sin límite práctico, robusto). |
| **Seguridad** | Básica (contraseñas). | Secure Boot (solo aplicaciones firmadas). |
| **Resolución/Interacción** | Modo texto, limitado a 16 bits. | Soporta gráficos y red pre-arranque. |
| **Sector Crítico** | Primeros 512 bytes del disco (MBR). | Partición ESP (normalmente FAT32). |

**El Proceso de Arranque en Linux (GRUB 2)**

El **GRUB 2** (Grand Unified Bootloader) es el gestor por defecto en la mayoría de las distribuciones. Se encarga de cargar el kernel y el `initramfs` (sistema de archivos temporal en RAM) para montar la raíz real.
- **Configuración en Linux**:
- **Archivo definitivo (No editar manualmente)**: `/boot/grub/grub.cfg`.
- **Archivo de edición para el administrador**: `/etc/default/grub`.
- **Directorio de scripts**: `/etc/grub.d/` (donde se añaden entradas personalizadas en `40_custom`).
- **Comando de actualización**: Tras editar, es obligatorio ejecutar `update-grub` o `grub-mkconfig -o /boot/grub/grub.cfg`.
- **Parámetros del Kernel**: Se pueden pasar opciones desde el menú de GRUB (tecla `E` para editar) como `root=` para definir la partición raíz, `ro` para solo lectura inicial, o `quiet` para ocultar mensajes.

**Reparación y Resolución de Problemas**

Un Técnico Auxiliar debe saber reaccionar ante errores de tipo "No bootable device found" o corrupción del gestor de arranque.

**A. Reparación en Windows (Entorno de recuperación - CMD)**:
Se utiliza la herramienta **`bootrec.exe`** con los siguientes modificadores clave:
- `bootrec /fixmbr`: Repara el código del registro de arranque maestro (sólo discos MBR).
- `bootrec /fixboot`: Escribe un nuevo sector de arranque en la partición del sistema.
- `bootrec /rebuildbcd`: Busca instalaciones de Windows y permite añadirlas al almacén BCD.
- `bootrec /scanos`: Lista las instalaciones que no aparecen en el menú BCD actual.

**B. Reparación en Linux (Desde Live CD o Chroot)**:
- `grub-install /dev/sdX`: Instala el cargador en el dispositivo físico especificado.
- `grub-mkconfig -o /boot/grub/grub.cfg`: Regenera la configuración detectando nuevos núcleos.

**C. Diagnóstico de Mensajes**:
Si el sistema no arranca, el TAI debe revisar el **Kernel Ring Buffer** mediante el comando `dmesg` o consultar el diario de systemd con `journalctl -b` para ver los logs del arranque actual.

### Integridad y Reparación del Sistema de Ficheros

Como preparador de tu oposición, este epígrafe es fundamental porque aborda las herramientas que un **Técnico Auxiliar de Informática (TAI)** debe emplear cuando la estabilidad del sistema se ve comprometida por fallos lógicos o corrupción de datos. La integridad del sistema se divide en dos vertientes: la salud de los archivos protegidos del sistema operativo y la estructura lógica del sistema de archivos (NTFS, ext4, XFS, etc.).

```text
Herramientas de Integridad y Reparación
│
├── Windows: Diagnóstico de Archivos y Almacén
│   ├── SFC: System File Checker (Verificación de binarios)
│   └── DISM: Gestión y reparación de la imagen (Almacén WinSxS)
│
├── Windows: Estructura del Sistema de Ficheros
│   └── CHKDSK: Check Disk (Corrección lógica y de sectores)
│
└── Linux: Verificación y Reparación (fsck)
    ├── e2fsck: Herramienta específica para ext2, ext3 y ext4
    ├── xfs_repair: Herramienta específica para XFS
    └── tune2fs: Ajuste de parámetros de verificación proactiva
```

**Mantenimiento de Volúmenes en Windows (CHKDSK)**

Mientras que SFC y DISM se ocupan del contenido de los archivos, `chkdsk` se encarga de la estructura del contenedor (el sistema de archivos, generalmente NTFS). Es vital para resolver errores de redundancia cíclica o punteros huérfanos en la Tabla Maestra de Archivos (MFT).

| Parámetro | Función Técnica | Aplicabilidad Práctica |
| --- | --- | --- |
| `/f` | Corrige errores lógicos en el sistema de archivos. | Errores en el índice de archivos o descriptores de seguridad. |
| `/r` | Localiza sectores defectuosos y recupera información legible. | Incluye la función de `/f` y añade el escaneo de la superficie física. |
| `/v` | Muestra el nombre de cada archivo mientras se comprueba el disco. | Útil para auditoría de limpieza en sistemas FAT32. |
| `/x` | Fuerza el desmontaje del volumen si es necesario. | Imprescindible para reparar unidades de datos externas. |

**Nota técnica**: Ejecutar `chkdsk /r` sobre la unidad de sistema (C:) obliga a reiniciar el equipo, ya que el volumen debe estar bloqueado para el escaneo físico.

**Verificación de Sistemas de Ficheros en Linux (fsck)**

En entornos Linux, la herramienta estándar es `fsck` (Filesystem Check). Actúa como un wrapper que invoca la utilidad específica según el tipo de sistema de archivos (ej. `e2fsck` para la familia ext).

**A. Precauciones Críticas**
**NUNCA** se debe ejecutar `fsck` sobre un sistema de archivos montado, ya que esto puede provocar una pérdida masiva de datos. Para particiones críticas como la raíz (`/`), se suele realizar la comprobación desde un sistema de rescate o en el arranque si el sistema detecta que no se desmontó correctamente.

**B. Herramientas Específicas**
- **e2fsck (ext2/3/4)**: Soporta el modo interactivo por defecto, pero permite automatizaciones. El comando `e2fsck -p /dev/sdX` intenta corregir automáticamente la mayoría de los errores. La opción `-y` responde afirmativamente a todas las preguntas de reparación.
- **xfs_repair (XFS)**: Específica para sistemas XFS. El uso de `xfs_repair -n` realiza un escaneo de "sólo lectura" para informar de errores sin aplicar cambios. A diferencia de la familia ext, XFS utiliza una sección de registro (journal) que debe estar "limpia" antes de la reparación.

**Journaling y Mantenimiento Proactivo en Linux**

El journaling (presente en ext3, ext4 y XFS) es un registro interno donde se anotan las operaciones antes de ejecutarse. Esto permite que, tras un apagado brusco, el sistema se recupere rápidamente revisando el diario sin necesidad de un escaneo completo de todo el disco.

**Gestión con tune2fs**:
Un TAI puede configurar cada cuánto tiempo o tras cuántos montajes se debe forzar una comprobación del sistema de archivos.
- `tune2fs -c 30 /dev/sda1`: Establece que el sistema se compruebe cada 30 montajes.
- `tune2fs -i 6m /dev/sda1`: Establece un intervalo de comprobación de 6 meses.
- `tune2fs -e remount-ro /dev/sda1`: Configura el núcleo para que, ante un error de integridad, el sistema de archivos se vuelva a montar como "sólo lectura" para proteger los datos.

**Fuentes:** [Microsoft: documentación Windows Server](https://learn.microsoft.com/windows-server/); [Microsoft: reparar Windows Update con DISM y SFC](https://learn.microsoft.com/troubleshoot/windows-server/installing-updates-features-roles/fix-windows-update-errors); [Debian Administrator's Handbook](https://www.debian.org/doc/manuals/debian-handbook/); [systemd man pages](https://www.freedesktop.org/software/systemd/man/latest/); [Linux manual pages](https://man7.org/linux/man-pages/). Ejemplos propios, destinados a laboratorio/autorización.
