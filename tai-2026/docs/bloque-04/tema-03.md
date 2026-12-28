# Tema 3. Correo electrónico, contenedores, microservicios y nube

**Programa:** administración de servidores de correo y protocolos; administración de contenedores y microservicios; cloud computing, IaaS, PaaS, SaaS; nubes privadas, públicas e híbridas.

## 1. Arquitectura del correo electrónico

El correo electrónico es un servicio de almacenamiento y reenvío. El usuario redacta en un Mail User Agent (MUA), como cliente de escritorio o webmail. El Mail Submission Agent (MSA) recibe envíos autenticados del usuario y aplica políticas. Mail Transfer Agent (MTA) transporta mensajes entre servidores (Postfix, Exim, Sendmail, Exchange en sus roles correspondientes). Mail Delivery Agent (MDA) realiza entrega al buzón local, a menudo con reglas; un servidor de acceso permite consultar contenido mediante IMAP/POP. LMTP (Local Mail Transfer Protocol) es variante usada para entrega local con respuesta por destinatario. Mail Retrieval Agent puede recoger correo de otro servidor. Un producto integra varios roles; no confundir protocolo y aplicación.

El servicio DNS permite localizar servidores de dominio mediante registros MX, con prioridad numérica menor preferida. Múltiples MX pueden distribuir/respaldar recepción; un MX secundario retiene o reenvía según configuración, no es automáticamente respaldo íntegro de buzones. El MTA resuelve dirección IP A/AAAA del destino, establece SMTP y decide reintento o error. Si dominio carece de MX, SMTP define reglas de MX implícito según condiciones; Null MX (MX 0 .) declara dominio que no acepta correo. PTR relaciona IP con nombre en DNS inverso, operativo para reputación, no prueba identidad por sí solo. DNS también publica SPF, DKIM y DMARC.

El sobre SMTP (envelope) contiene remitente de retorno MAIL FROM y destinatarios RCPT TO, distintos de cabeceras From, To y Cc mostradas. Bcc permite no exponer destinatario en cabecera, pero se transmite en sobre al servidor correspondiente. Return-Path se genera según entrega a partir del reverse-path. Message-ID identifica mensaje conforme a generación, no autentica remitente. Cabeceras Received son añadidas por servidores de tránsito, cada servidor añade su traza; interpretar en contexto de confianza, pues remitente puede insertar cabeceras falsas antes de borde confiable.

Formato de mensaje (RFC 5322 y extensiones): cabeceras, línea en blanco y cuerpo. MIME amplía tipos de contenido y transferencia. Content-Type text/plain o text/html; multipart/alternative ofrece versiones equivalentes; multipart/mixed incluye partes de distinto tipo/adjuntos; multipart/related asocia recursos. Content-Transfer-Encoding base64 y quoted-printable permiten transmitir contenido en forma compatible; base64 no cifra. Aproximadamente cada 3 bytes generan 4 caracteres antes de saltos y cabeceras: adjunto 15 MB aumenta a unos 20 MB más overhead. Los límites de tamaño pueden aplicarse al mensaje completo, no archivo original. SMTPUTF8 permite direcciones/cabeceras internacionalizadas bajo negociación, no asumir compatibilidad de todo trayecto.

## 2. SMTP, envío y acceso

SMTP (Simple Mail Transfer Protocol) gestiona transporte y entrega, principalmente TCP 25 entre MTAs. Submission utiliza normalmente 587 con STARTTLS y autenticación, y 465 para submission con TLS implícito conforme a estándares actuales. STARTTLS comienza protocolo ordinario y negocia TLS tras comando; TLS implícito inicia canal cifrado desde conexión. El puerto no garantiza que certificado y autenticación sean correctos. SMTP tradicional no cifra por sí mismo. ESMTP anuncia extensiones mediante EHLO, como SIZE, STARTTLS, AUTH, 8BITMIME y SMTPUTF8 según servidor. HELO es saludo básico histórico.

```text
S: 220 mx.example ESMTP
C: EHLO emisor.example
S: 250-mx.example
S: 250 SIZE 10485760
C: MAIL FROM:<avisos@emisor.example>
S: 250 OK
C: RCPT TO:<usuario@destino.example>
S: 250 OK
C: DATA
S: 354 Envie contenido
C: From: avisos@emisor.example
C: To: usuario@destino.example
C: Subject: Aviso de prueba
C:
C: Mensaje de laboratorio.
C: .
S: 250 En cola
C: QUIT
S: 221 Cierre
```

Traza conceptual sin autenticación/TLS, no recomendación de enviar correo real en claro. DATA finaliza con línea que contiene solo punto, y dot-stuffing escapa puntos iniciales. Varios RCPT pueden aceptar/rechazar destinatarios individualmente. 2xx éxito, 3xx información intermedia, 4xx fallo temporal y reintento, 5xx fallo permanente. 250 indica que servidor aceptó responsabilidad según transacción, no que usuario haya leído mensaje. 421 servicio temporalmente no disponible; 450/451/452 fallos temporales típicos, 550 destinatario/política permanente según detalle. 535 suele autenticación fallida, 554 operación rechazada. Los enhanced status codes (p. ej. 5.1.1) añaden clasificación. Interpretar texto y contexto, no suponer que 550 siempre inexistente.

El MTA almacena cola para reintentos ante 4xx y genera DSN/rebote según políticas; no reintentar indefinidamente ante 5xx. NDR (non-delivery report) informa no entrega, no prueba de lectura. Una conexión que termina antes de confirmar puede inducir duplicado por reintento; correo no garantiza entrega exactamente una vez. Evitar backscatter: no aceptar mensaje destinado a usuario inválido para luego rebotar a dirección forjada cuando se puede rechazar durante SMTP.

POP3 (TCP 110, TLS implícito 995) recupera mensajes de servidor; tradicionalmente descarga y puede eliminarlos tras sesión según configuración/QUIT, admite dejar copia. IMAP (TCP 143, TLS implícito 993) mantiene estado de buzón, carpetas, flags y sincronización; permite acceso desde varios clientes y descarga selectiva. IMAP IDLE facilita notificaciones de cambios pero no es protocolo de envío. IMAP4rev2 RFC 9051 actualiza IMAP. Webmail usa HTTPS para interfaz y backend accede a servicios; no confundir HTTP con protocolo MTA. Exchange añade protocolos/APIs y funciones de calendarios/contactos, MAPI/HTTP y otros según versión/cliente, SMTP sigue para intercambio.

| Servicio | Puerto TCP habitual | Función |
|---|---:|---|
| SMTP relay | 25 | Entre MTAs |
| Submission STARTTLS | 587 | Envío autenticado |
| Submission TLS implícito | 465 | Envío protegido |
| POP3 / POP3S | 110 / 995 | Recuperación |
| IMAP / IMAPS | 143 / 993 | Acceso y sincronización |

## 3. Autenticidad del correo, spam y cifrado

SPF (Sender Policy Framework) publica política TXT del dominio del MAIL FROM (o HELO en condiciones correspondientes) para autorizar IP de envío. No firma contenido ni valida por sí solo From visible. Mecanismos ip4/ip6, include, a, mx, all y calificadores + pass, - fail, ~ softfail, ? neutral. El límite de operaciones DNS relevantes (10 según RFC 7208) exige revisar includes y mecanismos; no duplicar registros SPF de un mismo nombre. Reenvío tradicional puede romper SPF porque cambia IP, aunque mecanismos como SRS pueden reescribir remitente de sobre bajo diseño. No publicar -all sin inventario de emisores legítimos (aplicaciones, SaaS, proveedores).

DKIM (DomainKeys Identified Mail) firma partes del mensaje y cabeceras, con dominio d= y selector s=. El receptor consulta clave pública en selector._domainkey.dominio y verifica firma/canonicalización. Permite detectar cambios en contenido cubierto y asociar responsabilidad a dominio firmante. No cifra, no garantiza que contenido sea legítimo ni identidad personal. Un mailing list que modifica asunto/cuerpo puede invalidar firma. Rotar claves mediante selectores y retirar antiguos con prudencia.

DMARC aplica política de dominio de From visible (RFC 5322.From) combinando alineación con SPF o DKIM. Para pass basta al menos uno de SPF pass y alineado, o DKIM pass y alineado. El dominio alineado puede usar reglas relaxed o strict; una firma válida de dominio atacante no autentica From de tercero si no alinea. Políticas none (monitorización), quarantine y reject expresan disposición solicitada, receptor aplica política local y reglas del estándar vigente. Publica registro _dmarc.dominio y puede recibir informes aggregate según configuración. No activar reject sin analizar reportes y flujos legítimos. Los informes pueden revelar información sensible de infraestructura, tratar conforme a política.

Ejemplo ficticio: mensaje From: departamento@example.org, MAIL FROM: rebotes@example.org, IP autorizada por SPF de example.org → SPF alineado. DKIM d=proveedor.example diferente, no alineado; DMARC puede pasar por SPF. Si reenvío cambia IP y SPF falla, pero firma DKIM d=example.org intacta y alineada, DMARC puede pasar por DKIM. Si ambos pasan para dominios no alineados con From, DMARC falla. No usar autenticación de dominio como garantía contra fraude de un dominio legítimo comprometido o parecido.

TLS en SMTP protege salto a salto; STARTTLS oportunista en relay puede permitir entrega sin cifrado según condiciones/política, mientras submission debe proteger credenciales. MTA-STS (RFC 8461) permite publicar política de transporte TLS hacia MX con verificación del certificado; TLS-RPT informa problemas. DANE para SMTP usa TLSA y DNSSEC para política/confianza según especificación. No confundir SPF o DNSSEC con cifrado de mensaje. S/MIME usa certificados y criptografía para firma/cifrado de contenido; OpenPGP utiliza modelo de claves y herramientas compatibles. Para cifrado se usa clave del destinatario en esquema híbrido; para firma clave privada del firmante. TLS de servidor no proporciona cifrado extremo a extremo si intermediario accede al mensaje. Proteger claves y gestionar recuperación/revocación.

Controles: evitar open relay (no permitir tercero no autenticado que envíe a terceros), autenticar submission, cuotas y rate limits por cuenta/servicio, relay permitido por lista y red confiable, filtros antivirus, antispam, análisis de adjuntos y URLs, reputación y listas según política. Eludir controles mediante extensiones o listas globales genera riesgo. Greylisting responde temporalmente a ciertos emisores desconocidos y usa reintento legítimo; puede retrasar mensajes, evaluar. Cuarentena requiere revisión y mecanismo de falsos positivos. Las reglas de transporte pueden bloquear por tamaño, tipo, destinatario y clasificación; no desactivar protección para un único caso sin justificación.

## 4. Administración y diagnóstico de correo

Planificar espacio de buzones, cuotas, retención, backups, logs, colas, DNS, certificados, actualizaciones y migraciones. Mbox guarda varios mensajes en un archivo, Maildir utiliza archivos individuales en directorios cur/new/tmp, formatos y sistemas varían. Almacenes de Exchange y otros motores gestionan metadatos/índices propios. Migrar buzones requiere preserve mensajes, carpetas, flags, calendarios/contactos según protocolo, permisos, alias y grupos, comprobar recuentos y entregabilidad. IMAP sincroniza mensajes/carpetas pero no calendarios/ACL empresariales automáticamente.

Supongamos Postfix + Dovecot en Linux. Postfix gestiona transporte/submission, Dovecot IMAP/POP y puede entregar LMTP y autenticación según diseño. Configuración de Postfix main.cf parámetros globales y master.cf servicios; Dovecot configura protocolos, mail location, auth y SSL. Revisar versión, sintaxis, permisos y documentación; cambios de producción con prueba y rollback.

```bash
systemctl status postfix dovecot
postconf -n
postfix check
postqueue -p
journalctl -u postfix -u dovecot --since "1 hour ago"
dig MX ejemplo.test
dig TXT ejemplo.test
```

ejemplo.test es dominio de prueba; sustituir por autorizado en laboratorio. Comprobar cola, edad, destinos y razón de aplazado, no reenviar todos mensajes ni borrar cola sin autorización. openssl s_client -starttls smtp -connect HOST:587 -servername HOST permite diagnosticar negociación y cadena en servicio autorizado; para IMAPS 993 TLS implícito no usar starttls imap. Verificar hostname y certificado usando opciones adecuadas/documentación, no considerar que conexión exitosa implica confianza. No introducir contraseñas en terminal compartida. Herramientas de mensajería cloud ofrecen message trace, reportes de entrega, políticas de envío y registros de autenticación; consultar permisos correctos.

Caso: mensaje saliente queda en cola con 4.4.1 timeout. Comprobar resolución MX y conectividad al destino desde MTA, reglas de salida 25, incidencias del receptor, DNS y logs. No asumir bloqueo de usuario autenticado: 4xx temporal desde transporte. Caso 5.7.1 rechazo de política: investigar SPF/DKIM/DMARC, reputación, restricciones de envío, destinatario externo y detalle remoto, no reenviar repetidamente. Caso usuario no puede enviar pero recibe: revisar servicio submission, puerto/TLS, credenciales/OAuth, permisos de envío, cuota y límite de tasa; IMAP funcionamiento no prueba SMTP correcto. Caso recibe webmail pero no cliente local: revisar cuenta, IMAP habilitado, autenticación, conectividad y sincronización. Una dirección compartida puede necesitar permisos Send As (envío como), Send on Behalf (en nombre de) y acceso buzón diferenciados según producto. Una cuenta compartida no se administra entregando contraseña a todos.

## 5. Contenedores, imágenes y ejecución

Un contenedor es proceso o conjunto de procesos aislados que comparte kernel anfitrión (o kernel de VM intermedia según entorno). Linux namespaces aíslan vistas de recursos (PID, mount, network, IPC, UTS, user, cgroup, otros según versión) y cgroups contabilizan/limitan CPU, memoria y I/O. Una VM virtualiza hardware y ejecuta kernel propio; un contenedor Linux necesita kernel Linux compatible. Docker Desktop en otros SO utiliza mecanismos de VM/subsistema según plataforma. Menor overhead y arranque rápido no implican aislamiento equivalente a VM; evaluar fronteras y kernel compartido.

OCI define especificaciones de imagen, runtime y distribución. Una imagen es contenido por capas y configuración, identificable por digest; tag es referencia mutable, latest no significa versión más reciente garantizada. Dockerfile describe construcción; cada instrucción relevante puede crear capas, caché busca reutilización. FROM base; WORKDIR directorio; COPY añade archivos; RUN ejecuta durante build; EXPOSE documenta puerto (no publica); ENV define entorno; USER cambia identidad efectiva; CMD comando/argumentos por defecto; ENTRYPOINT define ejecutable según forma. Forma exec JSON evita shell implícito y facilita manejo de señales; forma shell expande y puede afectar PID 1. .dockerignore excluye contexto (secretos y archivos innecesarios). No copiar claves aunque luego se borren: quedan potencialmente en capas. BuildKit secret mounts u otros mecanismos seguros según herramienta.

```dockerfile
FROM nginx:stable-alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80
```

Ejemplo laboratorio; usar versión/digest verificado en despliegue. docker build crea imagen a partir de contexto; docker run crea/inicia contenedor; docker start inicia existente detenido; docker stop solicita terminación, docker rm elimina contenedor parado según reglas. docker ps muestra activos, -a incluye detenidos; docker images lista imágenes; docker inspect muestra configuración; docker logs salida capturada; docker exec ejecuta proceso adicional en activo. docker pull obtiene imagen; docker push publica en registro autorizado. No usar prune global sin revisar dependencias y backups.

```bash
docker build -t tai-web:1.0 .
docker run -d --name tai-web -p 127.0.0.1:8080:80 tai-web:1.0
docker ps
docker logs tai-web
docker inspect tai-web
docker stop tai-web
```

-p host:contenedor publica puerto en host según dirección. Aquí localhost limita acceso típico a host, sujeto a entorno/reglas. No confundir EXPOSE con publish. Un contenedor eliminado pierde capa writable, no necesariamente datos de volumen named. Docker volume separa datos persistentes de vida de contenedor; bind mount vincula ruta del host, permisos y propagación importan; tmpfs conserva en RAM/entorno temporal. Un volumen no es backup: corrupción y borrado permanecen. Backups de aplicación coordinados para BD. Redes bridge conectan contenedores; bridge definida por usuario facilita resolución DNS por nombres; host comparte red según SO/configuración, none sin red ordinaria; overlay distribuye redes entre hosts según orquestador. Contenedores internos no necesitan publicar todos puertos a host.

## 6. Compose, seguridad y operación

Docker Compose define servicios, redes, volúmenes y dependencias en YAML. docker compose up -d crea/inicia; ps, logs, exec, stop, down. down elimina recursos de proyecto según opciones; -v elimina volúmenes asociados que correspondan, peligroso si contienen datos. depends_on controla orden; arranque de proceso no implica readiness de BD, usar healthchecks y política/reintentos. Escalado de servicios con Compose tiene limitaciones y no aporta clustering automático.

```yaml
services:
  web:
    image: nginx:stable-alpine
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro
    restart: unless-stopped
```

Fragmento ejecutable si directorio y contenido existen. Bind ro limita escritura desde contenedor, no todo efecto host. Evitar --privileged, socket Docker montado y capabilities innecesarias: acceso al daemon puede equivaler a control de host en muchas configuraciones. Ejecutar rootless o usuario no root donde compatible, separar redes, read-only filesystem, seccomp/AppArmor/SELinux, límites CPU/memoria, escaneo de imágenes y SBOM, procedencia, firma y parches. Los secrets de configuración no deben incluirse en imagen ni publicarse en compose. Los secretos de Docker/Swarm, Compose y Kubernetes tienen comportamientos distintos, revisar cómo se montan/protegen. No asumir Base64= cifrado.

El contenedor debe ejecutar proceso principal en primer plano y escribir logs a stdout/stderr según estrategia. Limitar tamaño/rotación de logs; un contenedor sano puede llenar disco. Al actualizar, construir nueva imagen, probar y sustituir contenedor manteniendo datos persistentes y migraciones compatibles. No entrar y editar manualmente producción como práctica habitual: divergencia de imagen. Un fallo OOM puede verse como ExitCode 137, también otras causas SIGKILL; inspeccionar OOMKilled y métricas. Exit 0 significa proceso terminó correctamente, no que servicio esté accesible. Verificar health y puerto desde red correcta.

## 7. Microservicios y Kubernetes

Microservicio representa capacidad delimitada, contrato y despliegue independiente, no simplemente proceso pequeño. Puede correr en contenedor, VM o servicio gestionado. Ventajas: aislamiento de cambios, escalado selectivo, autonomía; desventajas: observabilidad distribuida, duplicación de infraestructura, transacciones parciales, latencia y complejidad operativa. Un monolito modular puede ser mejor para pequeño equipo o transacciones estrechamente acopladas. Service discovery localiza instancias, balanceador reparte, gateway centraliza acceso, circuit breaker limita cascadas, colas desacoplan, outbox e idempotencia protegen efectos. Logs, métricas y trazas permiten correlación; no registrar PII sin propósito.

Kubernetes orquesta estado declarado. Control plane: API server expone API; etcd almacena estado; scheduler decide nodo para Pods; controller manager ejecuta controladores de reconciliación; cloud controller manager según entorno. Nodos ejecutan kubelet, runtime CRI (containerd, CRI-O típicos) y red/Service según implementación. Docker Engine no es requisito; el antiguo dockershim se retiró, imágenes OCI siguen utilizables. Pod es unidad desplegable mínima, uno o varios contenedores comparten red y recursos/volúmenes definidos. Dentro de Pod comparten IP y puertos; distintos Pods tienen red propia. Pod es efímero; no usar IP fija como contrato.

Deployment controla ReplicaSets y réplicas de Pods, actualiza; StatefulSet gestiona identidad/orden/almacenamiento en cargas que lo requieren; DaemonSet crea Pods en nodos elegibles (agentes); Job ejecución finita; CronJob programa Jobs. Service ofrece endpoint estable; ClusterIP interno, NodePort expone puerto de nodo, LoadBalancer integra proveedor según disponibilidad; Ingress/Gateway API controlan entrada HTTP y requieren controlador. ConfigMap separa configuración no sensible; Secret conserva datos sensibles pero representación base64 habitual no cifra; activar cifrado en reposo, RBAC y controles. PV representa almacenamiento persistente, PVC solicita capacidad, StorageClass aprovisiona dinámicamente según provisioner. Los snapshots/backup del entorno requieren datos de aplicación y estado/configuración; etcd backup por sí solo no contiene contenido de todos volúmenes.

Requests orientan scheduling, limits restringen consumo; CPU limit puede throttlear, memoria puede llevar OOM. Liveness reinicia contenedor que se considera no vivo; readiness controla recepción tráfico; startup evita aplicar otras probes antes de inicialización según condiciones. Un liveness que depende de BD caída puede reiniciar masivamente Pods y agravar fallo. HPA ajusta réplicas según métricas configuradas, requiere métricas y límites. Namespace organiza recursos y cuotas, no aislamiento fuerte por sí solo; RBAC, NetworkPolicy (plugin compatible), Pod Security y cuentas de servicio mínimas complementan.

```bash
kubectl get pods -A
kubectl get deployments,services -n laboratorio
kubectl describe pod NOMBRE -n laboratorio
kubectl logs NOMBRE -n laboratorio
kubectl rollout status deployment/web -n laboratorio
```

No ejecutar cambios en clúster/namespace incorrecto; comprobar kubectl config current-context y permisos. Pending puede indicar falta recursos, PVC o restricciones; CrashLoopBackOff significa reintentos con backoff por fallos/terminaciones, estudiar logs y probes; ImagePullBackOff por imagen/registro/credenciales; Running no garantiza Ready. Registrar eventos y no reiniciar sin causa. Helm empaqueta plantillas y valores, no sustituye comprender manifiestos; GitOps reconcilia configuración versionada con clúster, secretos y permisos requieren control.

## 8. Cloud computing: modelos, responsabilidades y despliegue

NIST SP 800-145 define cinco características esenciales: autoservicio bajo demanda, amplio acceso por red, pooling de recursos, elasticidad rápida y servicio medido. No toda virtualización es nube: un host de VMs manuales sin autoservicio/elasticidad/medición no cumple necesariamente modelo. IaaS entrega recursos de cómputo, red y almacenamiento; usuario gestiona SO invitado, apps, datos y gran parte configuración. PaaS ofrece plataforma/runtime gestionados, cliente despliega código y configura datos/permisos; proveedor gestiona más capas. SaaS ofrece aplicación consumida por cliente, que conserva responsabilidades de identidad, acceso, datos y configuración permitida. FaaS/serverless ejecuta funciones/eventos según proveedor y límites; no significa ausencia de servidores, sino mayor abstracción y modelo de consumo.

| Capa | IaaS cliente | PaaS cliente | SaaS cliente |
|---|---|---|---|
| Datos/identidades | Sí | Sí | Sí, compartida según servicio |
| Aplicación | Sí | Código/configuración | Uso/configuración |
| Runtime | Normalmente sí | Proveedor | Proveedor |
| SO invitado | Sí | Proveedor | Proveedor |
| Hardware/hipervisor | Proveedor | Proveedor | Proveedor |

Esquema orientativo, contrato y servicio determinan reparto exacto. Azure VM, EC2 son ejemplos IaaS; App Service, plataformas de apps gestionadas PaaS; correo/ofimática web SaaS. Una BD gestionada puede considerarse PaaS/DBaaS. IaaS no traslada parcheado de SO invitado salvo servicio contratado; PaaS no quita obligación de actualizar dependencias de aplicación. En SaaS usuario responsable de compartir datos, retención y derechos según contrato/configuración.

Nube pública disponible para múltiples consumidores de proveedor; privada dedicada a una organización, puede estar on-premises o alojada; comunitaria para organizaciones con requisitos comunes; híbrida combina infraestructuras cloud distintas vinculadas con portabilidad/integración según NIST. Multicloud usa varios proveedores, no necesariamente híbrida. Región comprende área geográfica y zonas de disponibilidad son dominios diferenciados según proveedor; no asumir que varias zonas cubren desastre de región. Disponibilidad de servicio y residencia/transferencia de datos dependen de configuración y contrato. En administración cumplir ENS, protección de datos, contratación, interoperabilidad, reversibilidad y clasificación; no declarar que cualquier nube cumple automáticamente.

## 9. Operación cloud, costes y caso práctico

La red virtual (VPC/VNet) define espacios IP, subredes, rutas y controles (security groups/firewalls según proveedor). IP privada no debe exponerse directamente, preferir endpoints privados y NAT/egress controlado; bastion o acceso de gestión autorizado. IAM asigna roles a usuarios/cargas con mínimo privilegio y MFA, evita claves permanentes si identidades gestionadas disponibles. Landing zone define organización de cuentas/suscripciones, red, políticas, logs, etiquetas, presupuesto y seguridad base. Infrastructure as Code despliega recursos reproducibles; el estado puede contener secretos, protegerlo. Configuración declarativa y políticas detectan drift. Backups y replicación deben cubrir datos y configuración con pruebas de restauración y plan de salida.

Escalado vertical modifica tamaño; horizontal añade instancias; autoscaling usa métricas/umbrales según política. Elasticidad adapta capacidad a demanda, pero no instantánea: cold start, límites, disponibilidad regional. Balanceador y health checks, réplicas zonales, base resistente y cachés. Costes: compute por tiempo/capacidad, almacenamiento por GB/operaciones, transferencias salida, licencias, logs y backups; recursos apagados pueden mantener costes de disco/IP según servicio. FinOps coordina presupuesto, etiquetas, rightsizing e imputación. Ejemplo didáctico: 3 VMs a 0,08 €/h durante 730 h =175,20 €, discos y tráfico aparte; si 2 VMs todo mes y tercera 200 h, coste 2*730*0,08+200*0,08=132,80 €. No son tarifas reales, representan cálculo. Capacidad reservada compromete recursos/tiempo conforme a condiciones; comparar demanda base y picos.

Caso: oficina usa correo SaaS y despliega aplicación PaaS con BD administrada y red privada hacia CPD. Define acceso mediante identidad federada, MFA y roles, registros centralizados, backup de datos conforme a política, pruebas de exportación/reversibilidad. Si enlace al CPD cae, app debe decidir modo degradado y cola; dependencia híbrida añade latencia y disponibilidad. Si se usa VM IaaS para aplicación heredada, administra parcheado, agentes y discos según reparto. No migrar automáticamente todo a contenedores: identificar dependencias de SO, persistencia, licencias, latencia y criticidad.

## 10. Autoevaluación razonada

- ¿SMTP 25 consulta buzones? No, relay.
- ¿IMAP envía correo? No, sincroniza/accede.
- ¿SPF verifica From visible por sí solo? No.
- ¿DMARC exige que SPF y DKIM ambos pasen? No, al menos uno alineado.
- ¿Docker EXPOSE publica puerto? No.
- ¿Un volumen es backup? No.
- ¿Kubernetes Pod es una VM? No.
- ¿Readiness reinicia contenedor? No, controla tráfico; liveness puede reiniciar.
- ¿IaaS elimina administración SO invitado? Normalmente no.
- ¿Toda infraestructura virtualizada es cloud? No.
- ¿Secret base64 es cifrado? No.

## 11. Aplicación práctica: servicio de correo y despliegue redundante

Una entidad con 300 usuarios desea operar el correo y una aplicación de gestión documental sobre infraestructura virtualizada. Antes de decidir producto, inventaría dominios, buzones, listas, cuentas de servicio, alias, retención, tamaño de mensajes, volumen, reintentos, certificados y dependencias de identidad. Dimensionar almacenamiento mediante datos reales, incluyendo índices, registros y copias, no multiplicar únicamente cuota comercial por usuarios. Para migrar se planifica coexistencia de buzones, sincronización autorizada, cambio de MX cuando corresponda, validación de entrega y reversión. Un MX con preferencia numérica inferior se intenta normalmente antes; un MX secundario que acepta dominios sin comprobar destinatarios puede generar problemas de colas y rechazos. Supervisar edad de mensajes pendientes, códigos de error por dominio y espacio de spool, no solo número total en cola. Disponer de cuentas de monitorización sin privilegios administrativos y pruebas sintéticas con remitente/destinatario controlados.

Si el servidor local recibe pero no envía al exterior, distinguir resolución DNS (registro MX y A/AAAA), puerto de salida TCP 25 y respuesta SMTP. Un mensaje 4xx indica fallo temporal que normalmente se reintenta; 5xx fallo permanente para esa operación; un 250 en una transacción confirma aceptación SMTP según etapa, no que destinatario haya leído ni recibido en bandeja de entrada. El MTA que acepta responsabilidad puede generar aviso posterior ante error. Correlacionar ID de cola, Message-ID y trazas Received preservando privacidad. Si el mismo dominio envía desde proveedor externo, inventariar remitentes autorizados en SPF, configurar DKIM con selector adecuado y evaluar alineación DMARC del dominio visible. Modificar política DMARC gradualmente revisando informes; una política estricta aplicada antes de inventario puede rechazar comunicaciones legítimas.

En el despliegue documental, imagen de aplicación versionada e inmutable, almacenamiento persistente externo al contenedor para datos, base de datos con copia consistente y credenciales gestionadas como secretos. Realizar pruebas de salud distinguibles: liveness indica si proceso necesita reinicio, readiness si puede recibir tráfico, startup protege arranque lento. Si readiness depende de un servicio externo lento, todos los pods podrían retirarse simultáneamente; diseñar umbrales y dependencias con criterio. Un rollout con dos réplicas y capacidad de una adicional puede actualizar gradualmente según maxSurge/maxUnavailable, pero se deben probar cambios de esquema compatibles con instancias antiguas. PodDisruptionBudget limita ciertas interrupciones voluntarias, no garantiza continuidad ante averías ni reemplaza réplicas en dominios de fallo diferentes.

El responsable debe validar exportación/restauración de documentos, recuperación de base de datos, permisos, tiempos de respuesta, trazabilidad y dependencia de servicios cloud. Una réplica síncrona puede reducir pérdida ante fallo de nodo, pero replica también ciertos cambios erróneos; conservar copias independientes. Acordar RPO/RTO por servicio: correo puede tolerar cola temporal, expediente puede tener impacto diferente. Un SLA mensual de 99,9% permite aproximadamente 43,2 minutos de indisponibilidad en un mes de treinta días bajo cálculo simple, sujeto a exclusiones y medición contractual. El SLA del proveedor no sustituye el objetivo extremo a extremo desde usuario hasta datos.

**Fuentes:** [RFC 5321: SMTP](https://www.rfc-editor.org/info/rfc5321); [RFC 6409: submission](https://www.rfc-editor.org/info/rfc6409); [RFC 9051: IMAP](https://www.rfc-editor.org/info/rfc9051); [RFC 7208: SPF](https://www.rfc-editor.org/info/rfc7208); [RFC 6376: DKIM](https://www.rfc-editor.org/info/rfc6376); [IETF DMARC](https://datatracker.ietf.org/wg/dmarc/documents/); [Docker](https://docs.docker.com/); [Kubernetes](https://kubernetes.io/docs/); [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final). Ejemplos originales.
