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

## Análisis de paquetes y resolución de problemas TCP/IP

### Encapsulación: tamaños y unidades de datos

La comunicación TCP/IP se puede visualizar siguiendo un mensaje desde una aplicación hasta el medio físico. Una aplicación entrega datos al transporte. Si usa TCP, se añade una cabecera de segmento con puertos, números de secuencia, confirmaciones, indicadores y otros campos. IP incorpora direcciones de origen y destino, longitud y datos de control. En Ethernet, una trama transporta el paquete IP entre dispositivos del enlace local. Cuando el paquete cruza un router, la trama del enlace entrante no se copia sin cambios al enlace saliente: se construye una nueva trama con las direcciones correspondientes al siguiente salto.

Con una MTU Ethernet de 1.500 bytes, cabeceras IPv4 y TCP mínimas de 20 bytes cada una, quedan 1.460 bytes de carga TCP dentro del paquete IP. Este valor no incluye las cabeceras y tránsito de la aplicación. Opciones TCP o IP, encapsulaciones y protocolos de seguridad pueden cambiar el espacio disponible. La MTU se refiere al tamaño máximo del paquete que puede transportar el enlace en las condiciones consideradas; MSS es una característica de TCP que limita el tamaño de datos en un segmento. No son dos nombres del mismo valor.

En IPv4 existen mecanismos de fragmentación sujetos a sus reglas y a los indicadores de cabecera. En IPv6 los routers no fragmentan paquetes en tránsito; la fragmentación, cuando se utiliza, la realiza el origen mediante la cabecera de fragmentación. El descubrimiento de la MTU del camino evita enviar paquetes que no pueden alcanzar el destino de forma adecuada. Bloquear indiscriminadamente mensajes ICMP puede interferir con mecanismos necesarios de diagnóstico y notificación de errores. Una aplicación que establece conexión pero se bloquea cuando transmite mensajes grandes puede presentar un problema de MTU, aunque también existan otras causas.

### Ejercicio de encaminamiento por prefijo más largo

Un router ficticio tiene las siguientes rutas:

| Prefijo de destino | Siguiente salto |
|---|---|
| 0.0.0.0/0 | R1 |
| 10.0.0.0/8 | R2 |
| 10.40.0.0/16 | R3 |
| 10.40.20.0/24 | R4 |
| 10.40.20.96/27 | R5 |

Para enviar un paquete destinado a 10.40.20.110, coinciden todos los prefijos de la tabla. El /27 cubre las direcciones de 10.40.20.96 a 10.40.20.127, por lo tanto se elige R5 como coincidencia más específica. Una dirección 10.40.20.200 coincide con la ruta /24, pero no con el /27, así que se elige R4. La dirección 10.40.33.20 coincide con /16 y /8, y su siguiente salto será R3. Una ruta por defecto es una alternativa cuando no existe una ruta más específica.

La comparación de prefijos se realiza antes de elegir entre rutas igualmente específicas mediante los criterios del sistema de encaminamiento. La ruta con menor número de saltos no tiene por qué prevalecer frente a una ruta más específica. Una red directamente conectada, una ruta estática y una ruta aprendida por un protocolo dinámico tienen diferentes orígenes, pero la selección observa las reglas de prefijo y preferencias correspondientes.

### TCP: secuencias, confirmaciones y ventanas

En TCP, los números de secuencia se refieren a posiciones en el flujo de bytes. Supón que un segmento lleva 300 bytes y comienza con número de secuencia 1.000; los bytes ocupan posiciones 1.000 a 1.299. Una confirmación acumulativa con ACK 1.300 indica que el receptor espera el byte 1.300 como siguiente posición consecutiva. Si llega un segmento posterior antes que uno anterior, el receptor puede conservarlo y mantener una confirmación acumulativa que señale el hueco; los mecanismos de confirmación selectiva permiten informar de bloques recibidos cuando se han negociado.

La ventana anunciada por el receptor se relaciona con el control de flujo, que evita enviar más datos de los que este puede admitir. La ventana de congestión es una estimación del emisor para limitar datos en vuelo de acuerdo con las condiciones del camino. La ventana efectiva depende de ambos límites y del estado de la conexión. Un receptor con poca capacidad temporal y una red congestionada son problemas distintos, aunque ambos reduzcan el rendimiento.

La retransmisión se produce cuando el emisor determina que ciertos datos requieren reenvío. La pérdida de segmentos, reordenamiento y retardo variable pueden influir en los mecanismos de detección. TCP proporciona un flujo fiable de bytes, no preserva necesariamente las fronteras entre llamadas de escritura de la aplicación. Una aplicación que envía dos mensajes mediante dos llamadas no puede suponer que el receptor hará exactamente dos lecturas del mismo tamaño. Debe emplear su propio mecanismo de delimitación, como longitud explícita o un formato definido.

UDP mantiene la naturaleza de datagrama y no incluye en el protocolo mecanismos equivalentes de conexión, confirmación y reordenamiento fiable. Una aplicación puede construir sus propias garantías sobre UDP. QUIC es un ejemplo de protocolo que utiliza UDP como transporte subyacente y aporta sus propias funciones de conexión, fiabilidad y seguridad. Por ello, afirmar que «todo tráfico sobre UDP es intrínsecamente no fiable a nivel de aplicación» es incorrecto.

### Diagnóstico con un flujo de ejemplo

Un usuario indica que no puede acceder a una aplicación HTTPS. Desde su equipo se comprueba la dirección IP y la ruta prevista. DNS devuelve una dirección del servidor. Una prueba al puerto TCP 443 falla. Esto permite descartar, de momento, un problema simple de resolución de nombres, pero no demuestra que todos los registros DNS sean correctos ni que el destino responda a otros protocolos.

Si se observa una solicitud SYN sin respuesta, existen varias posibles explicaciones: filtrado en la ruta, host no disponible, encaminamiento asimétrico o ausencia de respuesta por otra causa. Si se recibe RST, puede indicar que no hay un proceso escuchando o que un dispositivo rechaza activamente la conexión. Si el establecimiento TCP termina correctamente y después se produce un error de TLS, conviene investigar certificados, versiones, nombre del servidor y negociación, más que la conectividad IP básica.

| Evidencia | Capa o cuestión principal |
|---|---|
| No existe enlace físico | Medio, interfaz y enlace |
| No hay configuración IP válida | Configuración local, DHCP |
| No hay ruta hacia el destino | Encaminamiento IP |
| Se resuelve el nombre pero el puerto no responde | Transporte, filtrado o servicio |
| TCP conecta y TLS falla | Seguridad de la sesión |
| TLS conecta y HTTP devuelve 403 | Autorización en el servicio o intermediario |

Las pruebas deben realizarse exclusivamente en sistemas propios o autorizados, con herramientas y permisos adecuados. La captura de tráfico puede contener información personal o confidencial; almacenar únicamente las evidencias necesarias y protegerlas conforme a los procedimientos aplicables.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Modelos de referencia: OSI y TCP/IP

**Modelo de referencia OSI (Open Systems Interconnection)**

El modelo OSI, definido por la ISO (Organización Internacional de Normalización), divide la comunicación en **siete capas** verticales. Cada capa ofrece servicios a la superior y utiliza los de la inferior, comunicándose con su capa homóloga en el sistema remoto mediante un **protocolo**.

A continuación se detallan las capas, desde la más cercana al medio físico hasta la más cercana al usuario:

- Nivel: **7**; Nombre: **Aplicación**; Unidad de Datos (PDU): Datos; Función Principal y Características: Interfaz directa con el usuario y las aplicaciones. Ofrece servicios de red (correo, transferencia de archivos).; Protocolos/Estándares Típicos: HTTP, FTP, SMTP, DNS, Telnet, SNMP.
- Nivel: **6**; Nombre: **Presentación**; Unidad de Datos (PDU): Datos; Función Principal y Características: Se encarga de la sintaxis y semántica de la información. Funciones de **cifrado**, compresión y formateo de datos.; Protocolos/Estándares Típicos: ASCII, EBCDIC, JPEG, MPEG.
- Nivel: **5**; Nombre: **Sesión**; Unidad de Datos (PDU): Datos; Función Principal y Características: Establece, gestiona y finaliza las sesiones entre aplicaciones. Control de diálogo y sincronización.; Protocolos/Estándares Típicos: RPC, SQL, NFS, NetBIOS.
- Nivel: **4**; Nombre: **Transporte**; Unidad de Datos (PDU): **Segmento**; Función Principal y Características: Comunicación extremo a extremo. Fiabilidad, control de flujo y reensamblado de mensajes. **Puede reordenar paquetes**.; Protocolos/Estándares Típicos: TCP, UDP, SPX.
- Nivel: **3**; Nombre: **Red**; Unidad de Datos (PDU): **Paquete**; Función Principal y Características: Direccionamiento lógico (IP) y **enrutamiento** (determinación de la mejor ruta). Control de congestión.; Protocolos/Estándares Típicos: IP, IPX, ICMP, IGMP, OSPF, RIP.
- Nivel: **2**; Nombre: **Enlace de Datos**; Unidad de Datos (PDU): **Trama**; Función Principal y Características: Acceso al medio, direccionamiento físico (MAC), detección de errores y control de flujo en el enlace.; Protocolos/Estándares Típicos: Ethernet (802.3), HDLC, Frame Relay, ATM.
- Nivel: **1**; Nombre: **Físico**; Unidad de Datos (PDU): Bit; Función Principal y Características: Transmisión de flujos de bits no estructurados por el medio físico. Especificaciones mecánicas y eléctricas.; Protocolos/Estándares Típicos: Cables (UTP, Coaxial, Fibra), Conectores (RJ45), Hubs.

**Subcapas del Nivel de Enlace (Nivel 2):**
El estándar IEEE 802 divide el nivel de enlace en dos subcapas, frecuentemente preguntadas en exámenes técnicos:
- **LLC (Logical Link Control - 802.2):** Interfaz con la capa de red; control de errores y flujo.
- **MAC (Media Access Control):** Controla el acceso al medio físico y el direccionamiento físico (Dirección MAC).

**Arquitectura TCP/IP**

La arquitectura TCP/IP, base de Internet, es un modelo más pragmático y simplificado que suele describirse en **cuatro capas** (a veces cinco, si se desglosa el acceso a red).

```text
Comparativa de Capas
OSI (7 Capas)                  TCP/IP (4 Capas)
────────────────────────       ────────────────────────
7. Aplicación           │
6. Presentación         ├────>  Aplicación
5. Sesión               │
────────────────────────       ────────────────────────
4. Transporte           ─────>  Transporte (Host-to-Host)
────────────────────────       ────────────────────────
3. Red                  ─────>  Internet
────────────────────────       ────────────────────────
2. Enlace de Datos      │       Acceso a Red
1. Físico               ├────>  (Network Interface)
────────────────────────       ────────────────────────
```

**Descripción de las capas TCP/IP:**

1.  **Capa de Aplicación:** Agrupa las funciones de las capas 5, 6 y 7 de OSI. Incluye protocolos como HTTP (web), FTP (archivos), SMTP (correo) y DNS (nombres).
2.  **Capa de Transporte:** Proporciona comunicación entre programas de aplicación. Define dos protocolos principales:
- **TCP (Transmission Control Protocol):** Orientado a conexión, fiable, garantiza la entrega y el orden de los datos.
- **UDP (User Datagram Protocol):** No orientado a conexión, no fiable (best-effort), sin control de flujo, utilizado para transmisiones rápidas (streaming, DNS).
3.  **Capa de Internet:** Equivale a la capa de red OSI. Su protocolo núcleo es **IP** (Internet Protocol), encargado del direccionamiento y enrutamiento de datagramas sin garantía de entrega. Incluye protocolos de control como **ICMP** (diagnóstico, ping) y **ARP** (resolución de direcciones IP a MAC).
4.  **Capa de Acceso a Red:** Engloba los niveles físico y de enlace de OSI. No especifica protocolos estrictos, sino que se adapta a estándares como Ethernet, Token Ring, ATM, etc.

### Direccionamiento IP y planificación de subredes

**Direccionamiento IPv4: Estructura y Clases**

La versión 4 del protocolo IP (IPv4) utiliza direcciones de **32 bits** (4 bytes), representadas habitualmente en formato decimal punteado (cuatro números del 0 al 255 separados por puntos, ej. `192.168.1.10`).

Cada dirección IP consta de dos partes diferenciadas mediante la máscara de subred:
1.  **Identificador de Red (NetID):** Identifica la subred lógica.
2.  **Identificador de Host (HostID):** Identifica al nodo específico dentro de esa subred.

**Clasificación tradicional (Classful addressing)**
Aunque en la práctica actual se utiliza CIDR (Classless Inter-Domain Routing), el temario y los exámenes siguen preguntando por las clases originales definidas por los primeros bits de la dirección:

- Clase: **A**; Bits de inicio: `0...`; Rango 1er Octeto: **1 - 126**; Máscara por defecto: /8 (255.0.0.0); Uso Típico: Grandes redes (ISP, Gobiernos); N.º Redes/Hosts: Pocas redes, muchos hosts (16M)
- Clase: **B**; Bits de inicio: `10...`; Rango 1er Octeto: **128 - 191**; Máscara por defecto: /16 (255.255.0.0); Uso Típico: Redes medianas (Universidades); N.º Redes/Hosts: Equilibrio (16k redes / 65k hosts)
- Clase: **C**; Bits de inicio: `110...`; Rango 1er Octeto: **192 - 223**; Máscara por defecto: /24 (255.255.255.0); Uso Típico: Redes pequeñas (LAN); N.º Redes/Hosts: Muchas redes (2M), pocos hosts (254)
- Clase: **D**; Bits de inicio: `1110...`; Rango 1er Octeto: **224 - 239**; Máscara por defecto: N/A; Uso Típico: **Multicast** (Multidifusión); N.º Redes/Hosts: No asignable a hosts individuales
- Clase: **E**; Bits de inicio: `1111...`; Rango 1er Octeto: **240 - 255**; Máscara por defecto: N/A; Uso Típico: Experimental / I+D; N.º Redes/Hosts: Reservado

**Direcciones Especiales y Reservadas:**
Es vital memorizar estos rangos, ya que aparecen frecuentemente como "trampas" en preguntas de identificación de direcciones válidas:
- **Loopback (Bucle local):** La red `127.0.0.0/8`. La dirección `127.0.0.1` se usa para pruebas internas de la pila TCP/IP. El tráfico no sale de la máquina.
- **Direcciones Privadas (RFC 1918):** No son enrutables en Internet.
- Clase A: `10.0.0.0` a `10.255.255.255`
- Clase B: `172.16.0.0` a `172.31.255.255`
- Clase C: `192.168.0.0` a `192.168.255.255`
- **APIPA (Automatic Private IP Addressing):** `169.254.x.x`. Asignada automáticamente por Windows cuando no encuentra servidor DHCP.

**Subnetting y Máscaras de Subred**

La planificación de subredes (subnetting) consiste en tomar bits prestados de la parte de host para crear subredes adicionales. La **máscara de subred** indica qué parte de la dirección IP corresponde a la red y cuál al host (poniendo a 1 los bits de red y a 0 los de host).

**Conceptos de cálculo binario para el examen:**

1.  **Dirección de Red:** Se obtiene realizando una operación **AND lógica** entre la dirección IP y la máscara. Todos los bits de host son `0`.
2.  **Dirección de Broadcast (Difusión):** Es la última dirección del rango. Todos los bits de host son `1`. Se usa para enviar datos a todos los equipos de esa subred.
3.  **Hosts utilizables:** Es el rango entre la dirección de red y la de broadcast.
- Fórmula: 2^n - 2 (donde n es el número de bits de host). Se restan 2 porque la primera es la red y la última el broadcast.

**Ejemplo de cálculo (Frecuente en examen):**
Dado `192.168.1.0/26` (Máscara `255.255.255.192`):
- Bits de host: 6 (32 total - 26 red).
- Saltos de red: 2^6 = 64.
- Subredes: `.0`, `.64`, `.128`, `.192`.
- Hosts por subred: 64 - 2 = 62.

**Direccionamiento IPv6**

IPv6 surge por el agotamiento de direcciones IPv4. Utiliza direcciones de **128 bits** (16 bytes), representadas en 8 grupos de 4 dígitos hexadecimales separados por dos puntos (`:`).

**Características clave de IPv6 frente a IPv4:**
- **Simplificación de cabecera:** Tiene un tamaño fijo (40 bytes) y menos campos para agilizar el procesamiento en routers.
- **Sin Broadcast:** IPv6 **no utiliza broadcast**. Sus funciones son asumidas por direcciones **Multicast**.
- **Autoconfiguración:** Capacidad Stateless Address Autoconfiguration (SLAAC).

**Tipos de direcciones IPv6:**
- **Unicast:** Identifica una interfaz única.
- Global Unicast: Equivalente a públicas IPv4 (empiezan por `2000::/3`).
- Link-Local: Válidas solo en el enlace local. Empiezan siempre por **`FE80::/10`**.
- Loopback: **`::1`** (equivalente a 127.0.0.1).
- **Multicast:** Uno a varios. Empiezan por **`FF00::/8`**.
- **Anycast:** Uno al más cercano. Misma dirección asignada a múltiples interfaces; el enrutamiento entrega el paquete a la más cercana topológicamente.

### Servicio DHCP

**Definición y propósito**

El **DHCP (Dynamic Host Configuration Protocol)**, o Protocolo de Configuración Dinámica de Host, es un estándar de la familia de protocolos TCP/IP diseñado para simplificar y automatizar la gestión de la configuración IP de los dispositivos de una red.

Su función principal es permitir que un servidor centralizado asigne direcciones IP y otros parámetros de configuración de red a los clientes (nodos) de forma automática y dinámica, eliminando la necesidad de configurar manualmente cada dispositivo.

**Características fundamentales:**
- **Modelo Cliente-Servidor:** El servidor DHCP posee un rango de direcciones disponibles (ámbito) y las asigna a los clientes que las solicitan.
- **Asignación Dinámica:** La dirección IP se "arrienda" (lease) por un tiempo determinado. Cuando el nodo se apaga o cambia de red, la dirección queda liberada y puede ser reasignada a otro dispositivo.
- **Parámetros suministrados:** Además de la dirección IP, el servidor DHCP proporciona información crítica para la conectividad, como:
- Máscara de subred.
- Puerta de enlace predeterminada (Gateway).
- Servidores DNS.

**Mecanismos de seguridad: DHCP Snooping**

Dado que el protocolo DHCP original no incluye mecanismos fuertes de autenticación, es vulnerable a ataques como la suplantación de servidor (Rogue DHCP) o el agotamiento de direcciones. Para mitigar estos riesgos, en el diseño de redes de campus se implementa la técnica de **DHCP Snooping** en la capa de acceso (switches).

**Conceptos clave del DHCP Snooping:**

1.  **Clasificación de Interfaces:**
- **Puertos de Confianza (Trusted):** Puertos conectados a servidores DHCP legítimos o enlaces troncales (uplinks) hacia el núcleo de la red. Se permite el tráfico de respuestas DHCP (Offer, Ack).
- **Puertos No Confiables (Untrusted):** Puertos conectados a usuarios finales o dispositivos desconocidos. El switch bloquea cualquier paquete de respuesta de servidor DHCP proveniente de estos puertos, impidiendo que un usuario conecte un router doméstico o servidor malicioso que asigne IPs incorrectas a otros usuarios (Rogue DHCP Server).

2.  **Tabla de Vinculación (Binding Table):**
    El switch construye dinámicamente una base de datos de dispositivos legítimos rastreando las transacciones DHCP exitosas en los puertos no confiables. Esta tabla almacena la relación: `[ Dirección MAC | Dirección IP | VLAN | Interfaz ]`.

    Esta tabla es fundamental para otras funciones de seguridad como **Dynamic ARP Inspection (DAI)** e **IP Source Guard**, que utilizan estos datos para validar el tráfico posterior.

3.  **Limitación de Tasa (Rate Limiting):**
    Se configura en las interfaces para restringir la cantidad de solicitudes DHCP por segundo, protegiendo al servidor DHCP contra ataques de Denegación de Servicio (DoS) por agotamiento de recursos.

### Servicio DNS

**Definición y arquitectura del sistema**

El **DNS (Domain Name System)** o Sistema de Nombres de Dominio es una base de datos jerárquica y distribuida a través de Internet que permite la resolución de nombres legibles por humanos en direcciones IP numéricas (y viceversa), facilitando la localización de servicios como servidores web y de correo electrónico.

Este servicio es fundamental para la usabilidad de la red, ya que elimina la necesidad de que los usuarios memoricen direcciones IP (p. ej., `192.0.34.163`), permitiendo el uso de nombres de dominio (p. ej., `icann.org`).

**Estructura Jerárquica:**
El espacio de nombres de dominio se organiza en una estructura de árbol invertido, similar a la estructura de directorios de un sistema de archivos UNIX o el árbol MIB de SNMP.

```text
Estructura Jerárquica del DNS
│
├── Raíz (Root) "."
│   ├── Top-Level Domains (TLDs)
│   │   ├── Genéricos (gTLD): .com, .org, .net
│   │   └── Geográficos (ccTLD): .es, .uk, .fr
│   │
│   └── Dominios de Segundo Nivel (Organizaciones)
│       ├── ejemplo.com
│       └── uned.es
│           │
│           └── Subdominios (Hosts/Servicios)
│               ├── www.uned.es
│               └── correo.uned.es
```

1.  **Dominio Raíz:** Representado por un punto final (aunque habitualmente implícito). Gestionado por ICANN.
2.  **Dominios de Nivel Superior (TLD):** Clasifican los dominios por tipo de organización o geografía.
3.  **Dominios de Segundo Nivel:** Registrados por organizaciones e individuos para alojar sus servicios.

**Funcionamiento y Protocolo**

El protocolo DNS opera en la **Capa de Aplicación** (Capa 7 del modelo OSI) y utiliza el modelo cliente-servidor.

**Características técnicas:**
- **Puerto:** Utiliza el puerto **53**.
- **UDP 53:** Para consultas estándar y respuestas (menores a 512 bytes).
- **TCP 53:** Para transferencias de zona (replicación entre servidores) o respuestas grandes (mayores a 512 bytes).
- **Resolución de Nombres:**
    1.  **Búsqueda Directa:** Convierte un nombre de dominio (FQDN) en una dirección IP (A o AAAA).
    2.  **Búsqueda Inversa:** Convierte una dirección IP en un nombre de dominio (usando el dominio especial `in-addr.arpa` para IPv4).

**Tipos de Servidores:**
- **Servidor Autoritativo:** Posee la información original y definitiva de una zona específica. Es la fuente de verdad.
- **Servidor Recursivo (Resolver):** Recibe las consultas de los clientes y recorre la jerarquía DNS (preguntando a raíces y TLDs) hasta obtener la respuesta.

**Tipos de Registros de Recursos (RR)**

La información en la base de datos DNS se almacena en forma de Registros de Recursos (Resource Records). Es imprescindible para el examen dominar los tipos principales:

| Tipo de Registro | Descripción y Función |
| --- | --- |
| **A** (Address) | Asocia un nombre de dominio a una dirección **IPv4** (32 bits). |
| **AAAA** | Asocia un nombre de dominio a una dirección **IPv6** (128 bits). |
| **CNAME** (Canonical Name) | Define un alias para un nombre canónico (verdadero). Permite que múltiples nombres apunten al mismo host. |
| **MX** (Mail Exchange) | Especifica el servidor de intercambio de correo para el dominio. Es crítico para el protocolo SMTP. |
| **SOA** (Start of Authority) | Identifica al servidor autoritativo principal de la zona y contiene parámetros vitales como el **correo del administrador**, número de serie y tiempos de refresco. |
| **PTR** (Pointer) | Utilizado en zonas de resolución inversa para mapear una IP a un nombre. |
| **TXT** | Almacena texto arbitrario. Muy usado para verificación de dominios y seguridad (SPF para correo). |
| **NS** (Name Server) | Indica los servidores de nombres autorizados para la zona delegada. |

**Herramientas de diagnóstico y gestión**

El administrador de sistemas dispone de comandos específicos para interactuar con el servicio DNS y solucionar problemas de resolución.
- **nslookup:** Herramienta de línea de comandos disponible en Windows y UNIX para consultar servidores DNS. Permite realizar búsquedas directas e inversas y especificar el servidor al que se consulta.
- Comportamiento: Si se ejecuta `nslookup IP_Objetivo IP_Servidor`, la herramienta interroga al `IP_Servidor` para resolver la `IP_Objetivo`. Si el servidor no tiene autoridad o no puede resolver (por ejemplo, una IP privada en un DNS público), puede fallar o devolver error.
- **ipconfig /flushdns:** Comando específico de sistemas Windows para purgar (vaciar) la caché de resolución DNS del cliente. Es el primer paso para solucionar problemas cuando se ha cambiado una IP pero el equipo sigue "recordando" la antigua.
- **dig (Domain Information Groper):** Herramienta potente en entornos Linux/UNIX para realizar consultas DNS detalladas.

**Seguridad en DNS**

El DNS original no fue diseñado con seguridad robusta, lo que ha llevado al desarrollo de extensiones y concienciación sobre ataques específicos.
- **Amenazas comunes:**
- **DNS Spoofing / Poisoning:** El atacante introduce datos falsos en la caché de un servidor DNS para redirigir el tráfico a sitios maliciosos.
- **DNS Sinkholing:** Técnica defensiva utilizada por administradores para redirigir el tráfico destinado a dominios maliciosos (como botnets) hacia una IP controlada (sumidero) para su análisis y bloqueo.
- **DNSSEC (DNS Security Extensions):** Conjunto de extensiones que añaden autenticación criptográfica a las respuestas DNS para garantizar su integridad y autenticidad (evitando el spoofing), aunque no cifran el tráfico (no garantizan confidencialidad).

**Fuentes:** [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), [RFC 791](https://www.rfc-editor.org/rfc/rfc791), [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632), [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768](https://www.rfc-editor.org/rfc/rfc768), [IANA: puertos](https://www.iana.org/assignments/service-names-port-numbers/), [IANA: registros de direcciones](https://www.iana.org/numbers). Explicaciones y ejercicios originales.
