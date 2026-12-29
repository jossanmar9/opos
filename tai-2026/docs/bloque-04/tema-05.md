# Tema 5. Seguridad de la información, criptografía, CPD e incidencias

**Programa:** seguridad física y lógica; amenazas y vulnerabilidades; técnicas criptográficas, protocolos seguros y firma digital; infraestructura física del CPD, acondicionamiento y equipamiento; sistemas de gestión de incidencias y control remoto.

## 1. Dimensiones de seguridad y gestión del riesgo

Seguridad de la información protege datos, servicios y procesos frente a riesgos. Confidencialidad asegura que solo acceden sujetos autorizados; integridad que información y función no se alteran indebidamente; disponibilidad que datos y servicios están accesibles cuando se necesitan. Autenticidad verifica identidad/origen, trazabilidad permite reconstruir actuaciones y conservación protege persistencia durante plazo apropiado. En el ENS, RD 311/2022, las medidas se adecúan a dimensiones y categorías del sistema. El esquema incluye marco organizativo, operacional y medidas de protección; no confundir categoría de sistema con clasificación de un documento. Ver bloque I para normativa detallada.

Activo es elemento valioso (información, servicio, equipo, red, personal, instalación, credenciales); amenaza causa potencial de daño; vulnerabilidad debilidad; impacto consecuencia; riesgo combinación según metodología de posibilidad y efecto. Una vulnerabilidad sin exposición no tiene necesariamente mismo riesgo que una expuesta. Ejemplo: servidor sin parche (vulnerabilidad), intento de explotación o malware (amenaza), acceso a expedientes (impacto). CVE identifica vulnerabilidad publicada, CVSS expresa severidad técnica según versión y métricas, no riesgo completo para organización. Priorizar por exposición, explotabilidad, criticidad, controles, dependencias y evidencias. No almacenar credenciales en plan de riesgos.

Gestión: identificar activos y dependencias, amenazas/vulnerabilidades, estimar probabilidad e impacto, evaluar, tratar (evitar, reducir, transferir/compartir o aceptar con autorización) y revisar riesgo residual. MAGERIT ofrece metodología de análisis y gestión de riesgos de sistemas de información en España; PILAR es herramienta asociada, no metodología idéntica. ISO/IEC 27001 define requisitos de sistema de gestión de seguridad de información (SGSI), ISO/IEC 27002 guía controles; ISO/IEC 27005 guía riesgo. ENS es marco normativo de su ámbito, no certificación ISO equivalente. NIST CSF 2.0 agrupa gobernar, identificar, proteger, detectar, responder y recuperar. No convertir una lista de controles en cumplimiento automático.

Clasificación de controles: preventivos (MFA, segregación, hardening), detectivos (alertas, registro, revisión), correctivos (respuesta, restauración), disuasorios (avisos, vigilancia), compensatorios suplen control cuando autorizado, administrativos (procedimientos), físicos y técnicos. Un control puede cumplir varios propósitos. Defensa en profundidad presupone fallos individuales y combina capas, no agrega herramientas sin integración. Mínimo privilegio otorga solo acceso necesario y temporal donde posible; segregación de funciones evita concentración incompatible; need-to-know restringe datos por función. Zero Trust exige verificación explícita, mínimo privilegio y asumir brechas, no confiar solo en ubicación interna. Seguridad por oscuridad no sustituye controles efectivos.

## 2. Seguridad física, lógica y amenazas

Seguridad física protege instalaciones, soportes y equipos: control de acceso, perímetro, cerraduras, identificación, registro de visitas, cámaras conforme a normativa, sensores, protección contra incendio/agua, climatización, energía y almacenamiento seguro. Una puerta de CPD abierta elimina beneficio de firewall frente a alguien con acceso a consola/cable. Seguridad lógica controla identidades, permisos, red, software, datos, cifrado, registro y configuración. Las capas físicas y lógicas se refuerzan: cifrado de disco restringe exposición ante robo, pero sesión desbloqueada puede exponer datos.

Amenazas accidentales: error humano, borrado, fallo eléctrico, defecto hardware, incompatibilidad, inundación; intencionales: fraude, robo, abuso de privilegios, malware, phishing, ataques a cadena de suministro, denegación. Malware incluye virus (se asocia a archivo/programa y se propaga al ejecutarse), gusano (propagación autónoma por redes según mecanismo), troyano (apariencia legítima), ransomware (busca extorsión, puede cifrar y/o robar), spyware (recoge información), rootkit (oculta/persiste bajo privilegios), bot (equipo controlado remotamente). Categorías se solapan; no asumir que todo ransomware solo cifra ni que antivirus detecta todos. Phishing suplanta comunicación para engañar, spear phishing dirigido, smishing SMS, vishing voz. BEC busca fraude mediante correo empresarial. Proteger: formación, verificación por canal independiente ante cambio de pago/credenciales, MFA resistente al phishing donde aplique, filtros, segmentación y límites.

Vulnerabilidades: software sin parche, configuración por defecto insegura, contraseñas reutilizadas, permisos excesivos, secretos embebidos, inyección SQL, XSS, fallos de memoria, exposición de servicios, confianza indebida. Un zero-day se usa para vulnerabilidad desconocida/no corregida según contexto; no toda CVE nueva es zero-day. Herramientas de inventario y escáner autorizado identifican versiones/configuraciones y posibles CVE; falsos positivos/negativos requieren contraste. No explotar sistemas para verificar sin autorización y alcance. Gestión de vulnerabilidades: descubrir, validar, priorizar, remediar, probar y registrar excepción/residual. La corrección puede ser parche, deshabilitación, ACL, WAF temporal, actualizar arquitectura o retirar producto fuera de soporte.

## 3. Identidad, autorización y controles

Autenticación utiliza factores conocimiento (contraseña/PIN), posesión (token/dispositivo/clave), inherencia (biometría). Dos contraseñas no son dos factores. MFA aumenta resistencia a credenciales robadas, pero métodos SMS o códigos introducidos pueden sufrir phishing, SIM swap o fatiga; llaves/passkeys FIDO/WebAuthn pueden resistir phishing por vinculación al origen cuando se configuran correctamente. Biometría no es contraseña reemplazable; valorar privacidad, falsos positivos/negativos y alternativas accesibles. FAR tasa de aceptación falsa, FRR rechazo falso, EER punto de igualdad en evaluación. No almacenar biometría sin base y protección. SSO reduce múltiples autenticaciones, concentra dependencia del proveedor; federación comparte confianza entre dominios. SAML y OpenID Connect permiten escenarios de identidad, OAuth 2.0 autorización delegada.

Autorización: DAC propietario controla acceso según política; MAC reglas centrales por etiquetas/clasificación (no confundir MAC criptográfico ni dirección MAC); RBAC roles, ABAC atributos del sujeto/recurso/entorno, ACL permisos sobre objeto. Denegar por defecto, revisar permisos heredados y cuentas privilegiadas. PAM puede significar Privileged Access Management (gestión accesos privilegiados), distinto de Pluggable Authentication Modules Linux. Usar cuentas individuales, acceso temporal, registro, bastion y rotación. Un usuario administrador no debería usar cuenta privilegiada para navegar/correo habitual. Sesión y token deben revocarse/expirar conforme riesgo; cerrar ventana no necesariamente revoca token.

Auditoría registra quién, qué, cuándo, dónde y resultado con integridad y acceso restringido. Correlacionar reloj fiable. Un log no debe incluir secreto ni más dato personal del necesario. SIEM consolida/correlaciona eventos; SOAR automatiza flujos bajo reglas y aprobación; EDR supervisa endpoint y facilita detección/respuesta, XDR integra señales de varias capas según producto. Antivirus tradicional firma/heurística y protección comportamiento, no garantía. HIDS/NIDS observan host/red. El tema 9 de este bloque profundiza en redes y VPN.

## 4. Criptografía simétrica y técnicas de cifrado

Criptografía transforma datos para proteger propiedades. Cifrado simétrico usa clave secreta compartida; eficiente para grandes volúmenes, problema de intercambio/gestión. AES (Advanced Encryption Standard, FIPS 197) cifra bloques de 128 bits con claves 128,192,256 bits; tamaño bloque no cambia con clave. DES usa clave efectiva 56 bits, obsoleto; 3DES legado retirado/desaconsejado para usos nuevos conforme a políticas. ChaCha20 es cifrador de flujo frecuente combinado con Poly1305 para autenticación. No usar algoritmos caseros ni claves derivadas de contraseñas mediante hash simple.

Los modos de bloque importan: ECB cifra bloques iguales a iguales con misma clave y revela patrones, no adecuado para datos generales; CBC encadena bloques y usa IV adecuado, requiere autenticación separada en esquema diseñado correctamente; CTR genera flujo con contador/nonce y exige nunca reutilizar combinación bajo clave; GCM es modo AEAD (Authenticated Encryption with Associated Data) que proporciona confidencialidad e integridad/authenticidad criptográfica del mensaje y autentica datos asociados sin cifrarlos, requiere nonce único por clave y verificación de tag. CBC/CTR sin autenticación no protegen modificación. ChaCha20-Poly1305 AEAD. El IV/nonce no suele ser secreto, debe satisfacer requisitos de unicidad/impredecibilidad del modo. No reutilizar nonce GCM, pueden perderse garantías. Las bibliotecas de alto nivel generan/gestionan parámetros conforme a protocolo; no diseñar combinación manual.

Cifrado en reposo protege disco, backup, base o fichero; cifrado en tránsito protege canal; extremo a extremo intenta reservar plaintext a extremos autorizados. Un disco cifrado desbloqueado no impide que malware con permisos lea datos. Cifrado transparente de BD protege archivos físicos según producto, no evita abuso por usuario SQL autorizado. Cifrado de aplicación puede limitar acceso de infraestructura, complica búsquedas y gestión de claves. Gestión de claves: generación CSPRNG, distribución, acceso, rotación, revocación, almacenamiento, recuperación, destrucción. HSM protege operaciones/claves con controles hardware; TPM vincula ciertas claves/mediciones a plataforma; KMS gestiona claves, permisos y log, no es automáticamente HSM dedicado. Envelope encryption cifra datos con DEK y envuelve DEK con KEK, permite rotar KEK sin recifrar todo según esquema. Separar copia de datos cifrados y claves bajo custodia, evitar pérdida irreparable.

## 5. Hash, MAC, contraseñas y asimétrica

Una función hash criptográfica produce resumen de longitud fija; no es cifrado reversible. Propiedades esperadas: resistencia preimagen, segunda preimagen y colisiones (dos entradas distintas mismo hash). SHA-256/SHA-384/SHA-512 familia SHA-2, SHA-3 otra construcción; MD5 y SHA-1 presentan debilidades de colisión, no adecuados para firmas/integridad frente a adversario. Un hash de archivo comparado con hash obtenido de fuente confiable verifica integridad, pero si atacante sustituye archivo y hash publicado juntos sin autenticación, no prueba origen. HMAC combina clave secreta y función hash para integridad/autenticación entre poseedores de clave; no provee no repudio frente a tercero porque ambos podrían generar MAC. No confundir checksum CRC de errores accidentales con hash criptográfico.

Las contraseñas se almacenan mediante función de derivación resistente a búsqueda (Argon2id, scrypt, bcrypt o PBKDF2 según política/compatibilidad), sal única aleatoria almacenada junto al hash y factor de coste revisable. Sal evita tablas precalculadas y que contraseñas iguales tengan hash igual con sal distinta; no es secreto y no evita probar diccionario para cada hash. Pepper secreto opcional separado bajo custodia. No almacenar contraseñas en texto ni cifrado reversible ordinario. La validación no recupera contraseña, deriva comparación. MFA y límites de intentos complementan, no sustituir por política de complejidad arbitraria sin evaluar buenas prácticas. Las claves de cifrado requieren aleatoriedad suficiente, no derivarlas de timestamp.

Criptografía asimétrica usa pares de claves pública/privada. Cifrado hacia destinatario usa pública y descifrado privada dentro del esquema; firma genera con privada y verifica con pública. RSA permite cifrado y firma bajo esquemas/padding diferentes; RSA-OAEP para cifrado y RSA-PSS para firma son ejemplos, no «RSA bruto». ECC usa curvas elípticas, ECDH acuerda claves y ECDSA firma; EdDSA (Ed25519 según esquema) firma, X25519 acuerdo de claves, no intercambiables. Diffie-Hellman acuerda secreto, no autentica por sí solo contra intermediario; protocolo debe autenticar negociación. El cifrado híbrido usa asimétrica para acordar/proteger clave simétrica y simétrica para datos. La longitud de clave no se compara directamente entre AES, RSA y ECC. Seguridad poscuántica: NIST publicó ML-KEM (FIPS 203, encapsulación), ML-DSA (204, firmas) y SLH-DSA (205, firmas); evaluar estándares/planes actualizados, no afirmar que toda comunicación clásica es actualmente rota. La migración requiere inventario cripto, agilidad y compatibilidad.

## 6. Firma digital, certificados y protocolos

Una firma digital combina algoritmo, clave privada y datos (a menudo hash estructurado según esquema). Verificación con pública comprueba integridad y origen asociado a clave bajo condiciones criptográficas. No cifra documento ni impide que pueda leerse. Si se firma factura y luego se modifica una cifra, verificación debe fallar. Un hash compartido sin firma no acredita signatario. «Cifrar con clave privada» es explicación imprecisa universal: esquemas de firma tienen construcción propia. No repudio depende además de custodia de clave, identidad, evidencia y marco jurídico; no es garantía absoluta de matemática.

Certificado X.509 asocia clave pública con identidad/atributos, emisor CA, número de serie, periodo validez, firma del emisor y extensiones (Key Usage, Extended Key Usage, SAN, Basic Constraints). PKI integra CA raíz, intermedias, RA/autoridad registro, repositorios, suscriptores, revocación y políticas. Cadena termina en ancla confiable según cliente. Root self-signed puede ser confiable si distribuida por política; autofirmado desconocido no equivale a confianza. Verificar firmas de cadena, vigencia, uso, identidad/nombre y revocación según contexto. CRL lista certificados revocados; OCSP consulta estado individual y stapling permite adjuntar respuesta; no asumir disponibilidad ni éxito como prueba de todo. Sellado de tiempo vincula evidencia a instante según TSA confiable; ayuda a validar firma tras expiración/revocación considerando estado temporal y política. No es lo mismo fecha de ordenador.

eIDAS (Reglamento UE 910/2014 modificado, entre otros, por UE 2024/1183) distingue firma electrónica, avanzada y cualificada. Firma electrónica es concepto jurídico más amplio que firma digital criptográfica; avanzada cumple vinculación e identificación de firmante, control adecuado y detección de modificaciones según norma. Cualificada es avanzada basada en certificado cualificado y creada mediante dispositivo cualificado conforme a requisitos; tiene efecto jurídico equivalente a firma manuscrita en términos de Reglamento. No se deniega efecto/admisibilidad solo por forma electrónica o no cualificación. Sello electrónico se vincula a persona jurídica y finalidad de origen/integridad, no confundir firma de persona física. CAdES (CMS), XAdES (XML), PAdES (PDF) son familias de formatos; niveles de evidencia/timestamp y preservación dependen de perfiles. En España, consultar eIDAS, Ley 6/2020 y reglas del procedimiento. Firmar documento con imagen de rúbrica no aporta automáticamente garantías criptográficas/cualificación.

TLS protege canal mediante negociación de versión, algoritmos, acuerdo de clave y autenticación. HTTPS=HTTP sobre TLS; SSL histórico obsoleto, TLS 1.2/1.3 según política y compatibilidad. RFC Editor identifica RFC 9846 como actualización de TLS 1.3 que sustituye RFC 8446 a fecha de consulta; estudiar distinción de versiones y estándares vigentes. En TLS 1.3 se negocian suites AEAD y mecanismo de claves, se autentica servidor habitualmente certificado y opcionalmente cliente mTLS. Perfect forward secrecy busca que compromiso futuro clave estática no permita recuperar sesiones anteriores bajo condiciones; los modos de acuerdo efímero proporcionan propiedad. SSH protege acceso remoto y túneles, utiliza claves de host y autenticación de usuario; verificar huella de host confiable antes de aceptar. IPsec protege tráfico IP mediante ESP/AH e IKE según diseño; se desarrolla en IV.9. S/MIME/OpenPGP protegen contenido de correo; DNSSEC valida datos DNS firmados, no cifra.

| Técnica | Aporta principalmente | No sustituye |
|---|---|---|
| AES-GCM | Confidencialidad e integridad AEAD | Identidad jurídica |
| SHA-256 | Resumen e integridad con referencia confiable | Autenticación |
| HMAC | Integridad/autenticación compartida | Firma frente a tercero |
| Firma digital | Integridad y origen asociado a clave | Cifrado |
| Certificado | Vínculo identidad-clave bajo confianza | Autorización funcional |
| TLS | Canal protegido | Protección integral endpoint |

## 7. Infraestructura física de un CPD

Centro de proceso de datos (CPD) reúne equipos de cómputo, almacenamiento, comunicaciones y sistemas de soporte. Ubicación evalúa riesgo inundación, incendio, accesos, disponibilidad energía/red, estructura y crecimiento. Sala técnica con control de acceso zonificado, registro, escolta y armarios cerrados. Evitar conducciones de agua sobre equipos según diseño; detectores fuga, temperatura/humedad, humo y sistemas adecuados de extinción diseñados por profesionales. No improvisar intervención eléctrica o incendios. La normativa y prevención riesgos laborales se aplican. Pasillos calientes/fríos separan entrada de aire frío (frentes de servidores) y salida caliente (traseras); contención mejora eficiencia evitando mezcla. Paneles ciegos reducen recirculación. Climatización de precisión, redundancia, filtración, sensores y supervisión; objetivos de temperatura/humedad según especificación equipos y guías ASHRAE aplicables, no un único valor universal.

Racks 19 pulgadas habituales, unidad U=1,75 pulgadas≈44,45 mm. Un rack 42U no significa 42 servidores de 1U si se reservan switches, PDU, patch panels, espacios, peso/energía y acceso. Equipos pesados abajo y fijación según fabricante; no manipular batería/servidor pesado sin personal/técnica adecuada. Cableado estructurado, etiquetado extremos, rutas independientes de potencia/datos según norma, fibra con curvatura/radio y limpieza. Patch panel ordena terminaciones, no conmutador. Racks con PDU distribuyen energía, PDU inteligente monitoriza consumos. A/B feeds a fuentes redundantes según equipo y ruta real; dos cables a misma PDU no protegen caída de PDU.

SAI/UPS suministra temporalmente electricidad y acondiciona según tipo: offline/standby conmuta ante fallo, line-interactive regula perturbaciones con AVR típico, online doble conversión alimenta desde inversor continuamente en modo normal. Potencia VA aparente, W activa, factor de potencia W/VA. Un SAI 2.000 VA/1.800 W no admite 2.000 W. Carga 1.200 W con FP 0,9 ≈1333 VA; verificar ambas dimensiones, autonomía y pico según especificación. Autonomía depende de batería, carga, temperatura y eficiencia, no extrapolar linealmente desde etiqueta VA. Ejemplo idealizado, batería usable 1.200 Wh y carga 600 W, 2 h sin pérdidas; con eficiencia global 80% ~1,6 h, pero fabricante/descarga real determinan. Generador de respaldo sostiene interrupciones largas, ATS transfiere fuentes según diseño; SAI cubre transición y apagado ordenado. Pruebas y mantenimiento por personal cualificado.

Calor disipado aproximadamente igual potencia eléctrica consumida por IT; 10 kW IT ≈10 kW calor, 1 W≈3,412 BTU/h, 10.000 W≈34.120 BTU/h. Climatización debe considerar cargas adicionales, redundancia y condiciones externas. PUE = energía total instalación / energía equipo IT en periodo/frontera definidos, ideal cercano a 1. Si energía total 180 MWh y TI 120 MWh, PUE=1,5; 60 MWh soporte, no significa 50% total sino 33,3% total. No compara productividad de servidores ni eficiencia de agua. WUE mide agua con definición específica. DCIM integra inventario, sensores y capacidad.

Redundancia N capacidad necesaria, N+1 unidad adicional, 2N duplicación completa según subsistema. N+1 no asegura rutas independientes ni protección de fallo común. Uptime Institute Tier I capacidad básica, Tier II componentes de capacidad redundantes, Tier III mantenibilidad concurrente (mantenimiento sin impacto en IT bajo criterios), Tier IV tolerancia a fallo además de mantenibilidad bajo estándar. No equiparar a garantías exactas de porcentaje de uptime ni certificación por contar UPS. TIA-942 es estándar distinto con clasificación propia; no confundir niveles. Diseñar dominios de fallo, doble alimentación, rutas de red, redundancia de cooling, quórum y backup externo.

## 8. Gestión de incidencias y soporte remoto

Un incidente de servicio es interrupción no planificada o reducción de calidad, o fallo que puede afectar servicio. Un problema es causa o posible causa de uno o más incidentes; un error conocido documenta problema analizado según prácticas. Solicitud de servicio es petición habitual (alta, información, instalación estándar) distinta de restaurar interrupción. Evento es cambio de estado relevante registrado; alerta notifica condición que requiere evaluación. Incidente de seguridad implica compromete o amenaza seguridad según marco, puede coexistir con incidencia TI. ITIL 4 orienta prácticas ITSM, no certifica por sí solo seguridad. Prioridad combina impacto y urgencia según matriz; severidad describe gravedad técnica, pueden diferir. SLA acuerdo de nivel de servicio, OLA acuerdo interno de soporte, UC contrato de soporte subyacente según terminología habitual.

Flujo: detección/registro, categorización, priorización, diagnóstico inicial, escalado funcional a especialista o jerárquico por impacto, investigación, solución/mitigación, restauración, confirmación usuario/monitorización y cierre con evidencia. Ticket contiene id, fechas, servicio/activo, usuario autorizado, síntoma, pasos, impacto, logs minimizados, propietario, estado, solución y causa si conocida. No registrar contraseñas ni datos innecesarios. Service Desk punto de contacto; N1 atiende frecuentes, N2 especialización, N3 proveedor/desarrollo según organización. Major incident coordina respuesta rápida, comunicación y revisión posterior. Un incidente resuelto por workaround no elimina problema: abrir seguimiento para causa raíz.

Incidente seguridad: preparar, detectar/analizar, contener, erradicar, recuperar y aprender como flujo práctico; NIST SP 800-61 Rev.3 se alinea con CSF 2.0 y sustituye Rev.2, integra respuesta en gestión del riesgo. Contención puede aislar endpoint/red según autorización; preservar evidencias, registrar tiempos y cadena de custodia, coordinar responsables. No borrar logs/reinstalar sin valorar necesidad forense. En ámbito ENS, notificación según artículo 33 y cauces CCN-CERT aplicables; protección de datos, RGPD art. 33 exige notificar a autoridad competente en supuestos y plazos aplicables (sin dilación indebida, si posible 72 h tras constancia cuando proceda), art.34 comunicación a interesados cuando alto riesgo salvo casos previstos. No todo incidente TI es brecha notifiable; informar responsable/DPO y seguir protocolo. El técnico no decide unilateralmente comunicaciones legales.

Control remoto: RDP (TCP/UDP 3389 habitual) presenta escritorio, SSH TCP 22 consola/túneles seguros, VNC 5900+n típico transmite framebuffer, protección depende de variante/configuración; herramientas corporativas de asistencia remota usan agentes/brokers con permisos y trazabilidad. Windows Quick Assist, herramientas MDM/RMM y remotas Linux se eligen según política. No exponer RDP/VNC a Internet; gateway/VPN/bastion, MFA, ACL, NLA en RDP, cifrado y parches. Diferenciar asistencia (usuario presente y comparte sesión) de administración no atendida (requiere justificación, control y auditoría). Obtener autorización/consentimiento según política, confirmar identidad y ticket, explicar acciones, evitar observar datos personales ajenos, pedir que usuario introduzca credenciales sin revelar, desactivar redirección de archivos/clipboard si no necesaria, finalizar sesión y registrar acciones. No instalar software de acceso persistente sin autorización.

Caso: 100 usuarios no pueden autenticarse tras cambio DNS; prioridad alta por servicio crítico, correlacionar cambio y restaurar configuración aprobada. Comunicar estado, no publicar datos personales. Si una sola cuenta sufre acceso extraño y filtración, impacto seguridad puede ser alto aunque usuarios afectados pocos. Escalar al responsable/CSIRT, revocar sesiones/cambiar credenciales según procedimiento, conservar evidencia, medir acceso anómalo, restaurar, documentar medidas. No confundir rapidez de cierre con resolución segura.

## 9. Autoevaluación razonada

- ¿Amenaza y vulnerabilidad son iguales? No, causa potencial y debilidad.
- ¿Cifrado de disco protege sesión abierta comprometida? No necesariamente.
- ¿AES-256 bloque de 256 bits? No, 128 bits.
- ¿Un hash cifra datos? No.
- ¿Firmar con privada equivale universalmente a cifrar con privada? No.
- ¿Certificado concede permiso sobre todos recursos? No.
- ¿SAI 2 kVA equivale a 2 kW? Depende de factor y especificación.
- ¿Tier III equivale a tolerancia total a fallos? No, mantenibilidad concurrente; Tier IV tolerancia según estándar.
- ¿Incidente y problema? Interrupción/evento frente a causa o posible causa.
- ¿RDP abierto a Internet recomendable? No, acceso remoto controlado.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Administración remota

La administración remota es el **conjunto de técnicas, protocolos y herramientas** que permiten a los administradores de red gestionar, configurar y supervisar dispositivos sin necesidad de acceso físico directo a los mismos. Esta capacidad resulta fundamental en entornos empresariales modernos, donde la infraestructura de red puede estar distribuida en múltiples ubicaciones geográficas, edificios o plantas, haciendo impracticable y costoso el desplazamiento físico para cada tarea administrativa.

La evolución tecnológica ha transformado la administración remota de una conveniencia operativa a una **necesidad estratégica**. En organizaciones con sedes distribuidas, centros de datos remotos o infraestructuras cloud híbridas, la capacidad de gestionar dispositivos a distancia determina directamente la velocidad de respuesta ante incidentes, la eficiencia en la implementación de cambios y la capacidad de mantener niveles de servicio adecuados. Sin administración remota efectiva, problemas menores pueden escalar rápidamente debido a los tiempos de desplazamiento del personal técnico.

Sin embargo, la administración remota introduce **consideraciones críticas de seguridad**. Cada mecanismo de acceso remoto constituye potencialmente un vector de ataque que podría ser explotado por actores maliciosos para comprometer dispositivos críticos de la infraestructura. Por ello, es imprescindible implementar protocolos seguros que garanticen autenticación robusta, cifrado de comunicaciones, control de acceso granular y registro exhaustivo de todas las actividades administrativas realizadas remotamente.

La **diversidad de protocolos y herramientas** de administración remota responde a diferentes necesidades operativas. Mientras que protocolos como SSH proporcionan acceso interactivo seguro mediante línea de comandos para configuraciones manuales, SNMP permite la consulta automatizada de información de estado y configuración de dispositivos. Interfaces web de administración ofrecen gestión intuitiva mediante navegador, y herramientas de automatización permiten ejecutar operaciones masivas sobre múltiples dispositivos simultáneamente.

La tendencia actual en administración de redes apunta hacia la **automatización progresiva** de tareas repetitivas mediante scripting y herramientas de orquestación. La gestión manual individual de cada dispositivo resulta ineficiente en redes con decenas o cientos de elementos. Scripts automatizados, plantillas de configuración y herramientas como Ansible, Python o PowerShell permiten aplicar cambios consistentes, reducir errores humanos y liberar tiempo del personal técnico para tareas de mayor valor añadido.

A continuación se detallan los elementos fundamentales que componen la administración remota de dispositivos de red:

| **Epígrafe** | **Contenido** |
| --- | --- |
| **3.3.1. SSH y acceso seguro** | Implementación de protocolos seguros para acceso remoto interactivo a dispositivos, incluyendo SSH, autenticación mediante claves públicas, deshabilitar protocolos inseguros como Telnet y configuración de acceso restringido. |
| **3.3.2. SNMP** | Configuración y uso del Simple Network Management Protocol para monitorización y gestión de dispositivos, incluyendo versiones del protocolo, comunidades, traps y consultas de información operativa. |
| **3.3.3. Protocolos de gestión remota** | Otros mecanismos de administración como interfaces web HTTPS, APIs REST, Netconf/Yang, consolas de gestión out-of-band y herramientas propietarias de fabricantes. |
| **3.3.4. Automatización y scripting** | Implementación de scripts y herramientas de automatización para ejecutar tareas repetitivas, aplicar configuraciones masivas, recopilar información de múltiples dispositivos y orquestar cambios complejos de forma controlada. |

La administración remota efectiva requiere un **equilibrio óptimo entre seguridad, funcionalidad y eficiencia operativa**, garantizando que los administradores pueden gestionar la infraestructura ágilmente sin comprometer la protección de los sistemas críticos.

### SNMP

**Arquitectura y Componentes**

El modelo de gestión SNMP se basa en una arquitectura cliente-servidor compuesta por tres elementos fundamentales:

1.  **Gestor SNMP (Manager):** Es la entidad central (consola de administración) que ejecuta el software de supervisión (NMS - Network Management System). Su función es consultar a los agentes, recibir alertas y procesar la información para mostrarla al administrador.
2.  **Agente SNMP (Agent):** Es un proceso software que se ejecuta en el dispositivo gestionado (router, switch, servidor, impresora). Recopila información local sobre el estado del dispositivo y la almacena en una base de datos estructurada. Responde a las peticiones del gestor y envía alertas no solicitadas.
3.  **MIB (Management Information Base):** Es la base de datos virtual y jerárquica que reside en el dispositivo. Define qué parámetros ("objetos gestionados") pueden ser monitorizados o configurados.
- **Estructura:** Se organiza como un árbol invertido. Cada objeto se identifica mediante un **OID** (Object Identifier), una secuencia numérica única (ej. `1.3.6.1.2.1...`).
- **MIB-II:** Es el estándar básico (RFC 1213) que deben soportar todos los dispositivos, incluyendo grupos como System, Interfaces o IP.

**Operaciones y Mensajes SNMP**

El protocolo utiliza el puerto **UDP 161** para el intercambio de mensajes de consulta/respuesta y el puerto **UDP 162** para la recepción de alertas (Traps).

Las operaciones primitivas son:
- **GET:** El gestor solicita al agente el valor de un objeto específico (ej. "¿Cuál es el uso de CPU?").
- **GET-NEXT:** Se utiliza para recorrer secuencialmente una tabla de la MIB (ej. leer la siguiente fila de la tabla de enrutamiento).
- **SET:** El gestor envía una orden al agente para modificar el valor de una variable (ej. "Apagar interfaz 1"). Es el mecanismo de **configuración remota**.
- **TRAP:** El agente envía un mensaje asíncrono y no solicitado al gestor para notificar un evento crítico (ej. "Enlace caído" o "Temperatura alta").
- **GET-BULK (SNMPv2/v3):** Permite recuperar grandes bloques de datos en una sola petición, optimizando el ancho de banda frente a múltiples `GET-NEXT`.

**Versiones y Seguridad**

La evolución del protocolo ha estado marcada por la necesidad de mejorar la seguridad, que era inexistente en su diseño original.

| Versión | Características de Seguridad | Funcionalidad |
| --- | --- | --- |
| **SNMPv1** | **Inseguro**. Utiliza "comunidades" (cadenas de texto plano como contraseñas) para autenticar. Las comunidades por defecto suelen ser `public` (lectura) y `private` (escritura). No cifra los datos. | Funcionalidad básica. Contadores de 32 bits (insuficientes para redes Gigabit). |
| **SNMPv2c** | **Inseguro**. Mantiene el esquema de comunidades de texto plano. | Introduce la operación **`GetBulk`** y contadores de 64 bits para redes de alta velocidad. |
| **SNMPv3** | **Seguro**. Introduce el modelo **USM** (User-based Security Model). | Soporta **Autenticación** (MD5/SHA) para verificar la identidad, **Cifrado** (DES/AES) para confidencialidad y control de acceso granular. |

### Protocolos de gestión remota

**Protocolos de Instrumentación y Monitorización Avanzada (WMI y RMON)**

Más allá del control interactivo, existen protocolos diseñados para la recolección automatizada de métricas y la gestión proactiva.
- **WMI (Windows Management Instrumentation):**
- Es la implementación de Microsoft del estándar WBEM (Web-Based Enterprise Management).
- Permite obtener información detallada del estado del sistema (hardware, inventario de software, procesos) y ejecutar acciones de gestión en entornos Windows.
- **Rendimiento:** A diferencia de SNMP, el uso intensivo de WMI puede generar una carga significativa de CPU en los equipos gestionados.
- **RMON (Remote Monitoring):**
- Es una extensión del protocolo SNMP (definida en RFC 1757 y RFC 2819) diseñada para mejorar la gestión de redes distribuidas y resolver problemas de escalabilidad.
- **Funcionamiento:** Utiliza sondas o agentes inteligentes que analizan el tráfico localmente en un segmento de red. En lugar de enviar todos los datos al servidor central (lo que saturaría la red), la sonda RMON procesa la información y solo envía estadísticas acumuladas o alarmas cuando se superan ciertos umbrales.
- **Versiones:**
- **RMON1:** Opera en la capa 2 (Enlace), proporcionando estadísticas basadas en direcciones MAC y tramas Ethernet.
- **RMON2:** Extiende la visibilidad a la capa 3 (Red) y superiores, permitiendo analizar el tráfico por direcciones IP y protocolos de aplicación.

**Gestión de Energía y Acceso Fuera de Banda**

- **WOL (Wake on LAN):**
- Estándar que permite encender remotamente un ordenador apagado enviando una trama especial a través de la red.
- **Requisito:** La tarjeta de red (NIC) debe ser compatible y permanecer en espera (standby) con alimentación auxiliar.
- **Magic Packet:** El encendido se activa al recibir una trama de difusión que contiene 6 veces la dirección MAC del equipo destino, conocida como "Trama Mágica". Al operar en capa 2, normalmente no atraviesa routers (requiere forwarding dirigido para funcionar entre subredes).
- **ACPI (Advanced Configuration and Power Interface):**
- Especificación que permite al sistema operativo controlar la gestión de energía del hardware (suspensión, hibernación, apagado), integrándose con tecnologías como WOL para la gestión remota eficiente.

### Automatización y scripting

**Concepto y Beneficios de la Automatización**

La automatización de redes y sistemas consiste en el uso de software para realizar tareas de gestión, configuración, pruebas y despliegue que tradicionalmente realizaban los administradores de forma manual. El objetivo no es solo la velocidad, sino la **consistencia** y la **reducción del riesgo** operativo.

**Beneficios Clave:**
- **Reducción de errores humanos:** Elimina fallos tipográficos o de procedimiento en tareas repetitivas.
- **Escalabilidad:** Permite aplicar cambios a miles de dispositivos simultáneamente desde una ubicación central, algo inviable manualmente.
- **Eficiencia operativa:** Libera al personal de TI de tareas tediosas (trabajo repetitivo o toil), permitiéndoles centrarse en la innovación.
- **Cumplimiento continuo:** Asegura que los sistemas mantengan una configuración base (baseline) deseada y corrige desviaciones automáticamente (auto-remediación).

**Herramientas de Scripting y Gestión de Configuración**

Para implementar la automatización, se utilizan lenguajes de scripting y herramientas de gestión de configuración (CM).

**1. PowerShell (Entornos Microsoft)**
Es el marco de automatización y configuración multiplataforma de Microsoft.
- **Cmdlets:** Los comandos en PowerShell se denominan **`cmdlets`** (pronunciado command-lets). Siguen una sintaxis `Verbo-Sustantivo` (ej. `Get-Service`, `Stop-Process`).
- **DSC (Desired State Configuration):** Una extensión de PowerShell que permite administrar la infraestructura como código (IaC), definiendo el estado deseado de los servidores (ej. "el servicio IIS debe estar corriendo") y asegurando que se cumpla automáticamente.

**2. Herramientas de Orquestación y Gestión de Configuración (CM)**
Estas herramientas permiten definir el estado de la infraestructura de forma declarativa.
- **Ansible:** Herramienta de automatización de código abierto que facilita el despliegue de aplicaciones y la gestión de configuraciones. Es notable por ser agentless (sin agentes), utilizando protocolos estándar como SSH para comunicarse con los nodos.
- **Puppet / Chef / SaltStack:** Otras soluciones populares para la administración de configuraciones en sistemas Unix/Linux y Windows, que permiten la gestión centralizada y declarativa.

**3. Shell Scripting (Entornos Linux/Unix)**
El uso de scripts en **Bash** o **Perl** sigue siendo fundamental para tareas de administración local, procesamiento de logs y automatización de tareas programadas mediante `cron`.

### Seguridad y detección de amenazas

**Sistemas SIEM**

Un sistema **SIEM** (Security Information and Event Management o Gestión de Información y Eventos de Seguridad) representa el componente analítico central en las arquitecturas de seguridad de red modernas. Esta tecnología surge de la convergencia de dos disciplinas complementarias: **SIM** (Security Information Management), enfocada en el almacenamiento, la recolección centralizada y el análisis retrospectivo de registros, y **SEM** (Security Event Management), centrada en la monitorización de la infraestructura, el análisis en tiempo real y la notificación de alertas.

El objetivo fundamental de un SIEM es dotar a la organización de un repositorio centralizado que permita revisar, analizar y correlacionar los registros de auditoría y tráfico provenientes de múltiples componentes distribuidos dentro del sistema. Al centralizar esta información, los analistas de seguridad obtienen un conocimiento global de la situación (situational awareness) que sería imposible de alcanzar observando los dispositivos de red de forma aislada.

### IDS e IPS

**Sistema de Detección de Intrusos (IDS)**

Un **IDS** (Intrusion Detection System) es un mecanismo de monitorización que analiza el tráfico de red o el comportamiento de los sistemas en busca de actividades sospechosas o violaciones de políticas, generando las alertas correspondientes.
- **Naturaleza Pasiva:** El IDS tradicional opera "fuera de banda" (out-of-band). Se conecta típicamente a un puerto **SPAN o Mirror** en un switch, lo que le permite recibir una copia de todo el tráfico que atraviesa el punto de agregación sin interferir en el flujo real de datos.
- **Desventajas:** Dado que no está en la línea de tránsito del tráfico (no in-line), un IDS no puede bloquear el ataque por sí mismo en tiempo real de forma directa, limitándose a alertar al administrador o al sistema de gestión de eventos (SIEM).
- **Gestión de Alertas:** Todos los sistemas de detección generan un cierto nivel de **falsos positivos** (alertas sobre tráfico legítimo) y falsos negativos (ataques no detectados). Es necesario aplicar filtros contextuales y mantener las reglas actualizadas para evitar la "fatiga de alertas".
- **Estándar de la Industria:** **Snort** es el sistema IDS de código abierto más común y extendido. Su eficacia se basa en un motor que utiliza un conjunto de reglas (Snort rules) que deben ser descargadas y actualizadas constantemente para identificar nuevas amenazas.

**Sistema de Prevención de Intrusos (IPS)**

Un **IPS** (Intrusion Prevention System) es cualquier sistema que amplía las capacidades de un IDS, añadiendo la capacidad técnica de **prevenir activamente** la intrusión intentada. 
- **Naturaleza Activa:** A diferencia del IDS, el IPS se despliega **en línea** (in-line). Todo el tráfico debe atravesar físicamente el dispositivo IPS antes de llegar a su destino.
- **Acciones de mitigación:** Al detectar una amenaza, el motor IPS puede ejecutar acciones inmediatas preconfiguradas, tales como: bloquear el tráfico (drop), restablecer la conexión TCP (reset), o poner en cuarentena la dirección IP del atacante durante un tiempo de expiración determinado.
- **Impacto operativo:** Al operar en línea, el IPS debe realizar el análisis a velocidades de Gigabit para no introducir latencia (cuellos de botella) en la red. Un falso positivo en un IPS es más crítico que en un IDS, ya que implica la interrupción directa de un servicio legítimo para el usuario.

**Clasificación según el Método de Detección**

Tanto los sistemas IDS como los IPS utilizan principalmente dos metodologías para identificar el tráfico malicioso, las cuales son complementarias en las soluciones modernas:

| Método de Detección | Mecanismo de funcionamiento | Ventajas y Limitaciones |
| --- | --- | --- |
| **Basado en Firmas** (Signature-based) | Compara el contenido de los paquetes contra una base de datos de patrones o cadenas de bits conocidos que corresponden a ataques documentados (firmas). | Muy rápido y preciso para ataques conocidos. Sin embargo, es ineficaz frente a ataques nuevos de "día cero" (zero-day) o ante tráfico cifrado sin descifrar previamente. |
| **Basado en Anomalías** (Anomaly-based) | Utiliza heurística, estadísticas y algoritmos (frecuentemente apoyados por Aprendizaje Automático - ML) para establecer una **línea base** de comportamiento normal. Cualquier desviación significativa dispara la alerta. | Es capaz de detectar ataques desconocidos o nuevas variantes. El inconveniente es que genera una tasa mucho mayor de falsos positivos y requiere un periodo de entrenamiento inicial. |

**Arquitectura de Implementación (NIDS vs HIDS)**

Dependiendo de su ubicación y alcance, los sistemas se clasifican en:

1.  **NIDS / NIPS (Network-based):** Se ubican en puntos estratégicos de la infraestructura (ej. detrás del cortafuegos perimetral o en el núcleo) para monitorizar el tráfico de segmentos enteros de red. 
2.  **HIDS / HIPS (Host-based):** Se instalan como agentes de software en estaciones de trabajo o servidores individuales (endpoints). Monitorizan el tráfico local, las llamadas al sistema operativo y las modificaciones en los archivos del sistema, proporcionando una última línea de defensa.

Esquema de implementación en red:

```text
[Despliegue IDS - Pasivo/SPAN]
                                 Copia del tráfico
Internet ── Firewall ── Switch ══════════════════> [ NIDS (Ej. Snort) ] ──> Alertas
                           │
                       Servidores

[Despliegue IPS - Activo/En línea]

Internet ── Firewall ── [ NIPS ] ── Switch ── Servidores
                    (Filtra y bloquea)
```

### Sistemas SIEM

**Funciones y Capacidades Técnicas del SIEM**

Las normativas y marcos de seguridad, como los controles de la familia Audit and Accountability (AU) e Incident Response (IR) del NIST SP 800-53, definen las capacidades técnicas críticas que todo SIEM debe proporcionar:
- **Ingesta y Revisión Centralizada:** El sistema debe proveer la capacidad de recolectar masivamente eventos generados por dispositivos de red (cortafuegos, routers), servidores, endpoints y aplicaciones. Esta recolección se apoya frecuentemente en el envío de registros mediante protocolos como **Syslog** (formateados a menudo bajo estándares estructurados como CEF o Common Event Format) o flujos estadísticos (NetFlow).
- **Correlación de Eventos:** Es el motor lógico que diferencia a un SIEM de un simple servidor de logs. La correlación consiste en integrar los procesos de revisión y análisis de registros dispares para investigar y responder automáticamente a indicios de actividades ilícitas, no autorizadas o inusuales. Un evento aislado (como un intento fallido de inicio de sesión) puede no ser indicativo de un ataque, pero si el SIEM correlaciona miles de fallos en distintas máquinas seguidos de un inicio de sesión exitoso y la escalada de privilegios en el Directorio Activo, el motor lo identificará como un ataque de fuerza bruta exitoso.
- **Detección Automatizada y Análisis de Comportamiento:** Las soluciones SIEM modernas (como Microsoft Sentinel) incorporan algoritmos de aprendizaje automático (Machine Learning) y herramientas de automatización para revisar de forma continua los registros. Estos sistemas generan alertas basadas en el análisis de desviaciones frente a unas líneas base (baselines) de comportamiento previamente establecidas para los usuarios, la red y las aplicaciones.
- **Integración y Contextualización Avanzada:** Para reducir los falsos positivos y mejorar la capacidad de identificar actividades inapropiadas, el SIEM integra el análisis de los logs con datos externos. Esta información de contexto incluye la integración de inteligencia de amenazas (Threat Intelligence), resultados de escaneos de vulnerabilidades y datos de rendimiento de la red.
- **Apoyo a la Respuesta ante Incidentes:** Las plataformas analíticas del SIEM son la base para establecer una capacidad operativa eficaz de manejo de incidentes. Priorizan las alertas generadas por urgencia y severidad (reducción de ruido), permitiendo a los defensores centrar los esfuerzos de investigación, contención y recuperación técnica ante las brechas más críticas.

### Detección de tráfico malicioso

**Enfoques y Técnicas de Detección**

La evolución de las amenazas ha forzado la transición de un modelo puramente reactivo basado en firmas hacia sistemas dinámicos impulsados por Inteligencia Artificial y análisis de comportamiento.

1.  **Inspección Profunda de Paquetes (DPI - Deep Packet Inspection):**
    Analiza la carga útil (payload) del paquete hasta el nivel 7 del modelo OSI para identificar la aplicación subyacente y detectar patrones exactos de ataques.
    
2.  **Clasificación Conductual (Behavioral Classification):**
    El cifrado masivo del tráfico web (HTTPS, TLS 1.3) impide el análisis tradicional de la carga útil mediante DPI. Para superar esta limitación, se implementan métodos inteligentes de gestión y detección basados en el comportamiento.
- El sistema extrae características temporales y estadísticas del flujo que permanecen visibles a pesar del cifrado, como la distribución del tiempo entre llegadas de paquetes, el tamaño de los mismos y los patrones de ráfaga (burst patterns).
- La aplicación de algoritmos de Aprendizaje Automático (Machine Learning) permite comparar estas métricas con modelos conductuales establecidos para identificar tráfico anómalo o malicioso con un alto grado de precisión.

3.  **Filtrado de Reputación IP y DNS:**
    Los dispositivos de seguridad perimetral se conectan a bases de datos globales que clasifican direcciones IP y nombres de dominio según su peligrosidad. Esto permite bloquear de forma preventiva el tráfico hacia servidores conocidos por distribuir malware o actuar como centros de Mando y Control (C&C) de botnets.

**Tecnologías de Seguridad y Respuesta (XDR)**

La arquitectura de defensa requiere la consolidación de eventos procedentes de diversos vectores.
- **Sistemas XDR (Extended Detection and Response):**
    Es la evolución natural del EDR (enfocado solo en el puesto de trabajo) y del SIEM tradicional. El XDR recolecta telemetría de múltiples recursos en toda la organización (registros de flujos de red, puntos finales, servicios en la nube e identidades) y centraliza la información en una única consola. Utiliza analítica avanzada para correlacionar eventos dispersos, reduciendo el ruido operativo de las alertas aisladas y automatizando la remediación del tráfico malicioso.
- **Protección contra Código Malicioso (Sandboxing):**
    Los cortafuegos de nueva generación (NGFW) incorporan funciones de Desarme y Reconstrucción de Contenido (CDR) en tiempo real y reenvían archivos sospechosos no reconocidos a entornos aislados (sandboxes) para analizar su comportamiento antes de permitir que alcancen al usuario final.
- **DNS Sinkholing / Redirecting:**
    Método utilizado para redirigir el tráfico dirigido a direcciones IP maliciosas hacia un entorno controlado (sumidero) por razones de seguridad. Permite analizar el comportamiento anómalo y evitar que las máquinas infectadas contacten con sus servidores atacantes.

**Amenazas y Ataques Frecuentes en Redes**

La detección de tráfico debe hacer frente a una amplia taxonomía de ataques dirigidos contra las comunicaciones de la red corporativa.

| **Tipo de Ataque** | **Descripción y Mecanismo de Acción** |
| --- | --- |
| **Eavesdropping / Sniffing** | Ataque pasivo que compromete la confidencialidad. Consiste en la intercepción y obtención de información sin modificarla, mediante el uso de herramientas que capturan el tráfico que transita por un medio compartido (ej. redes inalámbricas o hubs). |
| **Spoofing (MAC / IP)** | Ataque de suplantación de identidad. El atacante falsifica su dirección origen (IP o MAC) dentro de las cabeceras de red para sortear controles de acceso (ACLs) basados en listas blancas o hacerse pasar por una entidad de confianza. |
| **Pharming** | Ataque que compromete la resolución de nombres. Consiste en manipular o corromper un servicio de infraestructura como DNS (DNS cache poisoning) para redirigir el tráfico del usuario hacia una página web falsa predeterminada por el atacante, simulando ser la original. |
| **Phishing** | Fraude basado en ingeniería social y suplantación. Se envía un mensaje (habitualmente correo electrónico) haciéndose pasar por una entidad de confianza para solicitar datos personales, contraseñas o datos bancarios de la víctima. |
| **Ransomware** | Código malicioso (malware) diseñado para secuestrar información. Cifra los datos del disco duro de la víctima o bloquea el acceso al sistema, exigiendo un pago económico (rescate) a cambio de la clave de descifrado. |
| **Hoax** | Alarma falsa o bulo. Es un mensaje inofensivo distribuido por correo electrónico que alerta sobre un problema informático inexistente con la intención de engañar al usuario para que realice acciones perjudiciales en su sistema o reenvíe el mensaje masivamente. |

### Respuesta ante incidentes

**Fases del Proceso de Respuesta a Incidentes**

Una gestión eficaz de respuesta a incidentes no se improvisa bajo ataque, sino que sigue una metodología estructurada. Según los estándares internacionales y las buenas prácticas operativas, el ciclo de vida se divide en las siguientes etapas:

1.  **Preparación (Preparation):** Es la planificación de la estrategia de respuesta con base en un análisis y evaluación previa de los riesgos. Implica establecer equipos de respuesta, ubicar controles de monitorización en la red (antes de que ocurra el incidente) y garantizar que las políticas y procedimientos sean conocidos y accesibles.
2.  **Detección y Notificación (Detection & Notification):** Utilización de alertas y herramientas de monitorización de red (como IDS o SIEM) para identificar un evento anómalo. Durante esta fase se determina quiénes deben recibir las alertas, incluyendo contingencias e informes a autoridades externas o partes interesadas (accionistas, clientes, policía) si el incidente lo requiere.
3.  **Análisis y Respuesta Inicial (Analysis & Response):** Evaluación del alcance y el impacto real del incidente sin caer en el pánico ni sobrerreaccionar ante alertas menores. Permite establecer prioridades basadas en el riesgo analizado.
4.  **Contención o Contramedidas (Containment & Countermeasures):** Ejecución de acciones inmediatas para frenar la propagación de la amenaza. Incluye el aislamiento de sistemas, servicios, subredes o sedes completas. Operativamente, el aislamiento lógico (físico o virtual de la red) suele ser preferible a la desconexión eléctrica, con el fin de preservar las evidencias forenses residentes en la memoria volátil de los equipos.
5.  **Erradicación y Recuperación (Recovery):** Eliminación completa del componente malicioso y restauración paulatina de los servicios a un estado seguro y operativo. Es imperativo asegurar de manera estricta que no se están restaurando los sistemas a partir de copias de seguridad (backups) que ya hubieran sido alteradas o infectadas por el atacante. Durante esta fase se bloquean direcciones IP y protocolos a corto plazo para mitigar reincidencias.
6.  **Seguimiento y Lecciones Aprendidas (Follow-Up):** Documentación exhaustiva de todo el evento. Se evalúa el impacto total con los directivos y se extraen lecciones para mejorar los procesos de investigación, actualizar las firmas de detección y refinar las políticas de infraestructura.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_5](https://github.com/gabrilov/tai/blob/main/md/b4_5.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Autenticidad, trazabilidad y no repudio

**Trazabilidad [T]**

**Definición normativa (Anexo IV, RD 311/2022):**

**Explicación.** La trazabilidad garantiza que es posible reconstruir el historial de acciones realizadas sobre un sistema o sobre la información, vinculando cada acción a un sujeto identificado. Es el fundamento de los registros de auditoría y de la rendición de cuentas.

Se distingue de la autenticidad en que la autenticidad acredita el origen en el momento del acceso o comunicación, mientras que la trazabilidad permite reconstruir a posteriori qué hizo cada entidad y cuándo.

**Amenazas típicas:**

- Borrado o manipulación de registros de actividad (log tampering).
- Accesos con cuentas compartidas o anónimas que impiden la atribución.
- Ausencia o deficiencia de registros de auditoría.

**Medidas ENS asociadas (ejemplos):**

- op.exp.8 — Registro de la actividad (activado por dimensión T; escala hasta correlación automática de eventos en ALTO).
- op.acc.1 — Identificación (por dimensiones T y A; identificador único por entidad).
- op.acc.4 — Proceso de gestión de derechos de acceso.
- mp.info.3 — Firma electrónica (por dimensiones I y A).
- mp.info.4 — Sellos de tiempo (solo exigible en nivel ALTO de trazabilidad).

**Relación con el artículo 24.** El artículo 24 del RD 311/2022 (Registro de actividad y detección de código dañino) concreta la exigencia de trazabilidad como requisito mínimo: «cada usuario que acceda al sistema de información deberá estar identificado de forma única, de modo que se sepa, en todo momento, quién recibe derechos de acceso, de qué tipo son éstos, y quién ha realizado una determinada actividad».

**Fuentes:** [ENS, RD 311/2022](https://www.boe.es/eli/es/rd/2022/05/03/311); [CCN-STIC serie 800](https://www.ccn-cert.cni.es/es/series-ccn-stic/guias/series-ccn-stic/800-guia-esquema-nacional-de-seguridad.html); [NIST AES FIPS 197](https://csrc.nist.gov/pubs/fips/197/final); [FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final); [eIDAS](https://eur-lex.europa.eu/eli/reg/2014/910/oj); [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final); [Uptime Institute: clasificación Tier](https://journal.uptimeinstitute.com/explaining-uptime-institutes-tier-classification-system/). Ejemplos propios.
