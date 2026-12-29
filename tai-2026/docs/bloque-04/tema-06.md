# Tema 6. Comunicaciones, medios, conmutación y redes móviles

**Programa:** medios y modos de transmisión; equipos terminales, de interconexión y conmutación; redes de comunicaciones, de conmutación y difusión; comunicaciones móviles e inalámbricas.

## 1. Sistema de comunicación y magnitudes

Una comunicación requiere fuente de información, transmisor, canal, receptor y destino, además de reglas de interpretación. La fuente genera datos; el transmisor codifica y adapta señal al medio; el canal introduce atenuación, ruido, interferencias y retraso; el receptor recupera señal/datos y el destino los interpreta. Un protocolo establece sintaxis, semántica y sincronización. Una señal analógica varía continuamente; digital representa estados discretos. Los datos digitales pueden viajar mediante una señal modulada analógica; no confundir naturaleza de información con medio físico.

Frecuencia f en hertz indica ciclos por segundo; periodo T=1/f; longitud de onda lambda=v/f según velocidad de propagación. Amplitud expresa magnitud de señal; fase posición relativa de ciclo. Ancho de banda en Hz es intervalo de frecuencias, y en redes coloquialmente capacidad bit/s; no son misma magnitud. Tasa de bits Rb mide bit/s; tasa de símbolos Rs en baudios, cambios/símbolos por segundo. Si M símbolos distintos codifican log2(M) bits y esquema ideal de correspondencia, Rb=Rs*log2(M). Con 2.400 baudios y 16 símbolos, 9.600 bit/s brutos. La tasa útil se reduce por codificación, FEC, pilotos, tramas, retransmisiones y protocolo.

Nyquist para canal ideal sin ruido limitado a ancho B y M niveles: tasa máxima teórica 2B log2(M) bit/s. Shannon-Hartley para canal gaussiano ruidoso: C=B log2(1+S/N), con S/N lineal. Si B=3.000 Hz y S/N=30 dB, relación 10^(30/10)=1000, C≈3.000*log2(1001)≈29.900 bit/s. No sumar capacidades de fórmulas ni asumir alcanzable exacta; cada modelo tiene hipótesis. Aumentar niveles exige distinguir señales más cercanas y puede aumentar errores con ruido. BER representa bits erróneos / bits recibidos según medición. FER/PER mide tramas/paquetes erróneos. Retransmisión mejora entrega a coste de tiempo/capacidad.

Decibelios relacionan potencias: 10 log10(P2/P1). Una ganancia +3 dB aproximadamente duplica potencia, -3 dB mitad; +10 dB multiplica por 10. Para amplitud bajo igual impedancia se usa 20 log10(A2/A1). dBm expresa potencia respecto a 1 mW: 0 dBm=1 mW, 10 dBm=10 mW, -30 dBm=0,001 mW. No sumar dBm como potencias lineales; pérdidas/ganancias en dB se suman algebraicamente a nivel dBm. dBi expresa ganancia de antena respecto isotrópica. Balance simplificado: transmisor 20 dBm + antena TX 3 dBi - pérdidas 70 dB + antena RX 2 dBi = -45 dBm recibido. Margen frente a sensibilidad -85 dBm sería 40 dB bajo hipótesis, no garantía por ruido/interferencias.

Retardo de transmisión L/R (bits/tasa), propagación distancia/velocidad, procesamiento y cola. Trama 1.500 bytes=12.000 bits en 100 Mbit/s tarda 0,12 ms de transmisión; fibra de 100 km a 2*10^8 m/s tarda aproximadamente 0,5 ms de propagación unidireccional, sin cola ni procesamiento. RTT es ida y vuelta. Ancho de banda no reduce necesariamente propagación. Throughput efectivo y goodput (datos útiles de aplicación) difieren de tasa nominal. Jitter variación de retardo, crítico para voz. Pérdida produce retransmisiones o calidad degradada según protocolo.

## 2. Medios guiados: cobre y fibra

Medio guiado limita señal a soporte físico. Par trenzado usa pares conductores con torsión que reduce interferencias/diafonía. UTP sin blindaje adicional, F/UTP con pantalla general, U/FTP pantallas por par, S/FTP malla general y pantalla por par, nomenclatura conforme a construcción. Blindaje requiere terminación/puesta a tierra adecuada según diseño, no arregla instalación incorrecta. Cableado Ethernet de cuatro pares usa conector modular 8P8C comúnmente llamado RJ45. Categorías expresan prestaciones de transmisión y frecuencia, no velocidad aplicable sin estándar/longitud. Cat 5e suele soportar 1000BASE-T a 100 m de canal, Cat 6 puede soportar 10GBASE-T a distancias limitadas bajo condiciones, Cat 6A soporta 10GBASE-T hasta canal 100 m según especificaciones. Cat 8 orientada a 25/40GBASE-T y distancias cortas típicas de CPD. Ver certificación de canal, conectores y entorno.

Coaxial tiene conductor central, dieléctrico, pantalla y cubierta; buena inmunidad y características de impedancia. Usado en televisión/cable DOCSIS, radiofrecuencia y Ethernet histórico 10BASE2/10BASE5. Impedancia típica 50 ohm en muchos sistemas RF/datos y 75 ohm televisión, no intercambiar sin diseño. Reflexiones por desadaptación o terminadores incorrectos degradan señales. No confundir coaxial con fibra porque ambos pueden transportar información de banda ancha.

Fibra óptica utiliza guía dieléctrica, luz confinada por diferencia de índice/refracción. Núcleo, revestimiento y recubrimiento. Monomodo (SMF) núcleo pequeño nominal ~9 micras, un modo principal, alcance largo y transceptores/láser apropiados; multimodo (MMF) núcleo 50/62,5 micras según tipo, varios modos, mayor dispersión modal y distancias menores según óptica. OM1/OM2/OM3/OM4/OM5 y OS1/OS2 caracterizan fibra; conectores LC/SC/MPO según sistema. Longitudes de onda comunes 850 nm multimodo, 1310/1550 nm monomodo según aplicación. No confundir color funda con certificación absoluta. Fibra inmune a interferencia electromagnética, difícil acceso directo sin medios, pero no invulnerable a interceptación/corte. No mirar conectores activos, manipular y limpiar con procedimientos profesionales.

Presupuesto óptico: potencia TX y sensibilidad RX definen pérdida tolerable. Si TX -3 dBm, RX sensibilidad -18 dBm, presupuesto 15 dB. En 10 km a 0,35 dB/km, fibra 3,5 dB, 4 conectores 0,5 dB=2, 6 fusiones 0,1=0,6, margen 3 dB: total 9,1 dB, dentro de 15. Ver también máxima potencia admisible receptor, dispersión, tipo/transceptor y márgenes de diseño; no usar cálculo atenuación como único criterio. OTDR analiza reflexiones/eventos a distancia y potencia/medidor verifica enlace; certificador cobre comprueba parámetros como NEXT, pérdida retorno y longitud. No sustituir pruebas por continuidad simple.

| Medio | Ventaja | Limitación |
|---|---|---|
| Par trenzado | Económico, PoE posible | Alcance e interferencia según instalación |
| Coaxial | Apantallamiento y RF | Topologías/terminales específicos |
| Fibra multimodo | Alta tasa local | Dispersión y alcance según tipo |
| Fibra monomodo | Larga distancia | Ópticas/instalación compatibles |

PoE (Power over Ethernet) suministra energía y datos por cable compatible; PSE equipo suministrador, PD dispositivo alimentado. Estándares IEEE 802.3af/at/bt definen detección, clases y potencias; potencia disponible al PD es menor que salida máxima PSE por pérdidas. Usar switches/injectores compatibles, no conectar alimentación pasiva no verificada. PoE facilita AP/teléfono/cámara, pero presupuesto eléctrico y SAI del switch importan.

## 3. Medios no guiados y espectro

Radio utiliza ondas electromagnéticas por espacio, puede atravesar/reflectar según frecuencia/material. Microondas terrestres punto a punto requieren visibilidad y zona Fresnel adecuada; obstáculos y lluvia afectan según banda. Satélite aporta cobertura extensa, con retardo y capacidades según órbita. GEO ~35.786 km sobre ecuador, apariencia estacionaria, elevado retardo; MEO intermedia; LEO menor altitud/latencia de propagación, requiere constelación y seguimiento/handover. No todos sistemas satelitales tienen misma latencia. Infrarrojo usos de corto alcance/línea vista según sistema; luz visible (Li-Fi experimental/comercial según aplicaciones) emplea modulación óptica. No atraviesa paredes como radio en condiciones normales.

El espectro se regula por país y banda (en España, Cuadro Nacional de Atribución de Frecuencias y normativa aplicable). Bandas de uso común sin licencia individual no significan ausencia de límites de potencia/canales/uso. 2,4 GHz Wi-Fi ofrece alcance generalmente mayor y más congestión, 5 GHz más canales y características DFS según banda/región, 6 GHz disponible según regulación y equipos compatibles. La atenuación en espacio libre aumenta con frecuencia y distancia bajo modelo; materiales, antenas y potencia influyen. No afirmar que 5 GHz siempre tiene menor alcance en todo escenario. Interferencia cocanal (mismo canal compite) y adyacente (solapamiento) afectan rendimiento. SNR es relación señal/ruido, SINR incluye interferencia; RSSI indica nivel recibido según equipo, no garantiza calidad. Una señal -55 dBm con ruido -90 dBm tiene SNR 35 dB en modelo simple.

Antenas isotrópicas son referencia ideal; omnidireccional cubre alrededor en plano según patrón, direccional concentra energía. Diversidad mejora recepción frente a desvanecimiento; MIMO utiliza múltiples antenas para diversidad y/o flujos espaciales según canal; MU-MIMO sirve múltiples usuarios compatibles. Beamforming orienta patrón mediante fase/amplitud. Multipath puede causar interferencia y también aprovecharse en MIMO/OFDM. Plan de cobertura requiere estudio, canales/potencia, capacidad de usuarios, movilidad y medir después, no poner máxima potencia a todos APs (cliente tiene capacidad limitada, roaming y interferencia).

## 4. Modos de comunicación, codificación y modulación

Simplex transmite en un solo sentido (difusión unidireccional típica); half-duplex ambos sentidos pero no simultáneos en canal compartido (walkie-talkie); full-duplex simultáneo (enlace Ethernet conmutado adecuado, telefonía según arquitectura). Distinguir dirección lógica de solicitud/respuesta de duplex físico. Serial transmite bits por secuencia; paralelo varios canales simultáneos, susceptible a skew/distorsión a alta frecuencia; interfaces modernas seriales de alta velocidad pueden usar múltiples lanes. Síncrona usa sincronización continua/recuperada según sistema, asíncrona histórica caracteres con start/stop y reloj aproximado; isócrona prioriza ritmo/temporización en ciertos buses/servicios. En red de paquetes se puede proporcionar tráfico en tiempo real aunque transporte no sea circuito síncrono.

Codificación de línea representa bits en señal baseband. NRZ mantiene nivel, largas secuencias pueden dificultar sincronización; Manchester incorpora transición central y facilita reloj, requiere más ancho espectral según codificación. 4B/5B y 8b/10b mapean grupos con redundancia para propiedades de señal, 64b/66b reduce overhead, técnicas modernas emplean scrambling/FEC. No confundir codificación de línea con compresión o cifrado. Si 8b/10b codifica 8 bits en 10, eficiencia 80%; tasa señal 1,25 Gbit/s representa 1 Gbit/s de datos antes de otros overhead. NRZI representa transiciones según convención, no es Manchester.

Modulación cambia portadora: ASK amplitud, FSK frecuencia, PSK fase. BPSK 2 símbolos=1 bit, QPSK 4=2, 16-QAM 4, 64-QAM 6, 256-QAM 8, 1024-QAM 10, 4096-QAM 12 bits/símbolo ideales. QAM combina amplitud y fase. Cuanto mayor constelación, más bits por símbolo pero necesita mejor calidad para distinguir. Modulación adaptativa reduce nivel o tasa de código ante canal malo. AM/FM/PM son modalidades analógicas. OFDM divide canal en subportadoras ortogonales, reduce ciertos efectos de multipath con prefijo cíclico y procesamiento; OFDMA asigna grupos de recursos a varios usuarios. No equivaler OFDM a multiplexación de usuarios necesariamente. Spread spectrum: DSSS expande mediante secuencia, FHSS salta frecuencias; CDMA separa por códigos bajo condiciones, tiene control de potencia/interferencia.

## 5. Multiplexación, detección y control de errores

Multiplexar comparte medio entre señales. FDM asigna bandas de frecuencia; TDM turnos temporales (síncrono reserva slots, estadístico según demanda); WDM longitudes de onda en fibra, CWDM y DWDM distinguen espaciamiento/capacidad según tecnología; CDM códigos. SDM separa espacio/antenas/fibras según sistema. Multiplexación y método de acceso están relacionados, no idénticos: multiplexar combina señales; acceso múltiple coordina usuarios. En telefonía móvil FDMA/TDMA/CDMA/OFDMA según generaciones.

Detección errores: bit de paridad detecta número impar de bits erróneos, no todos errores pares; checksum suma/operación según protocolo; CRC divide representación polinómica y detecta patrones conforme al polinomio, no garantiza detectar toda corrupción. Ethernet FCS usa CRC, no hash criptográfico. FEC añade redundancia para corregir ciertos errores sin retransmisión, útil radio/video; códigos Hamming, Reed-Solomon, LDPC, polar según sistema. ARQ solicita retransmisión mediante ACK/NACK, timeout y secuencias: stop-and-wait envía una unidad y espera; Go-Back-N retransmite desde fallo según esquema; Selective Repeat retransmite selectivamente. Ventana permite varias unidades en tránsito. La combinación HARQ usa FEC y retransmisiones/cooperación.

Ejemplo stop-and-wait: trama 12.000 bits, tasa 10 Mbit/s, transmisión 1,2 ms, RTT propagación+ACK aproximadamente 20 ms, ignorando tiempo ACK, ciclo 21,2 ms, eficiencia ~5,7%. Ventana de al menos 17 tramas aproximadamente cubre producto tasa por RTT bajo hipótesis, con restricciones de protocolo. El bandwidth-delay product en 10 Mbit/s*0,020 s=200.000 bits=25 KB en tránsito. En enlaces de gran RTT la ventana pequeña puede desaprovechar capacidad; TCP ajusta ventanas y congestión conforme a mecanismos propios.

## 6. Equipos terminales, interconexión y clases de red

DTE (Data Terminal Equipment) origina/consume datos; DCE (Data Circuit-terminating Equipment) adapta conexión a canal en terminología clásica (módem). Un módem modula/demodula señal según medio, ONT termina red óptica PON, transceptor combina emisión/recepción, convertidor de medios adapta física cobre/fibra. Una NIC conecta equipo a red, implementa funciones físicas/enlace según tecnología, dirección MAC y drivers. Repetidor regenera señales (OSI 1), hub repite a puertos y comparte colisión en Ethernet clásico, bridge/switch aprende/reenvía tramas (2), router encamina paquetes IP (3), gateway puede traducir protocolos o representar puerta de enlace según contexto. Switch capa 3 realiza conmutación y routing; access point une estación inalámbrica a red/distribución según modo; firewall aplica política a tráfico, proxy actúa como intermediario. No confundir módem-router doméstico combinado con un único rol.

Redes PAN personales, LAN locales, CAN campus (sigla también Controller Area Network en otro contexto), MAN metropolitanas, WAN amplias, GAN globales según clasificación; WLAN LAN inalámbrica, WWAN móvil amplia. Ámbito no se define por cifra única kilómetros. Internet red de redes, intranet interna, extranet acceso controlado a terceros. Redes públicas y privadas se distinguen por acceso/gestión, no siempre por direccionamiento privado. Línea dedicada reserva capacidad/enlace, red pública con VPN crea conexión lógica protegida. SD-WAN abstrae conectividad WAN y aplica políticas sobre underlays según solución; MPLS etiqueta tráfico y permite VPN de operador/QoS según diseño, no cifra por sí mismo.

## 7. Conmutación y difusión

Conmutación de circuitos establece camino y reserva recursos antes de transferencia, mantiene durante sesión; retardo predecible tras establecimiento bajo capacidad, ineficiencia si silencio. Red telefónica clásica ejemplo. Conmutación de mensajes almacena mensaje completo y reenvía salto a salto, puede requerir gran buffer y demora; correo en capa aplicación es store-and-forward, no necesariamente red de conmutación de mensajes a nivel físico. Conmutación de paquetes divide datos en unidades con cabeceras, comparte recursos estadísticamente. Datagramas se encaminan independientemente (IP), pueden seguir rutas distintas y llegar reordenados; circuitos virtuales establecen camino lógico/estado de red y etiquetas/conexiones, no reservan necesariamente capacidad como circuito físico. Frame Relay y ATM históricos; ATM usa celdas de 53 bytes (5 cabecera +48 payload). MPLS reenvía por etiquetas y LSP según configuración, no es circuito físico dedicado.

Store-and-forward de switch recibe trama completa y puede verificar FCS antes de reenviar; cut-through empieza antes de recibir todo, reduce latencia pero puede propagar errores según modo; fragment-free espera parte inicial en implementaciones históricas. No confundir con store-and-forward de correo. En red de difusión un medio compartido ofrece transmisión observable por múltiples nodos (radio, bus Ethernet histórico), se selecciona destino y se coordina acceso. Unicast uno a uno, broadcast uno a todos en dominio, multicast uno a grupo, anycast entrega a una instancia elegida por routing según misma dirección anunciada. IPv6 no usa broadcast, multicast/anycast. Un switch moderno limita unicast conocido, pero broadcast dentro de VLAN se difunde. Una red de conmutación también puede soportar broadcast/multicast; clasificaciones no son mutuamente excluyentes en todas capas.

## 8. Comunicaciones móviles e inalámbricas

Red celular divide cobertura en celdas con estaciones base, reutiliza espectro y gestiona movilidad. Handover transfiere conexión entre celdas/tecnologías según sistema; roaming permite usar red visitada con acuerdos/autenticación, no es igual handover. SIM/UICC o eSIM almacena identidad y material de autenticación conforme a sistema; IMEI identifica terminal, IMSI identidad de suscripción en generaciones pertinentes, no equivalentes. En generaciones modernas existen mecanismos de protección de identificadores. Operador gestiona RAN (acceso radio) y core (autenticación, movilidad, sesiones, interconexión).

1G analógica; 2G digital GSM (FDMA/TDMA según estructura, voz/SMS, GPRS y EDGE datos), 3G UMTS/WCDMA y HSPA datos, 4G LTE/EPC orientada a paquetes, OFDMA downlink y SC-FDMA en LTE uplink clásico, VoLTE usa IMS para voz, 5G NR y 5G Core en SA o combinación con LTE/infra existente NSA según despliegue. 5G contempla eMBB (banda ancha mejorada), URLLC (alta fiabilidad/baja latencia para ciertos usos), mMTC (conexiones masivas). Network slicing ofrece redes lógicas con características según implementación y contrato, no garantiza aislamiento absoluto. Sub-6 GHz y mmWave tienen compromisos de alcance/capacidad/bloqueo. 6G/IMT-2030 en desarrollo y normalización al cierre de 2026; no atribuir velocidades comerciales garantizadas de una red no desplegada generalizadamente. Disponibilidad de 2G/3G depende de operador/país y apagados.

Wi-Fi IEEE 802.11 para WLAN (detalles IV.10). Bluetooth IEEE 802.15.1 histórico y especificaciones Bluetooth SIG actuales, corto alcance, Classic y BLE de menor consumo según uso. BLE usa canales en 2,4 GHz y advertising/conexiones según protocolo; no equivale a Wi-Fi. Zigbee sobre IEEE 802.15.4, Thread también sobre 802.15.4 con IPv6 y malla según especificación; Matter capa de aplicación para interoperabilidad sobre redes compatibles (no radio propia). NFC corto alcance por acoplamiento, usos identificación/pago; no asumir contacto garantiza autenticación. RFID puede pasivo/activo, identificación por radio. LPWAN como LoRaWAN, NB-IoT y LTE-M se orientan baja tasa/consumo y cobertura; tienen diferencias de espectro, operador, topología y latencia. IoT necesita gestión identidad, actualización y segmentación, no conectar dispositivos con credenciales por defecto.

## 9. Ejercicios y autoevaluación

Caso enlace remoto: archivo 500 MB decimales (4.000 Mbit), enlace nominal 100 Mbit/s, goodput medido 80 Mbit/s. Tiempo transferencia aproximado 50 s, no 5 s; si se mide MiB convertir. RTT 40 ms, ventana 64 KiB, límite ventana/RTT aproximado 13,1 Mbit/s si no hay más datos en vuelo; escalado ventana y congestión pueden cambiarlo. Caso radio: RSSI -72 dBm, ruido -92 dBm, SNR 20 dB; otro AP -65 con interferencia -67 puede tener peor calidad aunque señal más fuerte. Medir SINR, utilización, errores y ubicación. Caso 8b/10b: 10 símbolos bits transmitidos por 8 útiles, overhead 2/10=20% del flujo, o 25% respecto a datos originales; distinguir denominadores.

- ¿Baudio equivale siempre bit/s? No, depende bits/símbolo.
- ¿Fibra electromagnéticamente inmune equivale a invulnerable? No.
- ¿Full-duplex simultáneo? Sí.
- ¿Conmutación de paquetes reserva circuito físico? No necesariamente.
- ¿WDM comparte longitudes de onda? Sí, canales ópticos diferenciados.
- ¿CRC proporciona seguridad criptográfica? No.
- ¿Un router reenvía por MAC de destino extremo a extremo? No, decide ruta IP y enlace siguiente.
- ¿OFDM y OFDMA idénticos? No, OFDMA reparte recursos entre usuarios.
- ¿Roaming y handover son iguales? No.
- ¿5G siempre usa mmWave? No.
- ¿Diferencia entre dB y dBm? Relación frente a potencia referida a 1 mW.

## 10. Dimensionamiento y selección de un enlace

Dos edificios necesitan transportar datos de expediente, voz y copia nocturna. La distancia física es 650 m y existe canalización. Cobre Ethernet convencional no permite ese tramo como un único canal, por lo que fibra es opción natural. Valorar fibra existente certificada, monomodo/multimodo, transceptores de la misma especificación, redundancia de recorrido, conectores, potencia y presupuesto. Dos fibras por la misma canalización reducen fallo de un transceptor o hilo, pero no protegen corte de obra civil que afecte ambos; la independencia física debe comprobarse. Si se usa radio como respaldo, estudiar visibilidad, zona de Fresnel, regulación de espectro, disponibilidad climática y alimentación de ambos extremos. La capacidad del enlace de respaldo puede ser menor; priorizar servicios críticos y reprogramar tareas voluminosas.

Dimensionamiento de una copia de 600 GiB en ventana de 4 horas: 600 * 2^30 * 8 / 14400 ≈ 357,9 Mbit/s de goodput mínimo medio. Con eficiencia estimada 75% respecto a tasa nominal, se necesitarían aproximadamente 477 Mbit/s de capacidad nominal dedicada para esa tarea en ventana ideal. Si el enlace de 1 Gbit/s se comparte con otros servicios, comprobar horarios, picos y la política QoS; el cálculo no incluye tiempos de lectura/disco, cifrado, compresión ni reintentos. Una compresión de 2:1 sería útil si comprobada con datos reales, no una suposición por defecto para imágenes ya comprimidas. Si la tarea se realiza incrementalmente, estimar variación diaria y tiempos de restauración, que pueden ser mayores.

Para voz, una codificación de 64 kbit/s con intervalos de 20 ms produce 160 bytes de carga por paquete. Con IP v4 20, UDP 8, RTP 12, tamaño IP 200 bytes, a 50 paquetes/s: 80 kbit/s antes de cabeceras de enlace/túnel. En Ethernet sin etiqueta, añadir 18 bytes de trama y 20 bytes equivalentes de preámbulo/IFG; tasa aproximada 95,2 kbit/s por dirección, más RTCP y demás overhead. Treinta llamadas simultáneas requieren aproximadamente 2,86 Mbit/s por dirección bajo hipótesis. A pesar de tasa baja frente a un enlace gigabit, cola excesiva y pérdida pueden deteriorar audio. Los buffers de jitter compensan variación aumentando retardo; no eliminan pérdida. QoS clasifica y prioriza pero debe respetar políticas y capacidad.

## Ingeniería básica del enlace y dimensionamiento de comunicaciones

### Potencia, decibelios y presupuesto de enlace

La pérdida en un enlace de comunicaciones suele representarse en decibelios (dB), una unidad logarítmica de relación. Cuando se compara potencia, la ganancia en dB se calcula como 10 veces el logaritmo decimal del cociente entre potencia de salida y de entrada. Una ganancia de 3 dB aproxima una duplicación de potencia; una pérdida de 3 dB aproxima una reducción a la mitad. La magnitud dBm, en cambio, expresa una potencia referida a 1 mW: 0 dBm equivale a 1 mW y 10 dBm a 10 mW. No se debe sumar potencias absolutas expresadas en dBm como si fueran valores lineales.

Un presupuesto de enlace permite comparar las pérdidas previstas con las características de transmisor y receptor. En una fibra ficticia, el transmisor emite a −2 dBm y el receptor necesita al menos −18 dBm. El presupuesto máximo de pérdidas es 16 dB. Si la fibra pierde 5 dB, los conectores en conjunto 2 dB y los empalmes 1 dB, las pérdidas estimadas son 8 dB. Quedan 8 dB de margen antes de considerar otras penalizaciones y tolerancias. Si se reserva un margen de ingeniería de 3 dB, el margen disponible es 5 dB. Debe contrastarse también la potencia máxima admisible por el receptor; una señal excesivamente intensa puede saturarlo.

Una medida de potencia óptica evalúa la señal en el punto de medida; un reflectómetro óptico en el dominio del tiempo (OTDR) permite localizar eventos a lo largo de un enlace midiendo reflexiones y retrodispersión. Los resultados se interpretan con las especificaciones del enlace, el tipo de fibra, la longitud de onda utilizada y las condiciones de instalación. El proceso de diagnóstico se realiza con medios adecuados, sin mirar directamente a conectores ópticos activos.

### Tramas, símbolos y ancho de banda

La tasa de símbolos se expresa en baudios, mientras que la velocidad de información se expresa en bit/s. Si M símbolos diferentes representan estados distinguibles y se utilizan todos de manera ideal, cada símbolo puede codificar log2(M) bits. Por ejemplo, con cuatro estados se pueden codificar dos bits por símbolo; una tasa de 1.000 símbolos/s daría una tasa bruta ideal de 2.000 bit/s. En sistemas reales se aplican códigos, redundancia, pilotos y mecanismos de sincronización, por lo que la tasa de datos útiles puede ser inferior.

El ancho de banda físico se expresa en Hz y describe un intervalo de frecuencias, no equivale automáticamente a una velocidad en bit/s. La modulación permite transmitir información mediante variaciones controladas de una portadora. En una modulación por amplitud se modifica la amplitud, en una por frecuencia se modifica la frecuencia y en una por fase se modifica la fase. Una constelación QAM combina amplitud y fase para representar distintos símbolos. Aumentar el número de estados puede incrementar los bits por símbolo, pero también exige una separación suficiente frente a ruido y distorsión.

El teorema de Shannon establece un límite ideal de capacidad de un canal con ruido en función del ancho de banda y de la relación señal/ruido. Es una cota teórica, no una velocidad garantizada de un producto o de un operador. Por ejemplo, no se puede afirmar que duplicar el número de antenas siempre duplique el caudal de un enlace inalámbrico: la propagación, interferencias, condiciones de canal y protocolo influyen en el resultado.

### Acceso radioeléctrico y planificación

Las comunicaciones inalámbricas comparten un medio que está sujeto a interferencias, atenuación, reflexiones y obstáculos. Las ondas pueden seguir diferentes trayectorias antes de llegar al receptor, provocando propagación multitrayecto. En un edificio con varias plantas, una señal recibida con alta potencia no asegura buena calidad si existe interferencia de otros equipos o un medio muy ocupado. La planificación debe valorar cobertura, capacidad, reutilización de frecuencias y coexistencia con otras redes.

En redes móviles, el área de cobertura se organiza en células y el dispositivo se comunica con la infraestructura de acceso. La movilidad implica mecanismos para mantener o restablecer conectividad al pasar de una zona a otra. La gestión de la movilidad no es idéntica a la de una red Wi-Fi doméstica: deben considerarse la infraestructura de operador, las tecnologías de acceso, la autenticación y las características del servicio. La separación entre red de acceso y núcleo ayuda a entender dónde se realizan funciones de radio y de encaminamiento o gestión de sesiones.

Las redes celulares emplean distintas técnicas de multiplexación y acceso. OFDM divide una banda en numerosas subportadoras ortogonales; OFDMA permite asignar subconjuntos de recursos a diferentes usuarios. MIMO utiliza múltiples antenas para mejorar capacidad o fiabilidad según el diseño y las condiciones del canal. Ninguna de estas técnicas implica que todos los dispositivos reciban permanentemente la velocidad máxima anunciada.

### Dimensionamiento por aplicación

Para una videoconferencia no basta con calcular el caudal máximo. Hay que considerar tráfico en los dos sentidos, latencia, variación de retardo y pérdida de paquetes. Supón que 30 puestos realizan sesiones con un caudal medio estimado de 2 Mbit/s de subida cada uno: la demanda conjunta media sería de 60 Mbit/s. Añadir margen para fluctuaciones, señalización, audio, otros servicios y sobrecarga. Si la conexión dispone de 100 Mbit/s simétricos, no se garantiza que todas las sesiones funcionen en condiciones óptimas: el cuello de botella podría encontrarse en la red local o en otra parte del recorrido.

El retardo de propagación depende de la distancia y velocidad de la señal; el retardo de transmisión depende del tamaño de la unidad transmitida y de la velocidad del enlace; el tiempo de encolado depende de la carga; el procesamiento depende de los equipos. Un paquete de 1.500 bytes contiene 12.000 bits. Su retardo ideal de serialización en un enlace de 10 Mbit/s es 1,2 ms, sin contar otras demoras. En un enlace de 1 Gbit/s sería 12 microsegundos. Reducir el tiempo de serialización no elimina necesariamente una cola congestionada.

La detección de errores mediante CRC permite identificar muchas alteraciones accidentales de una trama; no es una firma criptográfica ni prueba de autenticidad. La corrección de errores hacia adelante añade redundancia para recuperar ciertos errores sin retransmisión, mientras los mecanismos ARQ utilizan confirmaciones y retransmisiones. En una aplicación interactiva, retransmitir puede introducir un retardo incompatible con la utilidad de la información, por lo que la estrategia se elige según requisitos.

| Indicador | Uso correcto |
|---|---|
| SNR | Relación entre señal y ruido |
| BER | Proporción de bits erróneos |
| RSSI | Indicador de potencia de señal recibida, según implementación |
| Latencia | Tiempo de tránsito |
| Jitter | Variación del retardo |
| Goodput | Caudal de datos útiles de la aplicación |

Un caso de examen debe indicar qué magnitud se ha medido, en qué punto, durante qué periodo y qué aplicación se pretende soportar. La elección de medio y tecnología debe justificarse por distancia, rendimiento, disponibilidad, entorno de instalación y mantenimiento, sin confundir ancho de banda nominal con rendimiento operativo.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b4_4](https://github.com/gabrilov/tai/blob/main/md/b4_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Tipos de transmisión: unicast, multicast y broadcast

**Unicast (Difusión única o Punto a Punto)**

Es el método de transmisión "uno a uno" (**1:1**). Un único emisor envía datos a un único receptor identificado por su dirección de red única.
- **Funcionamiento**: El paquete se envía desde un host origen a un host destino específico. Si el emisor necesita enviar la misma información a varios receptores, debe generar una copia independiente del paquete para cada uno, lo que puede saturar el ancho de banda si el número de receptores es elevado.
- **Uso típico**: Es el modo predominante en Internet y redes LAN para servicios como navegación web (HTTP), transferencia de archivos (FTP), correo electrónico (SMTP) y sesiones de terminal (Telnet/SSH).
- **Protocolos asociados**: TCP (siempre unicast por naturaleza de conexión) y UDP (puede ser unicast).

**Broadcast (Difusión total)**

Es el método de transmisión "uno a todos" (**1:Todos**). Un emisor envía datos a **todos** los dispositivos conectados en el mismo segmento de red o dominio de difusión (broadcast domain).
- **Funcionamiento**:
- **Nivel 2 (Enlace)**: Se utiliza la dirección MAC de difusión `FF:FF:FF:FF:FF:FF`. Los conmutadores (switches) reenvían estas tramas por todos sus puertos activos, excepto por el que se recibió.
- **Nivel 3 (Red)**: En IPv4, se utiliza la dirección IP de difusión de la red (ej. `192.168.1.255` para una red `/24`) o la dirección `255.255.255.255` (difusión limitada).
- **Uso típico**: Fundamental para protocolos de descubrimiento y configuración automática en redes LAN, como **ARP** (para descubrir la MAC asociada a una IP) y **DHCP** (cuando un cliente busca servidor para obtener IP).
- **Limitaciones**: El tráfico de broadcast interrumpe a todas las CPUs de la red (que deben procesar el paquete para ver si les interesa) y puede provocar "tormentas de broadcast" que degradan el rendimiento hasta colapsar la red (especialmente si hay bucles no controlados por STP). **Importante**: Los routers bloquean el tráfico de broadcast por defecto, delimitando el dominio de difusión.

**Multicast (Multidifusión)**

Es el método de transmisión "uno a varios" (**1:N**). Un emisor envía una sola copia de los datos, y la red (routers y switches) se encarga de replicarla solo para el grupo de receptores que han solicitado explícitamente recibirla.
- **Funcionamiento**: Permite enviar información a un "grupo de interesados" sin saturar a los nodos que no participan. Es mucho más eficiente que el unicast para envíos masivos y menos intrusivo que el broadcast.
- **Direccionamiento**:
- **IPv4**: Utiliza direcciones de **Clase D** (Rango `224.0.0.0` a `239.255.255.255`).
- **IPv6**: Utiliza direcciones que comienzan por `FF00::/8`.
- **Protocolos clave**:
- **IGMP** (Internet Group Management Protocol): Usado por los hosts para informar a su router local de que quieren unirse a un grupo multicast.
- **PIM** (Protocol Independent Multicast): Usado entre routers para encaminar el tráfico multicast.
- **Uso típico**: Streaming de vídeo, IPTV, videoconferencias corporativas, actualizaciones de sistemas masivas y radio por Internet.

**Cuadro comparativo de tipos de transmisión**

- Característica: **Relación**; Unicast: 1 a 1; Broadcast: 1 a Todos; Multicast: 1 a Grupo (N); Anycast: 1 a 1 (el más cercano)
- Característica: **Eficiencia ancho banda**; Unicast: Baja (en envíos masivos); Broadcast: Muy Baja (satura la red); Multicast: Alta (envío único); Anycast: Alta (ruta óptima)
- Característica: **Destino IPv4**; Unicast: IP específica (Clase A, B, C); Broadcast: 255.255.255.255 o dir. red; Multicast: Clase D (224.x.x.x); Anycast: No estándar (BGP trick)
- Característica: **Destino IPv6**; Unicast: Unicast Address; Broadcast: **No existe**; Multicast: `FF00::/8`; Anycast: Unicast asignada a varios
- Característica: **Ejemplo real**; Unicast: Navegar web (HTTP); Broadcast: Petición ARP / DHCP; Multicast: TV por IP (IPTV); Anycast: DNS (8.8.8.8)

### Medios de transmisión: cableado estructurado y redes inalámbricas

**A. Elementos y Subsistemas**

Siguiendo los estándares internacionales (como TIA/EIA-568), el cableado se organiza jerárquicamente en subsistemas funcionales:

```text
Estructura Jerárquica del Cableado
│
├── Subsistema de Campus (Backbone de Campus)
│   ├── Interconecta edificios separados.
│   └── Medio típico: Fibra óptica (topología de doble anillo para redundancia).
│
├── Subsistema Vertical (Backbone de Edificio)
│   ├── Interconecta las plantas del edificio (subsistemas horizontales).
│   └── Medio típico: Fibra óptica o pares trenzados de alta velocidad.
│
├── Subsistema Horizontal (de Planta)
│   ├── Distribución desde el armario (Rack) hasta la roseta del usuario.
│   ├── Topología física en estrella.
│   └── Medio típico: Cable par trenzado (UTP/STP/FTP) Categoría 6/6A.
│
└── Área de Trabajo (Puesto de Usuario)
    ├── Elementos finales: Latiguillos (patch cords), rosetas y equipos.
```

**Componentes físicos clave:**
- **Rack (Armario de comunicaciones):** Estructura que centraliza las conexiones. Aloja paneles de parcheo (patch panels) y electrónica de red (switches).
- **Latiguillos (Patch cords):** Cables cortos y flexibles para conectar equipos a la roseta o realizar puentes en el rack.
- **Canaletas:** Conducciones protectoras para el tendido del cableado.

**B. Medios de transmisión en cobre (Par Trenzado)**

Es el medio más extendido en el subsistema horizontal. Consiste en hilos de cobre aislados y entrelazados (trenzados) para anular las interferencias electromagnéticas (EMI) y la diafonía (crosstalk).

**Tipos según el apantallamiento:**
- **UTP (Unshielded Twisted Pair):** Sin apantallamiento. Flexible y económico, pero sensible a interferencias. Es el estándar en entornos de oficina normales.
- **FTP (Foiled Twisted Pair):** Pantalla global de aluminio.
- **STP (Shielded Twisted Pair):** Malla metálica recubriendo cada par o el conjunto. Requiere conexión a tierra. Mayor inmunidad al ruido pero más rígido y caro.

**Clasificación por Categorías (Ancho de banda y Velocidad)**
Es fundamental para el examen conocer las prestaciones de cada categoría según los estándares TIA/EIA e ISO:

- Categoría: **Cat 5e**; Frecuencia (Ancho de Banda): 100 MHz; Velocidad Típica: 1 Gbps (1000Base-T); Distancia Máx.: 100 m; Aplicación Principal: Estándar base (obsoleto en nuevas instalaciones).
- Categoría: **Cat 6**; Frecuencia (Ancho de Banda): **250 MHz**; Velocidad Típica: 1 Gbps / 10 Gbps; Distancia Máx.: 100 m / 55 m; Aplicación Principal: Estándar actual en oficinas.
- Categoría: **Cat 6A**; Frecuencia (Ancho de Banda): 500 MHz; Velocidad Típica: 10 Gbps (10GBASE-T); Distancia Máx.: 100 m; Aplicación Principal: Centros de datos y nuevas oficinas.
- Categoría: **Cat 7**; Frecuencia (Ancho de Banda): 600 MHz; Velocidad Típica: 10 Gbps; Distancia Máx.: 100 m; Aplicación Principal: Entornos de alta interferencia (siempre apantallado).
- Categoría: **Cat 8**; Frecuencia (Ancho de Banda): 2000 MHz; Velocidad Típica: 25/40 Gbps; Distancia Máx.: 30 m; Aplicación Principal: Data Centers (distancias cortas).

(Nota: Cat 6 soporta 10 Gbps solo en distancias cortas, típicamente hasta 37-55 metros).

**Código de colores (T568B):**
El orden de los pares en el conector RJ45 es crítico:
1. Blanco-Naranja, 2. Naranja, 3. Blanco-Verde, 4. Azul, 5. Blanco-Azul, 6. Verde, 7. Blanco-Marrón, 8. Marrón.

**C. Fibra Óptica**

Medio de transmisión basado en la luz, totalmente **inmune a interferencias electromagnéticas (EMI)**, con menor atenuación y capacidad para grandes distancias. Se compone de núcleo (core), revestimiento (cladding) y cubierta. El núcleo tiene un índice de refracción mayor que el revestimiento para confinar la luz.

**Tipos de Fibra:**

- Tipo: **Monomodo (SMF)**; Diámetro Núcleo: ~9 micras; Propagación: Un solo rayo de luz (modo axial).; Distancia/Uso: **Larga distancia** (> 10 Km). Campus, WAN.; Fuente de Luz: Láser
- Tipo: **Multimodo (MMF)**; Diámetro Núcleo: 50 / 62.5 micras; Propagación: Múltiples rayos (modos).; Distancia/Uso: Corta/Media distancia (< 500 m). LAN, Backbone edificio.; Fuente de Luz: LED / Láser (VCSEL)

**Conectores comunes:**
- **ST / SC:** Conectores clásicos (ST de bayoneta, SC cuadrado de inserción).
- **LC:** Conector de factor de forma pequeño (SFF), muy común en alta densidad.
- **MPO/MTP:** Multifibra para alta velocidad (40G/100G).

**A. Estándares IEEE 802.11 (Wi-Fi)**

Es vital distinguir las bandas de frecuencia y velocidades teóricas:

- Estándar: **802.11b**; Año: 1999; Frecuencia: 2.4 GHz; Velocidad Máx. (Teórica): 11 Mbps; Características Clave: Pionero, baja velocidad.
- Estándar: **802.11a**; Año: 1999; Frecuencia: 5 GHz; Velocidad Máx. (Teórica): 54 Mbps; Características Clave: Menos alcance, menos interferencias.
- Estándar: **802.11g**; Año: 2003; Frecuencia: 2.4 GHz; Velocidad Máx. (Teórica): 54 Mbps; Características Clave: Compatible con 802.11b.
- Estándar: **802.11n (Wi-Fi 4)**; Año: 2009; Frecuencia: 2.4 / 5 GHz; Velocidad Máx. (Teórica): 600 Mbps; Características Clave: Introduce **MIMO** (Múltiples antenas).
- Estándar: **802.11ac (Wi-Fi 5)**; Año: 2013; Frecuencia: 5 GHz; Velocidad Máx. (Teórica): ~1.3 - 6.9 Gbps; Características Clave: Solo 5 GHz, MU-MIMO, mayor ancho de canal.
- Estándar: **802.11ax (Wi-Fi 6)**; Año: 2019; Frecuencia: 2.4 / 5 / 6 GHz; Velocidad Máx. (Teórica): 9.6 Gbps; Características Clave: Eficiencia (OFDMA), Wi-Fi 6E usa banda 6 GHz.
- Estándar: **802.11be (Wi-Fi 7)**; Año: 2024; Frecuencia: 2.4 / 5 / 6 GHz; Velocidad Máx. (Teórica): ~23 Gbps; Características Clave: MLO (Multi-Link Operation), 320 MHz ancho canal.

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

### Fundamentos de monitorización

**Métricas de red (latencia, jitter, pérdida de paquetes)**

El rendimiento de una red de comunicaciones y su Calidad de Servicio (QoS - Quality of Service) se evalúan de forma objetiva mediante un conjunto de métricas técnicas fundamentales. Estas métricas determinan la capacidad de la infraestructura para soportar el tráfico y tienen un impacto directo y proporcional sobre la Calidad de Experiencia (QoE - Quality of Experience), que es la percepción subjetiva de satisfacción por parte del usuario final.

Las arquitecturas modernas, que integran servicios convergentes (datos, voz y vídeo), exigen un control riguroso de las siguientes métricas, ya que las aplicaciones en tiempo real son extremadamente sensibles a sus variaciones.

### Métricas de red (latencia, jitter, pérdida de paquetes)

**Latencia (Delay)**

La **latencia** o retardo es el tiempo total que tarda un paquete de datos en viajar desde su nodo de origen hasta su nodo de destino a través de la red. Frecuentemente también se mide como el tiempo de ida y vuelta (RTT - Round Trip Time).
- **Impacto operativo:** Una latencia alta reduce drásticamente la capacidad de respuesta de las aplicaciones. Es un factor crítico para los servicios en tiempo real; por ejemplo, las comunicaciones de Voz sobre IP (VoIP) requieren latencias consistentes por debajo de los 100 milisegundos (ms) para mantener una calidad de llamada aceptable.
- **Entornos críticos:** En sistemas de automatización industrial, robótica o telemedicina, retrasos ínfimos (incluso del 1% del tiempo de un ciclo de transmisión) pueden provocar desajustes graves, errores de movimiento o fallos de seguridad.
- **Diagnóstico:** Tradicionalmente, la conectividad y la latencia (RTT) a nivel de red (Capa 3) se miden utilizando herramientas activas como el comando `ping`, el cual envía paquetes de solicitud de eco (Echo Request) del protocolo ICMP.

**Jitter (Fluctuación del retardo)**

El **jitter** se define como la variabilidad o fluctuación en el tiempo de llegada de los paquetes de un mismo flujo de datos; es decir, la desviación del tiempo de recepción de un paquete respecto a su tiempo esperado. 
- **Comportamiento:** En una red ideal, si un origen envía paquetes cada 10 ms, el destino debería recibirlos exactamente cada 10 ms. Sin embargo, debido a las variaciones en las colas de procesamiento de los enrutadores intermedios, un paquete puede tardar 20 ms y el siguiente 30 ms. Esa diferencia es el jitter.
- **Impacto operativo:** Aunque la latencia media global de una red sea baja, un jitter elevado introduce una inestabilidad severa en la entrega de datos. Esto degrada gravemente las comunicaciones en vivo, provocando cortes en el audio (audio dropouts) o artefactos visuales y saltos en la reproducción de vídeo (choppy media playback).
- **Mitigación:** Para compensar el jitter, los dispositivos receptores implementan "búferes de jitter" (jitter buffers) que almacenan temporalmente los paquetes entrantes para reproducirlos a un ritmo constante, a costa de añadir una ligera latencia general a la comunicación.

**Pérdida de Paquetes (Packet Loss)**

La **pérdida de paquetes** es la proporción o porcentaje de paquetes de datos transmitidos que no logran llegar a su destino.
- **Causas principales:** Generalmente es provocada por la congestión en los búferes de los switches o routers (cuando la tasa de tráfico entrante excede la capacidad de procesamiento o salida y los dispositivos se ven obligados a descartar tráfico) o por errores físicos y ruido en los enlaces de transmisión.
- **Impacto operativo:** En aplicaciones multimedia, causa la congelación de imágenes, distorsión severa y pérdida inteligible de voz. Cargas de trabajo de misión crítica o en tiempo real experimentan fallos notables con tasas de pérdida de paquetes superiores al 0.1%.
- **Interacción con protocolos:** En protocolos orientados a conexión y confiables como TCP, la pérdida de un paquete obliga a la retransmisión del mismo. Si el descarte es masivo (por ejemplo, mediante técnicas de control de tráfico o Policing), puede forzar retransmisiones continuas que derivan en una severa reducción del rendimiento global (fenómeno conocido como sincronización global de TCP). Por el contrario, en tráfico de tiempo real basado en UDP, el paquete simplemente se pierde definitivamente.

**Rendimiento (Throughput) y Ancho de Banda (Bandwidth)**

Aunque se usan frecuentemente como sinónimos, técnicamente difieren y su monitorización es vital para prever cuellos de botella:
- **Ancho de banda (Bandwidth):** Es la capacidad máxima teórica de transmisión de un medio físico o enlace, expresada en bits por segundo (bps).
- **Rendimiento (Throughput):** Es la tasa de transferencia de datos **efectiva** y real lograda en un momento dado de la comunicación. El rendimiento siempre es menor que el ancho de banda debido a la sobrecarga (overhead) de los encabezados de los protocolos (Ethernet, IP, TCP) y a las condiciones de latencia y pérdida de la red.

**Fuentes:** [IEEE 802](https://www.ieee802.org/); [IEEE 802.3](https://www.ieee802.org/3/); [ITU: IMT-2020 e IMT-2030](https://www.itu.int/en/mediacentre/backgrounders/Pages/5G-fifth-generation-of-mobile-technologies.aspx); [ITU: marco IMT-2030](https://www.itu.int/hub/2026/12/imt-2030-framework-rapid-progress-towards-6g/); [Bluetooth SIG](https://www.bluetooth.com/specifications/); [3GPP](https://www.3gpp.org/). Cálculos y ejemplos propios.
