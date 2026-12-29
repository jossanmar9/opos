# Comandos Linux y Windows
## Navegación, ficheros y ayuda
| Operación | Linux (Bash) | Windows (PowerShell) |
|---|---|---|
| Ubicación actual | pwd | Get-Location |
| Listar incluyendo ocultos | ls -la | Get-ChildItem -Force |
| Cambiar carpeta | cd /ruta | Set-Location C:\\ruta |
| Crear carpeta | mkdir pruebas | New-Item -ItemType Directory pruebas |
| Leer texto | cat fichero.txt | Get-Content fichero.txt |
| Buscar texto | grep -n ERROR log.txt | Select-String -Path log.txt -Pattern ERROR |
| Consultar ayuda | man comando | Get-Help Nombre-Comando |
| Copiar | cp origen destino | Copy-Item origen destino |
| Identificar fichero | file fichero | Get-Item fichero |
| Huella SHA-256 | sha256sum fichero | Get-FileHash fichero -Algorithm SHA256 |

Los comandos anteriores se prueban sobre ficheros de laboratorio. Bash y PowerShell se diferencian en la sintaxis y en el tratamiento de la salida: PowerShell trabaja habitualmente con objetos. La comparación de huellas comprueba igualdad de contenido, no la identidad del autor.

## Identidad y permisos
| Concepto | Linux | Windows |
|---|---|---|
| Identidad actual | id; whoami | whoami /all |
| Grupos | groups | whoami /groups |
| Permisos | ls -l; getfacl ruta | Get-Acl ruta |
| Configuración local | getent passwd usuario | Get-LocalUser |
| Cambiar modo en laboratorio | chmod 640 fichero | Get-Acl (consultar antes de modificar) |

El modo 640 equivale a rw-r-----: propietario lectura y escritura, grupo lectura, otros sin permisos. Windows combina permisos de compartición y NTFS para accesos por red; comprueba el acceso efectivo y la pertenencia a grupos. No otorgues permisos de administrador para solucionar una incidencia de lectura.

## Procesos, servicios y almacenamiento
| Objetivo | Linux | Windows |
|---|---|---|
| Procesos | ps aux; top | Get-Process |
| Servicios | systemctl status servicio | Get-Service |
| Registros | journalctl -u servicio | Get-WinEvent |
| Espacio de ficheros | df -h | Get-Volume |
| Uso por carpeta | du -sh carpeta | Get-ChildItem (inspección) |
| Dispositivos | lsblk | Get-Disk |
| Memoria | free -h | Get-CimInstance Win32_OperatingSystem |

En sistemas sin systemd, systemctl y journalctl pueden no estar disponibles. Antes de reiniciar un servicio, confirma su dependencia, impacto y autorización. Un sistema de ficheros lleno no siempre implica fallo del disco; comprueba uso, registros, espacio reservado y cuotas.

## Redes y diagnóstico
| Prueba | Linux | Windows |
|---|---|---|
| Direcciones | ip -br addr | Get-NetIPConfiguration |
| Rutas | ip route | Get-NetRoute |
| Vecinos | ip neigh | Get-NetNeighbor |
| DNS | dig ejemplo.test | Resolve-DnsName ejemplo.test |
| Alcance IP | ping -c 4 destino | Test-Connection destino -Count 4 |
| Ruta de red | traceroute destino | tracert destino |
| Puertos locales | ss -lntup | Get-NetTCPConnection |
| Probar TCP | nc -vz destino 443 | Test-NetConnection destino -Port 443 |

Los nombres ejemplo.test son marcadores de un laboratorio, no servicios públicos reales. Un ping exitoso no demuestra que HTTPS esté disponible; que ICMP esté filtrado tampoco demuestra que un host esté caído. Revisa primero dirección, prefijo, puerta de enlace, resolución de nombres, conectividad de transporte y aplicación.

## Prácticas guiadas
### 1. Un equipo no accede al portal
Obtén IP, máscara y puerta de enlace. Comprueba resolución del nombre y puerto del servicio. Compara con un equipo que sí funciona. Verifica reloj y certificado si aparece un error TLS. Documenta el alcance, evidencias, cambio autorizado y resultado.
### 2. Un usuario no escribe en una carpeta compartida
Identifica cuenta y grupos; revisa permisos efectivos, compartición y NTFS, bloqueo de archivo y espacio disponible. Prueba con archivo de laboratorio. Evita permisos amplios; concede solo los necesarios según autorización.
### 3. Un servicio no arranca
Consulta estado y registro, dependencia de otros servicios, puerto ocupado, configuración y permisos de su cuenta. Reproduce el fallo en pruebas. Verifica que arranca y que la función real responde.
### 4. Integridad de una copia
Calcula SHA-256 del archivo original y de la copia. Compara los valores. Restaura a una ruta separada y valida que el formato se abre y que el contenido es el esperado.

## Referencias
Consulta la ayuda instalada de cada herramienta y los manuales de distribución y versión. [Microsoft Learn, PowerShell](https://learn.microsoft.com/es-es/powershell/) y [documentación Linux man-pages](https://man7.org/linux/man-pages/). Los comandos que modifican el sistema requieren autorización; este manual se centra en diagnóstico y laboratorio.
