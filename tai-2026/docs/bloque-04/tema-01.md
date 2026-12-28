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

**Fuentes:** [Microsoft: documentación Windows Server](https://learn.microsoft.com/windows-server/); [Microsoft: reparar Windows Update con DISM y SFC](https://learn.microsoft.com/troubleshoot/windows-server/installing-updates-features-roles/fix-windows-update-errors); [Debian Administrator's Handbook](https://www.debian.org/doc/manuals/debian-handbook/); [systemd man pages](https://www.freedesktop.org/software/systemd/man/latest/); [Linux manual pages](https://man7.org/linux/man-pages/). Ejemplos propios, destinados a laboratorio/autorización.
