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


**Fuentes:** [RFC 9110: semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110); [RFC 9111: caché](https://www.rfc-editor.org/rfc/rfc9111); [RFC 9846: TLS 1.3](https://www.rfc-editor.org/info/rfc9846); [W3C SOAP 1.2](https://www.w3.org/TR/soap12-part1/); [WSDL](https://www.w3.org/TR/wsdl20/); [OpenAPI](https://spec.openapis.org/oas/); [gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/).
