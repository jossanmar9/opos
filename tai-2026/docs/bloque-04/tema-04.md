# Tema 4. Administración, usuarios y monitorización de redes locales

**Programa:** administración de redes de área local; gestión de usuarios y dispositivos; monitorización y control del tráfico.

## 1. Operación de una LAN

Una LAN conecta equipos dentro de ámbito local, con infraestructura normalmente administrada por una organización. Puede incluir cableado Ethernet, Wi-Fi, switches, routers, cortafuegos, servidores de red, clientes e IoT. Administrar LAN supone planificar direcciones, segmentar, configurar puertos, controlar accesos, inventariar, supervisar, documentar cambios y restablecer servicio. No basta con que los equipos «tengan Internet»: servicios internos, autenticación, DNS, DHCP, routing y políticas deben funcionar conforme a requisitos.

Documentación mínima: diagrama físico (racks, enlaces y cableado), lógico (VLAN/subredes, gateways, rutas, zonas de seguridad), inventario de activos (modelo, serie, versión, ubicación, propietario, IP de gestión), tabla de puertos y conexiones, direccionamiento y reservas, dependencias, credenciales en almacén autorizado, backups de configuración y procedimientos. IPAM administra espacios IP, subredes, asignaciones y solicitudes; CMDB relaciona configuración/servicios. La tabla MAC de switch es dinámica, no sustituye inventario. Registrar cambios con fecha, responsable, autorización, resultado y rollback.

En un campus se puede usar arquitectura acceso-distribución-núcleo. Acceso conecta endpoints y APs; distribución agrega switches y aplica políticas/routing; núcleo transporta tráfico con baja latencia y resiliencia. En diseños pequeños funciones se colapsan, en centros de datos leaf-spine conecta switches leaf con spines, facilitando rutas múltiples. No confundir arquitectura lógica con topología física. Cada nuevo enlace necesita validar redundancia, capacidad, bucles, VLAN permitidas y cableado. Segmentación reduce dominio de broadcast y limita movimientos, pero no garantiza aislamiento si routing permite todo.

## 2. Gestión de direccionamiento, DHCP y DNS

Cada interfaz IPv4 necesita dirección y máscara/prefijo compatibles; gateway por defecto permite llegar a destinos sin ruta local más específica, DNS resuelve nombres. Direcciones privadas RFC 1918 son 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16. No confundir todas las 172.x privadas: solo 172.16 a 172.31. Un prefijo /24 contiene 256 direcciones, habitualmente 254 utilizables en red multiacceso tradicional; red y broadcast reservadas. La puerta de enlace es una dirección usable compartida por los clientes como next-hop, no último octeto necesariamente 1. Un segmento /26 tiene 64 direcciones, 62 hosts típicos; /31 y /32 tienen usos especiales.

Ejemplo: oficina con VLAN 10 usuarios 10.20.10.0/24, VLAN 20 servidores 10.20.20.0/24, VLAN 30 invitados 10.20.30.0/24 y VLAN 99 gestión 10.20.99.0/24. Gateways 10.20.x.1. DHCP en servidor 10.20.20.10 entrega pool usuarios .50-.220, excluye infra y reservas. VLAN 10 y 30 necesita relay hacia servidor DHCP si servidor no está en el mismo dominio de broadcast; el relay informa segmento origen para elegir ámbito. No entregar DNS público a clientes de dominio si necesitan resolución de registros privados de AD.

DHCPv4 (UDP 67 servidor, 68 cliente) asigna dirección y parámetros. DORA: Discover, Offer, Request, Acknowledge. Cliente inicia broadcast al no contar IP, recibe oferta, elige y solicita, servidor confirma. Lease limita duración. T1 suele 50% y T2 87,5% de concesión si no se configuran otros valores, renovación primero unicast al servidor original, rebinding a servidores disponibles. NAK rechaza configuración inválida. Una reserva asocia identidad cliente a dirección específica (MAC/client-id según implementación). Una exclusión impide asignación desde pool, no configura por sí sola el equipo. Si DHCP falla, equipos pueden conservar concesión hasta expiración; nuevos Windows pueden asignar link-local IPv4 169.254/16 (APIPA) según condiciones. No es direccionamiento válido para salir mediante gateway ordinario.

DHCPv6 usa UDP 546/547, puede asignar direcciones y opciones; SLAAC permite autoconfiguración por Router Advertisements; IPv6 gateway por defecto procede de RA, no DHCPv6 ordinario. Las direcciones link-local IPv6 fe80::/10 son esenciales en enlace y usan scope. Un RA falso puede alterar rutas; RA Guard en switch compatible limita fuentes autorizadas. DHCP snooping clasifica puertos de confianza para mensajes de servidor, genera bindings para controles como Dynamic ARP Inspection e IP Source Guard en equipos compatibles. Configuración de confianza debe incluir uplinks correctos y servidores autorizados; no activar sin plan porque puede cortar DHCP.

DNS utiliza resolutores y servidores autoritativos, normalmente UDP/TCP 53. Un caché almacena respuestas por TTL y errores de resolución conforme a reglas. Registros A/AAAA, CNAME, MX, PTR, TXT, SRV, NS y SOA tienen roles. AD usa SRV para localización de controladores de dominio; un cliente configurado con DNS externo puede resolver web pero no localizar dominio. Split DNS devuelve respuestas diferentes según vista interna/externa; gestionar seguridad y consistencia. Para diagnóstico, distinguir NXDOMAIN (nombre no existe), SERVFAIL (fallo de servidor/validación) y timeout. DNSSEC aporta autenticidad/integridad de datos firmados, no cifra consultas; DoT/DoH protegen transporte hacia resolutor según modelo, no garantizan confianza del servicio.

```bash
ip addr
ip route
ip neigh
resolvectl status
dig @10.20.20.10 servidor.oficina.test A
```

```powershell
ipconfig /all
Get-NetIPConfiguration
Get-NetRoute -AddressFamily IPv4
Resolve-DnsName servidor.oficina.test -Server 10.20.20.10
Test-NetConnection servidor.oficina.test -Port 443
```

Son comandos de inspección y pruebas para red de laboratorio/autorizada. Un ipconfig /renew modifica concesión, no siempre necesario; una desconexión remota puede impedir recuperar acceso. Antes de cambiar IP de equipo administrado remotamente, tener canal alternativo o rollback. ipconfig /flushdns limpia caché cliente, no corrige DNS autoritativo.

## 3. Usuarios, directorios y autenticación de red

La administración de usuarios distingue identidad, cuenta, grupo, rol, equipo y credenciales. LDAP es protocolo de acceso a directorios, no sinónimo de AD; un directorio organiza entradas con DN (distinguished name), RDN, atributos y clases de objeto. AD DS usa LDAP, Kerberos, DNS, SMB y otros protocolos. DN ejemplo CN=Ana,OU=Soporte,DC=oficina,DC=test identifica entrada jerárquica; sAMAccountName/UPN son identificadores de inicio con distintas formas. OU organiza/delega y permite GPO; grupo asigna derechos, no sustituir uno por otro. Un grupo puede incluir usuarios de varias OU. Un dominio representa ámbito administrativo y de replicación; bosque agrupa dominios con esquema y confianza según diseño.

Kerberos usa KDC (Authentication Service y Ticket Granting Service): usuario obtiene TGT, solicita ticket para servicio mediante SPN y presenta ticket al servicio. Requiere tiempo sincronizado y DNS/SPN correcto en escenarios típicos. No transmite contraseña al servicio en cada acceso; protege con tickets y claves, pero configuración y robo de tickets siguen riesgos. NTLM es mecanismo desafío-respuesta legado en ciertos escenarios, no es lo mismo que Kerberos. Evitar protocolos antiguos y deshabilitar tras inventario/compatibilidad, no romper servicio sin plan. LDAP simple bind debe proteger credenciales con TLS; LDAPS TCP 636 habitual, StartTLS sobre 389 según configuración; Global Catalog 3268/3269 en AD. LDAP firma/channel binding aplican políticas según entorno.

AAA (Authentication, Authorization, Accounting) controla identidad, permisos y registro. RADIUS (UDP 1812 autenticación, 1813 accounting típicos) integra acceso Wi-Fi/VPN/802.1X; TACACS+ (TCP 49) se usa frecuentemente administración de dispositivos, separa AAA según diseño. No confundir RADIUS con protocolo de cifrado Wi-Fi ni 802.1X con VLAN. 802.1X controla acceso basado en puerto: supplicant endpoint, authenticator switch/AP, servidor autenticación (RADIUS habitual). EAP (Extensible Authentication Protocol) transporta métodos: EAP-TLS utiliza certificados y autenticación mutua conforme a configuración; otros métodos usan túnel y credenciales. Verificar certificado servidor, no aceptar cualquiera. MAB (MAC Authentication Bypass) para dispositivos sin supplicant usa MAC como identidad, fácilmente suplantable, limitar aislamiento y permisos. NAC incluye cumplimiento, posture y respuesta, 802.1X es mecanismo posible.

El alta de usuario se solicita por canal autorizado, se asignan grupos de rol, acceso de red y aplicaciones, se comprueba identidad y expiración. Baja revoca credenciales, sesiones, certificados y grupos según procedimiento. Un usuario que cambia puesto no conserva accesos indefinidamente; revisión periódica. Las cuentas administradoras separadas de ordinarias, MFA y bastión cuando proceda. Los dispositivos requieren identidad también: certificado de equipo, enrolamiento MDM, inventario, estado de parcheado. Controlar invitados mediante red independiente, portal cautivo o credenciales temporales según política. Un captive portal no cifra por sí mismo tráfico Wi-Fi ni garantiza autenticidad.

## 4. Switches, VLAN y configuración de dispositivos

Switch Ethernet aprende MAC origen en tabla CAM por VLAN/puerto y reenvía unicast conocido hacia puerto asociado. Destino desconocido se inunda dentro de VLAN (excepto origen, según reglas), broadcast se difunde. Una VLAN es dominio L2 lógico; access port asigna tráfico no etiquetado a VLAN conforme a configuración; trunk transporta varias VLAN con etiquetas IEEE 802.1Q y reglas de native VLAN según equipo. Una VLAN puede tener varias subredes, pero uso común una subred por VLAN; no son equivalentes. Routing inter-VLAN requiere dispositivo L3 o router con subinterfaces. Un host con gateway en misma VLAN puede alcanzar otras según rutas y ACL, segmentación sin firewall no impone permisos.

STP (Spanning Tree Protocol) evita bucles L2 bloqueando caminos redundantes y mantiene árbol. BPDUs intercambian información de bridge raíz, costes y roles; bridge ID considera prioridad y MAC/identificador. RSTP acelera convergencia mediante mecanismos mejorados; MSTP mapea VLAN a instancias. BPDU Guard en puertos edge puede deshabilitar ante BPDU inesperada; Root Guard evita que puerto introduzca raíz indebida; loop guard cubre ciertos fallos, depende de fabricante. Un puerto edge no debe conectarse a switches no previstos. Storm control limita broadcast/multicast/unicast desconocido según dispositivo. No desactivar STP para que «todos enlaces estén verdes». LACP agrega enlaces compatibles, distribuye según hash, mejora redundancia/capacidad agregada; un flujo normalmente usa un miembro por equilibrio, no suma todos por flujo.

Configurar dispositivo: identidad y versión, dirección de gestión y gateway, SSH seguro, AAA, ACL de gestión, NTP, syslog, SNMPv3, deshabilitar Telnet/servicios no requeridos, backup cifrado y acceso restringido. Configuración running en memoria y startup persistente según plataforma (Cisco IOS tradicional), guardar tras verificar; no todos fabricantes funcionan igual. Una modificación sin acceso alternativo puede desconectar administración. Control fuera de banda (OOB) usa canal de gestión independiente de datos, útil para recuperar fallos; no conectarlo públicamente. Actualización firmware requiere imagen oficial/compatibilidad, copia, plan de caída y recovery.

Ejemplo conceptual Cisco IOS-like en laboratorio:

```text
vlan 10
 name USUARIOS
vlan 20
 name SERVIDORES
interface GigabitEthernet1/0/10
 switchport mode access
 switchport access vlan 10
interface GigabitEthernet1/0/48
 switchport mode trunk
 switchport trunk allowed vlan 10,20,99
```

Los comandos son específicos de familia/versiones y necesitan modo de configuración adecuado; VLAN 99 debe existir/configurarse según topología. El ejemplo no es configuración completa de seguridad, no aplicarlo ciegamente en dispositivos reales. Verificar show vlan brief, show interfaces trunk, show mac address-table, show spanning-tree, show interfaces counters errors según equipo. Si host de VLAN 10 aparece en 20, comprobar access PVID, etiquetado NIC, trunk y asignación dinámica NAC. Un trunk con VLAN 20 no permitida puede permitir gestión y dejar servidor aislado.

## 5. Monitorización: métricas y alarmas

La monitorización permite detectar degradación antes de que usuario informe, validar disponibilidad y capacidad. FCAPS organiza funciones: Fault, Configuration, Accounting, Performance, Security. Métricas: disponibilidad, latencia RTT, jitter (variación), pérdida, utilización, errores CRC/FCS, descartes, velocidad/dúplex, CPU/memoria, temperatura y estado de enlaces. Una alerta necesita umbral, ventana y severidad; evitar alertar por micro-picos normales. Una combinación de ICMP, pruebas TCP/HTTP y métricas de aplicación ofrece visión superior a ping. Un ping exitoso no prueba que servidor HTTPS funciona; bloqueo de ICMP no prueba caída.

SNMP (Simple Network Management Protocol): manager/NMS consulta agentes con OIDs definidos en MIB (Management Information Base). OID identifica objeto jerárquico; MIB describe tipo, semántica y organización, no necesariamente almacén de todos datos. Operaciones GET, GETNEXT, GETBULK (v2/v3), SET (modifica), RESPONSE; TRAP es notificación sin confirmación en diseño típico; INFORM solicita confirmación. Puertos UDP 161 consultas y 162 notificaciones habituales, SNMP admite otros transportes/perfiles según configuración. Polling periódico recopila muestras; traps/informs alertan eventos. Polling demasiado rápido consume recursos; demasiado lento pierde breves picos. Restringir SET y preferir solo lectura para monitorización.

SNMPv1 y v2c usan comunidades sin cifrado fuerte de credencial, con diferencias de operaciones y contadores. SNMPv3 proporciona autenticación, privacidad y control de acceso mediante mecanismos como USM y VACM; niveles noAuthNoPriv, authNoPriv, authPriv. Preferir authPriv con algoritmos adecuados y limitar origen de gestión, no utilizar comunidad public. Contadores de 32 bits pueden desbordarse rápidamente en enlaces rápidos; ifHCInOctets/out de 64 bits en IF-MIB son útiles, detectar reset/wrap. Una tasa se estima (contador2-contador1)*8/intervalo. Si diferencia 75.000.000 octetos en 60 s, 10.000.000 bit/s=10 Mbps. En enlace 100 Mbps, 10% en esa dirección. Si full-duplex, entrada y salida tienen capacidades por dirección; no sumar como si enlace fuera half-duplex.

Syslog transporta eventos, RFC 5424 estructura mensajes y severidad 0 emergencia, 1 alert, 2 critical, 3 error, 4 warning, 5 notice, 6 informational, 7 debug. Facility indica origen lógico. PRI=facility*8+severity. Facility local0=16 y severity warning=4: PRI=132. UDP 514 histórico sin confirmación/cifrado; TCP/TLS (6514 convencional para TLS) y almacenamiento protegido ofrecen garantías adicionales según configuración. NTP y correlación hora son críticos. SIEM centraliza/correlaciona eventos, no es mismo que syslog ni garantía de detección. Exportadores Prometheus y herramientas Zabbix, Nagios, LibreNMS, PRTG, Grafana y otros cumplen funciones distintas (recolección, alerta, visualización). Definir métricas y activos, no elegir solo dashboard bonito.

## 6. Análisis y control de tráfico

Captura de paquetes (Wireshark, tcpdump) examina tramas/paquetes en punto de observación autorizado. En red con switch, puerto ordinario normalmente ve tráfico propio y difusión/multicast pertinentes, no todo unicast ajeno. SPAN/port mirroring copia tráfico al puerto analizador con posibles pérdidas por saturación; TAP físico puede duplicar señales con características específicas. Capturas pueden contener credenciales, datos personales y metadatos: limitar filtros, periodo y acceso; eliminar conforme a política. TLS oculta payload a observador no autorizado, se mantienen metadatos y ciertos patrones. No desactivar TLS para diagnosticar producción.

```bash
ping -c 4 10.20.10.1
ip -s link show
ss -tn
tcpdump -ni eth0 -c 20 'icmp'
```

Los comandos son de laboratorio. -n evita resolución, -i interfaz, -c número de paquetes, filtro captura. En Windows ping -n 4, pathping/tracert, netstat, pktmon y herramientas autorizadas. Filtros de captura BPF frente a filtros de visualización Wireshark (ip.addr == ...); no tienen sintaxis igual. Trazado hop-by-hop usa expiración TTL/Hop Limit y respuestas ICMP; rutas asimétricas y filtrado pueden mostrar asteriscos aunque destino accesible. No interpretar última IP que contesta como punto exacto del fallo sin más evidencia.

NetFlow, IPFIX y sFlow exportan información de flujos/muestras, útil para volumen y conversaciones sin guardar todo payload. IPFIX estándar exporta registros con templates; NetFlow familia Cisco; sFlow muestrea paquetes/contadores. Un flujo suele agrupar 5-tupla (IP origen/destino, puerto origen/destino, protocolo) y otros campos, no siempre sesión completa. Sampling reduce volumen y precisión en flujos pequeños. Distinguir tráfico norte-sur (entrada/salida) y este-oeste (entre sistemas internos).

QoS clasifica, marca, encola y programa tráfico. DSCP en cabecera IP expresa clase, IEEE 802.1p PCP en etiqueta 802.1Q prioriza en L2. Shaping retiene/espacia tráfico para cumplir tasa; policing compara con perfil y descarta o remarca exceso según reglas. QoS no crea ancho de banda. Voz/vídeo sensibles a latencia/jitter/pérdida pueden tener prioridad controlada, no permitir que clase prioritaria sin límite monopolice enlace. WRED y mecanismos de gestión de cola pueden descartar/indicar congestión antes de llenar; no garantizan ausencia de pérdida. ACL filtra, firewall añade estado/política; VLAN segmenta L2. Rate limit protege aplicaciones y red, considerar ráfagas y usuarios compartidos por NAT.

## 7. Casos prácticos y método de diagnóstico

Fallo usuario sin conexión: definir alcance (un equipo, puerto, VLAN, planta, todos), recoger hora y cambios, comprobar físico (enlace, cable, PoE), IP/máscara/gateway/DNS, ping gateway y destino IP, DNS, TCP de servicio, aplicación y autorización. Si IP 169.254.x.x, investigar DHCP, VLAN, relay y concesiones. Si IP adecuada y gateway inaccesible, comprobar ARP, switch/puerto, dirección duplicada, ACL y enlace. Si gateway accesible y nombre no, comprobar resolver. Si puerto 443 falla pero ping respuesta, revisar servicio/firewall/TLS. No reiniciar todos dispositivos al principio ni cambiar DNS a externo en dominio.

Caso latencia: interfaz 1 Gbps recibe 600 Mbps y transmite 700 Mbps full-duplex, no necesariamente 130% de capacidad; cada dirección independiente. Si drops de salida suben durante pico, cola/congestión puede ser problema aunque promedio 70%. Si CRC/FCS aumenta, revisar cable, transceptor, compatibilidad y velocidad; colisiones en enlaces full-duplex modernos sugieren anomalía/interpretación de contador. Si CPU de switch alta y MAC flapping, investigar bucle; STP logs y topología. Aislar enlace autorizado si necesario por impacto, registrar, no desconectar aleatoriamente uplinks.

Caso usuarios de invitados acceden a servidores: revisar política gateway inter-VLAN, rutas y ACL, no solo etiqueta de VLAN. Invitados deberían resolver DNS permitido y salida controlada, negar redes internas por defecto con excepciones mínimas. Verificar que AP SSID asigna VLAN correcta, que trunk permite VLAN y que tráfico no sale por native inesperada. Probar desde cliente invitado con solicitud autorizada de prueba, sin escanear sistemas indiscriminadamente. Si VLAN 30 tiene IP /24 pero recibe DNS interno, revisar ámbito DHCP y relay. Segmentación de gestión VLAN 99 debe impedir acceso de endpoints ordinarios a SSH/SNMP; autenticación AAA y ACL aun dentro de gestión.

## 8. Capacidad, cambios y ejercicios

Una red con 48 puertos 1 Gbps y uplink 2x10 Gbps tiene relación nominal de sobresuscripción 48/20=2,4:1 si ambos miembros activos y agregados. No implica que todos clientes transmitan simultáneamente al máximo, ni que cada flujo llegue a 20 Gbps. Si un miembro falla capacidad baja a 10 Gbps y relación 4,8:1; revisar si puede atender picos. Un AP PoE requiere 20 W y se conectan 15: 300 W nominales, switch con presupuesto 250 W no satisface todos a esa potencia. Debe considerar clase PoE negociada, consumo máximo, temperatura y capacidad fuente, no solo promedio. IEEE 802.3af/at/bt tienen potencias/clases distintas; confirmar compatibilidad.

Cambio de VLAN de impresoras: crear VLAN/subred, DHCP reservas, reglas desde servidores de impresión y usuarios autorizados, rutas, DNS/nombres, acceso de gestión y monitorización. Migrar piloto, comprobar print y restricciones, aplicar por lotes, registrar puertos. Rollback contempla volver puerto y dirección anterior si se mantiene infraestructura durante ventana. Una VLAN nueva sin reglas de routing puede aislar servicio; no asumir que crearla en un switch propaga por toda red. Los protocolos de distribución de VLAN según fabricante requieren configuración y pueden provocar cambios masivos no deseados; revisar modo y dominio. Versionar configuraciones sanitizadas y guardar respaldo protegido.

## 9. Autoevaluación razonada

- ¿Un switch aprende MAC de destino? Aprende normalmente MAC origen.
- ¿DHCPv4 entrega gateway y DNS además de IP? Puede mediante opciones.
- ¿VLAN garantiza aislamiento entre subredes con routing abierto? No.
- ¿802.1X autentica acceso a puerto? Sí, con roles y métodos EAP.
- ¿SNMPv2c cifra community? No.
- ¿TRAP requiere respuesta? No normalmente, INFORM confirma.
- ¿Ping correcto garantiza HTTPS? No.
- ¿Shaping y policing son idénticos? No, moldeado mediante cola frente a acción sobre exceso.
- ¿LACP duplica velocidad de cada flujo? No necesariamente.
- ¿Una reserva DHCP configura host estático? No, el cliente debe solicitar/renovar.
- ¿Qué significa FCAPS? Fallos, configuración, contabilidad, rendimiento y seguridad.

## 10. Práctica de operación: degradación de red en una sede

Un centro con dos switches de acceso, un equipo de distribución, ocho AP y 120 puestos registra lentitud recurrente a las 9:15. Antes de reiniciar, delimitar alcance comparando sedes, VLAN, aplicaciones, cable y Wi-Fi. Capturar utilización y errores por interface, estado de uplinks y miembros LACP, CPU y memoria, tablas de rutas y MAC, cambios STP, tiempos DNS, latencia a servidor interno y salida externa, y eventos de autenticación. La información de flujos (NetFlow/IPFIX/sFlow según equipo) permite identificar conversaciones de gran volumen con metadatos, sin inspeccionar necesariamente contenido; debe tratarse conforme a finalidad y privacidad. Correlacionar tiempos mediante NTP y mantener registros de cambios.

Una subida de ifHCOutOctets de 750.000.000 bytes en 60 segundos equivale a 100 Mbit/s de tasa media: (incremento * 8) / 60. En un puerto de 1 Gbit/s representa 10% de capacidad en dirección de salida. Sin embargo, promedio no detecta ráfagas breves que llenen buffers; observar percentiles, drops de colas y muestras de intervalo apropiado. Los contadores se acumulan desde inicio o reinicio; detectar reinicios y discontinuidades antes de calcular deltas. Para enlaces rápidos usar contadores de 64 bits, pues un contador de 32 bits puede desbordarse en segundos a tasas altas. La utilización bidireccional full-duplex se evalúa por sentido: 800 Mbit/s de salida y 700 de entrada en interfaz de 1 Gbit/s no implican 150% de saturación de un canal único.

Si los AP presentan alto retry rate pero uplinks están al 10%, sospechar radio antes que ampliar fibra; comparar canal, ancho, interferencia, airtime y cantidad de clientes. Si todos los equipos sufren solo al acceder por nombre y la consulta DNS tarda segundos, revisar recursivo, alcance y caché, no cambiar switches. Si una copia programada ocupa enlace hacia CPD, coordinar ventana o política QoS con propietario, medir impacto y garantizar RPO. Las colas prioritarias no deben permitir que un flujo mal clasificado monopolice capacidad. Si existen drops sin utilización media elevada, revisar microbursts, velocidad desigual de entrada/salida y buffers.

Para el informe de resolución: fecha y alcance, servicios afectados, impacto, mediciones antes/después, hipótesis descartadas, causa confirmada o incertidumbre, cambio autorizado, reversión, evidencia de recuperación y acciones preventivas. Mantener una incidencia abierta mientras se verifica comportamiento en la siguiente ventana de carga, si procede. Convertir problemas recurrentes a gestión de problemas, con análisis de causa y responsable de acción. La recuperación de conectividad no demuestra que registros o transacciones anteriores hayan finalizado; coordinar verificaciones funcionales con responsable de aplicación. Definir alerta con evidencia y umbrales, no añadir notificaciones por cada variación normal.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Copias de seguridad de configuraciones

**Medios de Almacenamiento y Estándares**

La elección del soporte depende de la volatilidad de los datos, el coste y la velocidad de recuperación requerida.

1.  **Cinta Magnética:** Históricamente el medio más común para grandes volúmenes y retención a largo plazo.
- Tecnologías: DLT, DAT, y **LTO (Linear Tape-Open)**. La tecnología LTO Ultrium ha evolucionado en generaciones (LTO-3, LTO-4, etc.) aumentando capacidad y velocidad.
2.  **Disco Duro:** Permite copias más rápidas y acceso aleatorio a los datos (Virtual Tape Libraries o almacenamiento NAS/SAN).
3.  **Medios Ópticos:** CD/DVD regrabables.
- **Estándar ISO 9660:** Es el estándar de sistema de archivos para CD-ROM que garantiza que el medio pueda ser leído por múltiples sistemas operativos (Windows, Unix, Linux).

### Documentación de red

**Documentación Operativa y de Contingencia**

Esta documentación regula los procedimientos de gestión diaria y la respuesta ante incidentes críticos:
- **Calendario de Averías:**
    Registro sistemático de las incidencias del sistema. Su análisis permite detectar puntos únicos de fallo, evaluar la fiabilidad de componentes (hardware/software) y calcular tasas de error para justificar inversiones o cambios.
- **Plan de Contingencias:**
    Es el documento vital que recoge los procedimientos técnicos y organizativos para recuperar la actividad tras un desastre grave o parada del sistema.
- **Contenido:** No solo incluye las medidas de recuperación (correctivas), sino también el estudio y análisis de riesgos y las medidas preventivas para reducirlos. Garantiza una respuesta pautada y evita la precipitación en momentos de crisis.
- **Informe de Costes:**
    Estudio económico que abarca tanto el mantenimiento recurrente como las nuevas inversiones necesarias para la evolución de la red.

### OpenLDAP

**Definición y características**

**OpenLDAP** es una implementación de código abierto del protocolo LDAP (Lightweight Directory Access Protocol), desarrollada por el proyecto OpenLDAP. Se destaca por ser una implementación de referencia estricta de los estándares LDAPv3, ofreciendo alta flexibilidad, rendimiento y seguridad.

A diferencia de Active Directory, que es un servicio de directorio propietario integrado con el ecosistema Windows, OpenLDAP es multiplataforma y se ejecuta en diversos sistemas operativos, incluyendo Linux, BSD, AIX, HP-UX, macOS, Solaris y Windows (aunque su uso en este último es menos común en producción que en entornos Unix/Linux).

**Características principales:**
- **Cumplimiento de estándares:** Soporta más de 90 RFCs relacionados con LDAP, siendo más estricto y completo en su adherencia al estándar que otras implementaciones comerciales como Active Directory, que a menudo extienden o modifican el protocolo para sus propias funcionalidades.
- **Rendimiento:** Está altamente optimizado para operaciones de lectura. Pruebas de rendimiento indican que OpenLDAP puede manejar un volumen de autenticaciones por segundo significativamente mayor que Active Directory, especialmente en bases de datos con millones de entradas (escalando de manera eficiente hasta 5 millones de usuarios o más).
- **Backend de almacenamiento:** Utiliza una arquitectura modular de backends. Históricamente usaba BDB (Berkeley DB) o HDB, pero actualmente el backend recomendado y más performante es **MDB** (Memory-Mapped Database), también conocido como LMDB (Lightning Memory-Mapped Database), que ofrece lecturas extremadamente rápidas y alta fiabilidad transaccional.

### Gestión centralizada

**Delegación de administración**

La **delegación de administración** es el proceso mediante el cual se conceden permisos específicos a un usuario o grupo de usuarios para que gestionen un subconjunto delimitado de objetos o realicen tareas administrativas concretas, sin necesidad de otorgarles privilegios completos de administrador sobre todo el dominio o sistema.

Este concepto es fundamental para la seguridad y escalabilidad en grandes organizaciones, ya que permite descentralizar la gestión operativa manteniendo el control centralizado de la arquitectura y la seguridad crítica. Se alinea directamente con el **Principio de Mínimo Privilegio (Least Privilege)**, asegurando que cada administrador tenga solo los derechos necesarios para su función.

### Políticas de grupo (GPO)

**Jerarquía de aplicación y herencia (LSDOU)**

El orden en el que se procesan las GPOs es crítico para determinar la configuración final ("Resultant Set of Policy"). Las políticas se aplican siguiendo la secuencia **LSDOU**, donde la última política aplicada sobrescribe a las anteriores en caso de conflicto:

1.  **L**ocal: Políticas configuradas localmente en la máquina.
2.  **S**itio (Site): Vinculadas a la ubicación física (subredes IP) en Active Directory.
3.  **D**ominio (Domain): Vinculadas al dominio completo.
4.  **OU** (Unidad Organizativa): Vinculadas a contenedores específicos. Las GPOs vinculadas a OUs anidadas se aplican al final, teniendo la mayor precedencia por defecto.

Es posible modificar este comportamiento mediante:
- **Bloqueo de herencia:** Una OU puede impedir recibir políticas de niveles superiores.
- **No invalidar (Enforced):** Una GPO superior fuerza su aplicación sobre las inferiores, ignorando bloqueos.

### Delegación de administración

**Mecanismos de delegación en Servicios de Directorio**

En entornos Microsoft Active Directory (AD), la delegación se estructura principalmente en torno a las **Unidades Organizativas (OU)**. La OU es el contenedor diseñado específicamente para convertirse en una unidad administrativa.

El proceso técnico se realiza habitualmente mediante:

1.  **Asistente para delegación de control (Delegation of Control Wizard):** Herramienta que permite asignar tareas comunes (ej. "restablecer contraseñas de usuario", "crear, eliminar y administrar cuentas de usuario") a un grupo específico sobre una OU concreta.
2.  **Listas de Control de Acceso (ACL):** Modificación manual de los permisos de seguridad en los objetos del directorio para conceder derechos granulares (ej. Write Property sobre un atributo específico).

```text
Estructura de Delegación Jerárquica
│
├── Dominio (Administradores de Dominio - Control Total)
│   │
│   ├── OU_Ventas (Delegación: Grupo_Soporte_Ventas)
│   │   │   └── Permiso: Reset Password & Unlock Account
│   │   │
│   ├── OU_RRHH (Delegación: Grupo_Gestores_RRHH)
│   │   │   └── Permiso: Modificar atributos de dirección y teléfono
│   │   │
│   └── OU_Servidores (Sin delegación - Solo Admins Dominio)
```

### Clasificación por tipo y función

**Clasificación por Categoría de Activo (Modelo ITAM)**

Siguiendo las directrices de seguridad institucional y marcos de gestión de activos, los recursos se agrupan en tres categorías principales que deben ser inventariadas y monitorizadas: **Hardware, Software y Datos Críticos**.

Dentro de la categoría de **Hardware**, la clasificación se subdivide según el uso y la criticidad operativa,,:

| Categoría | Definición | Ejemplos Típicos |
| --- | --- | --- |
| **Infraestructura (Core)** | Componentes físicos que forman el núcleo de la red y soportan los servicios corporativos. Su fallo afecta a múltiples usuarios. | Servidores físicos, cabinas de almacenamiento (Storage), routers, switches, appliances de seguridad. |
| **Dispositivos de Usuario Final (Endpoints)** | Equipos utilizados directamente por el personal para acceder a los sistemas. Son la principal puerta de entrada de amenazas (phishing, malware). | Ordenadores de sobremesa, portátiles, tablets, smartphones, estaciones de trabajo. |
| **Internet de las Cosas (IoT)** | Objetos "inteligentes" conectados a la red que recogen e intercambian datos, a menudo con sistemas operativos embebidos y seguridad limitada. | Sensores, cámaras IP, micrófonos, sistemas de videoconferencia, asistentes de voz, termostatos inteligentes. |
| **Periféricos y Pantallas** | Dispositivos de salida o entrada complementarios. | Monitores, proyectores, impresoras, escáneres. |

### Gestión de activos TI

**Definición y Alcance del Activo TI**

Un activo de TI se define como cualquier componente, dispositivo, software o dato que forma parte de los sistemas de información de la organización y cuya pérdida, compromiso o modificación causaría un impacto negativo en la operativa o seguridad.

El alcance de ITAM abarca diversas categorías críticas que deben ser inventariadas y monitoreadas:

1.  **Hardware:** Incluye tanto la infraestructura del centro de datos (servidores, sistemas de almacenamiento, dispositivos de red) como los dispositivos de usuario final (equipos de escritorio, portátiles, móviles) y dispositivos IoT (sensores, cámaras).
2.  **Software:** Abarca sistemas operativos, aplicaciones, herramientas de desarrollo, licencias de software y suscripciones a servicios en la nube (SaaS).
3.  **Datos:** Información crítica o sensible que reside en los sistemas, la cual debe ser rastreada y protegida a lo largo de su ciclo de vida.

**El Ciclo de Vida del Activo (ITALM)**

La gestión del ciclo de vida de los activos de TI (ITALM - IT Asset Lifecycle Management) es el proceso central de ITAM. Se estructura generalmente en cinco fases secuenciales que permiten optimizar la eficiencia y reducir costes innecesarios:

1.  **Planificación (Planning):** Fase previa a la adquisición donde se identifican las necesidades empresariales y de seguridad, justificando la inversión y definiendo los requisitos del activo.
2.  **Adquisición (Procurement/Acquisition):** Proceso de compra, arrendamiento o construcción del activo. En esta etapa se registran los costes, garantías y condiciones contractuales en el sistema de gestión.
3.  **Despliegue (Deployment):** Instalación, configuración e integración del activo en la infraestructura de TI. Incluye las inspecciones preliminares de seguridad antes de su puesta en producción.
4.  **Operación y Mantenimiento (Operation/Maintenance):** Es la fase más extensa. Implica el uso productivo del activo, requiriendo monitoreo continuo, aplicación de parches, actualizaciones y reparaciones para mantener su seguridad y rendimiento.
5.  **Retirada o Disposición (Retirement/Disposal):** Cuando el activo deja de ser útil o rentable, se procede a su desmantelamiento seguro. Esto incluye la sanitización de datos (borrado seguro) y el reciclaje respetuoso con el medio ambiente, garantizando el cumplimiento normativo.

**Beneficios para la Ciberseguridad y Cumplimiento**

ITAM no es solo una función administrativa; es un componente crítico de la estrategia de ciberseguridad bajo la premisa de que "no se puede proteger lo que no se ve".
- **Mitigación de Riesgos:** Permite identificar activos obsoletos, no autorizados (Shadow IT) o mal configurados que representan vulnerabilidades de seguridad.
- **Respuesta a Incidentes:** Facilita la identificación rápida de los dispositivos afectados durante un ciberataque, acelerando la contención y el análisis forense.
- **Cumplimiento Normativo:** Asegura que la organización cumpla con los acuerdos de licencias de software (evitando multas por sublicenciamiento) y con regulaciones de protección de datos como GDPR o HIPAA, al tener localizados los repositorios de información sensible.

### Gestión centralizada de equipos

**Gestión de Aplicaciones y Escenarios BYOD**

La gestión centralizada moderna debe abordar escenarios donde el dispositivo no es propiedad de la empresa (Bring Your Own Device - BYOD).
- **MAM (Mobile Application Management):**
- Se centra en proteger los **datos corporativos dentro de las aplicaciones**, sin controlar la totalidad del dispositivo personal del usuario.
- Permite aplicar restricciones como "impedir copiar/pegar" desde Outlook corporativo a una app personal, o borrar selectivamente solo los datos empresariales (Enterprise Wipe) dejando intactas las fotos y apps personales.
- **Despliegue de Software:**
- Las herramientas centralizadas permiten la distribución automatizada de aplicaciones ("push") o la publicación en un portal de autoservicio para que el usuario las instale según demanda, gestionando las licencias y versiones de forma centralizada.

### Fundamentos de monitorización

**Objetivos de la monitorización**

La monitorización de red es una función operativa continua y vital que proporciona visibilidad integral sobre el estado de la infraestructura, el rendimiento de las aplicaciones y el comportamiento de los flujos de datos. Una vez que una red está instalada y en funcionamiento, es imperativo establecer un periodo de observación y medida sistemática para garantizar que se obtiene el mayor rendimiento y la máxima disponibilidad posibles.

El objetivo fundamental de la monitorización no es únicamente reaccionar ante las caídas del sistema, sino anticiparse a ellas, transformar una red opaca en un entorno transparente y proporcionar los datos necesarios para la toma de decisiones estratégicas.

**Métricas de red (latencia, jitter, pérdida de paquetes)**

El rendimiento de una red de comunicaciones y su Calidad de Servicio (QoS - Quality of Service) se evalúan de forma objetiva mediante un conjunto de métricas técnicas fundamentales. Estas métricas determinan la capacidad de la infraestructura para soportar el tráfico y tienen un impacto directo y proporcional sobre la Calidad de Experiencia (QoE - Quality of Experience), que es la percepción subjetiva de satisfacción por parte del usuario final.

Las arquitecturas modernas, que integran servicios convergentes (datos, voz y vídeo), exigen un control riguroso de las siguientes métricas, ya que las aplicaciones en tiempo real son extremadamente sensibles a sus variaciones.

### Métricas de red (latencia, jitter, pérdida de paquetes)

**Jitter (Fluctuación del retardo)**

El **jitter** se define como la variabilidad o fluctuación en el tiempo de llegada de los paquetes de un mismo flujo de datos; es decir, la desviación del tiempo de recepción de un paquete respecto a su tiempo esperado. 
- **Comportamiento:** En una red ideal, si un origen envía paquetes cada 10 ms, el destino debería recibirlos exactamente cada 10 ms. Sin embargo, debido a las variaciones en las colas de procesamiento de los enrutadores intermedios, un paquete puede tardar 20 ms y el siguiente 30 ms. Esa diferencia es el jitter.
- **Impacto operativo:** Aunque la latencia media global de una red sea baja, un jitter elevado introduce una inestabilidad severa en la entrega de datos. Esto degrada gravemente las comunicaciones en vivo, provocando cortes en el audio (audio dropouts) o artefactos visuales y saltos en la reproducción de vídeo (choppy media playback).
- **Mitigación:** Para compensar el jitter, los dispositivos receptores implementan "búferes de jitter" (jitter buffers) que almacenan temporalmente los paquetes entrantes para reproducirlos a un ritmo constante, a costa de añadir una ligera latencia general a la comunicación.

### Indicadores de rendimiento (KPIs)

**Evolución del Rendimiento: KQI y MOS (De QoS a QoE)**

La evolución de las redes y los servicios multimedia (como streaming o videoconferencias) ha demostrado que unos KPIs técnicos (QoS) excelentes no siempre garantizan que el usuario perciba un buen servicio. Por ello, las métricas han evolucionado hacia la **Calidad de Experiencia (QoE - Quality of Experience)**.

Para medir la QoE se utilizan indicadores de nivel superior:
- **KQI (Key Quality Indicators):** Indicadores Clave de Calidad. Traducen los KPIs técnicos a métricas de percepción del servicio. Por ejemplo, en navegación web, un KQI sería el "tiempo de primera visualización de la página", independientemente del rendimiento exacto del enlace.
- **MOS (Mean Opinion Score):** Puntuación Media de Opinión. Es la métrica estándar por excelencia para evaluar la QoE de forma subjetiva, especialmente en Voz sobre IP (VoIP) y vídeo. Se mide en una escala del 1 (Malo) al 5 (Excelente). Tradicionalmente se obtenía mediante encuestas de usuarios en entornos controlados, pero hoy en día se estima algorítmicamente a partir de los KPIs de red y factores de decodificación mediante mapeos de QoS a QoE.

**Cuellos de Botella y Líneas Base (Baselines)**

Un concepto esencial en la evaluación de los KPIs es el establecimiento de una **línea base (baseline)** de rendimiento normal. 
- **Funcionamiento:** Durante la puesta en marcha de la red, las herramientas de monitorización analizan el tráfico en condiciones nominales para establecer patrones normales.
- **Detección de anomalías:** Una vez establecida la línea base, cualquier desviación significativa en los KPIs (un pico inusual de tráfico, un aumento brusco en el uso de CPU, etc.) sugiere la aparición de un "cuello de botella", un fallo de configuración o, potencialmente, un ataque informático (ej. DDoS).

### SNMP

**Operaciones y Puertos (UDP)**

SNMP está diseñado para generar una sobrecarga de red mínima. Por ello, utiliza el protocolo de transporte no orientado a conexión **UDP** (User Datagram Protocol). Emplea dos puertos estándar diferenciados según el tipo de comunicación:
- **UDP 161 (Consultas):** Utilizado por el Agente para escuchar las peticiones del NMS.
- **UDP 162 (Notificaciones):** Utilizado por el NMS para escuchar las alertas enviadas autónomamente por los agentes.

Los mensajes básicos (PDU - Protocol Data Units) que rigen la comunicación son:
- **GET:** El gestor solicita el valor de un OID específico al agente.
- **GET-NEXT:** El gestor solicita el siguiente valor secuencial en la MIB (útil para recorrer tablas).
- **GET-BULK:** Introducido en **SNMPv2**, permite solicitar grandes bloques de datos en una sola petición, reduciendo drásticamente el tráfico de polling en la red.
- **SET:** El gestor ordena al agente modificar un valor (se usa para configuración remota, no solo monitorización).
- **TRAP:** A diferencia de los anteriores, es un mensaje **asíncrono** iniciado por el agente. Se envía al gestor (puerto 162) para notificar un evento extraordinario o crítico (ej. caída de una interfaz o temperatura alta) sin esperar a ser interrogado.

### Herramientas de análisis de tráfico

**Sistemas de Monitorización Continua e Infraestructura (NMS)**

Mientras que los sniffers analizan a nivel microscópico (paquete a paquete), los Sistemas de Gestión de Red (NMS) proporcionan una visión macroscópica, monitorizando el estado general, la disponibilidad y las métricas de rendimiento a lo largo del tiempo.
- **Nagios:** Es un estándar de la industria (de código abierto) para la monitorización de infraestructuras de Tecnologías de la Información (equipos, servicios, ancho de banda). Trabaja alertando a los administradores cuando los sistemas fallan y cuando se recuperan, basándose de manera habitual en el protocolo **SNMP**.
- **PRTG Network Monitor (Paessler):** Es una solución integral que permite visualizar el tráfico de la red en tiempo real. Utiliza un enfoque basado en sensores (SNMP, NetFlow, sFlow, WMI, Ping) distribuidos estratégicamente para recolectar estadísticas. Destaca por sus cuadros de mando (dashboards) que facilitan la identificación de patrones y cuellos de botella.
- **Sistemas basados en RRD (Round Robin Database):** Herramientas como **Cacti** u **Observium** recogen datos periódicamente (usualmente vía SNMP) y utilizan bases de datos de tamaño constante (RRD) para generar representaciones gráficas visuales de tendencias (por ejemplo, picos de uso de CPU o tráfico) a lo largo del tiempo.

### Detección de anomalías

**Técnicas y Algoritmos de Detección**

La evolución desde el análisis manual hacia sistemas automatizados ha introducido diferentes enfoques técnicos para la clasificación e identificación de anomalías:

1.  **Detección Estadística:** 
    Utiliza fórmulas matemáticas para determinar si el tráfico actual se desvía de la norma. Se basan en el cálculo de medias, desviaciones estándar, valores mínimos y máximos. Los métodos más avanzados utilizan medias móviles exponenciales (EMA) o análisis basados en la distribución de datos para ser menos sensibles a picos puntuales y reducir los falsos positivos.
2.  **Detección basada en Inteligencia Artificial y Machine Learning (ML):**
    Las redes modernas dependen de la analítica impulsada por IA para procesar grandes volúmenes de datos en tiempo real. Estos sistemas integran algoritmos supervisados y no supervisados (como Random Forest, K-Nearest Neighbors, máquinas de vectores de soporte o redes neuronales profundas) para clasificar patrones de red, identificar tráfico irregular y predecir posibles fallos de forma proactiva.
3.  **Analítica de Comportamiento de Usuarios y Entidades (UEBA):**
    Es un componente esencial en arquitecturas modernas como Zero Trust (ZTA). UEBA mejora la detección de amenazas al monitorizar actividades inusuales no solo a nivel de paquete de red, sino a nivel de la identidad del usuario y del comportamiento del dispositivo (entidad).

**Gestión del Ruido y Falsos Positivos**

Uno de los mayores desafíos en la detección de anomalías es la generación de **falsos positivos** (alertas sobre comportamientos que, aunque inusuales estadísticamente, son legítimos y benignos).
- **Fatiga de Alertas (Alert Fatigue):** Una tasa elevada de falsos positivos obliga a los administradores a realizar costosos análisis manuales, lo que reduce la eficacia operativa del sistema y provoca que alertas críticas puedan ser ignoradas.
- **Mitigación:** Los sistemas modernos de detección (como los integrados en ZTA o en plataformas SIEM/XDR) priorizan las alertas según su urgencia y severidad, aplicando técnicas de reducción de ruido y agrupando eventos relacionados para permitir a los defensores centrarse en las amenazas reales.

### Identificación de cuellos de botella

**Cuellos de Botella a Nivel de Servidor (Hardware)**

Los servidores de red son máquinas altamente consumidoras de recursos de procesamiento. Cuando la demanda de los clientes supera la capacidad del hardware, el servidor completo se ralentiza, afectando al rendimiento general.

Los principales cuellos de botella a nivel de nodo se concentran en tres componentes críticos:
- **Procesador (CPU):** Si un servidor tiene que brindar múltiples servicios distintos o atender a numerosos usuarios simultáneamente, la velocidad de proceso de la CPU puede llegar a su límite, situando allí el cuello de botella. Las medidas correctoras incluyen sustituir el procesador, incorporar más procesadores (SMP) o incrementar el número de servidores para distribuir la carga.
- **Memoria Principal y Paginación:** Los sistemas operativos actuales necesitan grandes cantidades de memoria para ejecutar aplicaciones. Cuando un servidor está escaso de memoria RAM, el sistema operativo recurre masivamente al disco duro (memoria virtual), volcando los datos residentes que prevé no utilizar de inmediato. Este proceso se denomina **paginación**. Si la escasez es crítica, el sistema entra en un estado de **hiperpaginación** (thrashing), donde el tiempo de acceso se dispara (el acceso a memoria se mide en nanosegundos, mientras que a disco es en milisegundos), desplomando el rendimiento. La solución directa es incorporar más memoria RAM.
- **Entrada/Salida (I/O) de Discos:** Un elevado número de usuarios realizando operaciones de lectura/escritura, la propia paginación del sistema o el disparo de aplicaciones remotas generan saturación en los discos. Aunque la CPU sea muy rápida, si hay demasiadas operaciones de E/S, la CPU entrará en estado de espera. Para corregirlo, se recomienda mejorar los controladores (Fibre Channel, SCSI), incrementar el número de discos (técnicas RAID) o repartir los accesos entre varios volúmenes. En redes muy exigentes, se recomienda segregar el tráfico implementando arquitecturas SAN (Storage Area Network) para evitar que la transferencia masiva de datos sature la red local.

### Análisis forense de red

**El Proceso de Respuesta a Incidentes**

El análisis forense no es una actividad aislada, sino que se enmarca dentro de un ciclo integral de **Respuesta a Incidentes** (Incident Response). La metodología estándar para abordar un incidente de seguridad en la red consta de las siguientes fases,,:

1.  **Preparación (Preparation):** Planificación previa de la estrategia de respuesta mediante análisis de riesgos e integración en la política de seguridad.
2.  **Notificación (Notification):** Alerta inicial tras la detección de un evento anómalo.
3.  **Respuesta (Response):** Actuación inicial del equipo de seguridad.
4.  **Contramedidas y Contención (Countermeasures):** Acciones como el aislamiento de sistemas, subredes o sitios. A menudo, el aislamiento físico o virtual es preferible a la interrupción de la alimentación eléctrica para no destruir la evidencia en la memoria volátil.
5.  **Recuperación (Recovery):** Restauración segura de los servicios (asegurando no restaurar desde copias de seguridad infectadas) y monitorización continua.
6.  **Seguimiento (Follow-Up):** Evaluación del impacto, documentación y lecciones aprendidas para mejorar la prevención futura.

**Fases de la Investigación Forense**

Dentro de la respuesta técnica al incidente, la investigación forense sobre la red debe seguir un protocolo estricto para garantizar que la información obtenida sea válida (incluso con fines legales). Este proceso se divide en tres acciones fundamentales:
- **Adquirir (Acquire):** Capturar la evidencia de red (trazas de tráfico, logs de Syslog o registros de NetFlow). Es crítico **establecer y mantener la cadena de custodia** (chain of custody) y verificar la integridad de la evidencia recopilada.
- **Analizar (Analyse):** Examinar los datos capturados de forma documentada, repetible y explicable, manteniendo la independencia del proceso.
- **Atestiguar e Informar (Attest):** Reportar los hallazgos basándose de forma estricta y exclusiva en la evidencia recolectada.

**Retención de Datos y Análisis Offline (NetFlow y PCAP)**

Dado que es inviable almacenar el 100% de la carga útil (payload) de todos los paquetes de una red corporativa durante largos periodos (formato `.pcap`), los administradores confían en el almacenamiento a largo plazo de datos estadísticos y metadatos, principalmente mediante tecnologías como **NetFlow**.

El almacenamiento de estos datos de flujo permite realizar un análisis diferido (off-line analysis) de vital importancia forense, posibilitando:
- **Observar tendencias** e identificar eventos pasados de forma retrospectiva.
- **Revisar el desarrollo de incidentes** (ej. cómo se propagó un malware lateralmente).
- **Trazabilidad inversa (Reverse-tracing):** Rastrear la secuencia de ataque hacia atrás hasta descubrir el vector de entrada inicial del atacante o el "paciente cero".
- **Re-ejecución del análisis:** Permite aplicar nuevas firmas o indicadores de compromiso (IoC) sobre el tráfico almacenado del pasado para comprobar si la red fue vulnerada antes de que la amenaza fuera de dominio público.

### Control de tráfico

**Priorización de tráfico**

La priorización de tráfico es el mecanismo fundamental dentro de las arquitecturas de Calidad de Servicio (QoS) que permite a los dispositivos de red (enrutadores y conmutadores) tratar los distintos flujos de datos de manera diferenciada. Su objetivo es asegurar que las aplicaciones críticas para el negocio o altamente sensibles al retardo (como la voz sobre IP o la videoconferencia) reciban los recursos necesarios, incluso en situaciones de congestión de red.

Dado que la capacidad de transmisión no es infinita y los enlaces pueden sufrir sobresuscripción o cuellos de botella por diferencias de velocidad (ej. pasar de un enlace de 40G a uno de 10G), la red debe disponer de estrategias para decidir qué paquetes se envían primero y cuáles pueden retrasarse o descartarse.

### Calidad de Servicio (QoS)

**Relación con las Métricas de Red (QoS vs QoE)**

La QoS se fundamenta en la medición, control y garantía objetiva de parámetros técnicos fundamentales:
- **Latencia (Delay):** El tiempo total de tránsito de un paquete. Es un factor restrictivo para aplicaciones de tiempo real.
- **Jitter:** La variabilidad en el tiempo de llegada de los paquetes. Un jitter elevado provoca una experiencia deficiente en tráfico de voz y vídeo.
- **Pérdida de Paquetes (Packet Loss):** La proporción de datos descartados, habitualmente por saturación de los búferes de red.
- **Rendimiento (Throughput):** La tasa de transferencia de datos efectiva lograda.

Es imperativo para el administrador de sistemas distinguir técnicamente entre **QoS** y **QoE**. Mientras que la QoS es una métrica puramente técnica y objetiva (medible mediante herramientas de red), la **QoE (Calidad de Experiencia)** es una medida subjetiva que refleja la percepción y la satisfacción general del usuario final con el servicio entregado. Una red puede presentar métricas de QoS excelentes pero ofrecer una mala QoE si las expectativas del usuario no se cumplen por factores de la aplicación o del entorno.

**Fuentes:** [RFC 2131: DHCP](https://www.rfc-editor.org/info/rfc2131); [RFC 3411: SNMP](https://www.rfc-editor.org/info/rfc3411); [RFC 5424: syslog](https://www.rfc-editor.org/info/rfc5424); [Microsoft AD DS](https://learn.microsoft.com/windows-server/identity/ad-ds/); [IEEE 802](https://www.ieee802.org/); [Wireshark: documentación](https://www.wireshark.org/docs/). Casos y redes de ejemplo propios.
