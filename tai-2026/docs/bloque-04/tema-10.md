# Tema 10. Redes de área local, acceso al medio y dispositivos de interconexión

**Programa:** redes de área local; topología; técnicas de transmisión; métodos de acceso; dispositivos de interconexión.

## 1. Diseño y alcance de una LAN

Una LAN conecta equipos dentro de ámbito limitado como edificio, planta o campus bajo administración común. Su alcance no se define por un número exacto de metros ni por usar protocolo concreto. Ethernet domina LAN cableada y Wi-Fi WLAN; pueden coexistir mediante puentes/AP y routing. PAN cubre entorno personal, MAN área metropolitana y WAN áreas extensas; una VLAN separa dominio de enlace lógicamente y no equivale a WAN. Una LAN puede contener numerosas subredes y VLAN. Red conmutada moderna suele organizarse en acceso, distribución y núcleo, o arquitectura spine-leaf en un centro de datos; tamaños pequeños pueden colapsar funciones. Diseño jerárquico facilita escalado, dominios de fallo, redundancia y operación.

Topología física describe conexiones reales; lógica describe recorrido/acceso. En bus todos comparten soporte, antiguo Ethernet coaxial con terminadores; fallo de troncal puede afectar conjunto. Estrella conecta nodos a dispositivo central, cable roto afecta normalmente nodo y fallo central afecta todos sus dependientes. Estrella extendida jerarquiza estrellas. Anillo enlaza nodos circularmente; tráfico puede circular según método de acceso; anillos redundantes mejoran disponibilidad con protocolo apropiado. Malla total conecta cada par (n(n-1)/2 enlaces bidireccionales), malla parcial reduce coste seleccionando enlaces; cinco nodos malla total requieren 10 enlaces. Árbol conecta niveles, facilita expansión pero ramas dependen de nodos superiores. Híbrida combina diseños. Un hub en estrella física crea medio lógico compartido; un switch en estrella física crea enlaces separados. La topología lógica no se deduce exclusivamente de dibujo de cables.

En acceso se conectan puestos, AP, impresoras, teléfonos y dispositivos IoT. Distribución concentra acceso y aplica políticas/routing según diseño. Núcleo ofrece transporte rápido y resiliente. En spine-leaf cada leaf conecta normalmente a cada spine y endpoints conectan a leaf; se busca previsibilidad de saltos y tráfico este-oeste. Los enlaces redundantes de capa 2 requieren mecanismos de prevención de bucles o agregación; en capa 3 se pueden utilizar rutas múltiples y protocolos dinámicos. No conectar cables redundantes sin plan. La documentación debe registrar rack, puerto, toma, latiguillo, VLAN, velocidad, alimentación, responsable y versión de diagrama.

## 2. Ethernet IEEE 802.3 y trama

Ethernet especifica métodos MAC y distintas capas físicas. MAC Ethernet normalmente 48 bits expresados en seis octetos hexadecimales. Primer bit transmitido de primer octeto (I/G) distingue unicast/grupo; bit U/L distingue administración universal/local. FF:FF:FF:FF:FF:FF es broadcast. Las direcciones multicast tienen bit de grupo activado; no todas son broadcast. La asignación local incluye direcciones aleatorizadas de privacidad y virtuales, por lo que MAC no constituye identidad autenticada ni prueba de fabricante. Unicast se dirige a interfaz, multicast a grupo, broadcast a todos en dominio de broadcast.

| Campo trama Ethernet II | Longitud |
|---|---|
| MAC destino | 6 bytes |
| MAC origen | 6 bytes |
| EtherType | 2 bytes |
| Datos y relleno | 46–1500 bytes sin etiqueta |
| FCS | 4 bytes |

Trama Ethernet básica sin VLAN tiene tamaño mínimo 64 y máximo 1518 bytes desde destino a FCS. Preámbulo 7 bytes y SFD 1 indican sincronización/inicio, no forman parte del cálculo habitual de tamaño. Interframe gap equivale a 96 bit-times (12 octetos de tiempo) en Ethernet clásico, tampoco es campo de trama. EtherType 0x0800 IPv4, 0x0806 ARP, 0x86DD IPv6. En interpretación IEEE 802.3 longitud se usan valores hasta 1500; EtherType a partir de 1536 (zona intermedia reservada), LLC/SNAP permiten multiplexación en formatos pertinentes. FCS usa CRC-32: si no coincide se descarta normalmente; no es firma criptográfica. En prácticas, adaptador puede retirar FCS antes de captura.

Etiqueta 802.1Q añade 4 bytes después de MAC origen en trama ordinaria: TPID (habitual 0x8100) y TCI con PCP 3 bits, DEI 1 bit y VID 12 bits. PCP permite clasificación de prioridad; DEI indica elegibilidad de descarte conforme a política; VID identifica VLAN, 0 prioridad sin VLAN explícita y 4095 reservado, habitualmente VLAN 1–4094 utilizables según equipo. Tamaño máximo ordinario etiquetado 1522 bytes con mismo MTU 1500. QinQ usa etiquetas apiladas en escenarios de operador con requisitos de tamaño. Jumbo frames permiten tamaños superiores en implementaciones (por ejemplo MTU 9000), pero no existe soporte universal; todos los segmentos relevantes y equipos deben admitirlo.

Eficiencia aproximada para trama máxima sin VLAN en Ethernet 1 Gbit/s: cada transmisión consume 1518+8+12 =1538 bytes equivalentes, de los que 1500 corresponden a carga Ethernet, eficiencia 97,5%. Paquetes por segundo de tramas mínimas: 1.000.000.000 / ((64+8+12)*8) ≈ 1.488.095 tramas/s. No confundir rendimiento en bit/s con capacidad en paquetes/s. Para TCP/IP v4 sin opciones, datos aplicación por trama máxima 1460, eficiencia sobre medio ~94,9% sin ACK ni retransmisión, y throughput real menor por múltiples factores. Una trama de 1500 bytes de payload no mide 1500 bytes desde destino a FCS.

## 3. Medios físicos y técnicas de transmisión en Ethernet

La notación 1000BASE-T expresa tasa nominal 1000 Mbit/s, transmisión baseband y par trenzado. 10BASE-T 10 Mbit/s, 100BASE-TX 100 Mbit/s, 1000BASE-T 1 Gbit/s, 2.5/5GBASE-T tasas intermedias, 10GBASE-T 10 Gbit/s según características de cableado. 100BASE-FX, 1000BASE-SX/LX, 10GBASE-SR/LR y variantes de mayor velocidad utilizan fibra con ópticas/distancias según especificación. SFP, SFP+, QSFP y formatos relacionados alojan módulos para distintas velocidades/medios; que encajen físicamente no asegura compatibilidad de velocidad, fibra, longitud de onda, potencia y soporte comercial. DAC usa cobre de conexión directa para distancias cortas. AOC integra óptica en cable. Elegir conforme a presupuesto óptico y matriz del fabricante.

| PHY | Medio/uso típico |
|---|---|
| 10BASE-T | Cobre, Ethernet histórico |
| 100BASE-TX | Cobre, dos pares |
| 1000BASE-T | Cobre, cuatro pares, canal estándar hasta 100 m |
| 10GBASE-T | Cobre, Cat 6A hasta 100 m bajo especificación |
| 1000BASE-SX | Fibra multimodo, óptica corta |
| 1000BASE-LX | Fibra monomodo y ciertos casos multimodo |
| 10GBASE-SR | Fibra multimodo |
| 10GBASE-LR | Fibra monomodo |

Cableado estructurado incluye distribuidor de edificio, planta, cableado horizontal, backbone, paneles de parcheo y tomas. Canal de cobre habitual hasta 100 m (en modelos típicos 90 m enlace permanente y 10 m latiguillos), con límites dependientes de estándar/instalación. Patch panel es organización/conexión pasiva, no conmuta; switch activo conecta tráfico. Esquemas T568A/B asignan pares a pines. Cable directo usa mismo esquema ambos extremos, cruzado A/B en contexto Ethernet antiguo; Auto MDI-X soluciona muchos casos automáticamente, no sustituye certificación. No deshacer trenzado excesivo en terminación. Separar potencia/datos según normativa e instalación; etiquetar, medir continuidad, diafonía y pérdidas con herramienta adecuada. Un cable que negocia 100 Mbit/s pero se esperaba 1 Gbit/s puede tener par defectuoso o terminación, además de configuración o NIC.

La codificación física representa bits en símbolos; 10BASE-T usa Manchester, 100BASE-TX combina 4B/5B y MLT-3 con procesos de codificación, 1000BASE-T utiliza modulación PAM de varios niveles en cuatro pares con procesamiento bidireccional; otras variantes emplean 8B/10B o 64B/66B según PHY. El overhead de codificación se tiene en cuenta en especificación de tasa MAC y física; no descontar doblemente. Autonegociación anuncia capacidades para elegir modos compatibles; en Ethernet moderno full-duplex predominante. Forzar velocidad/dúplex solo conforme a diseño y ambos extremos; un duplex mismatch puede generar colisiones tardías, CRC y bajo rendimiento. Auto MDI-X, EEE y autonegociación son mecanismos distintos.

PoE transmite alimentación por cable Ethernet conforme a IEEE 802.3af/at/bt (tipos/clases). PSE suministra, PD consume. 802.3af tipo 1 hasta 15,4 W en PSE y ~12,95 W disponibles en PD según condiciones estándar; 802.3at tipo 2 hasta 30 W y 25,5 W; 802.3bt tipos 3/4 hasta 60/90 W en PSE con potencia disponible inferior en PD. Ver clase negociada, presupuesto total switch, disipación, cableado, temperatura y UPS. Un switch de 24 puertos PoE de presupuesto 195 W no puede prometer 30 W simultáneos en los 24: 720 W. Ocho AP con 18 W presupuestados y cuatro teléfonos 7 W suman 172 W, quedando 23 W nominales, antes de margen y criterios del fabricante. Evitar inyectores pasivos incompatibles.

## 4. Métodos de acceso al medio

Si varios nodos comparten medio, necesitan coordinar cuándo transmiten. Acceso por contienda permite competir: ALOHA transmite y recupera ante colisión, slotted ALOHA sincroniza ranuras; CSMA escucha portadora antes de transmitir. En CSMA/CD (Carrier Sense Multiple Access with Collision Detection) de Ethernet compartido half-duplex, estación escucha medio, transmite si libre, detecta colisión, interrumpe con señal de jam y reintenta tras backoff exponencial binario con límites. El tiempo de ranura clásico de 512 bit-times para 10/100 Ethernet half-duplex se relaciona con diámetro de colisión y tamaño mínimo 64 bytes; el Ethernet gigabit half-duplex histórico empleó extensión de portadora. Full-duplex punto a punto sobre switch no comparte contienda de esa forma, no usa CSMA/CD. La pregunta «Ethernet usa CSMA/CD» se refiere a modo compartido clásico, no a todas instalaciones modernas.

Acceso por turno: polling hace que coordinador conceda turno a estaciones; token passing otorga derecho a transmitir a poseedor de testigo lógico (Token Ring IEEE 802.5 histórico, FDDI sobre fibra como tecnología histórica de anillo/token). Es más determinista en condiciones previstas que contienda, pero debe gestionar pérdida del token y fallos. Acceso por reserva/ranuras permite asignar tiempos o recursos de frecuencia; se utiliza en diversas redes, incluido wireless. Multiplexación horizontal y métodos de acceso son conceptos relacionados pero no idénticos: TDMA distribuye tiempo entre usuarios; FDMA distribuye bandas; CDMA códigos; OFDMA subportadoras/recursos; no atribuirlos indistintamente a Ethernet.

Wi-Fi usa CSMA/CA porque una estación radio no puede detectar colisión como Ethernet clásico mientras emite, y no todos nodos se oyen. Antes de transmitir verifica medio (físico y virtual), espera intervalos y backoff aleatorio. ACK confirma tramas unicast según mecanismo, falta de ACK puede indicar pérdida/colisión y provocar reintento. NAV mantiene reserva virtual; RTS/CTS opcional reduce problema de nodo oculto (A y C oyen AP B, pero no se oyen entre sí), con overhead. El nodo expuesto puede retrasar transmisión aunque destino no interfiera. EDCA prioriza categorías de tráfico mediante parámetros de contienda; no garantiza latencia estricta. OFDMA y planificación en generaciones recientes permiten compartir recursos con múltiples estaciones, sin eliminar todos mecanismos de contienda.

## 5. Dispositivos de interconexión

| Equipo | Función característica |
|---|---|
| Repetidor | Regenera/extiende señal, capa física |
| Hub | Repetidor multipuerto, medio compartido |
| Bridge | Filtra/reenvía tramas según MAC |
| Switch L2 | Puente multipuerto, tabla MAC, VLAN |
| Switch L3 | Conmutación y routing mediante interfaces L3 |
| Router | Encaminamiento entre redes IP |
| AP | Conecta estaciones WLAN a sistema de distribución |
| Módem/ONT | Adapta/termina medio de acceso específico |
| Gateway | Traducción/intermediación según contexto |
| Firewall | Aplica política de seguridad en capas pertinentes |

Un hub repite señal por puertos, todos comparten dominio de colisión y ancho de banda half-duplex. Un switch crea dominios de colisión por puerto (sin colisiones en enlaces full-duplex) y mantiene un dominio broadcast por VLAN. Un router separa dominios de broadcast, no reenvía broadcast L2 ordinario entre interfaces. Un switch L3 puede actuar router mediante SVI o puerto en modo enrutado. Un AP modo bridge extiende VLAN a clientes autorizados; no es necesariamente router/NAT. Un equipo doméstico comercializado como router puede integrar router, switch, AP, firewall, DHCP y DNS forwarder.

El switch aprende MAC origen y puerto/VLAN de las tramas recibidas; al buscar MAC destino, reenvía al puerto conocido, filtra si está en mismo puerto de entrada, o inunda unicast desconocido por puertos elegibles de VLAN salvo entrada. Broadcast también se inunda; multicast puede optimizarse con IGMP/MLD snooping y querier correctamente configurados. Entradas dinámicas caducan. La tabla MAC no es tabla ARP ni tabla de rutas. Si un equipo cambia de puerto, switch aprende ubicación nueva; flapping continuo sugiere bucle o dispositivos múltiples según contexto. Store-and-forward recibe trama completa y verifica FCS antes de reenviar; cut-through puede iniciar antes y reducir latencia, con limitaciones acerca de errores; implementación varía. Buffer absorbe ráfagas, pero saturación produce drops y aumento de retardo. Flow control PAUSE (802.3x) puede frenar enlace full-duplex, requiere evaluar impacto de congestión y no equivale a TCP flow control.

## 6. VLAN, trunks y agregación de enlaces

Un puerto access asocia tramas ordinarias sin etiqueta a VLAN configurada; etiqueta interna se aplica según switch y se retira al egresar por puerto sin etiquetar. Un trunk transporta varias VLAN con etiquetas 802.1Q, salvo VLAN nativa/no etiquetada según configuración. Configurar ambos extremos de forma coherente, restringir lista de VLAN y evitar negociación automática innecesaria. VLAN nativa no debe confundirse con VLAN por defecto ni gestión. PVID identifica VLAN para tramas de entrada sin etiqueta según modelo de bridge. Un puerto de teléfono IP puede transportar voz etiquetada y datos sin etiqueta según diseño. VLAN gestión debe tener acceso restringido desde zona autorizada; cambiar número VLAN no constituye autenticación. Inter-VLAN routing se hace mediante router-on-a-stick con subinterfaces etiquetadas o switch L3 con SVI, y políticas ACL/firewall.

Ejemplo: VLAN 10 usuarios 10.10.10.0/24, VLAN 20 telefonía 10.10.20.0/24, VLAN 30 servidores 10.10.30.0/24, VLAN 99 gestión. Switch de acceso conecta PCs por VLAN 10, teléfonos por voz VLAN 20, trunk hacia distribución permite 10,20,99 y solo VLAN 30 si tiene necesidad de extenderla. SVI 10.10.10.1 actúa gateway de usuarios; acceso a servidores por ACL con servicios concretos. Los hosts en misma VLAN pueden comunicar en L2 aunque router esté caído si no dependen de otros servicios. Un host con máscara errónea puede considerar local un destino remoto y emitir ARP sin respuesta. DHCP relay en SVI ayuda a llegar a servidor DHCP central. VLAN y subred no son lo mismo, aunque diseño habitual asigna una subred IPv4 por VLAN.

LACP se especifica en IEEE 802.1AX y negocia miembros de agregación (LAG). Distribución suele usar hash de direcciones/puertos para preservar orden de flujos; dos enlaces 1 Gbit/s ofrecen capacidad agregada potencial 2 Gbit/s para múltiples flujos, pero un flujo suele limitarse a un miembro 1 Gbit/s. Modos active/passive: al menos extremo activo para negociar según implementación; agregación estática requiere configuración compatible. LAG no une arbitrariamente dos switches independientes salvo arquitectura compatible (stack/MLAG u otra). STP considera agregado lógico como enlace. Revisar velocidad, dúplex, VLAN, hashing, número mínimo de miembros y riesgos de reparto desigual. No confundir LACP con STP ni bonding activo-respaldo.

## 7. Bucles de capa 2 y Spanning Tree

Ethernet de capa 2 no posee TTL propio para cada trama; enlaces redundantes formando ciclo pueden provocar tormentas broadcast, duplicación y cambios continuos en tabla MAC. STP crea árbol sin bucles sobre topología física redundante bloqueando caminos alternativos. BPDU intercambian información de puente y coste. Root bridge elegido por menor Bridge ID (prioridad y extensión de sistema cuando aplica, MAC para desempate). Cada puente no raíz selecciona root port por mejor camino, cada segmento designated port por mejor BPDU; puertos restantes no reenvían datos en estados bloqueados. Coste expresa preferencia asociada a velocidad/administración; no número de saltos necesariamente. STP original 802.1D histórico tiene estados blocking, listening, learning, forwarding, disabled; RSTP introducido como 802.1w usa estados discarding, learning, forwarding y roles root/designated/alternate/backup. Estándares modernos se integran en 802.1Q.

MSTP (histórico 802.1s) asigna múltiples VLAN a instancias, permite distintos árboles y reduce instancias comparado con un árbol por VLAN; exige coherencia de región (nombre/revisión/mapa VLAN-instancia). Variantes de fabricante pueden mantener STP por VLAN. La convergencia RSTP usa mecanismos de propuesta/acuerdo en enlaces adecuados y puertos edge; no asumir tiempo fijo de todos diseños. Edge/PortFast permite transición rápida en puertos destinados a hosts, no debe usarse sin protección donde se conecten switches no autorizados. BPDU Guard desactiva/protege puerto edge ante BPDU según implementación; Root Guard evita que puerto designado acepte raíz inesperada; Loop Guard detecta pérdida de BPDUs en roles pertinentes. Storm control limita tráfico según umbrales, no reemplaza prevención de bucle.

Triángulo A-B-C: A tiene Bridge ID menor y es raíz. Enlaces iguales, B y C seleccionan su enlace directo a A como root port. En enlace B-C, si Bridge ID B menor, B queda designated y C alternate/discarding (supuestos de empate indicados). Ante caída A-C, C puede usar C-B-A tras reconvergencia. Si A-B y A-C pertenecen a distintas VLAN/instancias, resultados dependen de diseño. Configurar raíz y secundaria intencionadamente cerca de distribución, no dejar elección a MAC aleatoria. Un cambio de raíz inesperado es alerta operativa. Verificar show spanning-tree (sintaxis dependiente del fabricante), puertos bloqueados esperados y contadores de cambios.

## 8. WLAN IEEE 802.11

WLAN usa radio, estaciones STA y AP. BSS es conjunto básico de servicio, BSSID identifica instancia normalmente mediante MAC. SSID es nombre lógico, varios AP pueden compartirlo formando ESS sobre sistema de distribución. IBSS corresponde a modo ad hoc histórico, no infraestructura central. Mesh conecta nodos con backhaul inalámbrico o mixto, requiere planificación de capacidad y seguridad. Un AP multi-SSID puede asociar VLAN/seguridad por servicio; múltiples SSID aumentan señalización. Roaming depende de cliente y red; 802.11k/v/r puede asistir medición, transición y autenticación rápida según soporte, no garantiza continuidad absoluta. SSID oculto no es barrera de seguridad.

| Generación | Característica típica |
|---|---|
| 802.11a | 5 GHz, OFDM |
| 802.11b | 2,4 GHz, DSSS/CCK |
| 802.11g | 2,4 GHz, OFDM |
| 802.11n (Wi-Fi 4) | 2,4/5 GHz, MIMO |
| 802.11ac (Wi-Fi 5) | 5 GHz, canales anchos, MU-MIMO según fase |
| 802.11ax (Wi-Fi 6/6E) | OFDMA, eficiencia, 6E extiende a 6 GHz |
| 802.11be (Wi-Fi 7) | MLO, hasta 320 MHz donde permitido |

Las velocidades teóricas dependen de ancho de canal, modulación/codificación, número de spatial streams, guard interval y capacidades de ambas partes. MIMO usa múltiples antenas/cadenas, multiplexación espacial aumenta tasa en condiciones adecuadas; beamforming orienta energía según técnica. MU-MIMO atiende múltiples usuarios mediante recursos espaciales según soporte; OFDMA distribuye resource units entre estaciones. MLO de Wi-Fi 7 permite operar múltiples enlaces según modo y capacidades. No confundir nombre comercial con estándar ni suponer todos clientes aprovechan prestaciones máximas.

2,4 GHz tiende a mayor alcance bajo condiciones comparables pero menos canales no solapados; plan frecuente 1/6/11 en 20 MHz según entorno regulatorio. 5 GHz ofrece más canales, algunos requieren DFS para proteger radar; 6 GHz añade espectro según país y modalidad de potencia. Confirmar regulación vigente y configuración de país, no aplicar tablas estadounidenses a España sin verificar. Anchos 20/40/80/160/320 MHz según estándar y banda; canal ancho aumenta capacidad potencial pero reduce reutilización y puede sufrir interferencias. En edificio denso, 20/40 MHz pueden rendir mejor agregadamente. RSSI mide señal recibida; SNR diferencia respecto al ruido; utilización canal, retries y airtime revelan carga. Un cliente lento puede consumir mucho tiempo de aire. Elegir ubicación/potencia y canales mediante site survey, no subir potencia indiscriminadamente: enlace es bidireccional.

WPA3-Personal utiliza SAE, WPA2-Personal PSK, Enterprise EAP/802.1X con autenticación individual según arquitectura; PMF protege tramas de gestión específicas. EAP-TLS con validación de servidor y cliente evita depender de contraseña reutilizada. OWE cifra enlace de redes abiertas compatibles sin autenticar identidad del AP; no sustituye validación de servicios. Portal cautivo no cifra por sí mismo el medio. Aislamiento de clientes puede limitar tráfico lateral y debe probarse. AP invitados mapeados a VLAN separada con acceso solo a Internet; dispositivos IoT a zona limitada. Gestión centralizada/controlador aporta configuración y roaming/telemetría según solución, con redundancia y licencias evaluadas. No repetir contraseña corporativa en Wi-Fi invitados.

## 9. Diagnóstico y caso de diseño completo

Centro de 90 puestos, tres plantas y 12 AP. Los usuarios por planta requieren ~30 puertos; añadir impresoras, teléfonos si independientes, uplinks y reserva. Escoger switches por capacidad real de puertos y PoE, no solo cifra comercial. Cuatro AP de 22 W por planta = 88 W; si hay teléfonos, sumar previsión y margen. Un switch PoE alimentado por UPS mantiene AP y teléfonos solo mientras UPS y red superior funcionan; una ONT o firewall fuera de UPS puede interrumpir servicio. Usar fibra backbone entre racks con transceptores compatibles y gestión de cableado. Dos uplinks agregados o en topología redundante según diseño y equipos. Planificar VLAN usuarios, voz, invitados, servidores, gestión; ruta y firewall de cada una. Reservar direccionamiento para crecimiento. Verificar STP y LACP, DHCP por VLAN, DNS, pruebas de acceso y denegación, Wi-Fi con medición por área, failover y rendimiento.

Incidente: una planta funciona a ratos y aparecen cambios MAC frecuentes. Revisar eventos STP, flapping, tormentas, consumo CPU, puertos con errores y cambios recientes. Si se detecta enlace redundante no autorizado, aislar puerto conforme al procedimiento, no desconectar troncal principal al azar. Si solo un puerto tiene CRC creciente, revisar cable y transceptor, negociar velocidad y certificar. Si solo Wi-Fi se degrada a hora de máxima ocupación, medir airtime, retries, canal, dispositivos lentos, cobertura y capacidad cableada. Si clientes invitados alcanzan impresora interna, revisar VLAN/PVID, trunk y ACL; una contraseña diferente en SSID no separa redes automáticamente. Si AP reinicia, revisar presupuesto PoE, clase, logs, cable y fuente.

Práctica de lectura en Linux:

```bash
ip -br link
ip -s link show
bridge vlan show
ethtool enp1s0
iw dev
```

Las interfaces y herramientas dependen del entorno. En switches gestionados, comandos equivalentes de lectura muestran tabla MAC, VLAN, trunk, spanning tree, agregación, estado y PoE. Guardar configuración autorizada, comparar inventario y validar cambios. Una captura Wireshark en laboratorio permite observar ARP broadcast y EtherType; la NIC puede quitar etiqueta o FCS por offload, por lo que ausencia en captura no prueba ausencia en cable. No capturar tráfico de terceros sin autorización.

**Autoevaluación aplicada:** hub comparte dominio de colisión; switch aprende MAC origen; router separa broadcasts; VLAN 802.1Q añade 4 bytes; Ethernet full-duplex no usa CSMA/CD; Wi-Fi usa CSMA/CA; LACP no duplica necesariamente velocidad de un único flujo; STP evita ciclos L2; un enlace access no suele etiquetar en puerto usuario; PoE presupuesto PSE es distinto de potencia PD; SSID no identifica de forma criptográfica; canales anchos no siempre mejoran capacidad total.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Topologías físicas y lógicas (bus, estrella, anillo, malla)

**B. Topología en Anillo**

Los nodos se conectan punto a punto formando un círculo cerrado físico. La información circula generalmente en un solo sentido, pasando por cada nodo que actúa como repetidor (regenerando la señal) hasta llegar al destino.
- **Tipos**:
- **Anillo simple**: Vulnerable, si se rompe un enlace cae la red.
- **Doble anillo**: Utilizado en **FDDI** (Fiber Distributed Data Interface). Un segundo anillo permite la recuperación ante fallos mediante el "bucle de retorno", manteniendo la operatividad si se corta el anillo principal.
- **Hardware específico**: Requiere dispositivos MAU (Multistation Access Unit) en implementaciones como Token Ring de IBM, que físicamente centralizan el anillo (topología física en estrella, lógica en anillo).

**Topologías Lógicas**

Define la metodología con la que las señales se transmiten por el medio, independientemente del cableado físico.

1.  **Broadcast (Difusión)**:
- Cada host envía sus datos a todos los demás nodos del medio. No hay orden estricto; se basa en "el primero que llega, se sirve" (contienda).
- **Ejemplo**: **Ethernet**. Aunque físicamente sea una estrella (conectada a un Hub), lógicamente funciona como un bus de difusión: la señal llega a todos.

2.  **Transmisión de Tokens (Paso de testigo)**:
- Un "testigo" (trama electrónica) circula secuencialmente. Solo el nodo que posee el testigo puede transmitir. Elimina las colisiones.
- **Ejemplo**: **Token Ring** (IEEE 802.5) y **FDDI**.

### Segmentación de red

**Definición y objetivos fundamentales**

La **segmentación de red** se define técnicamente como una técnica común para implementar seguridad en la red que divide la red empresarial en subredes o zonas separadas que pueden ser controladas, monitorizadas y protegidas de forma independiente.

En el diseño de arquitecturas empresariales, los planificadores definen la arquitectura y los administradores aplican reglas de negocio para gestionar las comunicaciones. La división de la red es el mecanismo principal para aplicar distintas reglas de negocio, como restricciones de acceso y controles de autenticación, a diferentes partes de la infraestructura.

**Objetivos principales:**

1.  **Seguridad y Aislamiento:** Restringir la conectividad a usuarios, dispositivos e instalaciones específicas. A diferencia de Internet abierta, las redes empresariales utilizan cifrado (VPN) y segmentación para garantizar que los datos sensibles estén protegidos.
2.  **Optimización del Rendimiento:** Al dividir la red, se reducen los cuellos de botella y se optimiza el tiempo de actividad (uptime), facilitando operaciones fluidas mediante la reducción de protocolos de comunicación innecesarios en segmentos donde no se requieren.
3.  **Aplicación de Políticas:** Permite agrupar segmentos de red con categorizaciones de seguridad similares en "Zonas de Seguridad" (por ejemplo, zona de producción vs. zona de pruebas) para aplicar reglas de transmisión de datos y fuerza de cifrado coherentes.

**Tipos y niveles de segmentación**

La segmentación puede implementarse en diferentes capas del modelo OSI y con distintos niveles de granularidad.

| Tipo de Segmentación | Nivel OSI | Descripción Técnica |
| --- | --- | --- |
| **Física** | Capa 1 | Separación mediante hardware distinto (switches o cableado separado). Poco escalable y costosa. |
| **Lógica (VLAN)** | Capa 2 | Segmentación basada en el estándar IEEE 802.1Q. Separa dominios de difusión sin necesidad de hardware adicional, permitiendo flexibilidad lógica independiente de la ubicación física. |
| **Enrutada (Subnetting)** | Capa 3 | Uso de direccionamiento IP y máscaras de subred. Los routers o switches L3 actúan como fronteras, filtrando tráfico mediante ACLs (Listas de Control de Acceso). |
| **Microsegmentación** | Capa 2-7 | Práctica de diseño de seguridad donde una red interna (ej. centro de datos) se divide en segmentos aislados muy pequeños (incluso a nivel de carga de trabajo individual) para monitorizar y controlar el tráfico este-oeste. |

**Diferenciación entre Macro y Microsegmentación:**
En arquitecturas modernas como SD-Access (Software-Defined Access), se distingue entre:
- **Macro-segmentación (Virtual Network - VN):** Aislamiento de primer nivel que asegura cero comunicación entre grupos grandes (ej. IoT vs. Corporativo).
- **Micro-segmentación (Security Group Tags - SGT):** Control de acceso basado en roles dentro de una misma red virtual (ej. impedir que una cámara IoT hable con un sensor IoT, aunque estén en la misma VLAN).

**Dominios de colisión y difusión**

Para el examen, es crítico entender cómo la segmentación afecta a los dominios de tráfico. La segmentación efectiva reduce el tamaño de estos dominios para mejorar la eficiencia.

```text
Jerarquía de Dominios según Dispositivo
│
├── Hub (Capa 1)
│   ├── 1 Dominio de Colisión (todos compiten por el medio).
│   └── 1 Dominio de Difusión (Broadcast).
│
├── Switch (Capa 2)
│   ├── N Dominios de Colisión (uno por cada puerto, microsegmentación física).
│   └── 1 Dominio de Difusión (por defecto, salvo uso de VLANs).
│
└── Router / Switch L3 (Capa 3)
    ├── N Dominios de Colisión.
    └── N Dominios de Difusión (cada interfaz/VLAN bloquea el broadcast).
```
- **Hubs:** Crean un único dominio de colisión; si dos dispositivos transmiten a la vez, ocurre una colisión y deben retransmitir (CSMA/CD), lo cual es ineficiente.
- **Switches:** Eliminan las colisiones en el enlace al microsegmentar cada puerto (dominio de colisión dedicado), permitiendo comunicación Full-Duplex. Sin embargo, sin VLANs, el tráfico de broadcast (difusión) sigue llegando a todos los puertos.
- **Routers:** Son necesarios para interconectar distintos segmentos (subredes o VLANs) y detener el tráfico de difusión, actuando como frontera de la red.

**Zonas de seguridad y "Zero Trust"**

La segmentación es la base de la arquitectura de seguridad. Las "Zonas de Seguridad" agrupan segmentos con requisitos similares.
- **Zonas DMZ (Zona Desmilitarizada):** Segmento expuesto a Internet (servidores web/correo) separado de la red interna.
- **Zonas de Producción vs. Pruebas:** Es vital separar estos entornos para que las pruebas de compatibilidad o seguridad no impacten en los sistemas en servicio.
- **Segmentación basada en Identidad (Zero Trust):** En lugar de confiar en la topología física o direcciones IP, se asignan etiquetas de seguridad (SGT) basadas en el contexto (usuario, dispositivo). Esto permite aplicar políticas como "Cámaras no pueden hablar con Servidores de RRHH" independientemente de su IP o VLAN.

### Diseño jerárquico (acceso, distribución y núcleo)

**Capa de Acceso (Access Layer)**

Es la capa inferior de la jerarquía, conocida también como desktop layer (capa de escritorio), ya que es el punto donde los dispositivos finales (PCs, teléfonos IP, impresoras, puntos de acceso inalámbrico) se conectan a la red.
- **Función Principal**: Proporcionar conectividad a los usuarios y actuar como la primera línea de seguridad y control de admisión.
- **Características Técnicas**:
- En esta capa se implementan políticas de **seguridad de puerto** (Port Security, 802.1X) para prevenir accesos no autorizados.
- Se definen los dominios de difusión (VLANs) y se marca el tráfico para Calidad de Servicio (QoS), clasificando los paquetes antes de que entren en las capas superiores.
- Proporciona servicios como **PoE** (Power over Ethernet) para alimentar dispositivos como teléfonos y cámaras IP.
- **Dispositivos**: Generalmente conmutadores (switches) de Capa 2 de bajo coste por puerto y alta densidad de conexión, así como Puntos de Acceso Inalámbrico (WAP).

**Capa de Distribución (Distribution Layer)**

Es la capa intermedia, a menudo denominada workgroup layer (capa de grupo de trabajo). Actúa como un punto de agregación para múltiples conmutadores de acceso y como frontera entre los dominios de Capa 2 (enlace) y Capa 3 (red).
- **Función Principal**: Es la capa "inteligente" de la red. Su función es agregar el tráfico de la capa de acceso, aplicar políticas de red y encaminar los paquetes hacia el núcleo.
- **Características Técnicas**:
- **Enrutamiento Inter-VLAN**: Permite la comunicación entre distintas VLANs originadas en la capa de acceso.
- **Aplicación de Políticas**: Es el lugar idóneo para implementar listas de control de acceso (ACLs) y filtrado de paquetes para seguridad y control de tráfico.
- **Redundancia y Resumen**: Agrega rutas para esconder la complejidad de la topología de acceso al núcleo y proporciona balanceo de carga.
- Define la frontera de los dominios de difusión (broadcast domains).
- **Dispositivos**: Conmutadores multicapa (L3 Switches) o Routers con alta capacidad de procesamiento.

**Capa de Núcleo (Core Layer)**

Es la capa superior, conocida como el backbone (columna vertebral) de la red. Su único propósito es transportar grandes volúmenes de tráfico de manera fiable y rápida.
- **Función Principal**: Transporte de alta velocidad y conmutación de paquetes entre los diferentes bloques de distribución y recursos centrales (como el Centro de Datos o la salida a WAN/Internet).
- **Características Técnicas**:
- **Velocidad y Latencia**: Prioriza la conmutación rápida (hardware switching). No debe realizar tareas intensivas de CPU como filtrado de paquetes (ACLs) o manipulación de tráfico, ya que esto aumentaría la latencia.
- **Alta Disponibilidad**: Debe diseñarse con redundancia total para evitar puntos únicos de fallo; un fallo en el núcleo afecta a toda la red.
- **Dispositivos**: Conmutadores y routers de muy alto rendimiento (e.g., interfaces 10Gbps/40Gbps/100Gbps).

**Modelo de Núcleo Colapsado (Collapsed Core)**

Para redes de tamaño pequeño o mediano (PYMES), donde el coste de mantener tres capas separadas no está justificado, se utiliza frecuentemente el diseño de **Núcleo Colapsado**.
- **Concepto**: Se fusionan las capas de **Núcleo y Distribución** en una única capa física.
- **Ventajas**: Reduce costes de hardware y complejidad de gestión.
- **Desventajas**: Menor escalabilidad comparado con el modelo puro de tres capas.

**Cuadro Comparativo de Funciones por Capa**

| Característica | Capa de Acceso | Capa de Distribución | Capa de Núcleo |
| --- | --- | --- | --- |
| **Enfoque** | Conectividad de Usuario | Políticas y Agregación | Velocidad y Transporte |
| **Tecnología típica** | Switching L2 | Routing / Switching L3 | Switching de alta velocidad |
| **Servicios Clave** | PoE, Port Security, VLANs | ACLs, Inter-VLAN Routing, QoS | Redundancia, Tolerancia a fallos |
| **Manipulación de Paquetes** | Marcado (QoS) | Filtrado y Enrutamiento | Mínima (Solo conmutación) |

### VLANs y segmentación lógica

**Concepto y Estándar IEEE 802.1Q**

Una **VLAN (Virtual Local Area Network)** es una tecnología de conmutación (Capa 2 del modelo OSI) que permite la segmentación lógica de una red física en múltiples dominios de difusión (broadcast domains) independientes. Esto permite agrupar dispositivos según su función, departamento o aplicación, independientemente de su ubicación física en la infraestructura de cableado.

El estándar internacional que define el mecanismo para identificar a qué VLAN pertenece una trama Ethernet es el **IEEE 802.1Q**.

**Funcionamiento del Etiquetado (Tagging) 802.1Q:**
Para que los switches distingan el tráfico de diferentes VLANs a través de un enlace compartido (troncal), el estándar 802.1Q inserta una etiqueta (tag) de 4 bytes en la cabecera de la trama Ethernet original.
- **Identificador de VLAN (VID):** Campo de 12 bits dentro de la etiqueta que identifica la VLAN (permite hasta 4096 VLANs teóricas).
- **Prioridad (CoS):** Campo de 3 bits (IEEE 802.1p) usado para Calidad de Servicio (QoS), permitiendo priorizar tráfico crítico como voz o vídeo.

**Protocolos de Gestión: VTP (Virtual Trunk Protocol)**

Aunque el estándar es 802.1Q, en entornos de grandes campus (especialmente con equipos Cisco) se utiliza el protocolo **VTP** para gestionar centralizadamente la creación, eliminación y renombrado de VLANs, propagando estos cambios a todos los switches del dominio.

**Modos de funcionamiento VTP:**

| Modo | Descripción |
| --- | --- |
| **Servidor (Server)** | Crea, modifica y elimina VLANs. Envía y reenvía anuncios VTP a otros switches. Guarda la configuración en la NVRAM. |
| **Cliente (Client)** | Recibe actualizaciones y las aplica, pero no puede crear ni borrar VLANs localmente. No guarda la configuración tras un reinicio. |
| **Transparente** | No procesa las actualizaciones VTP para sí mismo (permite configuración local independiente), pero **reenvía** los anuncios VTP a los vecinos. |
| **Off** | Ignora las actualizaciones VTP y no las reenvía. |

### Redundancia y alta disponibilidad

**Conceptos fundamentales y métricas**

En la administración de sistemas, se considera que un sistema es seguro o de alta disponibilidad cuando su tiempo de actividad (uptime) es extremadamente alto. Un estándar de referencia es la disponibilidad del **99,99%**, lo que implica un tiempo de inactividad máximo permitido de aproximadamente 52 minutos al año (o, según algunas métricas teóricas, un día de paro por cada 10.000 días de utilización).

El diseño de HA busca optimizar dos métricas clave:
1.  **MTBF (Mean Time Between Failures):** Tiempo medio entre fallos. Se busca maximizar.
2.  **MTTR (Mean Time To Repair):** Tiempo medio de reparación. Se busca minimizar.

La redundancia se aplica en todos los niveles de la jerarquía: hardware (fuentes, ventiladores), enlaces físicos, dispositivos y protocolos lógicos.

**Redundancia de almacenamiento (RAID)**

Para proteger la integridad de los datos ante fallos físicos de los discos, se utiliza la tecnología **RAID** (Redundant Array of Independent Disks). Es fundamental para el examen distinguir los niveles estándar:

| Nivel RAID | Nombre Común | Descripción Técnica | Redundancia |
| --- | --- | --- | --- |
| **RAID 0** | Striping (Volumen distribuido) | Los datos se reparten entre discos para mejorar velocidad. | **Nula**. Si falla un disco, se pierden todos los datos. |
| **RAID 1** | Mirroring (Espejo) | Duplicación exacta de datos en dos discos (1:1). | Alta. Soporta el fallo de un disco. |
| **RAID 5** | Striping con Paridad | Datos y paridad se distribuyen rotativamente entre todos los discos (mínimo 3). | Alta. Soporta el fallo de un disco. |

**Redundancia de Pasarela (Capa 3 - FHRP)**

Para asegurar que los dispositivos finales siempre tengan salida de su subred (Default Gateway), se utilizan protocolos de redundancia de primer salto (FHRP). Un grupo de routers comparte una **IP virtual** y una **MAC virtual**.

1.  **HSRP (Hot Standby Router Protocol):** Propietario de Cisco. Modelo Activo/Standby.
2.  **VRRP (Virtual Router Redundancy Protocol):** Estándar abierto (IETF). Funcionalmente similar a HSRP.
3.  **GLBP (Gateway Load Balancing Protocol):** Propietario de Cisco. Permite **balanceo de carga** real, donde múltiples routers reenvían tráfico simultáneamente usando distintas MACs virtuales para la misma IP de puerta de enlace.

### Switches

**Principios de Funcionamiento y Tabla MAC**

A diferencia de los concentradores (hubs) que difunden el tráfico a todos los puertos, el switch realiza una "micro-segmentación" de la red.

1.  **Aprendizaje (Learning):** Cuando un switch se enciende, su tabla de direcciones MAC (o tabla CAM - Content Addressable Memory) está vacía. A medida que recibe tramas, examina la **dirección MAC de origen** y la asocia con el puerto físico por el que llegó, registrándola en su tabla.
2.  **Reenvío (Forwarding):** Cuando el switch recibe una trama destinada a una dirección MAC que ya conoce en su tabla, la envía exclusivamente por el puerto asociado. Si la dirección de destino es desconocida (unknown unicast) o es de difusión (broadcast), inunda la trama por todos los puertos excepto por el de origen.
3.  **Micro-segmentación:** Cada puerto del switch constituye un **dominio de colisión** independiente. Esto permite comunicaciones simultáneas sin colisiones entre diferentes pares de dispositivos, aumentando el rendimiento global de la red.

**Métodos de Conmutación**

La tecnología interna del switch determina cómo procesa las tramas antes de reenviarlas. Los modos principales descritos en la bibliografía técnica son:
- **Almacenamiento y reenvío (Store-and-Forward):** El switch recibe la trama completa y la almacena en un búfer. Antes de enviarla, verifica la integridad de los datos mediante el cálculo de redundancia cíclica (CRC). Si la trama contiene errores, la descarta. Es el método más seguro y fiable, pero introduce mayor latencia.
- **Cortar y pasar (Cut-Through / On the fly):** El switch comienza a retransmitir la trama tan pronto como lee la dirección de destino (los primeros 6 bytes), sin esperar a recibir el resto. La latencia es mínima, pero tiene el riesgo de propagar tramas corruptas o fragmentos de colisión por la red.

**Segmentación Lógica (VLANs) y Trunking**

Los switches permiten la creación de **Redes de Área Local Virtuales (VLANs)**, que segmentan lógicamente una red física en múltiples redes de difusión independientes.
- **Estándar IEEE 802.1Q:** Es el protocolo estándar de la industria para el etiquetado de tramas (tagging) en enlaces troncales (trunks). Permite que múltiples VLANs viajen a través de un solo enlace físico entre switches añadiendo una etiqueta a la cabecera Ethernet.
- **VTP (Virtual Trunk Protocol):** Protocolo (propietario de Cisco) para gestionar la base de datos de VLANs de forma centralizada. Define tres modos de operación:
- **Servidor:** Crea, modifica y elimina VLANs; propaga configuraciones.
- **Cliente:** Recibe actualizaciones pero no puede crear/modificar VLANs.
- **Transparente:** No procesa las actualizaciones VTP para sí mismo, pero las reenvía a otros switches.

**Seguridad en el Puerto**

La seguridad en la capa de acceso es la primera línea de defensa. Las configuraciones esenciales incluyen:
- **Port Security:** Limita el número de direcciones MAC permitidas en un puerto o las restringe a direcciones específicas. Protege contra ataques de inundación de tabla CAM (CAM table overflow).
- **DHCP Snooping:** Mecanismo de seguridad que filtra mensajes DHCP no confiables para prevenir ataques de Rogue DHCP Server (servidores DHCP falsos que entregan IPs maliciosas).
- **Dynamic ARP Inspection (DAI):** Previene ataques de envenenamiento ARP (ARP Poisoning) validando los paquetes ARP contra la base de datos de confianza generada por DHCP Snooping.

### Routers

**Definición y función en el Modelo OSI**

El **encaminador** o router es un dispositivo de interconexión de redes, tanto hardware como software, que opera fundamentalmente en la **Capa 3 (Red)** del modelo de referencia OSI. Su función principal es enviar (enrutar) paquetes de datos desde una red local (LAN) o amplia (WAN) a otra, basándose en el direccionamiento lógico (direcciones IP) en lugar del físico (MAC).

A diferencia de los switches y puentes, que operan a nivel de enlace y filtran tramas basándose en direcciones MAC, el router es capaz de interpretar direcciones lógicas y determinar la mejor ruta para alcanzar una subred destino distinta.

**Características fundamentales:**
- **Interconexión de redes heterogéneas:** Permite conectar redes que utilizan diferentes tecnologías de nivel físico o enlace (por ejemplo, Ethernet con Frame Relay o ADSL).
- **Aislamiento de dominios de difusión (Broadcast):** Los routers no reenvían tramas de difusión (broadcast) por defecto. Cada interfaz del router representa un dominio de difusión independiente, lo que reduce la congestión y mejora el rendimiento global de la red.
- **Seguridad y Filtrado:** Actúan como primera línea de defensa mediante el uso de Listas de Control de Acceso (ACL) para filtrar tráfico basado en direcciones IP origen/destino, puertos y protocolos.

**Mecanismos de Enrutamiento y Tablas**

El router toma decisiones de reenvío consultando su **Tabla de Enrutamiento**. Esta base de datos registra qué redes son alcanzables y a través de qué interfaz o "siguiente salto" (next hop) se debe enviar el paquete para llegar a ellas.

Existen dos paradigmas principales para construir y mantener esta tabla:

1.  **Enrutamiento Estático:** El administrador de red configura manualmente las rutas hacia cada red destino.
- Ventaja: Mayor seguridad y menor consumo de recursos (CPU/ancho de banda) al no intercambiar mensajes de actualización.
- Desventaja: No escala bien y no se adapta automáticamente a cambios en la topología (si cae un enlace, la ruta estática sigue apuntando al enlace caído).
2.  **Enrutamiento Dinámico (Adaptativo):** Los routers utilizan protocolos de enrutamiento para intercambiar información sobre el estado de la red con sus vecinos y calcular automáticamente la mejor ruta. Si un enlace falla, recalculan una ruta alternativa.

**Protocolos de Enrutamiento Dinámico**

Los protocolos dinámicos se clasifican según el algoritmo que utilizan para determinar la "mejor ruta" (métrica) y su ámbito de operación.

**A. Según el algoritmo (IGP - Interior Gateway Protocols):**

| Categoría | Algoritmo | Protocolos | Características |
| --- | --- | --- | --- |
| **Vector Distancia** | Bellman-Ford | **RIP** (v1/v2) | La métrica se basa en el número de saltos (hop count). Convergencia lenta y propensos a bucles de enrutamiento. Envían su tabla completa a los vecinos periódicamente. |
| **Estado de Enlace** | Dijkstra (SPF) | **OSPF**, IS-IS | Cada router conoce la topología completa del área. La métrica se basa en el coste (ancho de banda). Convergencia rápida y uso eficiente del ancho de banda (solo envían cambios). |
| **Híbrido Avanzado** | DUAL | **EIGRP** | Protocolo (originalmente propietario de Cisco) que combina características de ambos. Métrica compuesta (ancho de banda, retardo, carga, fiabilidad). |

**B. Según el ámbito (EGP - Exterior Gateway Protocols):**
- **BGP (Border Gateway Protocol):** Es el protocolo estándar para enrutar tráfico entre distintos Sistemas Autónomos (AS) en Internet. Se basa en políticas y vectores de ruta (Path Vector).

### Puntos de acceso inalámbrico

**Definición y modos de operación**

Un **Punto de Acceso Inalámbrico (WAP o AP)** es un dispositivo de interconexión que permite que dispositivos inalámbricos (estaciones) se conecten a una red cableada mediante estándares de comunicación por radiofrecuencia (generalmente la familia IEEE 802.11). Actúa como un puente entre el medio inalámbrico y la red Ethernet convencional.

**Topologías y Modos de Funcionamiento:**
El estándar IEEE 802.11 define fundamentalmente dos modos de arquitectura de red,:

1.  **Modo Infraestructura (BSS - Basic Service Set):**
- Es el modo más común en entornos empresariales.
- Las comunicaciones entre los clientes inalámbricos no son directas, sino que pasan obligatoriamente a través del AP, que actúa como intermediario o estación base.
- El AP transmite una trama de administración ("beacon") que contiene el **SSID** (Service Set Identifier), el identificador único de la red que los clientes deben conocer para asociarse.
2.  **Modo Ad-Hoc (IBSS - Independent Basic Service Set):**
- Configuración descentralizada donde los dispositivos se comunican directamente entre sí (punto a punto) sin necesidad de un AP ni de infraestructura cableada de soporte.
- Es útil para redes temporales pequeñas o de emergencia.

**Arquitectura de Gestión: Controladoras (WLC) y CAPWAP**

En entornos corporativos ("Campus"), la gestión de cientos de APs individuales es inviable. Se utiliza una arquitectura centralizada basada en **Controladoras de LAN Inalámbrica (WLC)**.
- **AP Ligero (Lightweight):** El AP pierde inteligencia autónoma y depende de la WLC para la configuración, políticas de seguridad y gestión del espectro de radiofrecuencia.
- **Protocolo CAPWAP:** (Control and Provisioning of Wireless Access Points). Es el protocolo estándar utilizado para la comunicación entre el AP y la WLC.
- Establece túneles seguros (usando **DTLS** - Datagram Transport Layer Security) para encapsular tanto el tráfico de control como, opcionalmente, el de datos de los usuarios.
- Permite centralizar funciones críticas como la autenticación, la gestión de interferencias y el roaming (itinerancia) de usuarios entre distintos APs sin perder la sesión.

**Modelos de despliegue avanzados:**
- **Modo Local:** El AP y la WLC están en el mismo sitio físico; todo el tráfico viaja tunelizado hasta la controladora central.
- **FlexConnect:** Ideal para oficinas remotas. El AP puede conmutar el tráfico de datos localmente (sin enviarlo a la central) si la conexión con la WLC se pierde, manteniendo la operatividad crítica.

**Estándares IEEE 802.11 (Wi-Fi)**

La evolución de los puntos de acceso viene marcada por las enmiendas al estándar IEEE 802.11, que definen las velocidades, frecuencias y tecnologías de modulación.

- Estándar: **802.11b**; Denominación: Wi-Fi 1; Frecuencia: 2.4 GHz; Velocidad Máx. (Teórica): 11 Mbps; Tecnología Clave: DSSS (Espectro ensanchado)
- Estándar: **802.11g**; Denominación: Wi-Fi 3; Frecuencia: 2.4 GHz; Velocidad Máx. (Teórica): 54 Mbps; Tecnología Clave: OFDM, compatible con 'b'
- Estándar: **802.11a**; Denominación: Wi-Fi 2; Frecuencia: 5 GHz; Velocidad Máx. (Teórica): 54 Mbps; Tecnología Clave: Menos interferencias, menos alcance
- Estándar: **802.11n**; Denominación: Wi-Fi 4; Frecuencia: 2.4 / 5 GHz; Velocidad Máx. (Teórica): 600 Mbps; Tecnología Clave: **MIMO** (Múltiples antenas)
- Estándar: **802.11ac**; Denominación: Wi-Fi 5; Frecuencia: 5 GHz; Velocidad Máx. (Teórica): 6.9 Gbps; Tecnología Clave: MU-MIMO, canales más anchos
- Estándar: **802.11ax**; Denominación: Wi-Fi 6 / 6E; Frecuencia: 2.4/5/**6 GHz**; Velocidad Máx. (Teórica): 9.6 Gbps; Tecnología Clave: OFDMA, eficiencia en alta densidad
- Estándar: **802.11be**; Denominación: **Wi-Fi 7**; Frecuencia: 2.4/5/6 GHz; Velocidad Máx. (Teórica): ~23 Gbps; Tecnología Clave: MLO (Multi-Link Operation)

**Seguridad en el Acceso (WPA3 y 802.1X)**

La seguridad es el aspecto más crítico en la configuración de APs debido a que el medio de transmisión (el aire) es accesible públicamente.

**Evolución de los protocolos de cifrado:**
1.  **WEP:** Obsoleto y altamente inseguro. Usaba cifrado estático fácilmente rompible.
2.  **WPA2 (802.11i):** Estándar actual mínimo. Utiliza cifrado **AES** (Advanced Encryption Standard) con protocolo CCMP.
3.  **WPA3:** El estándar más reciente y obligatorio para **Wi-Fi 6E** y **Wi-Fi 7**. Introduce mejoras críticas,:
- **WPA3-Personal:** Sustituye la clave precompartida tradicional por **SAE** (Simultaneous Authentication of Equals), que protege contra ataques de diccionario y fuerza bruta pasivos.
- **WPA3-Enterprise:** Para entornos corporativos de alta seguridad, introduce la suite criptográfica de 192 bits (Suite B) y hace obligatorio el uso de **PMF** (Protected Management Frames) para evitar ataques de desconexión y honeypots.
- **OWE (Enhanced Open):** Cifrado oportunista para redes abiertas (como aeropuertos) que cifra el tráfico sin necesidad de contraseña.

**Autenticación Corporativa (802.1X):**
En entornos empresariales, los APs no validan contraseñas locales. Actúan como autenticadores que reenvían las credenciales del usuario a un servidor **RADIUS** (como Cisco ISE o Microsoft NPS) usando el estándar **IEEE 802.1X**.

**Fuentes:** [IEEE 802.3 Ethernet](https://www.ieee802.org/3/); [IEEE 802.1](https://1.ieee802.org/); [IEEE 802.11](https://www.ieee802.org/11/); [Wi-Fi Alliance](https://www.wi-fi.org/); [IEEE Get Program](https://standards.ieee.org/products-programs/ieee-get-program/). Cálculos, tablas y prácticas originales.
