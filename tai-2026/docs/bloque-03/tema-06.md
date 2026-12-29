# Tema 6. Arquitecturas cliente-servidor, multicapas y servicios web

**Programa:** componentes y operación del modelo cliente/servidor y multicapas, arquitecturas de servicios web y protocolos asociados.

## 1. Sistemas distribuidos y cliente-servidor

El modelo cliente-servidor asigna papeles a procesos que cooperan. El cliente solicita un servicio y el servidor lo proporciona mediante protocolo. Un navegador consume HTTP; un cliente de correo consulta IMAP; una herramienta de administración consulta un SGBD. Un proceso puede ser servidor frente a un cliente y cliente frente a otro servicio. No se define por potencia de hardware ni por ubicación: ambos pueden ejecutarse en una misma máquina utilizando sockets locales.

En sistemas centralizados, una máquina concentra procesamiento y terminales muestran información. En cliente-servidor se distribuye responsabilidad. Un cliente pesado realiza parte relevante de lógica y necesita instalación/actualización local; uno ligero delega procesamiento y almacenamiento al servidor, aunque un navegador actual puede ejecutar lógica compleja. Peer-to-peer reparte papeles entre pares, sin exigir un servidor central para todas las operaciones. Un modelo híbrido combina descubrimiento o coordinación central con intercambio directo.

Una conexión identifica extremos mediante direcciones y puertos, o mecanismos equivalentes. El protocolo define formato, significado, secuencia y respuestas. La interoperabilidad necesita que ambas partes acuerden el contrato: un servicio JSON debe distinguir campos obligatorios, tipos, unidades y versión; aceptar cualquier texto no convierte a dos aplicaciones en interoperables. La ubicación física puede ser transparente para el cliente, pero la red introduce latencia, pérdidas, particiones y fallos parciales. Una llamada remota puede ejecutarse aunque el cliente no reciba respuesta.

## 2. Componentes y recorrido de una solicitud

Supongamos una sede que permite consultar expediente desde navegador. El nombre se resuelve mediante DNS; el cliente abre conexión al servidor o proxy y establece TLS; envía solicitud HTTP. Un balanceador recibe tráfico, elige instancia disponible, puede terminar TLS según arquitectura y reenvía. El servidor web entrega estáticos o deriva al servidor de aplicaciones. Middleware autentica, autoriza, valida, enruta y registra una correlación. Controlador llama servicio de negocio, repositorio ejecuta consulta parametrizada mediante conexión de pool y SGBD devuelve resultados. Se transforma a DTO, serializa y retorna con código y cabeceras. El navegador renderiza.

```text
Navegador -> DNS: resolver nombre
Navegador -> Proxy: TLS, HTTP
Proxy -> Aplicacion: peticion
Aplicacion -> BD: consulta parametrizada
BD -> Aplicacion: filas
Aplicacion -> Proxy: HTTP y representacion
Proxy -> Navegador: respuesta
```

TLS no debe desaparecer en la red interna sin evaluar riesgo; puede haber nueva conexión TLS desde proxy al backend. Autenticación identifica a usuario o servicio y autorización determina operaciones. Sesión guarda estado lógico de conversación; conexión TCP conserva estado de transporte. Un usuario puede tener varias conexiones, y una conexión transportar solicitudes distintas. No se usa un campo global de servidor para identificar a usuario de la petición. El pool de conexiones a base amortiza coste de establecer nuevas; una conexión ocupada debe devolverse oportunamente.

Un servidor concurrente puede usar hilos por petición, pools, eventos no bloqueantes o procesos. Concurrencia permite progresar varias tareas; paralelismo realiza simultáneamente en recursos distintos. Bloquear un hilo mientras espera una consulta reduce capacidad si pool es limitado. Un servidor asíncrono puede multiplexar I/O, pero el cálculo intensivo necesita CPU y límites. Saturar base con peticiones concurrentes ilimitadas da mayor latencia, timeouts y cascada de errores.

## 3. Dos, tres y n capas

Dos niveles: cliente se comunica directamente con servidor de datos o servicio. Un cliente de escritorio puede acceder directamente a SGBD. Ventaja: simplicidad y baja cantidad de saltos; limitaciones: distribución de credenciales, reglas repetidas e incompatibilidad al cambiar esquema. Tres capas separan presentación, negocio y datos. Cliente llama aplicación, que autoriza y aplica reglas antes de acceder a base. Esta separación facilita centralizar actualizaciones, pero requiere operar más componentes.

Una capa (layer) es separación lógica de responsabilidades; un nivel de despliegue (tier) es separación física o de proceso. Una aplicación con tres capas Java en un solo proceso y base separada tiene tres capas lógicas aunque dos niveles de despliegue. Una arquitectura n-tier puede incorporar API gateway, servicio de identidad, caché, colas, procesamiento de archivos, almacenamiento y otros servicios. No duplicar capas sin necesidad: cada salto cuesta latencia, observabilidad y mantenimiento.

Patrones: MVC organiza interfaz; arquitectura hexagonal sitúa dominio tras puertos e implementa adaptadores de entrada/salida; clean architecture dirige dependencias hacia reglas de dominio. Un monolito modular empaqueta módulos cohesivos en un artefacto. SOA organiza funcionalidades reutilizables como servicios con contratos, a veces intermediados por ESB. Microservicios favorecen capacidades de negocio independientes y despliegues separados; datos y consistencia se distribuyen. No son obligatorios ante cualquier escala.

| Modelo | Ventaja | Riesgo |
|---|---|---|
| Dos niveles | Simplicidad | Cliente ligado a esquema y permisos |
| Tres capas | Reglas centrales | Operación adicional del servidor |
| Monolito modular | Transacciones locales y despliegue simple | Crecimiento de acoplamiento si mal modularizado |
| SOA | Integración heterogénea | Dependencia del bus o gobierno central |
| Microservicios | Evolución y escalado selectivos | Fallos parciales y transacciones distribuidas |

## 4. Escalabilidad, disponibilidad y rendimiento

Escalado vertical añade CPU, RAM o capacidad a un nodo. Horizontal añade nodos y necesita repartir carga. Un balanceador L4 opera sobre transporte, uno L7 toma decisiones de protocolo de aplicación como host/ruta. Round robin distribuye por turnos; least connections considera conexiones activas; hash por clave puede mantener afinidad. Una sesión anclada a servidor (sticky) simplifica estado local pero dificulta recuperación y reparto. Llevar sesión a almacén compartido o diseñar servicios sin estado conversacional local favorece réplicas; las operaciones siguen teniendo datos persistentes.

Alta disponibilidad reduce tiempo de interrupción, no significa cero pérdida. Health checks distinguen si instancia vive y si está preparada para tráfico; una prueba excesivamente profunda puede amplificar fallos de dependencias. Readiness false evita envío de tráfico mientras arranca. La observabilidad combina registros, métricas y trazas distribuidas. Una petición debe llevar identificador de correlación no sensible; una traza enlaza spans por componente. Métricas p50, p95 y p99 describen distribución, no promedio aislado. Errores, tasa de solicitudes, saturación y latencia informan decisiones.

Ejemplo: una petición consume 25 ms de gateway, 80 ms de aplicación, 120 ms base y 30 ms de red agregada. Si pasos son secuenciales, total aproximado 255 ms; optimizar 10 ms gateway no resuelve 120 ms base. Dos dependencias independientes de 90 y 140 ms, invocadas en paralelo ideal, contribuyen aproximadamente 140 ms en vez de 230, pero compiten por capacidad. Ley de Little L=lambda*W: en régimen estable 200 solicitudes/s con tiempo medio 0,25 s implica unas 50 solicitudes simultáneas de media. No dimensionar pool solo con media: considerar picos, variabilidad, dependencias.

Cache almacena resultados temporales. Cache-aside lee caché y, ante fallo, consulta base y rellena. Write-through actualiza caché al escribir según implementación. TTL limita validez, invalidación elimina dato obsoleto. Un dato sensible debe particionarse por autorización o no cachearse. Un reverse proxy protege/orquesta servidores, un forward proxy actúa en nombre de clientes. CDN distribuye contenido cerca de usuarios; no almacenar respuestas personales públicamente.

Los timeouts limitan espera. Reintento con backoff exponencial y jitter reduce sincronización de clientes, pero no debe duplicar operaciones no idempotentes. Circuit breaker corta temporalmente llamadas a servicio degradado. Bulkhead limita recursos por dependencia para aislar fallos; rate limiting controla volumen; backpressure impide que productores superen capacidad de consumidores. Una cola no elimina límite de capacidad: si entran 100 mensajes/s y se procesan 80/s, crece 20/s (1.200 por minuto) mientras se mantenga diferencia.

## 5. Comunicación síncrona y asíncrona

En comunicación síncrona el llamador espera resultado de la operación, aunque implementación de I/O sea asíncrona. En comunicación desacoplada mediante mensajes, productor publica y consumidor procesa posteriormente. Una cola de trabajo reparte mensajes entre consumidores; publicación/suscripción permite varios interesados en un evento según suscripción. Un broker como RabbitMQ o una plataforma de eventos como Kafka difieren en persistencia, orden, confirmación y modelo de consumo. No son intercambiables en todos los requisitos.

Entrega at-most-once evita repetición a costa de posible pérdida; at-least-once permite duplicados y exige consumidor idempotente; exactly-once necesita garantías acotadas a una plataforma/transacción y no implica efectos externos únicos por arte de magia. Si consumidor actualiza BD y falla antes de confirmar mensaje, podría recibirlo de nuevo. Registrar identificador de evento procesado con restricción única en la misma transacción de modificación evita aplicar dos veces bajo condiciones adecuadas.

Outbox transaccional guarda cambio de negocio y evento en la misma base, luego publicador independiente extrae eventos. Una saga coordina pasos locales mediante eventos u orquestador y compensaciones, que no son rollback global: cancelar una reserva puede tener consecuencias propias. Consistencia eventual permite convergencia tras retraso y no significa que se renuncie a toda validez. El teorema CAP se refiere a imposibilidad de garantizar simultáneamente consistencia linealizable y disponibilidad en presencia de partición en un sistema distribuido; no es una lista de tres opciones permanentes en ausencia de partición.

## 6. HTTP, recursos y contratos REST

HTTP es protocolo de aplicación petición/respuesta. La semántica se mantiene entre versiones: HTTP/1.1 utiliza mensajes con formato textual de cabeceras y conexión sobre TCP, HTTP/2 multiplexa streams mediante frames binarios normalmente sobre TCP, HTTP/3 usa QUIC sobre UDP. HTTPS es HTTP protegido por TLS. TLS autentica normalmente servidor mediante certificados, protege confidencialidad e integridad en tránsito y puede autenticar cliente con mTLS; no sustituye autorización funcional ni protege datos almacenados.

Una URI identifica recurso. URL proporciona una forma de localizarlo. En ejemplo https://sede.example/expedientes/17?vista=breve, esquema https, host sede.example, ruta /expedientes/17 y query vista=breve. Fragmento tras # se procesa normalmente en cliente y no se envía en solicitud HTTP. Content-Type describe representación enviada; Accept indica representaciones deseadas. Authorization transmite credenciales según esquema; Cache-Control expresa reglas de caché. Los nombres de cabecera son insensibles a mayúscula.

REST (Representational State Transfer) es estilo arquitectónico, no protocolo. Sus restricciones incluyen cliente-servidor, stateless, cacheable, interfaz uniforme, sistema por capas y code-on-demand opcional. Stateless significa que cada solicitud contiene contexto necesario para procesarla, no que servidor no guarde datos. La interfaz uniforme identifica recursos, los manipula mediante representaciones, mensajes autodescriptivos y enlaces/acciones hipermedia (HATEOAS) como restricción de REST pleno. Una API HTTP con JSON puede no cumplir todas esas propiedades.

| Método | Significado habitual | Seguro | Idempotente |
|---|---|---|---|
| GET | Obtener representación | Sí | Sí |
| HEAD | Como GET sin contenido de respuesta | Sí | Sí |
| POST | Procesamiento según recurso | No | No por definición |
| PUT | Crear/reemplazar estado de recurso identificado | No | Sí |
| PATCH | Modificación parcial | No | No garantizado |
| DELETE | Eliminar asociación al recurso | No | Sí |
| OPTIONS | Consultar opciones | Sí | Sí |

Seguro en HTTP significa no solicitar cambio de estado, no que la respuesta esté libre de riesgos. Idempotencia significa que repetir idéntica solicitud tiene efecto pretendido equivalente a una sola, no misma respuesta: DELETE puede devolver 204 primero y 404 después. Una operación POST que crea expediente podría usar una clave de idempotencia asociada a usuario y contenido; no se debe reintentar sin saber garantías. GET no debe utilizarse para cambiar estado porque cachés, lectores y prefetch pueden invocarlo.

Códigos 1xx informativos, 2xx éxito, 3xx redirección/caché, 4xx error relativo a petición, 5xx fallo servidor. 200 OK, 201 Created (Location cuando procede), 202 Accepted (tarea aceptada no completada), 204 No Content, 304 Not Modified; 400 error de petición, 401 falta de credencial válida, 403 rechazo por permisos, 404 no hallado, 409 conflicto, 412 precondición fallida, 415 tipo no soportado, 422 contenido semánticamente no procesable, 429 demasiadas solicitudes; 500 fallo interno, 502 respuesta inválida gateway, 503 indisponibilidad, 504 timeout gateway.

```http
GET /api/expedientes/17 HTTP/1.1
Host: sede.example
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json
ETag: "v3"
Cache-Control: private, no-cache

{"id":17,"estado":"abierto"}
```

El ejemplo omite detalles de transporte y longitud de mensaje. ETag identifica versión de representación. If-None-Match: "v3" en consulta permite 304 si no cambió. If-Match: "v3" en modificación protege frente a pérdida de actualización si servidor evalúa precondición atómicamente; si otro usuario generó v4, servidor responde 412. Cache-Control no-cache permite almacenar sujeto a revalidación; no-store pide no almacenar; private impide uso por cachés compartidas. Un CDN no debe servir datos de un usuario a otro.

OpenAPI describe rutas, esquemas, parámetros, respuestas y seguridad de APIs HTTP de forma legible por herramientas, en JSON/YAML. Puede generar documentación, clientes y stubs; no garantiza implementación correcta ni sustituye pruebas de contrato. Versionado de API puede usar ruta /v1, cabecera o media type; añadir campo opcional suele ser menos disruptivo que quitar un campo o cambiar su significado. Documentar paginación, límites y deprecación.

## 7. SOAP, WSDL, XML y alternativas

SOAP es protocolo/marco de mensajería basado en XML. Un mensaje contiene Envelope, Header opcional y Body obligatorio; Fault representa error con estructura definida. SOAP 1.1 y 1.2 difieren en namespace y detalles HTTP/media type. Puede utilizar HTTP como transporte, aunque SOAP no es sinónimo de HTTP. WSDL describe interfaz, operaciones, mensajes/tipos, bindings y endpoints de servicios (WSDL 1.1 usa portType, binding, service/port; 2.0 cambia terminología). XSD describe estructuras XML y restricciones. UDDI fue especificación de registros de servicios, menos presente en desarrollos actuales.

```xml
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope">
  <s:Body>
    <m:consulta xmlns:m="urn:ejemplo:expedientes">
      <m:id>17</m:id>
    </m:consulta>
  </s:Body>
</s:Envelope>
```

Es un mensaje SOAP 1.2 didáctico; el servicio receptor debe pactar operación y esquema. WS-Security especifica mecanismos de seguridad de mensajes, como firmas y tokens, diferentes de protección solo a nivel TLS. Una firma XML puede sobrevivir a intermediarios según diseño y validación; gestionar canonicalización, referencias, confianza y ataques de envoltura requiere bibliotecas robustas. WS-Addressing define información de direccionamiento; WS-ReliableMessaging aborda entrega fiable con su semántica. No todos los servicios SOAP implementan todas las extensiones WS-*.

REST/HTTP suele usar JSON ligero y semántica uniforme; SOAP formaliza mensajería XML y contratos detallados. Ninguno es intrínsecamente seguro si no se configuran autenticación y permisos. gRPC facilita RPC mediante contratos .proto, serialización binaria Protocol Buffers y transporte HTTP/2 habitual, con llamadas unary y streaming cliente, servidor o bidireccional. GraphQL permite solicitar campos específicos según esquema y resolver consultas/mutaciones; controlar profundidad/complejidad y autorización por resolver. WebSocket permite canal bidireccional persistente; Server-Sent Events permite eventos de servidor hacia cliente sobre HTTP. No son sustitutos automáticos de CRUD.

## 8. Caso práctico de integración y fallos

Una unidad recibe solicitud y genera justificante firmado mientras notifica a otro servicio. La petición POST crea expediente en la base con id, estado y evento outbox; el commit termina transacción local y responde 201 si expediente se creó, o 202 si solo se aceptó trabajo futuro. Un worker firma y actualiza estado utilizando identificador de operación. Si el servicio de firma tarda más del plazo, reintenta con control de duplicados; la UI consulta estado mediante GET. No mantener transacción de base abierta mientras espera operación remota larga. Si la firma no se completa, estado PENDIENTE_FIRMA o ERROR se documenta y se posibilita recuperación. Una notificación no se confunde con que el documento se haya leído; el estado debe reflejar evidencias reales.

Para diagnosticar 504 revisar trace: gateway envió petición, backend bloqueado en pool de BD, saturación de conexiones correlacionada con consultas lentas. Aumentar timeout indiscriminadamente puede empeorar saturación. Investigar plan, limitar concurrencia y fijar presupuesto de tiempo extremo a extremo. Si devuelve 502, revisar si upstream terminó conexión o respuesta no válida; si 503, capacidad/readiness o mantenimiento. El cliente debe informar error sin repetir automáticamente una creación cuando desconoce efecto.

## 9. Autoevaluación razonada

- ¿Capa y nivel físico son sinónimos? No, una capa es lógica.
- ¿HTTP stateless impide almacenar expedientes? No, se refiere al contexto de solicitudes.
- ¿DELETE es idempotente aunque devuelva códigos diferentes? Sí.
- ¿202 significa completado? No, aceptado para procesamiento.
- ¿Qué diferencia SOAP y WSDL? Mensajería y descripción del servicio.
- ¿Por qué un reintento puede duplicar un pago o alta? El servidor pudo completar antes de perder respuesta.
- ¿Un balanceador L7 interpreta ruta HTTP? Puede hacerlo, a diferencia de L4.
- ¿Para qué ETag e If-Match? Control de precondición sobre versión de representación.
- ¿Una cola resuelve un desequilibrio permanente entre llegada y consumo? No, backlog sigue creciendo.

## Laboratorio. Diseño de un servicio tolerante a fallos

Una aplicación recibe trámites y permite adjuntar documento. El requisito es registrar una solicitud una sola vez aunque la conexión móvil se corte, y permitir al usuario consultar su estado. Elegimos POST /solicitudes para creación, GET /solicitudes/{id}, y si se admite cancelación, una transición explícita autorizada. El cliente envía Idempotency-Key aleatoria por intento lógico, y el backend vincula clave a usuario, endpoint y huella de contenido. Si se repite con mismo contenido, recupera resultado de operación ya registrada; si se reutiliza con contenido distinto, devuelve conflicto según contrato. La clave no debe sustituir autenticación ni durar indefinidamente sin política de retención.

### Secuencia y semántica de fallos

El backend inicia transacción al crear solicitud, reserva clave única y persiste solicitud y outbox. Tras commit responde 201 Location: /solicitudes/42. Si se pierde respuesta pero commit ocurrió, repetir misma clave no crea segunda fila. Si la primera transacción falló antes de confirmar, la nueva petición puede realizar creación. Si la primera sigue en ejecución, contrato debe distinguir en progreso/respuesta de conflicto temporal. Deben probarse dos peticiones simultáneas con misma clave y dos con claves diferentes. Si no se almacena resultado de forma atómica, existe ventana entre efecto y registro de clave.

Procesamiento documental puede ser asíncrono: aceptar expediente, estado PENDIENTE_VALIDACION, cola worker, inspección de tipo y firma y transición VALIDADO o REQUIERE_REVISION. No responder que está validado antes de terminar. El worker procesa eventos al menos una vez, registra id procesado en misma transacción de cambio, y confirma mensaje después. Publicador outbox puede repetir evento; consumidor idempotente evita duplicación. Si el servicio de firma externo es no idempotente, se necesita su identificador de operación o mecanismo de conciliación antes de repetir. La idempotencia local no garantiza efectos externos únicos.

### Cache, concurrencia y versionado

La consulta GET devuelve ETag basado en versión de representación. Cliente que posee versión "v5" solicita If-None-Match: "v5", servidor puede responder 304 sin cuerpo nuevo. Un cambio usa If-Match: "v5" y autorización; si actualización concurrente produce v6, la vieja se rechaza 412. El backend debe comparar dentro de operación atómica, no leer versión antes y actualizar sin condición. Con autorización, una respuesta 304 revela existencia de versión; se verifica acceso igualmente. La caché compartida no usa únicamente clave ruta cuando contenido depende de identidad/idioma. Vary: Accept-Language indica variaciones por idioma cuando se negocia representación; la privacidad requiere controles separados.

La versión v1 del contrato incluye id y estado; en v2 se desea introducir datos de validación. Añadir campo opcional puede conservar clientes antiguos tolerantes a extensiones, pero ciertos consumidores validan exactitud estricta. Eliminar estado o cambiar significado de ABIERTO rompe contrato. Probar consumidor antiguo y nuevo, anunciar deprecación y observar uso. Los esquemas OpenAPI permiten generar mocks para pruebas de consumidor y verificar que proveedor cumple contrato; no garantizan semántica de negocio. Los mensajes de eventos también necesitan versiones y compatibilidad.

### Dimensionado cuantitativo

Un servicio soporta 400 peticiones por segundo y espera media de 150 ms. Según Little, simultaneidad media aproximada 60. Si un pico duplica llegada y aumenta tiempo a 300 ms, simultaneidad sería 240 si el régimen se estabiliza; capacidad de 80 hilos bloqueantes no alcanza. Aumentar hilos hasta 240 no asegura solución si todos esperan un pool de 20 conexiones. Se mide qué fracción usa base y duración de transacción. Si cada petición exige una conexión durante 25 ms de media, 400/s implican 10 conexiones ocupadas en promedio; 20 podrían ser razonables pero hay variabilidad, otras cargas y límites del SGBD. No convertir cálculo medio en garantía de percentil ni límite exacto.

Disponibilidad objetivo 99,95% en un mes de 30 días equivale a 0,0005*43.200 = 21,6 minutos de indisponibilidad permitida si indicador es tiempo. Si dos componentes necesarios en serie tienen 99,9% cada uno y fallos independientes, disponibilidad conjunta ideal =0,999²=99,8001%, inferior a ambos. Si se duplican instancias independientes de mismo nivel con 99,9%, probabilidad de las dos caídas a la vez =0,001², disponibilidad ideal 99,9999%; independencia rara vez se cumple plenamente debido a recursos comunes (red, energía, DNS, código, base). El diseño evalúa dominios de fallo, no solo número de réplicas.

### Interpretación de tecnologías

SOAP puede ser necesario si un sistema existente publica WSDL y exige firma de mensaje, por ejemplo interoperabilidad específica. Un adaptador traduce DTO REST a esquema SOAP, correlaciona errores y no expone XML interno a UI sin necesidad. Un bus puede agregar políticas, transformación y routing, pero crea otro componente crítico. gRPC facilita comunicación entre microservicios con contratos tipados y streaming cuando infraestructura lo admite; no hay necesidad de cambiar API pública JSON solo por disponer de gRPC interno. GraphQL puede reducir sobreobtención si cliente necesita composiciones variables, pero requiere controlar resolución N+1, coste de consultas y permisos de campos. Elegir protocolo por partes, participantes y garantías.


## Profundización. Protocolos, integración y errores frecuentes

### Negociación de representación y seguridad del canal

El servidor puede ofrecer JSON o XML. Accept: application/json expresa preferencia; Content-Type: application/json describe cuerpo. Si la petición lleva tipo de contenido no soportado, 415; si ningún formato de respuesta aceptable está disponible, 406 según semántica y política. Content-Encoding comunica codificación aplicada, como gzip, mientras Transfer-Encoding de HTTP/1.1 describe transferencia por salto; no confundir con tipo MIME. HTTP/2 y HTTP/3 tienen encuadre propio, no trasladan exactamente mecanismos del mensaje de HTTP/1.1. La compresión puede reducir ancho de banda pero consumir CPU; en datos secretos mezclados con contenido controlable puede requerir consideración de riesgos de canal lateral.

TLS establece claves de sesión y protege canal. Certificado X.509 asocia clave pública e identidad conforme a cadena de confianza. Cliente verifica nombre, vigencia y confianza; usar conexión cifrada a atacante no proporciona autenticación legítima. mTLS añade certificado de cliente para autenticar dispositivo/servicio según política. La terminación TLS en proxy deja al proxy acceso a contenido; los enlaces internos se protegen según fronteras. TLS 1.3 es protocolo vigente, RFC 9846 actualiza especificación original RFC 8446 según RFC Editor en la fecha de consulta. HTTPS no valida que un usuario pueda acceder al expediente solicitado. Un proxy debe aceptar cabeceras Forwarded/X-Forwarded-For solo de proxies confiables, pues cliente puede enviarlas arbitrariamente.

OAuth 2.0 define delegación de autorización; OpenID Connect añade capa de identidad. Un cliente puede recibir access token para invocar API, pero debe distinguirlo de ID token dirigido al cliente. El flujo Authorization Code con PKCE se utiliza en escenarios apropiados y evita ciertos riesgos de interceptación de código. Un token no se acepta solo porque tiene aspecto de JWT: validar firma, algoritmo permitido, audiencia, emisor, vigencia y permisos conforme a perfil. Revocación y expiración requieren diseño. Entre servicios puede usarse identidad de carga de trabajo, mTLS o credenciales de cliente según arquitectura. Gestionar rotación, confianza y privilegios mínimos.

### Ejercicio de contratos y errores

Una API de documentos recibirá un adjunto. POST /documentos devuelve 201 si el documento se registra; si el procesamiento antivirus/firma aún no concluye puede indicar estado pendiente o devolver 202 para operación aceptada según diseño. Si tipo de contenido global no admitido 415; si excede tamaño 413 Content Too Large; si falta autenticación válida 401 con desafío según contexto; si documento es visible pero operación no permitida 403; si versión anterior en If-Match no cumple 412; si la transición de estado entra en conflicto con regla 409. No devolver 200 con {"error":true} para todos los fallos sin contrato, pues clientes, cachés y observabilidad pierden semántica.

Para redirección, 301/302 históricamente pueden cambiar POST a GET en ciertos clientes; 303 expresa que se obtenga otro recurso mediante GET/HEAD según contexto; 307/308 preservan método. 304 no es redirección de navegación sino respuesta a petición condicional. Un cliente que sigue redirecciones a orígenes distintos debe cuidar credenciales. Las respuestas de error pueden utilizar Problem Details (RFC 9457, application/problem+json) para código, tipo, título, estado, detalle e instancia según contrato, sin filtrar stack trace. Id de correlación no debe contener información personal.

### API gateway y bus

Gateway centraliza autenticación técnica, routing, cuotas y transformación; no debe concentrar todas las reglas de negocio ni sustituir autorización en servicio destino. Un service mesh gestiona comunicación entre servicios, identidades, mTLS y telemetría mediante infraestructura; no define contrato funcional. Un ESB puede transformar formatos y orquestar flujos, pero si es cuello común afecta disponibilidad y evolución. Un BFF (backend for frontend) adapta API a necesidades de web/móvil sin duplicar reglas centrales. Cada intermediario añade punto de fallo y latencia; implementar si mejora un requisito concreto.

La integración por archivos (CSV/XML firmado depositado en almacenamiento seguro) puede ser asíncrona por lotes, adecuada para sistemas heredados sin API en tiempo real. Debe pactar esquema, encoding, nombre, atomicidad de publicación (no leer fichero incompleto), firma/hashes, acuse, reenvíos y reconciliación. Una API no elimina necesidad de integridad de extremo a extremo. En mensajería, un offset identifica posición en partición de log según plataforma; no significa orden global de todos eventos. Para mantener orden por expediente se usa clave de partición y consumidor correspondiente sin asumir orden entre expedientes. Un consumidor que procesa en paralelo debe preservar orden de aquellos eventos que lo requieren o diseñar transiciones tolerantes.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_6](https://github.com/gabrilov/tai/blob/main/md/b3_6.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Seguridad por segmentación

**Concepto y propósito fundamental**

La segmentación de red es la práctica de dividir lógicamente o físicamente una red informática corporativa en varias subredes más pequeñas y aisladas, a menudo denominadas zonas o segmentos. Cada uno de estos segmentos actúa como una red reducida y autónoma, regida por sus propias reglas, listas de control de acceso (ACL) y políticas de firewall.

El propósito primordial de esta división en el contexto de las arquitecturas multicapa es **limitar la propagación de las brechas de seguridad**, mitigando específicamente el denominado **movimiento lateral**. En una red plana tradicional, si un atacante compromete un nodo, tiene vía libre para infiltrarse en toda la infraestructura. Al implementar la segmentación, la brecha queda contenida dentro del segmento inicial, salvaguardando los sistemas críticos y proporcionando tiempo a los administradores para responder a la amenaza.

**Tipología y tecnologías de segmentación**

Dependiendo de la criticidad del sistema y la complejidad de la infraestructura, las organizaciones emplean distintos niveles y métodos de segmentación:
- **Segmentación Física:** Consiste en mantener infraestructura, cableado, enrutadores y conmutadores totalmente dedicados y separados para diferentes áreas. Es la variante más segura, pero también la más costosa y menos escalable.
- **Segmentación Lógica (VLAN):** Es el método más extendido. Utiliza Redes de Área Local Virtuales (VLAN) creadas mediante la configuración del software de los conmutadores (switches) sobre la misma infraestructura física. Permite crear dominios de transmisión independientes de forma flexible y económica.
- **Microsegmentación (SDN):** Representa la evolución hacia políticas de seguridad de alta granularidad. Al apoyarse en Redes Definidas por Software (SDN), aplica controles y aislamiento a nivel de la carga de trabajo, contenedor o aplicación individual. De este modo, aunque dos máquinas virtuales operen dentro de la misma capa de aplicación o la misma VLAN, su comunicación queda restringida, anulando drásticamente el movimiento lateral.
- **Air Gaps (Redes Aisladas):** Nivel extremo donde no existe ningún tipo de conexión física ni lógica con redes externas o internas. Se reserva para infraestructuras militares, gubernamentales o sistemas de control industrial críticos.

**Beneficios operativos y de cumplimiento**

Más allá de la fortificación contra amenazas activas, un esquema de segmentación bien planificado aporta ventajas operativas y regulatorias determinantes:
- **Reducción de la superficie de ataque:** Cada segmento minimiza la cantidad de puntos finales y servicios expuestos; las vulnerabilidades de un área (por ejemplo, dispositivos IoT comprometidos) no comprometen al sistema de forma global.
- **Cumplimiento normativo estricto:** Facilita la superación de auditorías. Normativas como PCI DSS (datos de tarjetas de pago), HIPAA (datos de salud) o RGPD imponen aislar de forma estricta los sistemas que procesan datos regulados del resto de la red corporativa general.
- **Rendimiento y eficiencia (Optimización de red):** Al dividir los dominios, se localiza el tráfico de transmisión (broadcast), se evitan congestiones o tormentas de red y se garantiza que el ancho de banda se asigne de manera más fluida.
- **Alineación con el Modelo Zero Trust (Confianza Cero):** La segmentación es un requisito inexcusable para establecer un marco de Confianza Cero, donde se exige que ningún tráfico, ni interno ni externo, sea considerado seguro por defecto.

### WSDL: descripción del servicio

**Evolución: Diferencias entre WSDL 1.1 y WSDL 2.0**

La versión original WSDL 1.1 (publicada como Nota W3C en 2001) logró una adopción masiva en la industria como estándar de facto, en conjunción con SOAP. Posteriormente, el W3C estandarizó el lenguaje con la recomendación de **WSDL 2.0** en 2007, que introdujo cambios conceptuales y semánticos muy profundos respecto a su predecesor. 

Además de una simplificación general y un mejor soporte para servicios web estilo REST (permitiendo el enlace con todos los métodos HTTP como GET, PUT, DELETE, y no solo POST), WSDL 2.0 modificó la nomenclatura central de la arquitectura para hacerla más intuitiva:

| Característica / Elemento | WSDL 1.1 | WSDL 2.0 |
| --- | --- | --- |
| Colección de operaciones | `<portType>` | `<interface>` |
| Punto de acceso de red | `<port>` | `<endpoint>` |
| Definición de datos | `<message>` | Eliminado (uso directo de XML Schema) |

A pesar de las mejoras técnicas de la versión 2.0, la versión 1.1 de WSDL sigue siendo la más extendida y soportada en los marcos de desarrollo y herramientas empresariales consolidadas.

### UDDI: registro y descubrimiento de servicios

**Interfaces de operación (APIs)**

Para interactuar con el registro, la especificación UDDI proporciona un conjunto de llamadas a procedimientos programados como mensajes SOAP, agrupados en varias Interfaces de Programación de Aplicaciones (APIs). 

Las dos interfaces primarias son:

1. **Inquiry API (Interfaz de Consulta):**
   Utilizada por los consumidores para buscar y localizar servicios. Emplea patrones de búsqueda (browse) mediante métodos como `find_business`, `find_service` o `find_tModel`; y patrones de profundización (drill-down) mediante métodos como `get_businessDetail` o `get_bindingDetail` para obtener el XML completo del registro.

2. **Publishing API (Interfaz de Publicación):**
   Utilizada por los proveedores para crear, modificar o eliminar sus entradas en el registro. Requiere autenticación e incluye métodos transaccionales como `get_authToken`, `save_business`, `save_service` y `delete_binding`.

Además de estas, las versiones modernas de UDDI (v3.0) incorporan APIs avanzadas para suscripción (notificación de cambios), replicación entre nodos de directorio, transferencia de custodia y control de seguridad.

### WebSockets: comunicación bidireccional y casos de uso

**Comparativa con HTTP y Casos de Uso**

En contraste con las llamadas REST tradicionales (basadas en técnicas de sondeo continuo o Long Polling para emular inmediatez), WebSockets reduce enormemente la latencia y el uso de ancho de banda al eliminar las cabeceras HTTP en cada mensaje enviado.

| Característica | HTTP Tradicional (REST) | WebSockets |
| --- | --- | --- |
| Modelo de comunicación | Petición-Respuesta (Half-Duplex) | Bidireccional simultáneo (Full-Duplex) |
| Iniciativa | Siempre iniciada por el cliente | Cliente y Servidor pueden iniciar envíos |
| Conexión | Múltiples peticiones | Persistente sobre una única conexión TCP |
| Sobrecarga de transporte | Alta (cabeceras repetidas) | Muy baja (tras el handshake inicial) |

**Casos de uso idóneos:**
Debido a sus características, WebSockets es la arquitectura preferida para sistemas distribuidos y aplicaciones de alta interactividad, destacando:
- **Aplicaciones en tiempo real:** Sistemas de mensajería instantánea y salas de chat.
- **Juegos multijugador online:** Donde la latencia mínima es un requisito crítico.
- **Finanzas y telemetría:** Paneles de visualización (dashboards) con actualizaciones en vivo de cotizaciones bursátiles (tickers) o lectura constante de sensores IoT.
- **Colaboración en vivo:** Herramientas de ofimática (ej. edición colaborativa de documentos) o pizarras virtuales interactivas.

### XML: características, estructura y validación

**Concepto y características de XML**

El lenguaje XML (eXtensible Markup Language) es un metalenguaje de marcado estandarizado por el World Wide Web Consortium (W3C). Derivado del estándar SGML (Standard Generalized Markup Language), su propósito principal es definir un conjunto de reglas para la codificación de documentos en un formato que sea simultáneamente legible por humanos y procesable por máquinas.

A diferencia del lenguaje HTML, que posee un conjunto predefinido de etiquetas orientadas a la presentación visual de los datos, XML es un lenguaje **extensible**. Esto significa que no tiene etiquetas predefinidas; en su lugar, proporciona los mecanismos lógicos para que los desarrolladores y las organizaciones definan sus propias etiquetas personalizadas, estructurando la información de acuerdo con las necesidades específicas de su dominio de negocio.

Las características fundamentales de XML son:
- **Estructura jerárquica:** Los datos se organizan en forma de árbol, estableciendo relaciones claras de parentesco (padre, hijo, hermano) entre los distintos nodos de información.
- **Separación de contenido y presentación:** XML se limita estrictamente a describir la estructura y el significado semántico de los datos. La presentación visual se delega a otras tecnologías complementarias, como XSLT (eXtensible Stylesheet Language Transformations) o CSS.
- **Interoperabilidad:** Al basarse en texto plano (generalmente codificado en UTF-8 o UTF-16), garantiza el intercambio de información entre sistemas de hardware heterogéneos, lenguajes de programación incompatibles y bases de datos distintas.

**Estructura de un documento XML**

La anatomía de un documento XML se compone de dos partes lógicas claramente diferenciadas: el prólogo y el cuerpo del documento (donde reside el elemento raíz).

```text
Documento XML
├── Prólogo (Opcional pero fuertemente recomendado)
│   └── Declaración XML (Ej: <?xml version="1.0" encoding="UTF-8"?>)
└── Elemento Raíz (Único y obligatorio)
    ├── Elemento Hijo 1
    │   └── Atributo (Ej: id="001")
    └── Elemento Hijo N
        └── Contenido (Texto plano u otros subelementos)
```

1.  **Prólogo:** Contiene la declaración XML que indica la versión del estándar utilizado (habitualmente la 1.0) y la codificación de caracteres.

2.  **Elemento raíz:** Es el nodo principal que contiene a todos los demás elementos del documento. Un documento XML válido no puede tener más de un elemento en este nivel superior.

3.  **Elementos:** Son las unidades básicas de información, delimitadas por una etiqueta de apertura (`<etiqueta>`) y una etiqueta de cierre (`</etiqueta>`).

4.  **Atributos:** Proporcionan metadatos o información adicional sobre un elemento. Se declaran siempre dentro de la etiqueta de apertura y su valor debe ir obligatoriamente encerrado entre comillas dobles o simples.

**Reglas de sintaxis: Documento Bien Formado (Well-Formed)**

Para que un procesador o analizador sintáctico (parser) pueda interpretar un documento XML, este debe cumplir rigurosamente con las reglas de sintaxis básicas. Cuando un documento cumple estas reglas, recibe la calificación técnica de **Bien Formado (Well-Formed)**.

Las reglas obligatorias para que un documento esté bien formado son:
- Debe existir un **único elemento raíz** que englobe a todos los demás.
- Toda etiqueta de apertura debe tener su correspondiente **etiqueta de cierre**.
- El anidamiento de las etiquetas debe ser **estricto**. Una etiqueta abierta dentro de otra debe cerrarse antes que la etiqueta contenedora (ej. `<a><b>texto</b></a>` es correcto; `<a><b>texto</a></b>` es incorrecto).
- XML es **sensible a mayúsculas y minúsculas (case-sensitive)**. Las etiquetas `<Dato>` y `<dato>` son tratadas como elementos completamente distintos.
- Todos los valores asignados a los atributos deben estar delimitados obligatoriamente por **comillas**.

**Validación estructural: Documento Válido (Valid)**

Estar "bien formado" es el requisito sintáctico básico, pero a menudo no es suficiente para garantizar la consistencia en el intercambio electrónico de datos. Un documento se considera **Válido (Valid)** cuando, además de estar "bien formado", cumple rigurosamente con una estructura semántica y gramatical predefinida en un esquema de validación externo.

Existen dos mecanismos estandarizados principales para definir estas reglas de validación:

1.  **DTD (Document Type Definition):** Es el método más antiguo. Utiliza una sintaxis específica (distinta a XML) para definir qué elementos son obligatorios, cuáles opcionales y el orden en que deben aparecer en el documento.

2.  **XSD (XML Schema Definition):** Es el estándar moderno recomendado por el W3C. A diferencia de DTD, los esquemas XSD están escritos íntegramente en lenguaje XML y proporcionan un control exhaustivo sobre los tipos de datos (definiendo si un campo debe ser obligatoriamente un número entero, una fecha, etc.) y soportan el uso de espacios de nombres.

A continuación se sistematiza una comparativa orientada al examen entre ambos mecanismos:

| Característica | DTD (Document Type Definition) | XSD (XML Schema Definition) |
| --- | --- | --- |
| Formato y sintaxis | Sintaxis textual propia, no basada en el estándar XML. | Sintaxis estructurada basada íntegramente en lenguaje XML. |
| Tipado de datos | Muy limitado (trata la información como texto plano). | Amplio (soporta cadenas, enteros, fechas y tipos propios). |
| Espacios de nombres (Namespaces) | No soportado de forma nativa. | Soporte nativo para evitar colisiones de nombres. |
| Definiciones en línea | Permite definiciones en línea dentro del documento. | No permite definiciones en línea, siempre es externo. |

### JSON: sintaxis, ventajas y comparativa con XML

**Concepto y origen fundamental**

**JSON (JavaScript Object Notation)** es un formato de texto ligero, abierto y estándar utilizado para el intercambio de datos estructurados. Fue especificado originalmente por Douglas Crockford en el año 2001 derivándolo directamente de la sintaxis de objetos del lenguaje JavaScript.

A pesar de su origen ligado a JavaScript, JSON es un formato completamente independiente de la plataforma y del lenguaje de programación. Su popularidad actual ha desplazado a XML en el ámbito del desarrollo de aplicaciones web y servicios móviles, convirtiéndose en el formato de serialización predominante y en el estándar de facto para las comunicaciones de las APIs RESTful.

Su diseño persigue tres objetivos primordiales: ser fácil de leer y escribir para los seres humanos, ser fácil de analizar (parsear) y generar para las máquinas, y minimizar la sobrecarga de información (metadatos) durante la transmisión de red.

**Estructura sintáctica y Tipos de Datos nativos**

A diferencia de XML, que se basa en un metalenguaje de etiquetas de marcado (apertura y cierre), JSON organiza la información empleando una estructura de mapa basada exclusivamente en pares **clave-valor**. 

Las reglas sintácticas estructurales son estrictas:
- **Objetos:** Colecciones no ordenadas de pares clave-valor delimitadas por llaves `{ }`.
- **Arrays (Listas):** Colecciones ordenadas de valores delimitadas por corchetes `[ ]`.
- **Claves:** Deben ser obligatoriamente cadenas de texto (strings) encerradas entre comillas dobles.

Una de las diferencias estructurales más importantes respecto a XML es el **tipado de datos**. Mientras que en XML toda la información contenida entre etiquetas se interpreta inicialmente como texto plano (requiriendo un esquema XSD externo para inferir tipos), JSON soporta de manera nativa los siguientes tipos de datos básicos:
- Cadenas de texto (Strings, siempre entre comillas dobles).
- Números (enteros y de coma flotante, sin comillas).
- Booleanos (`true` o `false`, en minúsculas).
- El valor nulo (`null`, en minúsculas).
- Estructuras complejas (Objetos y Arrays anidados).

```text
Estructura representativa en JSON
{
  "usuario": {
    "id": 12345,
    "nombre": "Alice",
    "activo": true,
    "roles": ["admin", "editor"],
    "ultimoAcceso": null
  }
}
```

**Ventajas y limitaciones arquitectónicas**

El uso de JSON en arquitecturas de microservicios y sistemas distribuidos presenta importantes beneficios, pero también conlleva renunciar a ciertas características maduras del ecosistema XML.

**Ventajas principales:**
- **Eficiencia de tamaño y ancho de banda:** Al carecer de etiquetas de cierre, un documento JSON suele ser entre un 30% y un 40% más pequeño en tamaño (bytes) que su equivalente en XML, lo que reduce los tiempos de latencia y transferencia en la red.
- **Velocidad de parseo:** El análisis sintáctico de JSON es de 2 a 6 veces más rápido en la mayoría de lenguajes de programación. Las funciones de parseo (como `JSON.parse()`) trasladan directamente el texto plano a objetos nativos en memoria, eludiendo la necesidad de construir árboles complejos como hace el modelo DOM con XML.
- **Claridad en estructuras de colección:** Representar listas de elementos (arrays) es semánticamente más limpio en JSON mediante corchetes `[ ]`, frente a la repetición constante de nodos propia de XML.

**Limitaciones operativas:**
- **Ausencia de metadatos:** JSON no soporta el uso de atributos (a diferencia de XML, donde se pueden incluir metadatos dentro de la propia etiqueta).
- **Carencia de comentarios:** La especificación oficial de JSON no permite la inclusión de comentarios en el código, lo que dificulta su uso estricto en ficheros de configuración documentados.
- **Espacios de nombres (Namespaces):** JSON no dispone de soporte nativo para separar dominios y evitar colisiones de nombres, una característica crítica en la integración de grandes sistemas empresariales heterogéneos que XML sí resuelve con los Namespaces.

**Comparativa técnica detallada: JSON vs XML**

Para sistematizar las diferencias entre ambos lenguajes de representación, se muestra la siguiente tabla comparativa orientada al diseño y evaluación de arquitecturas web:

| **Característica** | **JSON** | **XML** |
| --- | --- | --- |
| Estructura base | Pares clave-valor (mapas) anidados en objetos y listas. | Árbol jerárquico basado en nodos y etiquetas de marcado. |
| Tipado de datos | Nativo (cadenas, números, booleanos, null, arrays, objetos). | Todo se interpreta inicialmente como texto plano (requiere XSD). |
| Uso de atributos | No soporta atributos (todo es una propiedad del objeto). | Soporta atributos incrustados en las etiquetas de apertura. |
| Listas o Arrays | Soporte nativo directo mediante el uso de corchetes de tipo `[ ]`. | Representadas mediante la iteración o repetición de elementos. |
| Namespaces y prefijos | No dispone de soporte nativo para utilizar espacios de nombres. | Soporte nativo completo para utilizar múltiples espacios de nombres. |
| Soporte a comentarios | No soportados de forma nativa en la especificación oficial. | Soportados de forma nativa mediante la sintaxis de tipo `<!-- -->`. |
| Fase de procesamiento | Muy rápido, con mapeo directo a objetos en memoria. | Lento y complejo (requiere analizadores específicos como DOM o SAX). |
| Riesgos de seguridad | Relativamente más seguro (riesgos de inyección o polución). | Históricamente vulnerable a ataques de entidades externas (XXE). |

### Protocolos de mensajería asíncrona: AMQP y MQTT

**Comparativa Técnica: MQTT vs AMQP**

En el diseño de una arquitectura distribuida, la elección entre ambos protocolos depende estrictamente del contexto operativo y del nivel de complejidad requerido.

| Característica técnica | MQTT | AMQP |
| --- | --- | --- |
| **Orientación principal** | Entornos IoT y dispositivos limitados | Entornos corporativos (Enterprise) e integración |
| **Arquitectura base** | Publish/Subscribe basado en Topics | Exchanges, Queues y Bindings (enrutamiento complejo) |
| **Concepto de Cola** | No existe concepto de cola nativa | Soporte nativo y estructurado de colas múltiples |
| **Tamaño de cabecera** | 2 bytes (muy ligero) | 8 bytes |
| **Niveles QoS** | 3 niveles (QoS 0, QoS 1, QoS 2) | Settle Format y Unsettle Format |
| **Protocolo subyacente** | TCP (habitualmente) | TCP |

### TCP/IP como base de la comunicación en red

**Fundamentos del modelo TCP/IP**

Toda la arquitectura de los servicios web y la interconexión global de sistemas distribuidos se sostiene sobre el modelo de referencia TCP/IP (Transmission Control Protocol / Internet Protocol). También conocido como Internet Protocol Suite, es un conjunto jerárquico de protocolos de comunicación estandarizados originalmente por el Departamento de Defensa de los Estados Unidos (DoD) para conectar redes dispares creando una "red de redes" robusta y tolerante a fallos.

A diferencia del modelo teórico OSI, el modelo TCP/IP es una arquitectura eminentemente práctica que dicta cómo los datos deben ser empaquetados, direccionados, transmitidos, enrutados y recibidos en su destino final. Se basa en un diseño modular donde cada capa superior se apoya en los servicios que le proporciona la capa inferior, logrando una interoperabilidad total independientemente del hardware o del sistema operativo subyacente.

### Seguridad en el diseño multicapa

**Segmentación y aislamiento de capas como mecanismo de contención**

El diseño de una arquitectura multicapa (N-Tier) y de microservicios segura se fundamenta en el principio de que ninguna capa individual ni componente es infalible. La seguridad debe concebirse de manera estratificada, asumiendo la premisa de la brecha (Assume Breach), de modo que la vulnerabilidad y posterior compromiso de un componente no resulte en el colapso de todo el ecosistema ni en la exfiltración masiva de datos.

La segmentación y el aislamiento actúan como mecanismos técnicos de contención, reduciendo el radio de impacto (blast radius) de un ataque y limitando el movimiento lateral del atacante dentro de la infraestructura.

**Principio de defensa en profundidad aplicado a la arquitectura**

*[Mención contextual: Conforme al temario oficial del examen TAI, es importante recordar que los mecanismos de hardware y configuración de red pura orientados a la seguridad perimetral (como arquitecturas de red, cortafuegos o IDS/IPS) se desarrollan exhaustivamente en el **Bloque IV, Tema 9**. En este epígrafe nos centraremos exclusivamente en el diseño de las capas desde la perspectiva de la **arquitectura del software y de servicios**].*

El principio de **Defensa en Profundidad** (Defense-in-Depth) aplicado a la arquitectura de software establece que la seguridad no debe depender de un único perímetro fortificado, sino que debe implementarse a través de una serie de capas o "anillos" concéntricos de controles de seguridad superpuestos y complementarios. 

La premisa subyacente es que ninguna capa individual es infalible; asumiendo la premisa de la brecha (Assume Breach), si un atacante logra evadir o comprometer una medida de seguridad inicial, se encontrará inmediatamente con una nueva barrera técnica diseñada para frustrar, contener o retrasar su avance hacia los datos críticos.

### Segmentación y aislamiento de capas como mecanismo de contención

**Evolución hacia la micro-segmentación**

Históricamente, la segmentación de red se limitaba a separar la zona desmilitarizada (DMZ) de la red interna mediante firewalls tradicionales, estableciendo un perímetro fuerte pero dejando el tráfico interno (Este-Oeste) en gran medida libre de inspección.

En las arquitecturas modernas, impulsadas por el despliegue en la nube y el uso de contenedores, la segmentación evoluciona hacia un modelo de **micro-segmentación** de granularidad fina, implementado frecuentemente a través de una Malla de Servicios (Service Mesh) y políticas definidas por software. Este enfoque se alinea con el modelo de Confianza Cero (Zero Trust), eliminando el concepto de redes internas intrínsecamente seguras.

### Validación de entradas y salidas entre capas

**Validación y Sanitización de Entradas (Input Handling)**

La validación de entrada asegura que los datos recibidos por una API o componente se ajustan estrictamente a los formatos, tipos y rangos esperados antes de ser procesados por la lógica de negocio. Este proceso se divide metodológicamente en dos acciones complementarias: la validación pura y la sanitización.
- **Validación basada en Listas Permitidas (Allowlists / Whitelists):**
    Es la regla de oro en el diseño seguro. Consiste en definir explícitamente qué datos son aceptables (por ejemplo, mediante expresiones regulares estrictas o esquemas de datos) y rechazar cualquier entrada que no coincida exactamente con ese patrón. Debe priorizarse frente a las "Listas Negras" (Blocklists / Blacklists), ya que los atacantes pueden eludir fácilmente los filtros basados en la búsqueda de payloads maliciosos conocidos.
- **Validación de Esquema (Schema Validation):**
    En las APIs modernas (REST, GraphQL), las pasarelas (API Gateways) y los controladores deben aplicar una validación estricta de la estructura del documento JSON o XML entrante. Esto incluye verificar los tipos de datos (entero, cadena, booleano), la longitud máxima y mínima de los campos, y la obligatoriedad de los parámetros, mitigando ataques de desbordamiento de búfer o manipulaciones lógicas.
- **Sanitización de Datos:**
    Mientras que la validación comprueba o rechaza, la sanitización implica la limpieza o eliminación proactiva de caracteres no deseados o potencialmente peligrosos dentro de una entrada que, por lo demás, es válida. Resulta esencial para textos libres o comentarios, donde se pueden emplear bibliotecas específicas para neutralizar fragmentos de código HTML o JavaScript inyectados por el usuario.

**Fuentes:** [RFC 9110: semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110); [RFC 9111: caché](https://www.rfc-editor.org/rfc/rfc9111); [RFC 9846: TLS 1.3](https://www.rfc-editor.org/info/rfc9846); [W3C SOAP 1.2](https://www.w3.org/TR/soap12-part1/); [WSDL](https://www.w3.org/TR/wsdl20/); [OpenAPI](https://spec.openapis.org/oas/); [gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/).
