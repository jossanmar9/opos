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

**Fuentes:** [RFC 2131: DHCP](https://www.rfc-editor.org/info/rfc2131); [RFC 3411: SNMP](https://www.rfc-editor.org/info/rfc3411); [RFC 5424: syslog](https://www.rfc-editor.org/info/rfc5424); [Microsoft AD DS](https://learn.microsoft.com/windows-server/identity/ad-ds/); [IEEE 802](https://www.ieee802.org/); [Wireshark: documentación](https://www.wireshark.org/docs/). Casos y redes de ejemplo propios.
