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

**Fuentes:** [Internet Society: historia de Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/); [CERN: nacimiento de la Web](https://home.cern/science/computing/birth-web); [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034), [RFC 4033](https://www.rfc-editor.org/rfc/rfc4033), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111), [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112), [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113), [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114), [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996). Desarrollo propio.
