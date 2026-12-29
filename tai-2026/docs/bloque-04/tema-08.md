# Tema 8. Internet, servicios, HTTP, HTTPS y SSL/TLS

**Programa:** Internet: arquitectura de red, origen, evolución y estado actual; principales servicios de Internet; protocolos HTTP, HTTPS y SSL/TLS.

## 1. Internet como red de redes

Internet es una interconexión de redes autónomas que cooperan mediante protocolos de la familia TCP/IP. La World Wide Web es uno de sus servicios, no una denominación equivalente. Correo, resolución de nombres, intercambio de ficheros, mensajería, voz y otros servicios pueden funcionar sin utilizar un navegador. Tampoco una intranet es necesariamente aislada físicamente: es una red o conjunto de servicios de acceso restringido a una organización que puede utilizar los mismos protocolos y conectarse a Internet a través de controles. Una extranet ofrece acceso limitado a colaboradores externos.

En los años sesenta se investigaron redes de conmutación de paquetes, con aportaciones de diversos grupos. ARPANET conectó sus primeros nodos en 1969. En 1983 se realizó la transición de ARPANET a TCP/IP; el DNS se desarrolló durante esa década para reemplazar mecanismos de mantenimiento centralizado de nombres. NSFNET ayudó a ampliar la interconexión académica. En 1989 Tim Berners-Lee propuso la Web en el CERN y en los primeros años noventa aparecieron sus protocolos, servidores y navegadores. CERN liberó el software de la Web en 1993, favoreciendo difusión. La apertura comercial, redes de banda ancha, acceso móvil, centros de datos, CDNs, servicios cloud y dispositivos conectados ampliaron masivamente las posibilidades. El modelo actual combina una infraestructura distribuida con concentración de algunos servicios y proveedores, por lo que la disponibilidad de Internet no implica disponibilidad de cada plataforma.

IETF desarrolla estándares de Internet a través de RFC y otros documentos; no todo RFC es estándar. IAB supervisa aspectos arquitectónicos; IRTF se orienta a investigación. ICANN coordina identificadores únicos globales y funciones IANA; registros regionales (RIR) gestionan recursos numéricos de sus áreas según políticas. RIPE NCC es RIR para Europa, Oriente Medio y parte de Asia Central. W3C y WHATWG desarrollan estándares de la Web en ámbitos respectivos. IEEE desarrolla, entre otros, estándares de enlace como Ethernet y WLAN. Internet Society favorece desarrollo abierto de Internet. No existe un único organismo que gestione todo tráfico.

## 2. Arquitectura física y lógica

Un usuario residencial o institucional conecta mediante tecnología de acceso (fibra FTTH con PON, xDSL, cable, radio o móvil). Equipo de acceso termina medio; router de cliente conecta redes; ISP agrega accesos, mantiene red troncal y enlaza con otras redes mediante tránsito y peering. En FTTH PON, OLT de operador y ONT de cliente se conectan por distribución óptica pasiva con divisores; capacidad puede compartirse. No confundir ONT con router aunque dispositivos integrados combinen funciones. En una administración, múltiples sedes pueden conectarse mediante redes privadas de operador, Internet con VPN o combinaciones; no exponer directamente redes internas por comodidad.

Un sistema autónomo (AS) es grupo de redes bajo política de encaminamiento común; posee ASN asignado según procedimientos. BGP intercambia rutas entre AS y aplica políticas comerciales/técnicas. Peering permite intercambio directo entre redes conforme a acuerdo; tránsito permite alcanzar otras redes mediante proveedor. Un IXP es infraestructura donde redes interconectan, habitualmente mediante plataforma de conmutación; no es proveedor obligatorio de tránsito. Los cables submarinos, redes terrestres, centros de datos y enlaces satelitales soportan tráfico. Una ruta geográficamente cercana puede tener más saltos o mayor latencia debido a políticas y capacidad.

Las CDNs distribuyen contenido en puntos de presencia próximos a usuarios. Un nombre DNS puede resolver a direcciones adecuadas a ubicación o utilizar anycast; el mismo prefijo anunciado desde ubicaciones distintas se encamina hacia una instancia conforme a BGP. Un CDN puede almacenar recursos, terminar TLS conforme a configuración, mitigar ciertas sobrecargas y reenviar a origen. Filtrar acceso al origen y validar autenticación/cabeceras de intermediario evita eludir controles. No cachear respuestas privadas como si fueran públicas. Los balanceadores L4 distribuyen conexiones por información de transporte; L7 pueden tomar decisiones por HTTP, ruta o cabeceras. Un proxy directo actúa para clientes; un proxy inverso representa servidores ante clientes. Una pasarela API añade tareas como autenticación, cuotas, transformación y observabilidad; no es lo mismo que puerta de enlace IP.

El agotamiento de IPv4 impulsó CIDR, NAT, CGNAT e IPv6. NAT44 modifica direcciones v4; PAT/NAPT multiplexa mediante puertos. CGNAT comparte direcciones públicas entre abonados, de modo que abrir un puerto en router doméstico puede no bastar para acceso entrante. El registro de IP pública por sí solo no identifica de forma concluyente un abonado detrás de CGNAT: hora, puerto y registros autorizados son relevantes. IPv6 facilita direccionamiento extremo a extremo con control de acceso independiente de NAT. La coexistencia es heterogénea, no se presupone que todo servicio sea alcanzable por ambos protocolos.

## 3. DNS: resolución, zonas y seguridad

DNS es una base de datos distribuida, jerárquica y delegada. Un nombre completo (FQDN) expresa etiquetas desde nodo hasta raíz, escrita opcionalmente como punto final. Resolutor stub del sistema envía consulta a un resolver recursivo. Este consulta (si no tiene caché) raíz, servidores TLD y servidores autoritativos de la zona correspondiente; cada paso puede devolver delegación, datos o error. La raíz no almacena todos los registros del mundo. Los servidores autoritativos responden por datos de su zona; los recursivos resuelven para clientes. Evitar exponer resolución recursiva abierta sin justificación y controles.

| Registro | Significado |
|---|---|
| A | Dirección IPv4 |
| AAAA | Dirección IPv6 |
| CNAME | Alias de otro nombre |
| MX | Servidor de correo y preferencia |
| NS | Servidor de nombres |
| SOA | Parámetros de autoridad y serial de zona |
| PTR | Resolución inversa |
| TXT | Texto para políticas/verificación, entre otros |
| SRV | Localización de servicio con prioridad, peso y puerto |
| CAA | Autoridades autorizadas para emitir certificados según política |
| DS/DNSKEY/RRSIG | Elementos de autenticidad DNSSEC |

TTL de un registro limita tiempo de caché en segundos; no obliga a todos los caches a renovar simultáneamente. NXDOMAIN significa nombre inexistente, NODATA indica que existe el nombre pero no ese tipo de dato, SERVFAIL que resolver no ha logrado responder adecuadamente. Caché negativa depende de parámetros definidos. Una migración de IP suele requerir planificación de TTL previa, coexistencia temporal y pruebas; no confiar en difusión instantánea. PTR IPv4 se consulta bajo in-addr.arpa con octetos invertidos; IPv6 bajo ip6.arpa, nibbles hexadecimales invertidos. PTR no crea por sí mismo un vínculo autenticado con identidad del emisor.

DNSSEC firma conjuntos de registros y construye una cadena de confianza mediante claves y delegaciones DS, permitiendo verificar origen e integridad de datos y pruebas de inexistencia. No cifra las consultas ni garantiza confidencialidad. DNS over TLS (DoT) normalmente TCP 853 y DNS over HTTPS (DoH) protegen transporte hasta resolver conforme a configuración; no reemplazan verificación DNSSEC ni ocultan destino al resolver. Hay DNS over QUIC (DoQ) también. En redes institucionales se define política de resolutores, evitando fuga de nombres internos y asegurando disponibilidad. Los registros DNS y certificados se administran con MFA, roles y cambios auditados.

Caso: desde acceso externo la web abre y desde red interna devuelve certificado de otro sitio. Revisar resolución interna y externa, split DNS, configuración de virtual hosts/SNI y ruta: cualquier nombre que resuelva a un IP compartido puede requerir SNI correcto. Si el serial SOA difiere entre secundarios o validación DNSSEC falla tras cambio de DS, investigar autoridad y claves, no eliminar validación indiscriminadamente. Consultas autorizadas con dig o Resolve-DnsName permiten distinguir respuesta autoritativa y recursiva.

## 4. URI y recursos de la Web

URI identifica recursos. URL describe localización/mecanismo de acceso, URN nombres conforme a esquemas; en uso cotidiano URL suele referirse a dirección web. Partes de https://portal.example.org:443/expedientes/42?vista=detalle#historial: esquema https, autoridad portal.example.org:443, ruta /expedientes/42, consulta vista=detalle, fragmento historial. El fragmento se interpreta por cliente y no se envía en solicitud HTTP ordinaria. Un carácter reservado debe codificarse cuando aparezca como dato según contexto; URI y HTML tienen reglas distintas (codificación por porcentaje frente a entidades XML/HTML). Los parámetros de consulta pueden terminar en historial, registros o Referer; no incluir contraseñas o datos sensibles innecesariamente.

Un origen web se define normalmente por esquema, host y puerto. https://a.example.org y https://b.example.org son orígenes diferentes, aunque compartan dominio registrable. La política same-origin limita acceso de scripts a recursos de otros orígenes; CORS permite al servidor expresar permisos para lecturas entre orígenes. CORS no sustituye autenticación ni control de autorización servidor. Un sitio puede permitir peticiones cross-origin específicas sin que cualquier navegador pueda leer respuestas. Las cookies son mecanismo de estado HTTP, con ámbito de dominio/ruta, caducidad y atributos Secure, HttpOnly y SameSite. HttpOnly dificulta lectura por JavaScript; Secure restringe transmisión a contextos seguros; SameSite limita ciertos envíos entre sitios. No elimina por sí solo riesgos de XSS, CSRF o robo de sesión.

## 5. Semántica HTTP

HTTP es protocolo de aplicación de solicitud/respuesta, sin estado en su semántica base; una aplicación conserva sesiones con cookies, tokens, almacenamiento servidor u otros mecanismos. Solicitud identifica método, recurso, cabeceras y en su caso contenido. Respuesta incluye código de estado, cabeceras y en su caso contenido. En HTTP/1.1 la línea de inicio usa texto; versiones posteriores codifican elementos en tramas binarias manteniendo semántica.

```http
GET /estado HTTP/1.1
Host: servicio.example.org
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store
Content-Length: 15

{"estado":"ok"}
```

La cabecera Host permite alojar múltiples sitios en IP; en HTTP/2 y 3 se utilizan pseudo-cabeceras como :authority. Content-Type describe medio/formato, Content-Encoding compresión/aplicación de codificación, Content-Length longitud de contenido en bytes cuando se utiliza. Accept expresa preferencias del cliente; Accept-Language idiomas; Authorization credenciales según esquema; WWW-Authenticate plantea desafío; Location indica recurso creado o redirección; Vary informa qué campos de solicitud afectan variantes almacenadas. Transfer-Encoding chunked es mecanismo de HTTP/1.1, no se traslada tal cual a HTTP/2. Un reverse proxy debe interpretar límites de mensajes consistentemente con el origen y eliminar cabeceras de salto a salto que no deban reenviarse.

| Método | Semántica habitual | Seguro / idempotente |
|---|---|---|
| GET | Obtener representación | Sí / sí |
| HEAD | Metadatos de GET sin contenido de respuesta | Sí / sí |
| POST | Procesar contenido según recurso | No / no garantizado |
| PUT | Crear o sustituir estado del recurso identificado | No / sí |
| PATCH | Modificación parcial | No / no necesariamente |
| DELETE | Eliminar asociación del recurso | No / sí |
| OPTIONS | Consultar opciones de comunicación | Sí / sí |
| CONNECT | Establecer túnel | No / no |
| TRACE | Diagnóstico de recorrido según protocolo | Sí / sí |

Seguro significa que cliente no solicita cambio de estado, no que la implementación carezca de logs o sea inmune a riesgos. Idempotente significa mismo efecto pretendido al repetir solicitud idéntica, no que respuesta sea idéntica (DELETE puede responder 204 y luego 404). POST de pago o alta no debería reintentarse ciegamente tras timeout: utilizar diseño de idempotencia de aplicación, identificador y comprobación de resultado. PUT no obliga a usar una base relacional. GET no debe ejecutar operaciones administrativas que cambien estado a solicitud del usuario.

| Código | Interpretación |
|---|---|
| 100 | Continue |
| 200 | OK |
| 201 | Created |
| 202 | Accepted, procesamiento no necesariamente completado |
| 204 | No Content |
| 206 | Partial Content |
| 301 / 308 | Redirección permanente; 308 conserva método |
| 302 / 307 | Redirección temporal; 307 conserva método |
| 303 | See Other, habitualmente consulta GET |
| 304 | Not Modified, reutilizar respuesta cacheada |
| 400 | Bad Request |
| 401 | Falta autenticación válida; desafío |
| 403 | Forbidden, solicitud rechazada |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 413 | Content Too Large |
| 415 | Unsupported Media Type |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |

Los 1xx informan, 2xx éxito, 3xx redirección/condicional, 4xx problema de solicitud según servidor y 5xx fallo servidor/intermediario. No traducir 401 como usuario no autorizado en todos los contextos: en HTTP señala falta de credencial válida; 403 rechazo ante solicitud entendida. Un 502 de proxy puede deberse a servicio origen caído o respuesta inválida, un 504 a timeout de origen, un 503 a indisponibilidad/sobrecarga transitoria. Revisar logs correlacionados.

## 6. Caché, negociación y rendimiento

Cache-Control: max-age indica frescura, no-cache exige revalidación antes de reutilizar (no significa necesariamente no almacenar), no-store pide no almacenar, private restringe caché compartida, public permite almacenamiento conforme a reglas. ETag etiqueta representación, If-None-Match habilita revalidación; Last-Modified/If-Modified-Since usan fechas. Si recurso no cambia, 304 sin contenido permite reutilizar representación. If-Match puede evitar sobrescribir cambios concurrentes usando ETag fuerte; respuesta 412 si precondición falla. Un archivo grande admite Range bytes y 206 si se soporta; no todas las respuestas aceptan rangos. Comprimir texto reduce bytes pero consume CPU y requiere negociación; no comprimir ciegamente contenido ya comprimido. Cachear perfil o expediente en proxy compartido puede provocar divulgación, por lo que políticas deben verificarse tanto en origen como CDN/proxy.

HTTP/1.0 normalmente abre conexión por petición salvo mecanismo keep-alive; HTTP/1.1 usa persistencia por defecto y admite pipelining, con limitaciones de bloqueo. HTTP/2 usa multiplexación de streams sobre conexión TCP, tramas binarias y HPACK; pérdida TCP puede bloquear temporalmente todos streams (head-of-line a transporte). HTTP/3 usa QUIC sobre UDP, TLS 1.3 integrado, streams con entrega independiente y QPACK; reduce ese bloqueo entre streams, pero capacidad y congestión siguen compartidas. QUIC no es UDP desnudo: ofrece controles de fiabilidad y congestión. Versiones pueden coexistir; navegador negocia capacidades, normalmente mediante ALPN en TLS para HTTP/2 y QUIC. Si se bloquea UDP 443, clientes compatibles suelen poder volver a HTTP/2 o HTTP/1.1 según disponibilidad.

## 7. SSL, TLS y PKI

SSL 2.0 y 3.0 son protocolos antiguos inseguros, sustituidos por TLS. TLS 1.0/1.1 están deprecados; TLS 1.2 y 1.3 son bases modernas, con configuración acorde al riesgo y normativa aplicable. Decir certificado SSL es denominación comercial histórica; HTTPS emplea HTTP protegido por TLS. TLS protege confidencialidad e integridad del canal y autentica normalmente servidor; puede autenticar también cliente mediante certificados (mTLS). No garantiza que contenido sea legítimo, no elimina vulnerabilidades de aplicación ni protege datos después de terminar el canal. Un proxy terminador tiene acceso a texto claro y debe estar controlado.

En una conexión TLS 1.3 típica, el cliente envía ClientHello con versiones, suites, grupos, key shares y extensiones (SNI/ALPN según caso). Servidor responde ServerHello y acuerdo de parámetros; ambos derivan claves de tráfico con los secretos compartidos mediante HKDF. Mensajes protegidos incluyen parámetros de servidor, Certificate, CertificateVerify (prueba de posesión de clave privada) y Finished (verificación del transcript). Cliente valida cadena, nombre, vigencia y demás políticas, verifica prueba y Finished y completa su Finished. El tráfico de aplicación emplea cifrado autenticado AEAD como AES-GCM o ChaCha20-Poly1305. El intercambio efímero (por ejemplo ECDHE) proporciona secreto hacia delante en modalidades adecuadas; no confundir con cifrar todo con clave pública del certificado. En TLS 1.2 existen combinaciones históricas distintas; elegir suites modernas. TLS 1.3 elimina suites antiguas y separa suites AEAD/hash del algoritmo de firma e intercambio.

El certificado X.509 contiene sujeto, emisor, número serie, validez, clave pública, extensiones y firma del emisor. SAN determina nombres autorizados en certificados web; validar hostname, no solo emisor. Una CA intermedia firma certificado de servidor; el cliente encadena hasta raíz confiable local. Servidor envía normalmente certificado y intermedias necesarias, no precisa enviar raíz ya confiada. Certificado autofirmado puede ser apropiado en entorno gestionado con confianza distribuida conscientemente, no se acepta sin validar. Revocación se gestiona mediante CRL, OCSP y otras estrategias según ecosistema y política. HSTS indica al agente que use HTTPS para dominio durante periodo y opcionales subdominios; exige planificar certificados antes. La redirección HTTP a HTTPS es útil pero no protege primer acceso HTTP sin HSTS previamente establecido/preload.

TLS 1.3 permite reanudación basada en PSK y en algunos casos 0-RTT. Datos tempranos tienen riesgo de replay; no habilitarlos para operaciones no idempotentes o sensibles sin controles. SNI convencional puede revelar nombre de servicio; ECH puede proteger parte de ClientHello cuando cliente, resolver e infraestructura lo soportan. TLS no oculta necesariamente IP, tiempos ni tamaños de tráfico. HTTPS en URL no certifica que una organización concreta sea honesta; certifica conexión al nombre validado bajo política de confianza. Un certificado caducado o nombre incompatible debe solucionarse, no indicar al usuario que ignore la alerta.

## 8. Servicios de Internet y resolución de casos

Además de Web y DNS, correo (SMTP, IMAP, POP3), transferencia de archivos (FTP, FTPS, SFTP, HTTPS), acceso remoto SSH/RDP bajo controles, NTP, mensajería, voz (SIP para señalización, RTP/RTCP para medio; SRTP para protección), streaming (segmentos HTTP o protocolos en tiempo real), APIs y servicios de identidad. FTP clásico usa canal control TCP 21 y canal datos separado, activo/pasivo con requisitos de firewall; transmite credenciales sin protección en modo clásico. FTPS aplica TLS a FTP; SFTP es protocolo de transferencia sobre SSH, no FTP con TLS. TFTP es protocolo sencillo UDP 69 para solicitud inicial, sin autenticación propia, usos controlados de aprovisionamiento; no usar para datos sensibles en Internet.

Caso sede electrónica: la petición pasa navegador, DNS, CDN/WAF o proxy institucional, balanceo, aplicación, base de datos. Correlacionar identificador de solicitud en registros de cada componente sin registrar credenciales ni datos excesivos. Si navegador recibe 504, verificar tiempos de backend y saturación de pool, no renovar certificado al azar. Si falla solo un navegador con error de confianza, revisar reloj, almacén de CA, intermedias y nombre. Si devuelve 403 solo tras autenticación, revisar permisos de recurso, política WAF y sesión. Si dirección IPv6 falla y v4 funciona, comprobar AAAA, ruta IPv6 y firewall de ambos. Si caché entrega versión antigua, comprobar Cache-Control/ETag, origen, purga controlada y TTL DNS, diferenciando cachés.

```bash
curl -I https://servicio.example.org/
curl -v https://servicio.example.org/estado
openssl s_client -connect servicio.example.org:443 \\
  -servername servicio.example.org -verify_hostname servicio.example.org
```

Los nombres son ilustrativos; ejecutar sobre servicio autorizado real. curl -I envía HEAD; -v muestra diagnóstico incluyendo cabeceras (no compartir secretos). s_client facilita inspección de cadena y negociación, pero verificar explícitamente resultado y política, no tomar cualquier conexión completada como prueba de confianza. No desactivar validación de certificados en producción. Para un entorno de prueba local, usar CA de laboratorio y distribuir su confianza únicamente a clientes de prueba.

**Autoevaluación:** ¿HTTP/2 usa UDP por definición? No. ¿HTTP/3 utiliza QUIC? Sí. ¿Un CDN es un DNS autoritativo necesariamente? No. ¿DNSSEC cifra consultas? No. ¿304 equivale a error? No. ¿PUT es seguro? No, aunque idempotente. ¿TLS cifra datos ya almacenados en servidor? No. ¿SFTP es FTPS? No. ¿Mismo dominio registrable garantiza mismo origen? No. ¿HTTPS implica que una web no puede suplantar marcas? No.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_6](https://github.com/gabrilov/tai/blob/main/md/b3_6.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Otros protocolos relevantes en arquitecturas de servicios

HTTP y los formatos de representación de datos cubren la mayor parte de los escenarios de comunicación en arquitecturas de servicios web, pero no todos. Existen situaciones en las que el modelo clásico de **petición/respuesta síncrona** resulta insuficiente o ineficiente: sistemas que deben intercambiar grandes volúmenes de mensajes entre componentes desacoplados, dispositivos con recursos limitados que necesitan comunicarse de forma ligera, o servicios que requieren una infraestructura de red robusta sobre la que construir protocolos de nivel superior.

Para estos escenarios, las arquitecturas distribuidas modernas recurren a protocolos especializados que complementan a HTTP sin sustituirlo. Su conocimiento es relevante no porque sean universales, sino porque aparecen con frecuencia en diseños reales y representan soluciones consolidadas a problemas concretos de comunicación que HTTP no resuelve de forma óptima.

En este apartado se abordan dos categorías bien diferenciadas. Por un lado, los **protocolos de mensajería asíncrona**, pensados para la comunicación desacoplada entre servicios y componentes, especialmente en arquitecturas orientadas a eventos y en entornos de IoT. Por otro, una mención contextual a **TCP/IP** como sustrato de red sobre el que operan todos los protocolos anteriores, con el objetivo de situar correctamente cada capa en el mapa arquitectónico general.

| Subepígrafe | Contenido |
| --- | --- |
| **4.3.1.** Protocolos de mensajería asíncrona: AMQP y MQTT | Fundamentos de la mensajería asíncrona basada en colas y publicación/suscripción. AMQP en entornos empresariales y MQTT en contextos de IoT y dispositivos con recursos limitados. |
| **4.3.2.** TCP/IP como base de la comunicación en red | Mención contextual al papel de TCP/IP como infraestructura sobre la que operan HTTP y el resto de protocolos de servicios. Su desarrollo completo corresponde al Bloque IV, Tema 7. |

### Evolución: HTTP/1.1, HTTP/2 y HTTP/3

**HTTP/2: Multiplexación y tramas binarias**

Para solventar las ineficiencias críticas de la versión anterior, HTTP/2 fue estandarizado en 2015 (RFC 7540) basándose fundamentalmente en el protocolo experimental SPDY de Google. HTTP/2 mantuvo intacta la semántica tradicional (métodos, códigos de estado, URLs), pero alteró por completo el formato de los datos y el modo de transmitirlos.

Sus principales innovaciones técnicas incluyen:
- **Capa de enmarcado binario (Binary Framing):** Abandona el texto plano. Las peticiones y respuestas se dividen en piezas más pequeñas llamadas "tramas" (frames) codificadas en binario.
- **Multiplexación nativa:** Permite enviar y recibir simultáneamente múltiples flujos de datos (streams) independientes a través de una **única conexión TCP** subyacente. Esto evita la necesidad de abrir múltiples conexiones paralelas desde el navegador.
- **Compresión de cabeceras (HPACK):** Reduce drásticamente la sobrecarga de la red comprimiendo los campos repetitivos en las cabeceras HTTP mediante el mantenimiento de tablas de estado sincronizadas entre cliente y servidor.
- **El nuevo cuello de botella (HoL Blocking en TCP):** Aunque HTTP/2 resolvió el Head-of-Line blocking a nivel de HTTP, chocó con un problema estructural del transporte. Al agrupar todos los flujos en una sola conexión TCP, si se pierde un solo paquete en la red, los mecanismos de fiabilidad de TCP detienen y bloquean todos los flujos activos (incluso aquellos cuyos datos sí llegaron intactos) hasta que el paquete extraviado se retransmite.

### Protocolos de mensajería asíncrona: AMQP y MQTT

**Protocolo MQTT (Message Queuing Telemetry Transport)**

MQTT es un protocolo de mensajería ligero diseñado para redes no confiables, de bajo ancho de banda o con alta latencia. Desarrollado originariamente por IBM y Eurotech en 1999, en la actualidad es un estándar aprobado por OASIS e ISO/IEC (ISO/IEC 20922), consolidándose como el protocolo dominante en el ecosistema de la Internet de las Cosas (IoT).

Las características técnicas que definen a MQTT son:
- **Modelo Publish/Subscribe estricto:** Los clientes nunca se comunican de forma directa entre sí. Un dispositivo (Productor) publica un mensaje sobre un canal lógico denominado **Topic** (tema), y un servidor central (Broker) se encarga de distribuir ese mensaje a todos los dispositivos (Consumidores) que estén suscritos a dicho Topic. En MQTT no existe el concepto tradicional de "cola" (Queue) en el sentido de almacenamiento temporal intermedio entre dos nodos.
- **Ligereza extrema:** Es un protocolo binario que minimiza la sobrecarga de red. Utiliza una cabecera fija de apenas 2 bytes, pudiendo transportar una carga útil (payload) de hasta 256 MB. Habitualmente opera sobre el protocolo TCP.
- **Niveles de Calidad de Servicio (QoS):** Para garantizar la fiabilidad en redes inestables, MQTT define tres niveles estrictos de entrega de mensajes:
- **QoS 0 (At most once / Fire-and-forget):** El mensaje se envía una vez y no se espera confirmación. Puede perderse si la red falla.
- **QoS 1 (At least once):** Garantiza que el mensaje llegará al receptor al menos una vez, pero podría llegar duplicado.
- **QoS 2 (Exactly once):** Es el nivel más seguro y lento. Garantiza mediante un proceso de handshake de cuatro vías que el mensaje llegará exactamente una sola vez, sin pérdidas ni duplicados.

A nivel conceptual, el enrutamiento se esquematiza de la siguiente forma:

```text
Arquitectura MQTT
[Productor] ──(Publica)──> └── Broker MQTT
                               ├── Topic: "sensor/temperatura" ──> [Subscriptor 1]
                               └── Topic: "sensor/humedad" ──────> [Subscriptor 2]
```

**Protocolo AMQP (Advanced Message Queuing Protocol)**

AMQP es un protocolo de capa de aplicación, estándar abierto (OASIS, ISO/IEC), diseñado expresamente para aplicaciones empresariales orientadas a mensajes. Creado inicialmente por JPMorgan Chase en 2003, su principal objetivo es garantizar la interoperabilidad, la seguridad, la fiabilidad y el enrutamiento complejo en sistemas financieros e infraestructuras de integración corporativa.

Sus características fundamentales incluyen:
- **Componentes de enrutamiento complejos:** En AMQP 0-9-1, utilizado por intermediarios de mensajes como RabbitMQ, se utilizan entidades diferenciadas: **Exchanges** (intercambiadores) y **Queues** (colas). 
- **El proceso de Binding:** El productor no envía mensajes directamente a una cola, sino que los envía a un Exchange. El Exchange actúa como un enrutador inteligente que, utilizando reglas predefinidas llamadas Bindings, decide a qué cola o colas debe depositar el mensaje para que finalmente sea procesado por el consumidor.
- **Formatos y eficiencia:** AMQP 1.0 es un protocolo binario con tramas, que puede utilizar TCP con TLS y autenticación SASL. El tamaño de trama y de mensaje está limitado por las condiciones negociadas y la implementación.
- **Fiabilidad:** AMQP 1.0 define estados de entrega, liquidación (settlement) y modalidades de confirmación. La garantía de entrega depende del protocolo, la configuración, el almacenamiento y el comportamiento de productor y consumidor. No debe confundirse con los tres niveles QoS de MQTT.

El flujo interno del protocolo se abstrae en el siguiente esquema:

```text
Arquitectura AMQP 0-9-1
[Productor] ──(Publica)──> └── Broker AMQP
                               └── Exchange (Recibe y evalúa el mensaje)
                                   ├── Binding (Regla de ruta A) ──> Queue A ──> [Consumidor 1]
                                   └── Binding (Regla de ruta B) ──> Queue B ──> [Consumidor 2]
```

**Comparativa Técnica: MQTT vs AMQP**

En el diseño de una arquitectura distribuida, la elección entre ambos protocolos depende estrictamente del contexto operativo y del nivel de complejidad requerido.

| Característica técnica | MQTT | AMQP |
| --- | --- | --- |
| **Orientación principal** | Entornos IoT y dispositivos limitados | Entornos corporativos (Enterprise) e integración |
| **Arquitectura base** | Publish/Subscribe basado en Topics | Exchanges, Queues y Bindings (enrutamiento complejo) |
| **Concepto de Cola** | No existe concepto de cola nativa | Soporte nativo y estructurado de colas múltiples |
| **Tamaño de cabecera** | 2 bytes (muy ligero) | Depende de versión y tipo de trama |
| **Niveles QoS** | 3 niveles (QoS 0, QoS 1, QoS 2) | Confirmaciones y estados de entrega según versión |
| **Protocolo subyacente** | TCP (habitualmente) | TCP |

### TCP/IP como base de la comunicación en red

**Fundamentos del modelo TCP/IP**

Toda la arquitectura de los servicios web y la interconexión global de sistemas distribuidos se sostiene sobre el modelo de referencia TCP/IP (Transmission Control Protocol / Internet Protocol). También conocido como Internet Protocol Suite, es un conjunto jerárquico de protocolos de comunicación estandarizados originalmente por el Departamento de Defensa de los Estados Unidos (DoD) para conectar redes dispares creando una "red de redes" robusta y tolerante a fallos.

A diferencia del modelo teórico OSI, el modelo TCP/IP es una arquitectura eminentemente práctica que dicta cómo los datos deben ser empaquetados, direccionados, transmitidos, enrutados y recibidos en su destino final. Se basa en un diseño modular donde cada capa superior se apoya en los servicios que le proporciona la capa inferior, logrando una interoperabilidad total independientemente del hardware o del sistema operativo subyacente.

### Modelos de autenticación en APIs: API Keys, Basic Auth y Bearer Tokens

**Tokens de Portador (Bearer Tokens)**

Los Bearer Tokens representan el estándar actual para asegurar el acceso en aplicaciones web modernas, dispositivos móviles y arquitecturas de microservicios.
- **Mecanismo de funcionamiento:**
    El cliente obtiene un token temporal tras autenticarse exitosamente contra un servidor de autorización, y posteriormente lo adjunta en el encabezado HTTP `Authorization` con el prefijo `Bearer` para acceder a recursos protegidos.
    Ejemplo: `Authorization: Bearer <token>`.
- **Validación sin estado (Stateless):**
    A menudo implementados como JSON Web Tokens (JWT) según el RFC 7519, los Bearer Tokens encapsulan afirmaciones (claims) sobre la identidad del usuario y sus permisos. Su principal ventaja arquitectónica es que el token contiene toda la información necesaria para que el servidor valide la petición verificando su firma criptográfica localmente, eliminando la necesidad de realizar búsquedas en bases de datos de sesiones para cada petición.
- **Gestión del ciclo de vida:**
    A diferencia de las API Keys, los Bearer Tokens deben ser de corta duración (caducidad definida) para reducir la ventana de exposición ante un posible robo. Su gestión requiere implementar flujos de renovación (Refresh Tokens) para mantener la sesión del usuario sin forzar una re-autenticación constante.

### OAuth 2.0 y OpenID Connect: flujos y aplicación arquitectónica

**Arquitectura de Tokens**

El funcionamiento de OAuth 2.0 y OIDC se basa en el intercambio y validación de tokens. Los tres tipos de tokens principales son:
- **Access Token (Token de Acceso):** Credencial utilizada por el cliente para acceder al Servidor de Recursos. Suele tener una vida útil muy corta (minutos u horas) para limitar el impacto en caso de compromiso.
- **Refresh Token (Token de Refresco):** Credencial de larga duración utilizada por el cliente para obtener un nuevo Access Token cuando el original ha caducado, sin requerir que el usuario vuelva a autenticarse interactuando con el sistema.
- **ID Token (Token de Identidad):** Exclusivo de OpenID Connect. Es un JSON Web Token (JWT) firmado criptográficamente que contiene afirmaciones (claims) verificadas sobre la identidad del usuario autenticado (por ejemplo, identificador único, nombre, correo electrónico y momento de la autenticación).

### Gestión de sesiones y tokens en arquitecturas multicapa

**Estrategias de propagación: By-Value, By-Reference y Phantom Tokens**

El diseño de la estructura del token impacta directamente en el rendimiento de la arquitectura y en la superficie de exposición de los datos. Existen tres enfoques fundamentales para la gestión y propagación de tokens entre las capas del sistema:

1.  **Tokens por Valor (By-Value):** Implementados típicamente como JSON Web Tokens (JWT). Contienen intrínsecamente toda la información requerida (afirmaciones o claims como identidad, expiración y alcances) y están firmados criptográficamente. Permiten validación descentralizada sin estado en cada microservicio, lo que reduce la latencia y mejora el rendimiento. Su principal debilidad es que sus cargas útiles (payloads) no están cifradas por defecto, exponiendo datos potencialmente sensibles si son interceptados o enviados a clientes externos no confiables.

2.  **Tokens por Referencia (By-Reference / Opaque Tokens):** Son identificadores pseudoaleatorios que no contienen información legible en sí mismos. Para validar el token y obtener los datos del usuario, el servidor de recursos debe realizar una llamada externa (introspección) contra el servidor de autorización o una base de datos central. Mejoran la confidencialidad y facilitan la revocación inmediata, pero introducen alta latencia y dependencia directa de la disponibilidad del servidor de identidad, creando cuellos de botella.

3.  **Patrón Phantom Token (Híbrido):** Para equilibrar las compensaciones de los dos enfoques anteriores, las arquitecturas seguras emplean el patrón de "Token Fantasma" (Phantom Token). En este modelo, el cliente externo interactúa exclusivamente con tokens opacos (por referencia), mientras que la red interna utiliza tokens por valor (JWT).

```text
Esquema del Patrón Phantom Token en Arquitectura Multicapa
│
├── 1. Cliente Externo (Navegador / SPA / Móvil)
│   └── Envía la petición con un Token Opaco en la cabecera 'Authorization'.
│
├── 2. Capa de Seguridad Perimetral (API Gateway / Microgateway)
│   ├── Intercepta la petición y extrae el Token Opaco.
│   ├── Realiza introspección contra el Servidor de Autorización para validarlo.
│   └── Traduce el token opaco y genera (o recibe) un JWT firmado.
│
└── 3. Capa de Lógica de Negocio (Microservicios Internos)
    ├── El API Gateway inyecta el JWT en la petición hacia el backend.
    └── Cada microservicio realiza la validación local (sin estado) mediante firma criptográfica.
```

| **Enfoque de Token** | **Descripción y Características** | **Ventajas Principales** | **Inconvenientes / Retos** |
| --- | --- | --- | --- |
| **Por Valor (By-Value)** | Contiene toda la información de autorización (ej. JWT). El servidor de recursos lo valida localmente. | Alta escalabilidad (sin estado), baja latencia (no requiere consultas adicionales a BBDD). | Gran tamaño de payload, dificultad para revocación inmediata y exposición de datos. |
| **Por Referencia (Opaco)** | Actúa como un identificador pseudoaleatorio. Requiere validación contra el servidor de autorización. | Control absoluto sobre la revocación, alta confidencialidad (no expone claims al cliente). | Alta latencia por consultas constantes a red/BBDD, creando cuellos de botella o puntos de fallo. |
| **Híbrido (Phantom Token)** | El cliente externo usa un token opaco, pero el API Gateway lo intercambia por un JWT hacia el interior. | Combina la confidencialidad en el exterior con el alto rendimiento (sin estado) en el interior. | Requiere un componente intermediario (API Gateway) que asuma la carga de realizar la traducción. |

**Restricción de tokens (Sender-Constrained y Audience-Restricted)**

Incluso en una red interna segmentada, la captura y reutilización (replay) de un token válido por parte de un atacante (o un microservicio comprometido) es un riesgo crítico documentado en el marco OAuth 2.0 (RFC 9700). Para mitigar esto, los tokens deben estar estrictamente delimitados:
- **Restricción de Remitente (Sender-Constrained Tokens):** Vincula criptográficamente el token de acceso a un cliente o instancia específica. El cliente receptor (el microservicio) está obligado a verificar que quien presenta el token puede demostrar la posesión de una clave criptográfica. Esto se logra comúnmente mediante Mutual TLS (mTLS) según el RFC 8705, donde el token se vincula a la huella digital (fingerprint) del certificado del cliente, o mediante DPoP (Demonstrating Proof-of-Possession) a nivel de capa de aplicación.
- **Restricción de Audiencia (Audience-Restricted Tokens):** La afirmación (claim) de audiencia (`aud` en un JWT) define los destinatarios previstos del token. Si un token está destinado al "Servicio A", un atacante no debe poder reutilizar ese mismo token para acceder al "Servicio B". El servidor de recursos está obligado a rechazar cualquier petición cuyo token no contenga su identificador explícito en la lista de audiencias permitidas.

**Ciclo de vida y mecanismos de revocación**

La revocación de tokens por valor (JWT) es el principal punto de fallo en arquitecturas sin estado, ya que un JWT es inherentemente válido hasta que se alcanza su marca temporal de expiración (`exp`). Para abordar este problema sin recurrir a listas de bloqueo (blocklists) masivas que degradan el rendimiento, se emplea la separación de roles temporal:
- **Access Tokens de vida corta:** Los tokens con permisos efectivos de acceso (ya sea por valor u opacos) deben expirar en un margen temporal muy estrecho (ej. 15-60 minutos).
- **Refresh Tokens y Rotación:** Se emplean credenciales de larga duración (Refresh Tokens) exclusivamente para solicitar nuevos Access Tokens cuando los originales expiran, sin requerir re-autenticación del usuario. Por seguridad, la mejor práctica (Best Current Practice) exige implementar la **Rotación de Refresh Tokens**: el servidor emite un nuevo refresh token cada vez que se consume el anterior.

Si el servidor de autorización detecta que se intenta utilizar un refresh token antiguo (comprometido o previamente consumido), debe asumir que ha ocurrido una brecha de seguridad y procedecer a invalidar automáticamente toda la familia de tokens asociada a esa sesión de usuario, mitigando los ataques de repetición.

**Persistencia de sesión (Session Persistence) en pasarelas**

Cuando un cliente ejecuta una transacción que requiere múltiples solicitudes consecutivas y la arquitectura mantiene estado temporal a nivel de infraestructura, el equilibrador de carga (load balancer) o API Gateway debe asegurar que todo el tráfico de dicha sesión se enrute hacia la misma instancia del microservicio upstream.

Esta necesidad se aborda técnica y habitualmente mediante **Sticky Cookies** (cookies pegajosas). El gateway inyecta una cookie de sesión en la primera respuesta al cliente que codifica (de forma cifrada) el identificador del servidor que procesó la solicitud; las peticiones subsecuentes que porten esta cookie serán enrutadas invariablemente a dicho nodo, garantizando la consistencia transaccional de la sesión. Es imperativo que la información de enrutamiento en esta cookie esté protegida y nunca exponga detalles internos de la topología de red al cliente.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_7](https://github.com/gabrilov/tai/blob/main/md/b3_7.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Componentes internos: motor de renderizado, motor JavaScript y gestión de red

La complejidad arquitectónica de los navegadores web modernos se articula en torno a componentes altamente especializados. A nivel estructural, un navegador estándar contiene una interfaz de usuario, un motor de navegación (browser engine), un motor de renderizado, un intérprete de JavaScript, una interfaz de red y un motor de persistencia de datos. 

De todos ellos, tres pilares tecnológicos sostienen la interpretación y ejecución del contenido web: el motor de renderizado, el motor de JavaScript y la pila de gestión de red.

```text
[Arquitectura Básica del Navegador]
                │
                ▼
      [Interfaz de Usuario]
                │
                ▼
         [Browser Engine]
                │
                ├──► [Gestión de Red]
                │
                ├──► [Persistencia de Datos]
                │
                ▼
       [Motor de Renderizado]
                │
                ├──► [Intérprete HTML / CSS]
                │
                └──► [Motor JavaScript]
```

**El motor de renderizado**

El motor de renderizado es el subsistema responsable de interpretar el marcado HTML y las declaraciones de estilo CSS para generar una representación visual gráfica coherente en la pantalla del usuario.

Este proceso se realiza siguiendo una secuencia de pasos estructurada, conocida como el **camino crítico de renderizado** (Critical Rendering Path):

1. **Construcción de los modelos de objetos:** Se analiza el código HTML recuperado para construir el Document Object Model (DOM) y, en paralelo, se parsean las hojas de estilo para generar el CSS Object Model (CSSOM).

2. **Generación del Render Tree:** Se fusionan el DOM y el CSSOM para crear el árbol de renderizado, el cual contiene exclusivamente los nodos que serán visibles en la pantalla, junto con sus reglas de estilo aplicadas.

3. **Fase de Layout (o Reflow):** El motor calcula la disposición geométrica exacta (coordenadas espaciales y dimensiones) de cada uno de los nodos visibles dentro del viewport del navegador.

4. **Fase de Paint (Pintado):** Tras los cálculos de diseño, los vectores y estilos definidos se transforman en píxeles reales que se renderizan en el dispositivo de salida.

A continuación, se exponen los motores de renderizado más relevantes en la actualidad que dan servicio a los principales navegadores del mercado:

| **Motor de Renderizado** | **Navegadores** | **Características Técnicas Principales** |
| --- | --- | --- |
| **Blink** | Chrome, Edge, Opera, Brave | Basado en una arquitectura multiproceso avanzada y optimización para GPU. Fork de WebKit iniciado en 2013. |
| **Gecko** | Firefox | Enfocado en el cumplimiento estricto de estándares y la consistencia multiplataforma. Utiliza el motor de composición Quantum. |
| **WebKit** | Safari, Navegadores en iOS | Optimizado para la eficiencia energética y la integración profunda con el hardware de Apple. |

**Motor de JavaScript**

El motor de JavaScript (o intérprete de scripts) es el componente encargado de dotar de lógica, interactividad y dinamismo a las aplicaciones web. Su función es transformar el código fuente en JavaScript en código máquina que pueda ser ejecutado rápidamente por el procesador del dispositivo anfitrión.

Históricamente, los navegadores utilizaban intérpretes puros de bajo rendimiento, pero las implementaciones contemporáneas (tales como V8 en la familia Chromium, SpiderMonkey en Firefox y JavaScriptCore en Safari) han abandonado la interpretación directa en favor de la **compilación Just-In-Time (JIT)**. Este enfoque permite que el código se compile a instrucciones nativas en el propio tiempo de ejecución, logrando niveles de rendimiento que se aproximan a los de los lenguajes compilados estáticamente.

Otro aspecto crítico de la arquitectura de este motor es la recolección de basura (Garbage Collection). Motores modernos como V8 emplean recolectores generacionales (como el denominado Orinoco) que ejecutan técnicas de marcado y barrido (mark-and-sweep) de manera concurrente y paralela. Este diseño es vital para minimizar las pausas de ejecución de los scripts y garantizar una experiencia de usuario fluida sin bloqueos visuales.

**Subsistema de gestión de red**

La gestión de red es el módulo del navegador encargado de orquestar todas las comunicaciones externas del agente de usuario mediante la implementación de los protocolos de Internet. Su responsabilidad es amplia y abarca desde la resolución inicial de dominios (DNS) hasta el establecimiento de canales cifrados y la descarga paralela de recursos.

La evolución de la gestión de red en los navegadores ha estado impulsada por el avance drástico de las especificaciones del protocolo HTTP:
- **HTTP/1.1:** Restringía fuertemente el paralelismo al sufrir de problemas de bloqueo de cabeza de línea (Head-of-Line Blocking), donde una solicitud inicial estancada bloqueaba indefectiblemente las peticiones subsiguientes sobre la misma conexión TCP.
- **HTTP/2:** Introdujo la multiplexación binaria sobre una misma conexión, permitiendo que múltiples solicitudes y respuestas se intercalen simultáneamente sin bloqueos de espera, además de añadir la compresión obligatoria de cabeceras (HPACK).
- **HTTP/3:** Representa el rediseño más disruptivo del subsistema de red al abandonar TCP en favor de **QUIC**, un protocolo de transporte eficiente que corre sobre UDP. QUIC integra la seguridad de TLS 1.3 de forma nativa, lo que reduce radicalmente el tiempo de establecimiento de sesión (permitiendo reanudar conexiones con 0-RTT, sin viajes de ida y vuelta de negociación). Su mayor aporte estructural es evitar el Head-of-Line Blocking a nivel de red, dado que la pérdida de un paquete UDP individual solo frena ese flujo de datos en particular, sin colapsar el resto de peticiones simultáneas.

### Seguridad en los navegadores web

**Arquitectura de seguridad y aislamiento de procesos**

El navegador web moderno opera en un entorno inherentemente hostil, ya que debe interpretar y ejecutar código de fuentes potencialmente maliciosas sin comprometer la integridad del sistema operativo subyacente ni la privacidad de los datos del usuario.

Para lograr este objetivo, la seguridad se basa en una **arquitectura modular y multiproceso** que aísla el núcleo del navegador (browser kernel, confiable y con acceso al sistema local) de los procesos de renderizado (renderer, no confiables y encargados de procesar HTML, CSS y JavaScript) mediante mecanismos de sandboxing.

Con el fin de evitar fugas de memoria y mitigar ataques de canal lateral (como Spectre), los navegadores han implementado el **Aislamiento de Sitios (Site Isolation)**. Este modelo garantiza que cada dominio resida en un proceso del sistema operativo completamente independiente, evitando que un script malicioso lea memoria sensible a través de recursos compartidos.

**Content Security Policy (CSP)**

El **Content Security Policy (CSP)** es un estándar de seguridad de defensa en profundidad diseñado primordialmente para mitigar ataques de Cross-Site Scripting (XSS) y exfiltración de datos.

Este mecanismo permite a los administradores del servidor web declarar listas blancas de fuentes de contenido aprobadas que el navegador tiene permitido cargar y ejecutar. Una política CSP estricta restringe severamente la superficie de ataque al deshabilitar la ejecución de scripts en línea (inline scripts) y bloquear funciones peligrosas de evaluación dinámica como `eval()`.

Las políticas se configuran a través de cabeceras HTTP de respuesta o elementos `<meta>` en el HTML, y emplean directivas específicas como:
- `default-src`: Directiva de respaldo o por defecto para todos los recursos.
- `script-src`: Define los orígenes válidos para la ejecución de JavaScript.
- `frame-ancestors`: Especifica qué dominios pueden incrustar la página actual como un iframe, previniendo ataques de clickjacking.
- `connect-src`: Controla los destinos permitidos para peticiones asíncronas como `XMLHttpRequest`, `WebSocket` o `Fetch`.

**Vulnerabilidades modernas y límites del aislamiento**

A pesar de estas sólidas capas de defensa, la complejidad del navegador permite nuevos vectores de ataque que explotan inconsistencias lógicas o fallos de gestión de memoria:
- **Ataques orientados a datos (Data-Oriented Attacks):** Las vulnerabilidades de corrupción de memoria en el proceso de renderizado pueden ser utilizadas para alterar el estado crítico del monitor de seguridad del SOP. Modificando indicadores lógicos en memoria, los atacantes logran eludir las verificaciones de origen sin necesidad de inyectar código externo, lo que anula la efectividad de defensas binarias como el DEP (Data Execution Prevention) o el CFI (Control-Flow Integrity).
- **Fugas de DOM mediante WeakRefs:** Extensiones del navegador o scripts inyectados pueden retener referencias no autorizadas a objetos sensibles del DOM (como contraseñas o tokens). Aprovechando APIs modernas como `WeakRef` y `FinalizationRegistry`, los atacantes pueden monitorizar los ciclos de recolección de basura (Garbage Collection) para detectar qué objetos permanecen en memoria de forma anómala.
- **Inconsistencias entre CSP y SOP:** Dado que el CSP opera por documento y el SOP otorga privilegios compartidos entre páginas del mismo origen, se genera un conflicto cuando una página padre sin CSP incrusta un iframe del mismo origen que sí tiene CSP (o viceversa). Si un atacante logra inyectar código en el documento desprotegido, puede utilizar los privilegios del SOP para acceder al documento protegido y eludir completamente su política CSP.

A continuación se resume el panorama de los principales componentes de contención en el navegador:

| **Mecanismo** | **Función Principal** | **Vulnerabilidades y Limitaciones** |
| --- | --- | --- |
| **SOP** | Aísla datos entre diferentes orígenes (protocolo, dominio y puerto). | Eludible mediante la API document.domain o corrupción de memoria en el renderizador. |
| **Sandbox** | Restringe privilegios del motor de renderizado a nivel del SO. | Vulnerable a ataques orientados a datos y a interferencias mediante referencias WeakRefs. |
| **CSP** | Controla la carga y ejecución de recursos para evitar inyecciones. | Puede verse comprometida si un iframe del mismo origen relaja sus políticas de seguridad. |
| **CORS** | Relaja el SOP permitiendo solicitudes controladas entre orígenes. | Su configuración incorrecta expone datos sensibles al autorizar dominios no confiables. |

### HTTPS, TLS y gestión de certificados

**Evolución del protocolo: De SSL a TLS 1.3**

Secure Sockets Layer (SSL) y su sucesor moderno, Transport Layer Security (TLS), se desarrollaron para crear canales de comunicación privados entre un cliente y un servidor. Debido al descubrimiento continuo de vulnerabilidades criptográficas complejas, estos protocolos han sufrido una evolución estricta:

| **Protocolo** | **Estado Normativo** | **Características y Vulnerabilidades** |
| --- | --- | --- |
| SSL 2.0 / 3.0 | Obsoleto y Prohibido | Vulnerable a ataques estructurales graves como POODLE. |
| TLS 1.0 / 1.1 | Obsoleto y Prohibido | Cifrados débiles, vulnerable a ataques como BEAST y degradaciones. |
| TLS 1.2 | Aceptable con cifrados robustos | Soporta AEAD (ej. GCM, CCM) y SHA-256, pero permite cifrados heredados débiles. |
| TLS 1.3 | Recomendado / Nuevo Estándar | Elimina el intercambio RSA estático; admite secreto hacia delante con (EC)DHE y permite 0-RTT en ciertas reanudaciones, con riesgo de repetición. |

SSL y TLS 1.0/1.1 están obsoletos. En sistemas públicos debe utilizarse una configuración acorde con los requisitos de seguridad aplicables y las guías criptográficas vigentes, priorizando versiones y algoritmos robustos. El perfil del NIST SP 800-52 Rev. 2 se dirige a sistemas federales estadounidenses; no equivale por sí mismo a una obligación jurídica del ENS español.

La versión **TLS 1.3** representa un salto arquitectónico masivo. Su principal hito es la eliminación del intercambio de claves basado en RSA estático a favor de algoritmos efímeros (como Diffie-Hellman efímero o ECDHE), lo que garantiza el **Perfect Forward Secrecy (PFS)**. Además, optimiza el rendimiento reduciendo los viajes de ida y vuelta (round-trips) necesarios en el saludo inicial (handshake), permitiendo incluso la reanudación de sesión en cero viajes (0-RTT).

### Infraestructura de Clave Pública (PKI) y Gestión de Certificados

**Automatización y Ciclo de Vida Moderno**

Históricamente, los certificados tenían vigencias de varios años, lo que propiciaba descuidos y caídas de servicio por expiración. La tendencia industrial actual es reducir el período de validez para minimizar la ventana de exposición en caso de compromiso de la clave. De hecho, a partir de marzo de 2026, la duración máxima permitida de los certificados SSL/TLS públicos se reduce a 200 días.

Esta reducción obliga a las organizaciones a abandonar la gestión manual y adoptar el estándar **ACME (Automated Certificate Management Environment)**. ACME (utilizado por entidades como Let's Encrypt) permite al servidor solicitar, validar, instalar y renovar certificados de forma desatendida mediante mecanismos de desafío-respuesta (como DNS-01 o HTTP-01).

**Fuentes:** [Internet Society: historia de Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/); [CERN: nacimiento de la Web](https://home.cern/science/computing/birth-web); [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034), [RFC 4033](https://www.rfc-editor.org/rfc/rfc4033), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111), [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112), [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113), [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114), [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996). Desarrollo propio.
