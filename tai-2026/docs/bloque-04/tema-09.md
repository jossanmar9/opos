# Tema 9. Seguridad en redes, seguridad perimetral, VPN y puestos de usuario

**Programa:** seguridad en redes; seguridad perimetral; acceso remoto seguro a redes; redes privadas virtuales (VPN); seguridad del puesto del usuario.

## 1. Objetivos y modelo de amenazas

Una red segura permite prestar servicios a sujetos autorizados preservando confidencialidad, integridad, disponibilidad, autenticidad y trazabilidad. Una vulnerabilidad es debilidad susceptible de explotación; amenaza es circunstancia o agente capaz de causar daño; riesgo combina probabilidad e impacto en contexto. No todo dispositivo tiene igual criticidad. Identificar activos, propietarios, servicios, datos clasificados, dependencias, ubicaciones, interfaces y usuarios permite priorizar controles. Para sistemas sujetos al Esquema Nacional de Seguridad (Real Decreto 311/2022), la categoría se determina a partir de dimensiones de seguridad y se seleccionan medidas de los anexos, conforme a aplicabilidad y posibles medidas compensatorias. Protección de datos añade principios de minimización y seguridad adecuada, no basta instalar un firewall.

Amenazas comprenden escucha de tráfico sin protección, suplantación de direcciones o identidad, malware, explotación de servicios vulnerables, credenciales comprometidas, abuso interno, denegación de servicio, errores de configuración, fallos físicos y dependencias de terceros. Ataques de intermediario intentan acceder o modificar comunicación; cifrado con autenticación y validación de identidad mitiga, cifrado sin verificar extremo no basta. La inundación de tráfico puede saturar ancho de banda antes de llegar al firewall local; exige coordinación con operador, limitación y mitigación aguas arriba. Un incidente de confidencialidad puede no interrumpir servicio, de modo que monitorizar disponibilidad sola no basta.

Defensa en profundidad establece controles independientes y complementarios: identidad, puesto, enlace/red, aplicación, datos, detección y recuperación. Evitar depender de una única contraseña, ubicación o equipo. Principio de mínimo privilegio y necesidad de conocer: un usuario de nóminas no obtiene por defecto acceso a toda red. Separación de funciones y cuentas administrativas reduce errores y abuso. Zero trust plantea no conceder confianza implícita por ubicación de red; verificar explícitamente, limitar privilegios y asumir posibilidad de compromiso. No equivale a producto concreto, ni a prescindir de segmentación. Debe medirse con políticas comprensibles, identidad, contexto y telemetría.

## 2. Segmentación y arquitectura perimetral

El perímetro separa dominios de confianza, que pueden ser físicos o lógicos, externos e internos. La red de Internet es no confiable por defecto. DMZ aloja componentes que necesitan interacción externa, como reverse proxy, pasarela de correo o VPN; las aplicaciones y datos sensibles residen en zonas internas separadas. Un firewall de tres interfaces puede implementar zonas externa, DMZ e interna; dos firewalls ofrecen separación adicional según arquitectura. La DMZ no es una red sin reglas, ni todo servidor público debe poder iniciar conexiones a interior. La segmentación entre departamentos, servidores, administración, IoT, invitados, almacenamiento y copias reduce superficie de movimiento lateral.

Una VLAN separa dominios de broadcast en capa 2. No es por sí sola un control completo de seguridad: tráfico entre VLAN puede circular por router o switch L3; las ACL/firewalls deben autorizar flujos concretos. VRF mantiene tablas de rutas independientes; microsegmentación aplica controles más granulares a cargas/identidades. Una red de administración separada con bastión, identidad fuerte y registro protege interfaces de gestión. La red de copias debe tener permisos y credenciales diferenciados, y mecanismos contra modificación. En CPD se puede disponer de gestión fuera de banda con acceso estricto. Evitar publicar RDP, SSH, hipervisores o interfaces de switch directamente a Internet.

Ejemplo de matriz para sede electrónica: usuarios externos acceden a proxy DMZ por TCP 443; proxy accede a frontal interno por puerto autorizado y TLS; aplicación accede a base de datos solo por puerto y cuenta necesarios; administradores entran desde red de gestión mediante bastión y MFA; servidores consultan DNS/NTP y repositorios autorizados; registros se envían a colector. El servidor de base de datos no acepta acceso de toda DMZ ni navegación general a Internet. Por defecto denegar comunicaciones no justificadas, evaluar tanto entrada como salida y revisar dependencias como DNS, NTP, autenticación, certificados y replicación.

| Origen | Destino | Servicio | Decisión |
|---|---|---|---|
| Internet | Proxy DMZ | HTTPS 443 | Permitir |
| Internet | Base de datos | Cualquiera | Denegar |
| Proxy DMZ | Aplicación | HTTPS autorizado | Permitir |
| Aplicación | BD específica | Puerto del motor | Permitir |
| Invitados | Redes internas | Cualquiera | Denegar |
| Gestión | Bastión autorizado | Acceso admin | Permitir con MFA |
| Resto | Resto | No autorizado | Denegar |

La matriz conceptual se transforma en reglas concretas de interfaces, direcciones o grupos, protocolos, puertos, identidad y registro. Mantener propietario, justificación, ticket, fecha de expiración para excepciones y criterios de prueba. Un cambio debe simularse o probarse de forma controlada, con acceso alternativo y plan de reversión. Las reglas amplias por comodidad («cualquiera a cualquiera») dificultan auditoría y pueden perpetuarse tras una incidencia. Las redes IPv6 deben tener políticas equivalentes cuando activen conectividad; una ACL v4 no filtra automáticamente v6.

## 3. Firewalls, proxies y traducción de direcciones

Un filtro sin estado evalúa cada paquete según campos de cabecera e interfaz, sin conocer lógica de la conexión anterior. Es útil para reglas rápidas de capa 3/4. Un firewall con estado conserva tabla de conexiones, reconoce dirección/estado y autoriza tráfico de respuesta conforme a política, evitando abrir todos puertos efímeros. TCP permite observar indicadores y secuencias según implementación; UDP puede seguirse por temporizadores y tuplas aunque no tenga conexión propia. Las sesiones asimétricas pueden requerir diseños que compartan estado. Una tabla llena puede afectar disponibilidad; monitorizar capacidad y límites.

Un firewall de próxima generación (NGFW) integra inspección de aplicaciones, identificaciones/contexto, IPS y otras capacidades conforme al producto. No implica que descifre automáticamente TLS ni que toda inspección sea legal o adecuada. Interceptar TLS requiere CA gestionada, política, exclusiones y valoración de privacidad; puede afectar aplicaciones con mTLS o pinning. Un proxy directo intermedia peticiones de clientes, controla egreso y caché; el inverso representa servidor, puede balancear, aplicar TLS y reglas. Un WAF se orienta a tráfico HTTP y protege ante patrones de ataques web o abuso según configuración, no sustituye código seguro, autorización del backend ni actualizaciones. Un firewall de host aplica reglas cerca de carga, útil incluso ante clientes de la misma red.

Las ACL suelen seguir orden y primera coincidencia, aunque el comportamiento exacto depende de fabricante. En una lista con permiso general anterior a denegación específica, esta última puede quedar sombreada. Verificar tráfico nuevo y establecido, dirección de interfaz, familias IP, temporizadores y logging. Un ACL que permite 443 no garantiza HTTPS auténtico; un servicio puede escuchar otro protocolo en ese puerto. Filtrar egreso ayuda a impedir comunicaciones innecesarias y exfiltración, pero evitar afectar actualizaciones oficiales y dependencias legítimas.

NAT modifica direcciones. SNAT cambia origen, DNAT cambia destino, PAT/NAPT incluye puertos para multiplexación. Port forwarding suele ser DNAT con regla de acceso asociada; el hecho de crear traducción no implica permiso en todos firewall. NAT estático mapea direcciones fija; dinámico asigna de pool. Hairpin NAT permite alcanzar una dirección publicada desde interior en diseños específicos; DNS dividido puede ser alternativa. NAT dificulta algunos protocolos que transportan direcciones dentro del contenido y puede necesitar mecanismos específicos. Ocultar direcciones privadas no equivale a autenticación ni filtrado. IPv6 puede usar firewall sin NAT. Un control que solo permite tráfico de conexiones iniciadas desde interior limita entrada no solicitada, pero una máquina comprometida aún puede iniciar tráfico saliente si no se controla.

## 4. Detección, prevención y supervisión

IDS detecta y alerta sobre actividad sospechosa. NIDS analiza tráfico visible en red; HIDS se centra en hosts y eventos locales. IPS se sitúa de modo que puede impedir tráfico según reglas, con riesgo de falsos positivos. NDR analiza comportamiento de red; EDR analiza actividad de endpoints y permite respuesta. SIEM centraliza/correlaciona eventos; SOAR puede orquestar respuestas aprobadas; no son sinónimos de firewall. Firmas detectan patrones conocidos; anomalías comparan con línea base y requieren contexto. Los sensores tienen límites ante cifrado, posición, rutas asimétricas y volumen. SPAN/mirror duplica tráfico al sensor con posibles pérdidas por saturación; TAP puede ofrecer otra visibilidad según tecnología.

Un SOC puede definir casos de detección: autenticación anómala, múltiples fallos seguidos de éxito, conexión desde dispositivo no gestionado, cambios de reglas sin ticket, nuevo servicio escuchando, volumen atípico de salida, desactivación de agente o borrado de logs. Recoger eventos de VPN, directorio, DNS, DHCP, firewall, servidores, EDR, proxy y gestión. Los relojes deben sincronizarse; usar identificador de activo, zona horaria, origen, destino, cuenta bajo política de privacidad, acción y resultado. Conservar conforme a necesidades normativas y de seguridad, controlar acceso y proteger integridad. No registrar contraseñas, tokens íntegros o contenido personal innecesario.

Falso positivo es alerta por actividad benigna; falso negativo actividad indebida no detectada. La tasa depende de prevalencia y umbrales, no solo exactitud nominal. Ejemplo: de 10000 eventos, 10 maliciosos; detector 90% sensibilidad identifica 9; si 1% benignos generan alertas, aparecen aproximadamente 100 falsas, solo ~8% de alertas son reales. Esto justifica contexto, priorización y revisión, no desactivar protección. Una alarma de tráfico alto puede ser copia programada legítima o exfiltración: investigar identidad del proceso, destino, tipo de dato, ventana de cambio y línea base.

Mitigación DDoS combina capacidad, servicios de operador/CDN, rate limits, protección de aplicación y redundancia. QoS prioriza según diseño pero no crea ancho de banda; bloquear una IP compartida puede dañar usuarios legítimos. DNS y bastiones son dependencias críticas; una única instancia de firewall o VPN puede ser punto único de fallo. Alta disponibilidad activo/pasivo o activo/activo según producto, sincronización de estado/configuración, rutas y pruebas de conmutación. Verificar que la conmutación no abra tráfico sin controles.

## 5. Seguridad de acceso a redes internas

802.1X es control de acceso basado en puerto, con supplicant (cliente), authenticator (switch/AP) y servidor de autenticación habitualmente RADIUS. EAP transporta métodos de autenticación, por ejemplo EAP-TLS con certificados de dispositivo y validación del servidor. El enlace puede admitir tráfico de autenticación antes de acceso ordinario. La red puede asignar VLAN/rol mediante política. MAB (autenticación por MAC) se utiliza para dispositivos sin supplicant, con menor confianza porque MAC es suplantable; combinar con segmentación. NAC añade postura de dispositivo, inventario, cuarentena y control según producto. Para invitados, red independiente, acceso limitado y sin acceso a activos internos, no reutilizar credenciales privilegiadas.

Port security limita MAC aprendidas por puerto según configuración; no sustituye 802.1X. DHCP snooping restringe respuestas DHCP a interfaces de confianza y crea bindings; Dynamic ARP Inspection puede comprobar ARP contra bindings/ACL; IP Source Guard limita orígenes según bindings. En IPv6, RA Guard y controles correspondientes protegen frente a anuncios no autorizados bajo capacidades del equipo. Las configuraciones requieren identificar enlaces legítimos, dispositivos estáticos, alta disponibilidad y evitar denegación accidental. Desactivar puertos no utilizados, restringir VLAN permitidas en trunks, controlar STP con BPDU Guard en puertos de acceso apropiados y asegurar gestión del switch. No se debe cambiar roles de puertos sin documentar topología.

WPA2/WPA3 protegen acceso inalámbrico según modos y cifrados. WPA2-Personal usa PSK, WPA3-Personal SAE; Enterprise aplica 802.1X/EAP y autenticación individual según arquitectura. Evitar WEP y TKIP antiguos. Protected Management Frames protege determinadas tramas de gestión; en WPA3 requerido. Validar certificado del servidor EAP y no aceptar redes de nombre parecido por confianza visual. Un SSID oculto no aporta autenticación, filtrado MAC tampoco. Un punto de acceso corporativo debe inventariarse, actualizarse y monitorizarse. Redes públicas no confiables requieren transporte autenticado/cifrado y política de acceso; VPN no protege de engaños de aplicación.

## 6. VPN y modalidades de acceso remoto

Una VPN crea conectividad lógica sobre infraestructura compartida con mecanismos de túnel y, según tecnología, cifrado y autenticación. VPN de operador basada en MPLS puede separar tráfico sin cifrarlo; no asumir que toda VPN ofrece cifrado extremo a extremo. En site-to-site, dos pasarelas conectan redes (sedes) y los usuarios no necesariamente ejecutan cliente; en acceso remoto, un dispositivo establece túnel hacia concentrador/pasarela. Dos redes con rangos solapados dificultan routing; planificar direccionamiento o traducción específica. Un túnel añade cabeceras, reduce MTU efectivo y puede requerir ajuste MSS/PMTUD. El rendimiento depende de cifrado, hardware, enlaces y concurrencia.

Full tunnel lleva tráfico predeterminado del cliente por VPN, facilita control de egreso pero aumenta capacidad necesaria y puede afectar latencia; split tunnel encamina solo prefijos o aplicaciones definidos, reduce carga pero exige analizar coexistencia de redes, DNS y rutas. Las excepciones deben definirse, no dejar que usuario decida accesos arbitrarios. Split DNS resuelve nombres internos por servidores adecuados, evita fugas y problemas de dominios. Un cliente puede quedar conectado a VPN pero sin ruta hacia aplicación, sin resolución interna o sin autorización. Diferenciar conectividad y acceso efectivo. Comprobar ruta, DNS, estado del cliente, reloj, certificado y logs de autenticación.

Acceso remoto seguro: identidad individual, MFA resistente al phishing cuando sea viable, certificado o identidad del dispositivo, postura (parches, cifrado, EDR), acceso restringido a servicios requeridos, sesión con caducidad, revocación, registros y monitorización. Evitar cuentas compartidas, acceso permanente de terceros y contraseñas reutilizadas. ZTNA puede proporcionar acceso por aplicación/contexto en vez de conectar a una red completa; no es equivalente a una VPN tradicional aunque ambas habiliten acceso remoto. Bastiones y PAM gestionan privilegios elevados, autorizaciones temporales y auditoría con proporcionalidad. Escritorio remoto puede enviarse a través de pasarela autorizada con MFA y TLS, no publicar el servicio directamente sin arquitectura aprobada.

## 7. IPsec e IKE

IPsec es conjunto de protocolos de seguridad en capa IP. Las Security Associations (SA) determinan parámetros criptográficos y selectores según arquitectura; tienen dirección unidireccional, por lo que comunicación bidireccional utiliza asociaciones correspondientes. SPD (Security Policy Database) determina tráfico que se protege, permite o descarta; SAD almacena parámetros de SA. IKEv2 negocia algoritmos, autentica pares, establece IKE SA y Child SAs para tráfico IPsec, gestiona renovación y eliminación. Autenticación mediante certificados/firmas, claves precompartidas y métodos apropiados según modo. Una PSK compartida escala mal y su revocación afecta pares; usar alta entropía y diferenciación si se emplea.

AH (Authentication Header, protocolo IP 51) aporta integridad, autenticación origen de datos y antirrepetición cuando configurada, no confidencialidad. Protege campos IP relevantes que no cambian de manera incompatible; NAT dificulta AH. ESP (Encapsulating Security Payload, protocolo IP 50) puede aportar confidencialidad e integridad/autenticación y antirrepetición de acuerdo con suite, habitual con AEAD. ESP es el mecanismo predominante para VPN cifrada. IPsec en modo transporte protege carga del paquete y mantiene cabecera IP original externa; en modo túnel encapsula paquete IP completo dentro de otro con cabecera exterior, típico entre pasarelas. No confundir AH/ESP con puertos TCP ni UDP.

IKEv2 normalmente utiliza UDP 500, y NAT traversal UDP 4500 encapsula ESP cuando corresponde. No abrir únicamente TCP 443 esperando funcionamiento de IPsec estándar. El número SPI identifica SA junto con destino/protocolo según contexto. Contador de secuencia y ventana antirreplay permiten detectar duplicados; la renovación de claves limita exposición. Perfect forward secrecy de nuevas Child SAs depende de intercambio adicional/configuración. Seleccionar suites y grupos criptográficos conforme a guía vigente de seguridad, evitando algoritmos obsoletos. El firewall debe permitir solo pares y flujos necesarios; las políticas de túnel pueden ser por tráfico (policy-based) o interfaz/ruta (route-based) según solución.

Ejemplo: sede A 10.1.0.0/24 y sede B 10.2.0.0/24 conectadas por túnel IPsec entre pasarelas. Tráfico de A a B se selecciona y encapsula en ESP, con direcciones públicas de pasarelas en paquete exterior. Cliente conserva dirección interna. El retorno necesita SA, ruta y política inversas. Si IKE funciona pero no hay acceso a B, revisar Child SA, selectores, contadores TX/RX, NAT exento según diseño y firewall interno. Si paquete pequeño funciona pero transferencia grande falla, investigar MTU y mensajes ICMP requeridos. Registrar estados/errores sin publicar claves ni material de autenticación.

## 8. VPN basadas en TLS y otras alternativas

Las VPN TLS utilizan TLS o protocolos asociados para autenticar y proteger túneles/pasarelas. Pueden ofrecer portal web, acceso a aplicaciones o túnel de red mediante software. La denominación «SSL VPN» es histórica; debe utilizar TLS vigente. Pasarelas expuestas deben actualizarse con prioridad, limitar administración, revisar vulnerabilidades y certificados. OpenVPN utiliza su propio protocolo con canal de control TLS y canal de datos protegido, puede emplear UDP o TCP según diseño; transportar TCP dentro de TCP puede degradar rendimiento en pérdidas. WireGuard es túnel IP L3 moderno con pares de claves y criptografía fija según protocolo, usa UDP y configura AllowedIPs que intervienen en selección/validación de peers; no aporta por sí solo un sistema empresarial de MFA o gestión de usuarios. Integrar ciclo de vida de claves, rotación, revocación, inventario y logs.

| Tecnología | Aspecto distintivo |
|---|---|
| IPsec/IKEv2 | Seguridad a nivel IP, frecuente site-to-site |
| VPN TLS | Túnel o portal protegido por TLS según producto |
| WireGuard | Túnel IP sobre UDP con pares de claves |
| SSH | Canal seguro para administración, túneles limitados autorizados |
| MPLS VPN | Separación lógica de operador; cifrado no implícito |
| ZTNA | Acceso contextual a aplicaciones, sin confianza de red implícita |

No existe tecnología universalmente mejor: comparar interoperabilidad, autenticación, gestión central, certificaciones requeridas, alta disponibilidad, clientes, rendimiento, mantenimiento, registros, dependencias y políticas ENS. PPTP es opción histórica no apropiada para protección moderna; L2TP por sí solo no cifra, se ha combinado con IPsec. Eliminar protocolos obsoletos una vez comprobada transición.

## 9. Puesto del usuario y ciclo de vida

Un puesto de trabajo contiene datos, sesión e identidad de usuario y constituye vía de acceso a servicios internos. Configuración de referencia: sistema soportado y actualizado, arranque seguro según hardware, cifrado de disco (BitLocker/LUKS según plataforma), bloqueo de pantalla, privilegios estándar, cuentas de administración separadas, firewall local, EDR/antimalware, restricción de software, navegador gestionado, control de macros y aplicaciones autorizadas, inventario y copias según tipo de dato. Secure Boot verifica componentes de arranque conforme a cadena de confianza, TPM puede proteger material de claves; no garantiza ausencia de malware en sesión activa. Recuperación de claves debe gestionarse con controles, no guardar clave junto al equipo de forma insegura.

MDM/UEM permite inventario, configuración, cumplimiento, despliegue y borrado remoto autorizado, no sustituye EDR. BYOD exige delimitar acceso y datos, condiciones de privacidad, contenedores o perfiles gestionados, pérdida/retirada y método de soporte. Un antivirus tradicional se centra en detectar código malicioso, EDR recoge telemetría y respuesta según producto. Aplicaciones allowlist reduce ejecución no autorizada; comprobar compatibilidad de scripts y actualizaciones. Parches se priorizan por explotación conocida, criticidad, exposición y dependencia, con pruebas y ventanas; verificar instalación real y tratamiento de excepciones.

Phishing, smishing y llamadas fraudulentas intentan engañar a usuario o soporte. Comprobar origen por canal oficial independiente, no introducir credenciales en enlaces inesperados, no aprobar MFA no iniciada, comunicar mensajes sospechosos, evitar compartir códigos, y aplicar procedimientos de verificación para cambios de contraseña y recuperación. Una campaña de formación debe permitir reportar sin castigo, medir mejoras y no limitarse a señalar al usuario. Gestores de contraseñas autorizados y passkeys/WebAuthn pueden reducir reutilización y engaños; MFA push sin controles puede sufrir fatiga. Un técnico nunca debe pedir contraseña del usuario para diagnosticar. Si pérdida de equipo o sospecha de compromiso, revocar sesiones, aislar según protocolo y preservar registros mientras se escala a seguridad.

## 10. Respuesta a un caso integral

Un portátil conectado por VPN provoca alertas de salida y múltiples accesos a compartidos. El soporte valida ticket, identifica equipo/cuenta y hora, informa al equipo responsable, mantiene evidencias y aplica aislamiento autorizado por procedimiento EDR/red. Revocar sesiones/tokens según alcance y valorar credenciales afectadas; no borrar el equipo de inmediato si puede destruir evidencias relevantes. Revisar registros de identidad, VPN, DNS, firewall y EDR, otros dispositivos asociados, cuentas privilegiadas y redes alcanzadas. La recuperación puede requerir reinstalación desde imagen fiable, parches, renovación de credenciales, verificación de datos y reingreso controlado. Analizar causa y ajustar reglas, segmentación y formación. Notificar por canales institucionales conforme a responsables y obligaciones aplicables, no divulgar detalles personales a terceros.

La prueba de seguridad debe realizarse con autorización, alcance, horarios, criterios de interrupción, contactos, tratamiento de datos e informe de hallazgos. Una prueba de conectividad entre VLAN puede verificarse con intento de acceso normal al servicio autorizado y revisión de logs; probar tanto permitido como denegado. No utilizar contraseñas reales en documentos, ni realizar escaneos indiscriminados fuera de laboratorio. Un análisis de riesgos documenta impacto y remediación; una auditoría de cumplimiento no garantiza que nunca ocurra incidente.

**Autoevaluación razonada:** firewall con estado sigue flujos; una VLAN necesita controles L3; IDS detecta e IPS puede bloquear; NAT no autentica; AH no cifra; ESP puede cifrar; IKEv2 negocia SA; L2TP no aporta por sí solo confidencialidad; VPN split tunnel necesita políticas; MFA no reemplaza permisos; EDR no sustituye copia; WAF no corrige autorización rota en aplicación; DRP exige pruebas reales.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Principios básicos de seguridad

**La Tríada de la Seguridad (CID)**

Estos tres principios constituyen la base sobre la que se construyen todas las políticas y mecanismos de seguridad de la red.

| Principio | Definición Técnica | Amenaza Típica | Mecanismo de Defensa |
| --- | --- | --- | --- |
| **Confidencialidad** | Garantía de que la información es accesible **únicamente** para aquellas personas o entidades autorizadas. Previene la divulgación no autorizada. | **Sniffing** (Intercepción), Ingeniería social, Robo de credenciales. | Cifrado (SSL/TLS, IPSec), Listas de Control de Acceso (ACL), Autenticación. |
| **Integridad** | Garantía de que la información y sus métodos de proceso son exactos y completos, y que no han sido modificados indebidamente (ni accidental ni maliciosamente). | **Spoofing**, Inyección de código (SQLi), Malware, Modificación de datos en tránsito. | Funciones **Hash**, Firmas digitales, Sumas de verificación (Checksums). |
| **Disponibilidad** | Garantía de que los usuarios autorizados tienen acceso a la información y a los recursos cuando lo requieren. | **DoS/DDoS** (Denegación de Servicio), Ransomware, Fallos de hardware/energía. | Redundancia (RAID, Clustering), Copias de seguridad (Backups), SAIs, Balanceo de carga. |

**Conceptos complementarios:**
Además de la tríada clásica, la normativa actual (como el ENS y estándares ISO/IEC) añade:
- **Autenticidad:** Garantía de que el emisor de una información o quien accede a un sistema es quien dice ser.
- **No repudio:** Garantía de que una entidad no puede negar la autoría de una acción o el envío de un mensaje (vinculada a la firma electrónica).

**Conceptos de Gestión de Riesgos**

Para implementar la seguridad, es necesario entender la terminología de gestión de riesgos, frecuentemente preguntada de forma literal en los exámenes:

```text
Relación entre conceptos de riesgo
│
├── Activo (Asset)
│   └── Componente del sistema con valor para la organización (Datos, Hardware, Software).
│
├── Amenaza (Threat)
│   └── Causa potencial (evento) que puede dañar un sistema.
│   └── Ejemplo: Un virus, un incendio, un hacker.
│
├── Vulnerabilidad (Vulnerability)
│   └── Debilidad o fallo en el sistema que puede ser explotada por una amenaza.
│   └── Ejemplo: Un puerto abierto, un parche no instalado, una contraseña débil.
│
├── Impacto
│   └── Consecuencia de la materialización de una amenaza sobre un activo.
│
└── Riesgo
    └── Probabilidad de que una amenaza explote una vulnerabilidad causando un impacto.
    └── Fórmula teórica: Riesgo = Probabilidad × Impacto.
```

### Segmentación y aislamiento de tráfico

**Niveles de segmentación: Macro y Microsegmentación**

En las arquitecturas de red actuales, especialmente bajo modelos de **Redes Definidas por Software (SDN)** y **SD-Access**, se distingue claramente entre dos niveles de aislamiento:

**1. Macro-segmentación (Aislamiento de Red Virtual - VN)**
Es el aislamiento de primer nivel que asegura **comunicación cero** entre grandes grupos de usuarios o dispositivos. Se basa en la creación de **Redes Virtuales (VN)** o instancias de enrutamiento separadas (VRF).
- **Funcionamiento:** Cada VN mantiene su propia tabla de enrutamiento y reenvío independiente. El tráfico de una VN (ej. "IoT") está totalmente aislado del tráfico de otra (ej. "Corporativa"), como si fueran barcos cruzándose en la noche, sin visibilidad mutua a menos que atraviesen un firewall perimetral.
- **Tecnología subyacente:** Tradicionalmente se implementa mediante **VRF-Lite** o **MPLS L3VPN**, y más recientemente mediante **LISP/VXLAN** en tejidos SD-Access.

**2. Micro-segmentación (Control basado en grupos)**
Es una práctica de diseño de seguridad donde una red interna se divide en segmentos muy pequeños (incluso a nivel de carga de trabajo individual) para controlar el tráfico "Este-Oeste" (lateral) dentro de una misma zona o VLAN.
- **Objetivo:** Limitar el rango de daños en caso de una brecha. Si un atacante compromete un equipo, la microsegmentación impide que se mueva lateralmente a otros equipos del mismo segmento.
- **Implementación (SGT):** Cisco implementa esto mediante **Etiquetas de Grupo Escalables (SGT - Security Group Tags)**. En lugar de usar direcciones IP (que pueden cambiar), se asigna una etiqueta al usuario/dispositivo tras la autenticación (ej. "Cámaras", "Empleados"). Las políticas de acceso se definen en base a estas etiquetas (ej. "Cámaras no pueden hablar con Empleados") independientemente de su IP o VLAN.

**Zonas de seguridad y VRF**

El concepto de **Zona de Seguridad** agrupa segmentos de red con clasificaciones de seguridad similares. Las reglas de transmisión de datos y la fuerza de los controles de cifrado se determinan por la categorización de seguridad del sistema.

**VRF (Virtual Routing and Forwarding):**
Es la tecnología clave para la segmentación a nivel de Capa 3 (Red). Permite que múltiples instancias de una tabla de enrutamiento coexistan en el mismo router al mismo tiempo.
- **Uso:** Es fundamental para crear redes privadas virtuales (VPN) de nivel 3, separando completamente el tráfico de distintos departamentos o clientes sobre la misma infraestructura física.
- **Ventaja:** Permite superposición de direcciones IP (dos departamentos pueden usar la misma subred `192.168.1.0/24` sin conflicto, ya que viven en tablas de rutas distintas).

**Técnicas de aislamiento en Capa 2 (VLANs Privadas)**

Además de las VLAN estándar, existen mecanismos para forzar el aislamiento de dispositivos dentro de la misma subred IP:
- **Private VLANs (PVLAN):** Dividen una VLAN primaria en sub-VLANs secundarias para aislar puertos:
- **Promiscuo:** Puede hablar con todos (ej. Gateway).
- **Aislado (Isolated):** Solo puede hablar con el puerto promiscuo, no con otros hosts de la misma VLAN.
- **Comunidad:** Pueden hablar entre ellos y con el promiscuo.
- **Protección de Puertos (Port Security):** Limita qué direcciones MAC pueden conectarse a un puerto, evitando que usuarios no autorizados conecten switches no gestionados o dispositivos ajenos.

### Seguridad en redes inalámbricas (WPA3, 802.1X)

**Evolución hacia WPA3 (Wi-Fi Protected Access 3)**

WPA3 es la tercera iteración del estándar de seguridad certificado por la Wi-Fi Alliance, diseñado para reemplazar a WPA2 y mitigar sus vulnerabilidades conocidas (como los ataques de diccionario offline contra el Handshake de 4 vías).

**Características y Mejoras Clave:**

1.  **Cifrado Robusto:**
- **WPA3-Personal:** Utiliza cifrado de 128 bits.
- **WPA3-Enterprise:** Introduce de forma opcional una suite de seguridad de **192 bits** (CNSA - Commercial National Security Algorithm), alineada con los requisitos de seguridad gubernamentales y de defensa para proteger datos altamente sensibles.

2.  **Marcos de Gestión Protegidos (PMF - 802.11w):**
- Su uso es **obligatorio** en todas las conexiones WPA3.
- Protege el tráfico de control y gestión (como tramas de desasociación o autenticación) contra ataques de falsificación (spoofing) que podrían causar Denegación de Servicio (DoS) o desconexiones forzadas.

**A. WPA3-Personal (SAE)**

Sustituye el mecanismo de Clave Pre-Compartida (PSK) de WPA2 por el protocolo **SAE (Simultaneous Authentication of Equals)**.
- **Funcionamiento:** SAE asegura que, incluso si la contraseña es débil, sea resistente a ataques de fuerza bruta offline (diccionario). Requiere interacción con la red en vivo para cada intento de adivinación, haciendo inviables los ataques masivos.
- **Confidencialidad Directa (Forward Secrecy):** Si un atacante descubre la contraseña de la red a posteriori, no podrá descifrar el tráfico capturado anteriormente.
- **Variantes SAE:**
- Hunting and Pecking (HnP).
- Hash-to-Element (H2E): Obligatorio para Wi-Fi 6E (6 GHz) y Wi-Fi 7, ya que es computacionalmente más eficiente y resistente.

**Requisitos de seguridad para Wi-Fi 6E y Wi-Fi 7**

La apertura de la banda de **6 GHz** (Wi-Fi 6E y posteriores) ha marcado un hito en la seguridad al eliminar el soporte de protocolos heredados (legacy).

| Característica | Banda de 2.4 GHz / 5 GHz | Banda de 6 GHz (Wi-Fi 6E / 7) |
| --- | --- | --- |
| **Protocolo Mínimo** | WPA2 es permitido. | **WPA3 es obligatorio**. |
| **Protocolos Prohibidos** | WEP, TKIP. | WPA2, WEP, TKIP. |
| **Redes Abiertas** | Open (sin cifrar) permitido. | Requiere **OWE** (Enhanced Open). |
| **PMF (802.11w)** | Opcional (salvo en WPA3). | **Obligatorio** siempre. |

**Modo de Transición:**
Para permitir la migración gradual, existe el **WPA3-Transition Mode**, que permite que un mismo SSID acepte clientes WPA2 (en 2.4/5 GHz) y clientes WPA3 simultáneamente. Sin embargo, este modo de transición **no está permitido** en la banda de 6 GHz, que debe ser WPA3 puro.

### Políticas de contraseñas

**Parámetros de configuración estándar**

En la administración de sistemas operativos (Windows Server mediante GPO, Linux mediante PAM) y servicios de directorio, se definen parámetros críticos para mitigar ataques de fuerza bruta y diccionario.

**A. Requisitos de Complejidad y Longitud**
El objetivo es aumentar la entropía de la clave para dificultar su adivinación.
- **Longitud mínima:** Número mínimo de caracteres. Las directrices actuales recomiendan frases largas (passphrases) sobre contraseñas cortas complejas.
- **Complejidad de caracteres:** Exigencia de combinar diferentes tipos de caracteres. Según el estándar tradicional, se suelen requerir al menos tres de las cuatro categorías siguientes,:
    1.  Letras mayúsculas (A-Z).
    2.  Letras minúsculas (a-z).
    3.  Números (0-9).
    4.  Caracteres no alfanuméricos o símbolos (!, $, #, %).

**B. Gestión de la Vigencia (Rotación)**
- **Vigencia máxima (Password Age):** Tiempo máximo que una contraseña puede ser usada antes de que el sistema obligue a cambiarla (ej. 90 días).
- Nota: Normativas modernas (NIST) desaconsejan la rotación forzada arbitraria si no hay indicios de compromiso, ya que fomenta patrones predecibles (ej. Clave1, Clave2).
- **Vigencia mínima:** Tiempo mínimo que debe mantenerse una contraseña antes de poder cambiarla de nuevo. Evita que un usuario cambie su contraseña N veces seguidas rápidamente para volver a usar una antigua preferida.

**C. Historial y Reutilización**
- **Historial de contraseñas:** Número de contraseñas antiguas que el sistema "recuerda" para impedir su reutilización. El control **IA-5(1)** del marco NIST/CMMC exige "prohibir la reutilización de contraseñas durante un número específico de generaciones".

**D. Bloqueo de cuenta (Lockout)**
- Mecanismo que deshabilita temporal o permanentemente la cuenta tras un número definido de intentos de autenticación fallidos consecutivamente. Es la defensa principal contra ataques de fuerza bruta online.

**Almacenamiento seguro de contraseñas**

Por principios de seguridad, las contraseñas **nunca deben almacenarse en texto claro** (plano). El sistema almacena una transformación matemática de la misma.

1.  **Función Hash:** Algoritmo unidireccional (irreversible) que transforma la contraseña en una cadena de longitud fija. Si dos contraseñas son idénticas, su hash será idéntico.
2.  **Salt (Sal):** Dato aleatorio que se añade a la contraseña antes de calcular el hash.
- Objetivo: Garantizar que dos usuarios con la misma contraseña tengan hashes diferentes almacenados, protegiendo contra ataques de Rainbow Tables (tablas precomputadas).
3.  **Ubicación en Sistemas UNIX/Linux:**
- **/etc/passwd:** Contiene información de usuario, pero **no** la contraseña (en sistemas modernos se sustituye por una 'x'). Es legible por todos los usuarios.
- **/etc/shadow:** Contiene los **hashes de las contraseñas** y la información de caducidad. Solo es legible por el usuario root para evitar ataques de fuerza bruta offline.

**Evolución Normativa: NIST SP 800-63B**

Es fundamental para el examen distinguir entre las prácticas "clásicas" y las directrices modernas del NIST (Special Publication 800-63B), que están redefiniendo las políticas en entornos de alta seguridad (como CMMC Nivel 2).

| Característica | Enfoque Clásico | Enfoque Moderno (NIST SP 800-63B) |
| --- | --- | --- |
| **Composición** | Reglas de complejidad forzada (mayús/minús/números). | Favorece la **longitud** (mínimo 8 caracteres, idealmente frases). No forzar caracteres especiales si la longitud es suficiente. |
| **Rotación** | Cambio obligatorio periódico (ej. cada 90 días). | **No forzar cambio periódico** salvo indicio de compromiso. La rotación arbitraria reduce la seguridad. |
| **Restricciones** | Bloqueo por intentos fallidos. | Uso de **Listas de Contraseñas Prohibidas** (Blacklist) que incluyan claves comunes o comprometidas en brechas de datos. |
| **Interacción** | A veces se impide "pegar" texto. | Se debe **permitir "copiar y pegar"** para facilitar el uso de gestores de contraseñas. |

### Autenticación multifactor (MFA)

**Los tres factores de autenticación**

El paradigma clásico de seguridad, recogido en normativas como **NIST SP 800-63B**, identifica tres factores fundamentales sobre los que se construye la autenticación robusta. Para que exista MFA real, se deben combinar al menos dos factores de **categorías distintas**.

| Factor | Concepto | Definición Técnica | Ejemplos |
| --- | --- | --- | --- |
| **Conocimiento** | Algo que sabes | Información secreta que el usuario debe memorizar y recordar. | Contraseña, PIN, respuesta a pregunta de seguridad. |
| **Posesión** | Algo que tienes | Un dispositivo o artículo físico que el usuario posee y controla. | Token criptográfico (hardware), tarjeta inteligente, teléfono móvil (para recibir SMS/OTP), llave USB. |
| **Inherencia** | Algo que eres | Características biológicas o de comportamiento únicas del individuo. | Huella dactilar, reconocimiento facial, iris, patrones de voz. |

**Matiz importante:** El uso de dos instancias del mismo factor (por ejemplo, dos contraseñas) **no constituye autenticación multifactor**, sino autenticación de un solo factor en dos pasos. MFA exige obligatoriamente factores de tipos diferentes.

**Niveles de Garantía de Autenticación (AAL) según NIST SP 800-63B**

El estándar **NIST SP 800-63B** (Authentication and Lifecycle Management) define tres Niveles de Garantía del Autenticador (AAL - Authenticator Assurance Level) que determinan la robustez del proceso de autenticación requerido según el riesgo asociado a la transacción.

Las agencias y organizaciones deben seleccionar el nivel adecuado (AAL1, AAL2 o AAL3) basándose en una evaluación de riesgos.

| Nivel AAL | Requisitos Técnicos | Descripción y Uso |
| --- | --- | --- |
| **AAL1** | **Factor Único o Múltiple** | Permite autenticación de un solo factor (generalmente contraseña), aunque admite MFA. Proporciona cierta seguridad de que el solicitante controla el autenticador registrado. No requiere técnicas criptográficas complejas. |
| **AAL2** | **MFA (Software/Hardware)** | **Requiere obligatoriamente dos factores distintos**. Exige prueba de posesión y control mediante un protocolo de autenticación seguro. Se requieren técnicas criptográficas aprobadas. Es el nivel estándar para proteger datos sensibles como información personal (PII). |
| **AAL3** | **MFA + Hardware Criptográfico** | El nivel más alto. Requiere dos factores distintos y, críticamente, exige el uso de un **autenticador basado en hardware** que proporcione resistencia a la suplantación del verificador (verifier impersonation resistance). La autenticación se basa en la prueba de posesión de una clave a través de un protocolo criptográfico. |

**Implementación y Requisitos de Seguridad**

La implementación de MFA en entornos corporativos modernos (como aquellos que buscan cumplimiento CMMC o ENS) implica directrices estrictas:

1.  **Protección de Datos Personales:** Según la Orden Ejecutiva 13681 referenciada por el NIST, cualquier transacción que haga accesibles datos personales a través de aplicaciones digitales **requiere el uso de múltiples factores de autenticación** (MFA), correspondiendo generalmente a un nivel AAL2 o AAL3.
2.  **Resistencia a la Reproducción (Replay):** Para el acceso a cuentas privilegiadas y no privilegiadas a través de la red, se deben emplear mecanismos de autenticación resistentes a ataques de reproducción (replay attacks). Los métodos AAL2 y AAL3 utilizan "nonces" (números aleatorios de un solo uso) o desafíos criptográficos para cumplir este requisito.
3.  **Acceso Privilegiado:** Es imperativo implementar MFA para todo acceso local y de red a **cuentas privilegiadas** (administradores), así como para el acceso remoto a cuentas estándar.

### Control de acceso basado en roles (RBAC)

**Definición y Modelo Conceptual**

El **Control de Acceso Basado en Roles (RBAC)** es un modelo de seguridad diseñado para gestionar los derechos de los usuarios dentro de un sistema basándose en su función laboral o responsabilidad dentro de la organización, en lugar de en su identidad individual. Este modelo simplifica la administración de permisos en entornos grandes y dinámicos.

**Componentes fundamentales del modelo RBAC:**
1.  **Rol:** Representa una función laboral (ej. "Analista", "Administrador", "Auditor") que agrupa un conjunto específico de privilegios o competencias.
2.  **Privilegio/Permiso:** La autorización para realizar una operación concreta sobre un objeto específico (ej. "Leer archivo de nóminas").
3.  **Usuario (Sujeto):** La persona o entidad que necesita acceso. En RBAC, los usuarios no reciben permisos directamente; se les asignan roles.

**Flujo de asignación:**
- Los **permisos** se asignan a los **roles**.
- Los **usuarios** se asignan a los **roles**.
- El usuario adquiere los permisos inherentes al rol que desempeña.

**Ventajas frente a modelos tradicionales (IBAC/ACL)**

A diferencia del Control de Acceso Basado en Identidad (IBAC) o las Listas de Control de Acceso (ACL), donde cada objeto debe tener una lista de usuarios autorizados, RBAC permite una gestión centralizada y escalable:
- **Administración eficiente:** Si un usuario cambia de departamento, el administrador simplemente le cambia el rol, sin necesidad de revocar y otorgar permisos en cada archivo u objeto individualmente.
- **Reducción de errores:** Al predefinir roles con permisos validados, se evita la asignación accidental de privilegios excesivos a usuarios individuales ("privilege creep").
- **Jerarquía de roles:** RBAC permite establecer relaciones jerárquicas donde roles superiores heredan automáticamente los permisos de roles inferiores (ej. un "Jefe de Enfermería" hereda los permisos de "Enfermero").

### Control de acceso basado en atributos (ABAC)

**Definición y concepto (NIST SP 800-162)**

El **Control de Acceso Basado en Atributos (ABAC)** es una metodología de control de acceso lógico donde la autorización para realizar un conjunto de operaciones se determina mediante la evaluación de atributos asociados al sujeto, al objeto, a las operaciones solicitadas y, en algunos casos, a condiciones del entorno, contrastándolos con una política, reglas o relaciones que describen las operaciones permitidas para un conjunto dado de atributos.

A diferencia de modelos anteriores como RBAC (basado en roles) o IBAC (basado en identidad), ABAC permite tomar decisiones de acceso sin conocimiento previo del sujeto específico, siempre que este presente los atributos necesarios. Esto facilita la colaboración en entornos distribuidos y el acceso de "usuarios externos o no anticipados".

**Los cuatro pilares de evaluación**

Según el estándar **NIST SP 800-162**, una decisión de acceso en ABAC se basa en la computación de cuatro categorías de atributos:

1.  **Atributos del Sujeto (Subject Attributes):** Características del usuario o entidad que solicita el acceso (ej. nombre, cargo, nivel de autorización de seguridad, nacionalidad, afiliación).
2.  **Atributos del Objeto (Object Attributes):** Características del recurso que se intenta acceder (ej. propietario, clasificación de sensibilidad, tipo de archivo, fecha de creación).
3.  **Operaciones (Operations):** La acción que se intenta realizar sobre el objeto (ej. leer, escribir, editar, borrar, ejecutar).
4.  **Condiciones del Entorno (Environment Conditions):** Factores dinámicos y contextuales independientes del sujeto y el objeto, pero críticos para la decisión (ej. hora del día, ubicación física o lógica, nivel de amenaza actual, estado del sistema).

**Arquitectura funcional y componentes**

La implementación de ABAC en un entorno empresarial requiere una arquitectura que gestione políticas y atributos. Los componentes funcionales estándar definidos por el NIST (y alineados con XACML) son,:
- **Punto de Administración de Políticas (PAP - Policy Administration Point):** Interfaz para crear, gestionar, probar y almacenar las políticas de acceso digital.
- **Punto de Decisión de Políticas (PDP - Policy Decision Point):** Es el motor lógico que computa la decisión de acceso. Evalúa las políticas aplicables y los atributos recuperados para emitir un veredicto (permitir/denegar).
- **Punto de Cumplimiento de Políticas (PEP - Policy Enforcement Point):** Es el componente que intercepta la solicitud del usuario, la envía al PDP y, finalmente, hace cumplir la decisión (bloquea o permite el paso).
- **Punto de Información de Políticas (PIP - Policy Information Point):** Actúa como la fuente de recuperación de atributos. El PDP consulta al PIP para obtener los datos necesarios (ej. consultar un directorio LDAP para saber el cargo del usuario) para tomar la decisión.

**Ventajas frente a RBAC: La "Explosión de Roles"**

Una de las principales justificaciones para adoptar ABAC es superar las limitaciones del Control de Acceso Basado en Roles (RBAC).
- **Problema de RBAC (Role Explosion):** En organizaciones complejas, si se quiere restringir el acceso basándose en múltiples factores (ej. "Gerentes" que además estén en el proyecto "X" y accedan desde "Sede Central"), se requiere crear un rol específico para cada combinación. Esto genera un número inmanejable de roles.
- **Solución ABAC:** No requiere crear nuevos roles. Simplemente se crea una regla política que evalúe los atributos existentes (Cargo="Gerente" AND Proyecto="X" AND Ubicación="Sede Central"). Esto permite una granularidad fina sin complejidad administrativa excesiva.

### Políticas de seguridad en endpoints

**Principio de Defensa en Profundidad en el Endpoint**

La protección del endpoint no recae en una única herramienta, sino en una superposición de controles de seguridad (capas) diseñados para mitigar diferentes vectores de ataque.

**Capas de Seguridad Esenciales:**

1.  **Protección Básica (EPP - Endpoint Protection Platform):** Antivirus tradicional basado en firmas para bloquear malware conocido.
2.  **Detección y Respuesta (EDR - Endpoint Detection and Response):** Monitorización en tiempo real del comportamiento del sistema para detectar amenazas avanzadas (como ransomware o ataques fileless) que evaden al antivirus, permitiendo el aislamiento automático del dispositivo.
3.  **Cortafuegos de Host (Host-based Firewall):** Reglas locales que filtran el tráfico entrante y saliente, vitales cuando el equipo se conecta a redes no confiables (ej. Wi-Fi público).
4.  **Cifrado de Disco (FDE - Full Disk Encryption):** Tecnologías como **BitLocker** (Windows) o **FileVault** (macOS) que protegen la confidencialidad de los datos en reposo en caso de pérdida o robo físico del dispositivo.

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

### Sistemas SIEM

**Funciones y Capacidades Técnicas del SIEM**

Las normativas y marcos de seguridad, como los controles de la familia Audit and Accountability (AU) e Incident Response (IR) del NIST SP 800-53, definen las capacidades técnicas críticas que todo SIEM debe proporcionar:
- **Ingesta y Revisión Centralizada:** El sistema debe proveer la capacidad de recolectar masivamente eventos generados por dispositivos de red (cortafuegos, routers), servidores, endpoints y aplicaciones. Esta recolección se apoya frecuentemente en el envío de registros mediante protocolos como **Syslog** (formateados a menudo bajo estándares estructurados como CEF o Common Event Format) o flujos estadísticos (NetFlow).
- **Correlación de Eventos:** Es el motor lógico que diferencia a un SIEM de un simple servidor de logs. La correlación consiste en integrar los procesos de revisión y análisis de registros dispares para investigar y responder automáticamente a indicios de actividades ilícitas, no autorizadas o inusuales. Un evento aislado (como un intento fallido de inicio de sesión) puede no ser indicativo de un ataque, pero si el SIEM correlaciona miles de fallos en distintas máquinas seguidos de un inicio de sesión exitoso y la escalada de privilegios en el Directorio Activo, el motor lo identificará como un ataque de fuerza bruta exitoso.
- **Detección Automatizada y Análisis de Comportamiento:** Las soluciones SIEM modernas (como Microsoft Sentinel) incorporan algoritmos de aprendizaje automático (Machine Learning) y herramientas de automatización para revisar de forma continua los registros. Estos sistemas generan alertas basadas en el análisis de desviaciones frente a unas líneas base (baselines) de comportamiento previamente establecidas para los usuarios, la red y las aplicaciones.
- **Integración y Contextualización Avanzada:** Para reducir los falsos positivos y mejorar la capacidad de identificar actividades inapropiadas, el SIEM integra el análisis de los logs con datos externos. Esta información de contexto incluye la integración de inteligencia de amenazas (Threat Intelligence), resultados de escaneos de vulnerabilidades y datos de rendimiento de la red.
- **Apoyo a la Respuesta ante Incidentes:** Las plataformas analíticas del SIEM son la base para establecer una capacidad operativa eficaz de manejo de incidentes. Priorizan las alertas generadas por urgencia y severidad (reducción de ruido), permitiendo a los defensores centrar los esfuerzos de investigación, contención y recuperación técnica ante las brechas más críticas.

**Fuentes:** [ENS, Real Decreto 311/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191); [CCN-CERT](https://www.ccn-cert.cni.es/); [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final); [NIST SP 800-41 rev. 1](https://csrc.nist.gov/pubs/sp/800/41/r1/final); [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301), [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302), [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303), [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296); [WireGuard](https://www.wireguard.com/); [INCIBE](https://www.incibe.es/). Escenarios y explicaciones originales.
