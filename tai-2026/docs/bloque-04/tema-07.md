# Tema 7. Los modelos OSI y TCP/IP. Protocolos TCP/IP

**Programa:** el modelo TCP/IP y modelo OSI de ISO; protocolos TCP/IP.

## 1. Arquitectura de comunicaciones por capas

Las aplicaciones no necesitan conocer cómo se transmite cada bit por fibra ni los equipos intermedios necesitan interpretar toda la aplicación. La división en capas permite delegar funciones, delimitar responsabilidades y favorecer la interoperabilidad. Una entidad de una capa ofrece servicios a la superior y usa servicios de la inferior. El protocolo define las reglas entre entidades pares; la interfaz define cómo se accede al servicio local. Por ejemplo, TCP ofrece un flujo de bytes a una aplicación mediante una interfaz de sockets, mientras TCP en ambos extremos intercambia segmentos conforme al protocolo TCP. Una API no es un protocolo de red necesariamente.

El encapsulado añade información de control para transportar los datos: una solicitud HTTP se convierte en datos de transporte, se añade cabecera TCP, se incorpora cabecera IP y finalmente cabecera/tráiler del enlace. En destino ocurre desencapsulado; los routers intermedios retiran la envoltura del enlace y construyen otra para el siguiente salto, pero no finalizan la conexión TCP habitual. El MTU (Maximum Transmission Unit) limita el tamaño de la unidad superior que puede transportar el enlace sin fragmentar; en Ethernet habitual el MTU IP es 1500 bytes. No confundir MTU con tamaño total de trama ni MSS (máximo de datos TCP por segmento).

## 2. Modelo de referencia OSI

La norma ISO/IEC 7498-1 presenta siete capas. Es un modelo conceptual, no una exigencia de que cada implementación posea siete módulos independientes.

| Capa | Función y ejemplos |
|---|---|
| 7. Aplicación | Servicios que solicitan aplicaciones: HTTP, SMTP, DNS |
| 6. Presentación | Sintaxis, representación, codificación, compresión, cifrado según arquitectura |
| 5. Sesión | Diálogo, control y sincronización de sesiones |
| 4. Transporte | Comunicación extremo a extremo, multiplexación y, según protocolo, fiabilidad |
| 3. Red | Direccionamiento lógico, encaminamiento y reenvío: IP |
| 2. Enlace | Tramas, direccionamiento de enlace, acceso al medio y detección de errores |
| 1. Física | Señales, medios, conectores, temporización, bits |

La capa física define características eléctricas, radioeléctricas u ópticas, modulación y codificación. La capa de enlace delimita tramas y permite entregar información dentro de un dominio de enlace. Ethernet utiliza direcciones MAC y FCS; el FCS detecta errores, no garantiza autenticidad. La subcapa MAC controla acceso/direccionamiento; LLC forma parte del modelo IEEE 802 aunque Ethernet II usa EtherType para indicar protocolo superior. La capa de red toma decisiones para alcanzar otras redes. La capa de transporte permite distinguir conversaciones mediante puertos; no todo transporte proporciona entrega fiable. En las capas superiores se realizan funciones de diálogo, formatos de datos y servicios semánticos, con fronteras que dependen de la arquitectura.

PDU (Protocol Data Unit) designa unidad intercambiada por entidades de una capa. SDU es información que llega de capa superior. En vocabulario habitual: bits en física, trama en enlace, paquete o datagrama en red, segmento TCP o datagrama UDP en transporte, datos en aplicación. No llamar segmento TCP a todo paquete IP. Cuando se incorpora una etiqueta VLAN sigue siendo información de enlace; una dirección IP sigue siendo de red aunque se configure en una interfaz virtual.

## 3. Modelo TCP/IP y correspondencia

El modelo de Internet se suele explicar mediante cuatro capas: enlace o acceso a red, Internet, transporte y aplicación. Algunas exposiciones docentes lo representan en cinco separando física y enlace. Ambas convenciones se resuelven identificando funciones, no cambiando el protocolo.

| TCP/IP | Correspondencia OSI aproximada |
|---|---|
| Aplicación | 5, 6 y 7 |
| Transporte | 4 |
| Internet | 3 |
| Enlace/acceso a red | 1 y 2 |

IP presta un servicio de datagramas sin conexión y de mejor esfuerzo. No promete entrega, orden, ausencia de duplicados ni ancho de banda. TCP aporta un flujo ordenado y fiable mientras resulte viable, con reconocimiento y control de flujo/congestión. UDP aporta datagramas con multiplexación y comprobación, sin retransmisión automática ni orden. ICMP transporta mensajes de control/error de IP, no usa puertos TCP ni UDP. ARP resuelve IPv4 a dirección de enlace en redes como Ethernet; se sitúa en la frontera enlace/Internet. IPv6 emplea Neighbor Discovery basado en ICMPv6.

Ejemplo extremo a extremo: el equipo 192.0.2.10 consulta un servidor DNS, obtiene 198.51.100.20, construye una conexión hacia el puerto 443 y ubica la puerta de enlace mediante ARP. La trama local lleva MAC del router, no la MAC del servidor remoto. IP mantiene las direcciones extremo a extremo salvo traducciones o túneles; el TTL se reduce en cada salto. El router elige el siguiente salto según su tabla y utiliza otro enlace; la aplicación remota recibe el flujo. Una captura en otro enlace verá otras MAC. DNS, ARP, TCP e IP realizan tareas distintas aunque todas intervengan en abrir una web.

## 4. IPv4: estructura y direccionamiento

IPv4 utiliza direcciones de 32 bits, escritas como cuatro octetos decimales. La cabecera mínima ocupa 20 bytes (IHL mínimo 5 palabras de 32 bits); contiene versión, longitud de cabecera, DSCP/ECN, longitud total, identificación, indicadores y desplazamiento de fragmento, TTL, protocolo, suma de comprobación de cabecera y direcciones origen/destino. TTL limita saltos y evita circulación indefinida. El campo Protocol discrimina, por ejemplo, ICMP 1, TCP 6 y UDP 17; esos números no son puertos. DSCP permite clasificación de tráfico y ECN señalización explícita de congestión cuando procede.

Una dirección se divide mediante prefijo CIDR. /24 indica 24 bits de red y 8 de host; máscara 255.255.255.0. La dirección de red se obtiene mediante AND entre IP y máscara; broadcast de subred mediante OR con la máscara inversa. En una subred convencional con broadcast, quedan 2^(32-prefijo)-2 direcciones de host. /31 para enlaces punto a punto y /32 para una única dirección tienen reglas específicas, no aplicar ciegamente la resta. El prefijo determina pertenencia, no la clase histórica. Clases A, B y C usaban respectivamente prefijos /8, /16 y /24 por defecto; CIDR reemplaza ese reparto rígido.

| Prefijo | Máscara | Direcciones totales |
|---|---|---|
| /16 | 255.255.0.0 | 65536 |
| /24 | 255.255.255.0 | 256 |
| /25 | 255.255.255.128 | 128 |
| /26 | 255.255.255.192 | 64 |
| /27 | 255.255.255.224 | 32 |
| /28 | 255.255.255.240 | 16 |
| /29 | 255.255.255.248 | 8 |
| /30 | 255.255.255.252 | 4 |
| /31 | 255.255.255.254 | 2 |

Las redes privadas RFC 1918 son 10.0.0.0/8, 172.16.0.0/12 (172.16–172.31) y 192.168.0.0/16. No deben anunciarse globalmente como direcciones públicas. 127.0.0.0/8 se destina a loopback, 169.254.0.0/16 a enlace local, 224.0.0.0/4 a multicast. 100.64.0.0/10 es espacio compartido para operadores, distinto de RFC 1918. 0.0.0.0 tiene significados especializados según contexto, incluida dirección no especificada; 0.0.0.0/0 es ruta por defecto. 255.255.255.255 broadcast limitado. Los ejemplos de documentación usan 192.0.2.0/24, 198.51.100.0/24 y 203.0.113.0/24; no son redes públicas asignables a una administración real.

Fragmentación IPv4: si datagrama excede MTU de salida y no está activado DF (Don't Fragment), puede fragmentarse; cada fragmento lleva cabecera y el desplazamiento se expresa en unidades de 8 bytes. El receptor final reensambla. Si DF activo, el router descarta y puede devolver ICMP indicando MTU necesaria. Path MTU Discovery evita fragmentación y los filtros deben permitir mensajes ICMP pertinentes. Para Ethernet MTU 1500 y cabeceras IPv4/TCP mínimas de 20 cada una, MSS típico 1460; IPv6 con cabecera base 40 y TCP 20, 1440. Opciones/túneles reducen espacio disponible.

## 5. Ejercicios resueltos de subredes

**Ejemplo A.** 192.0.2.118/27. El tamaño de bloque en el último octeto es 256-224=32. Los intervalos son 0–31, 32–63, 64–95, 96–127, etc. 118 pertenece a 96–127. Red 192.0.2.96, broadcast 192.0.2.127, hosts 97–126. La puerta de enlace puede ser cualquiera de los hosts disponibles; no necesariamente .97. La dirección .129 está fuera y se encamina mediante router (salvo ruta específica distinta).

**Ejemplo B.** 172.20.73.20/20. Máscara 255.255.240.0. Salto en tercer octeto: 16. 73 pertenece a 64–79. Red 172.20.64.0, broadcast 172.20.79.255, hosts 172.20.64.1–172.20.79.254. 12 bits de host, 4094 útiles convencionales.

**Ejemplo C.** Dividir 10.0.10.0/24 en cuatro subredes iguales. Pedir prestados dos bits, /26, 64 direcciones cada una. Redes .0, .64, .128, .192; broadcasts .63, .127, .191, .255. Cada una admite 62 hosts convencionales.

**Ejemplo D.** VLSM para 100, 50, 20 y 10 hosts en 10.0.20.0/24. Ordenar de mayor a menor, asignar bloques potencia de dos incluyendo direcciones reservadas: 128 (/25), 64 (/26), 32 (/27), 16 (/28).

| Necesidad | Red | Hosts | Broadcast |
|---|---|---|---|
| 100 | 10.0.20.0/25 | .1–.126 | .127 |
| 50 | 10.0.20.128/26 | .129–.190 | .191 |
| 20 | 10.0.20.192/27 | .193–.222 | .223 |
| 10 | 10.0.20.224/28 | .225–.238 | .239 |
| Reserva | 10.0.20.240/28 | .241–.254 | .255 |

**Ejemplo E.** Agregar 192.0.2.0/26, .64/26, .128/26 y .192/26: cubren exactamente 192.0.2.0/24. Se pueden anunciar agregadas si la política y topología lo permiten. No agregar redes no contiguas tomando solo dirección mínima y máxima: puede introducir rutas a espacios no controlados. La regla de prefijo más largo hace prevalecer una ruta /26 sobre /24 si ambas coinciden.

## 6. IPv6 y transición

IPv6 utiliza 128 bits, grupos hexadecimales de 16 bits separados por dos puntos. Se pueden suprimir ceros iniciales por grupo y comprimir una sola secuencia de grupos completamente nulos mediante ::. 2001:0db8:0000:0000:0000:00ab:0000:0001 se simplifica a 2001:db8::ab:0:1. Una segunda aparición de :: sería ambigua. IPv6 no usa broadcast; emplea unicast, multicast y anycast (misma dirección en múltiples nodos, encaminamiento hacia uno conforme a la topología). :: es no especificada y ::1 loopback; fe80::/10 enlace local; fc00::/7 direcciones locales únicas (habitualmente fd00::/8 para asignación local); ff00::/8 multicast. 2001:db8::/32 se reserva para documentación. Global unicast se asigna conforme a políticas de registros; buena parte pertenece a 2000::/3.

La cabecera base IPv6 tiene 40 bytes, versión, Traffic Class, Flow Label, longitud de carga, Next Header, Hop Limit y direcciones. No tiene checksum de cabecera ni fragmentación por routers intermedios; el origen puede emplear cabecera de extensión Fragment. MTU mínimo requerido de enlace IPv6 de 1280 bytes, con mecanismos inferiores cuando sea necesario. Las extensiones permiten funciones adicionales (Routing, Fragment, Destination Options, etc.) y se encadenan mediante Next Header. No confundir extensión con protocolo de aplicación.

SLAAC permite configurar una dirección a partir de prefijos anunciados por Router Advertisement (RA). El sistema puede utilizar identificadores estables o temporales por privacidad; EUI-64 es mecanismo histórico, no obligatorio universal. DAD comprueba duplicados. Router Solicitation solicita anuncios; Neighbor Solicitation y Neighbor Advertisement resuelven vecinos y comprueban alcance; ICMPv6 es esencial. DHCPv6 puede suministrar direcciones u opciones según configuración; la puerta de enlace se descubre mediante RA, no por una opción equivalente a DHCPv4 predeterminada. El DNS usa registros AAAA para IPv6. /64 es habitual para subredes SLAAC, no todos los enlaces deben tener /64 (punto a punto /127). Un /48 contiene 65536 prefijos /64.

La convivencia se realiza por dual stack, túneles o traducción (NAT64/DNS64, por ejemplo), según diseño. Doble pila implica mantener seguridad y monitorización de ambos protocolos. Desactivar IPv6 sin evaluar dependencias no es una política general de seguridad. NAT no es requisito técnico general de IPv6; un firewall controla acceso independientemente de existencia de traducción.

## 7. ARP, ICMP y encaminamiento

ARP pregunta por dirección de enlace asociada a una IPv4 dentro del enlace. Solicitud normalmente broadcast, respuesta usualmente unicast; se mantiene caché con caducidad. Si el destino está fuera de subred, se resuelve la MAC de siguiente salto. Un registro ARP no prueba identidad criptográfica. Equipos administrados pueden protegerse con inspección dinámica ARP, controles de acceso y enlaces de confianza correctamente configurados. Gratuitous ARP permite anuncios y detección de conflictos según contexto. Proxy ARP hace que un router responda por otra dirección bajo configuración específica.

ICMPv4 informa, por ejemplo, Echo Request/Reply, Destination Unreachable y Time Exceeded. Ping evalúa conectividad y RTT de sus mensajes, no disponibilidad de una aplicación; ausencia de respuesta puede ser política de filtrado. Traceroute usa TTL/Hop Limit crecientes e interpreta respuestas ICMP; implementaciones pueden enviar UDP, ICMP o TCP. Saltos sin respuesta no implican fallo si tráfico posterior llega. ICMPv6 añade funciones imprescindibles como NDP; no bloquear todos sus tipos por defecto.

Cada router consulta destino, selecciona prefijo coincidente más largo, resuelve siguiente salto y reenvía. Rutas conectadas, estáticas, por defecto y aprendidas dinámicamente. Si coinciden rutas de igual prefijo intervienen preferencia administrativa, métrica y políticas según implementación. El plano de control aprende/construye rutas (RIB); el plano de datos utiliza tablas de reenvío (FIB). Rutas asimétricas pueden ser válidas, pero afectar firewalls con estado.

RIP es vector distancia, métrica número de saltos, máximo 15 alcanzables (16 infinito). RIPv2 soporta CIDR, utiliza UDP 520. OSPF es estado de enlace: mantiene información topológica y calcula rutas SPF (Dijkstra); usa áreas y coste, área 0 backbone; protocolo IP 89, no TCP/UDP. IS-IS es otro protocolo de estado de enlace. BGP intercambia prefijos y atributos entre sistemas autónomos, TCP 179, protocolo vector de caminos y de políticas; AS_PATH ayuda a prevenir bucles. No elige necesariamente menor distancia física. IGP opera habitualmente dentro de AS y EGP como BGP entre AS (iBGP también dentro de AS). ECMP permite repartir flujos por rutas de coste equivalente según implementación.

## 8. TCP: establecimiento, fiabilidad y control

El TCP especificado actualmente en RFC 9293 ofrece comunicación fiable y orientada a conexión. Identifica conversaciones por pares de direcciones y puertos; número de secuencia cuenta bytes. Cabecera mínima 20 bytes: puertos, secuencia, acuse, longitud de cabecera, indicadores, ventana, checksum, puntero urgente y opciones. Los indicadores SYN y FIN consumen un número de secuencia; ACK confirma siguiente byte esperado, no el último. PSH solicita tratamiento de entrega, RST aborta, URG señala datos urgentes según semántica. El checksum combina pseudo-cabecera IP, cabecera TCP y datos; detecta errores accidentales, no manipulación criptográfica.

Establecimiento de tres pasos: cliente SYN seq=100, servidor SYN+ACK seq=500 ack=101, cliente ACK seq=101 ack=501. Si cliente envía 200 bytes desde secuencia 101, receptor confirma ACK=301 cuando dispone de todos ellos consecutivamente. Un segmento puede perderse, llegar duplicado o fuera de orden; el receptor reordena y la retransmisión recupera pérdidas. Segmentos no coinciden necesariamente con mensajes de aplicación. SACK ayuda a informar bloques recibidos. RTO se adapta a tiempos medidos y retransmisiones; no es una constante universal.

Control de flujo: ventana anunciada del receptor (rwnd) evita desbordar su capacidad. Control de congestión: ventana del emisor (cwnd) se adapta a red y señales de pérdida/ECN; algoritmos como Reno, CUBIC y otros varían. La cantidad de datos pendientes queda limitada por ventanas y otros factores. Ventana de 64 KiB y RTT de 40 ms limita tasa aproximada a 64*1024*8/0,04 = 13,1 Mbit/s si no se escala. Window Scale permite ventanas superiores cuando negociada. Producto ancho de banda-retardo para 1 Gbit/s con RTT 20 ms es 20 Mbit (2,5 MB) de datos en vuelo para llenar enlace ideal.

Cierre normalmente cada dirección con FIN y correspondiente ACK; medio cierre permite seguir recibiendo después de cerrar envío. TIME_WAIT permite manejar segmentos retrasados y retransmitir último ACK según estado. RST interrumpe conexión. Un puerto LISTEN aguarda peticiones; ESTABLISHED identifica conexión existente; no confundir socket de escucha con sesiones aceptadas. El protocolo no cifra ni autentica servidor por sí mismo: se añade TLS u otro mecanismo.

## 9. UDP y servicios de aplicación

UDP tiene cabecera de 8 bytes: origen, destino, longitud y checksum. Mantiene límites de datagrama; no establece sesión ni garantiza entrega, orden, retransmisión ni control de congestión automáticamente. Una aplicación sobre UDP puede implementar estas funciones, como QUIC. En IPv4 el checksum UDP puede omitirse conforme a protocolo; en IPv6 es generalmente obligatorio, con excepciones especializadas. UDP no es siempre más rápido en experiencia real: depende de pérdidas, diseño y carga.

Puertos son números de 16 bits. IANA distingue sistema 0–1023, registrados 1024–49151 y dinámicos/privados 49152–65535. Los sistemas pueden utilizar otros rangos efímeros. El mismo número TCP y UDP identifica espacios distintos. Un servicio puede utilizar puerto alternativo, no diagnosticar solo por el número.

| Servicio | Transporte y puerto usual |
|---|---|
| SSH | TCP 22 |
| DNS | UDP/TCP 53 |
| DHCPv4 | UDP 67 servidor, 68 cliente |
| DHCPv6 | UDP 547 servidor, 546 cliente |
| HTTP | TCP 80 |
| HTTPS | TCP 443; QUIC/HTTP3 UDP 443 |
| NTP | UDP 123 |
| SNMP | UDP 161 consultas, 162 notificaciones |
| SMTP | TCP 25; submission TCP 587/465 |
| IMAP | TCP 143/993 |
| POP3 | TCP 110/995 |
| LDAP | TCP 389/636 con TLS implícito |
| SMB | TCP 445 |
| RDP | TCP/UDP 3389 |
| BGP | TCP 179 |

DNS usa UDP frecuente para consultas pero también TCP, por ejemplo respuestas truncadas y transferencias de zona. DHCPv4 DORA: Discover, Offer, Request, Acknowledge. Un relay permite cruzar subredes sin reenviar indiscriminadamente broadcast. T1/T2 definen fases de renovación/rebinding según concesión; opción 3 router, 6 DNS, 51 tiempo de concesión. Una reserva vincula asignación con identidad del cliente según servidor; no sustituye autenticación. NTP sincroniza relojes con jerarquía de estratos y estimación de retardo; el estrato no equivale por sí solo a exactitud. Tiempo correcto importa para certificados, logs y Kerberos.

## 10. Diagnóstico por capas y práctica

Un administrador recibe aviso de que solo un usuario no puede acceder al expediente. Primero alcance: ¿sin enlace, sin IP, sin DNS, solo servicio? Un equipo con 169.254.x.x puede haber fallado DHCPv4. Si direccionamiento es adecuado, comprobar ARP/vecinos, ruta local y por defecto, conectividad a puerta de enlace y ruta a destino. Resolver nombre y comparar con destino esperado. Probar puerto y TLS, luego autenticación/aplicación. No deshabilitar temporalmente todos los controles de seguridad para comprobar conectividad. En Linux pueden usarse órdenes de lectura:

```bash
ip -br addr
ip route
ip -6 route
ip neigh
ss -tuna
dig A ejemplo.invalid
dig AAAA ejemplo.invalid
```

En Windows: ipconfig /all, Get-NetIPConfiguration, Get-NetRoute, Get-NetNeighbor, Resolve-DnsName y Test-NetConnection. Los dominios .invalid son ejemplos no resolubles intencionadamente; sustituir por servicio autorizado en práctica. Si el puerto conecta pero certificado no corresponde al nombre, el problema ya no es de capa física. Si DNS resuelve mal solo en una VLAN, comparar servidores/servidor de DHCP, registros y caché. Si la ruta por defecto falla, no atribuir a DNS sin evidencia. Usar capturas autorizadas limitadas, evitando datos personales y credenciales.

**Autoevaluación razonada:** /28 ofrece 14 hosts convencionales; una ruta /24 prevalece sobre /16 si ambas aplican; ARP no cruza routers de forma ordinaria; ICMP no tiene puerto; TCP no conoce límites de mensajes; IPv6 no utiliza broadcast; UDP no implica ausencia de seguridad, la aplicación puede cifrar; una MAC no identifica de manera global una aplicación; NAT cambia direcciones/puertos según modalidad, no reemplaza firewall.

**Fuentes:** [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), [RFC 791](https://www.rfc-editor.org/rfc/rfc791), [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632), [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768](https://www.rfc-editor.org/rfc/rfc768), [IANA: puertos](https://www.iana.org/assignments/service-names-port-numbers/), [IANA: registros de direcciones](https://www.iana.org/numbers). Explicaciones y ejercicios originales.
