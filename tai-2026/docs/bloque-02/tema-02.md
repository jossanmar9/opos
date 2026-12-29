# Tema 2. Periféricos, impresión, almacenamiento y videoconferencia

**Programa:** periféricos, conectividad y administración; elementos de impresión, almacenamiento, visualización y digitalización; videoconferencia (ampliación de 2026).

## 1. Clasificación e interfaces

Un periférico amplía capacidades de entrada, salida, almacenamiento o comunicación. Entrada: teclado, ratón, escáner, cámara y micrófono. Salida: monitor, altavoces e impresora. Mixtos: pantalla táctil, impresora multifunción, interfaz de red y almacenamiento externo. Un periférico puede estar integrado físicamente y seguir cumpliendo función de E/S.

La interfaz física define conexión y señal; el protocolo reglas de intercambio; un controlador (driver) permite al sistema operativo gestionar dispositivo. Plug and Play detecta y configura automáticamente cuando existen controladores compatibles. Hot plug permite conectar o desconectar en funcionamiento si hardware y sistema lo soportan; no debe confundirse con extracción segura de almacenamiento con escrituras pendientes.

| Interfaz | Usos y características |
|---|---|
| USB | Serie, periféricos, datos y alimentación; distintas versiones y conectores |
| Thunderbolt | Alta velocidad, datos, vídeo y alimentación según versión/equipo |
| HDMI / DisplayPort | Transporte digital de vídeo y audio |
| VGA / DVI | VGA analógico; DVI variantes digitales/analógicas |
| SATA / eSATA | Almacenamiento interno o externo según variante |
| Ethernet | Red cableada y periféricos de red |
| Bluetooth | Comunicación inalámbrica de corto alcance |
| Wi-Fi | Red inalámbrica local |
| NFC | Comunicación de muy corto alcance |
| PS/2, RS-232 | Interfaces heredadas de teclado/ratón y serie |

USB es bus gestionado por host; hubs amplían puertos y comparten capacidad/energía. USB Type-A, Type-B, micro y Type-C describen conector, no tasa. USB-C reversible puede soportar USB 2.0, velocidades superiores, modos alternativos, USB Power Delivery o vídeo, según dispositivo y cable. No todo USB-C transmite vídeo ni carga a máxima potencia. USB 2.0 High-Speed alcanza 480 Mbit/s teóricos; determinadas variantes USB 3.2 operan a 5, 10 o 20 Gbit/s; USB4 tiene distintas capacidades negociadas. El rendimiento real es inferior por sobrecargas y limitaciones.

Bluetooth clásico se utiliza, por ejemplo, en audio; Bluetooth Low Energy prioriza bajo consumo y admite perfiles específicos, incluido LE Audio cuando soportado. Emparejamiento establece relación de confianza; conexión activa no equivale a emparejamiento. Los dispositivos de red necesitan configuración IP, nombre, conectividad y, en muchos casos, autenticación. Un cable USB puede alimentar sin tener las capacidades de datos esperadas.

## 2. Administración y diagnóstico de periféricos

El sistema operativo enumera dispositivos, asigna recursos y carga controladores. Los identificadores de fabricante y producto ayudan a determinar hardware. Los controladores genéricos pueden habilitar funciones básicas; los específicos incluyen capacidades adicionales. Un firmware incompatible puede causar fallos incluso con controlador adecuado.

En Windows se emplean Administrador de dispositivos, configuración de Bluetooth/impresoras, visor de eventos y herramientas de administración. En Linux, lsusb, lspci, lsblk, dmesg o journalctl, según permisos y distribución, permiten identificar hardware y eventos; udev administra eventos y nodos de dispositivos. El hecho de aparecer en lsusb no garantiza que exista controlador funcional ni permisos de aplicación.

Proceso recomendado:

1. Recoger síntomas y alcance: ¿falla en todos los equipos o solo uno? ¿después de una actualización?
2. Comprobar alimentación, cable probado, puerto, indicadores y conectividad.
3. Verificar detección y estado del dispositivo, driver, firmware y permisos.
4. Comprobar configuración de aplicación y dispositivo predeterminado.
5. Probar con periférico conocido o equipo alternativo; evitar cambios simultáneos.
6. Registrar causa, solución y pruebas; escalar si existe avería física o requiere cambio autorizado.

La gestión en organizaciones incluye inventario, versiones soportadas, restricciones a dispositivos extraíbles, despliegue centralizado de drivers, actualizaciones y eliminación segura de datos de equipos retirados. Una cámara o micrófono requiere permisos de privacidad y política corporativa; no deshabilitar controles generales como solución a una incidencia puntual.

## 3. Sistemas de impresión

Impresora de impacto, como matricial, golpea cinta contra papel y permite formularios multicopia, con ruido y menor calidad gráfica. Inyección de tinta proyecta gotas, adecuada para color y fotografía, puede secarse si no se usa. Láser crea una imagen electrostática en tambor, deposita tóner y lo fija por calor y presión en fusor; suele ser eficiente para volumen documental. Térmica directa oscurece papel termosensible; transferencia térmica usa cinta y resulta útil para etiquetas. Impresión 3D es fabricación aditiva, con técnicas como extrusión de material o resina, distinta de impresión documental.

| Tecnología | Consumible | Aplicación típica |
|---|---|---|
| Matricial | Cinta | Formularios multicopia |
| Inyección | Tinta | Imagen y oficina de volumen moderado |
| Láser/LED | Tóner | Texto y volumen de oficina |
| Térmica directa | Papel especial | Tickets y etiquetas de duración limitada |
| Transferencia térmica | Ribbon y soporte | Etiquetas duraderas |

DPI representa puntos por pulgada; PPM páginas por minuto; IPM imágenes por minuto; tiempo de primera página, ciclo de trabajo y rendimiento del consumible también importan. Dúplex imprime ambas caras; ADF alimenta originales automáticamente y puede escanear ambas caras según modelo. Bandejas, gramajes y formatos condicionan papel. Resolución de impresión no equivale a resolución de escaneo o pantalla. El consumo real de tóner depende de cobertura y documento.

### Flujo y protocolos de impresión

Una aplicación genera trabajo; controlador o sistema de impresión crea formato; spooler lo pone en cola; dispositivo recibe, interpreta y ejecuta. Spooling permite liberar aplicación y gestionar prioridades, pausa y cancelación. PCL y PostScript son lenguajes de descripción/impresión; PDF puede ser formato admitido, según dispositivo. Los controladores host-based pueden convertir más trabajo en el equipo.

La impresión puede ser local por USB, compartida desde servidor o directa por red. IPP permite gestionar trabajos mediante protocolos web y es base de impresión moderna; IPPS protege mediante TLS. LPR/LPD es protocolo tradicional; impresión directa por puerto 9100 es frecuente, pero no implica cifrado/autenticación. CUPS es sistema de impresión en Unix/Linux y otros entornos. Windows ofrece cola de impresión y administración de impresoras y servidores.

Si el trabajo se queda en cola, verificar estado, conexión, cola y spooler, error del dispositivo, papel, consumibles, puerto/IPP, permisos y controlador. Si llega una página ilegible, revisar lenguaje/driver y formato. Manchas repetitivas pueden indicar tambor o rodillos; tóner no fijado puede indicar problema de fusor o configuración de soporte. No tocar fusor caliente ni manipular componentes sin procedimiento de fabricante.

Impresión segura por PIN o liberación autenticada reduce exposición de documentos. Una multifunción puede almacenar trabajos y escaneos: limitar administración, actualizar firmware, borrar datos al retirar equipos, deshabilitar protocolos innecesarios, segmentar red y proteger destinos de escaneo. No compartir credenciales SMTP con todos los operadores.

## 4. Almacenamiento y medios extraíbles

Los medios magnéticos incluyen HDD y cinta. HDD usa sectores en superficies; sectores lógicos y físicos pueden ser de tamaños distintos, como 512e y 4Kn. Latencia incluye búsqueda mecánica y rotacional. SSD usa memoria NAND y controlador, menor latencia y sin partes móviles; desgaste se gestiona mediante nivelación, bloques de reserva y corrección de errores. TRIM informa qué bloques ya no se necesitan y permite optimización del SSD; no equivale a destrucción segura.

| Medio | Ventajas | Limitaciones |
|---|---|---|
| HDD | Capacidad económica | Impactos, latencia mecánica |
| SSD | Rendimiento, baja latencia | Desgaste, coste y recuperación compleja |
| USB flash / SD | Portabilidad | Pérdida, falsificaciones, fiabilidad variable |
| Óptico CD/DVD/BD | Medio removible, distribución | Capacidad/velocidad limitadas |
| Cinta | Alta capacidad y archivo offline | Acceso secuencial |
| NAS | Ficheros en red | Dependencia de red y servicio |
| SAN | Almacenamiento en bloque por red | Complejidad y coste |

El acceso secuencial recorre datos en orden; el directo permite acceder a posición sin leer todo lo anterior. En almacenamiento se miden capacidad, IOPS (operaciones por segundo), latencia y MB/s; una carga aleatoria pequeña no se compara directamente con transferencia secuencial grande. Con 1000 IOPS de 4 KiB, rendimiento teórico 4.096.000 B/s, unos 3,91 MiB/s. La velocidad queda limitada por el componente más lento (dispositivo, bus, controlador, sistema de archivos o red).

Un disco puede tener particiones y sistemas de archivos. MBR usa tabla tradicional; GPT admite mayor flexibilidad y espacio. FAT32 permite amplia compatibilidad pero un archivo máximo de 4 GiB menos un byte. exFAT permite archivos grandes y uso interoperable; NTFS tiene permisos, journaling y otras funciones Windows; ext4 es habitual en Linux. La compatibilidad depende de SO, dispositivo y soporte. Formatear no equivale necesariamente a borrado seguro; técnicas de eliminación deben adecuarse a medio y política. Un sistema de archivos puede montarse en una letra de unidad o directorio.

SMART proporciona indicadores de salud, no garantiza predicción de toda avería. En un pendrive no reconocido, comprobar puerto y detección, gestor de discos/lsblk, partición, sistema de archivos y permisos. Si contiene datos críticos no inicializar ni formatear para comprobar si funciona; preservar medio y seguir procedimiento de recuperación. Un respaldo se verifica restaurándolo. RAID mejora disponibilidad frente a ciertos fallos; no protege por sí solo contra borrado, corrupción, incendio o ransomware.

## 5. Visualización

Un monitor presenta información mediante píxeles. LCD regula luz de retroiluminación; tecnologías IPS/TN/VA difieren en ángulos, contraste y respuesta; OLED emite luz por píxel y ofrece contraste elevado, con riesgos diferenciales de retención/desgaste. No elegir solo por tipo de panel; importan resolución, brillo, contraste, color, frecuencia, latencia, ergonomía y accesibilidad.

| Magnitud | Interpretación |
|---|---|
| Resolución | Número de píxeles (1920×1080, 2560×1440, 3840×2160) |
| Diagonal | Tamaño físico en pulgadas |
| PPI | Densidad de píxeles por pulgada |
| Hz | Refrescos por segundo |
| ms de respuesta | Tiempo de transición de píxel, no igual a latencia total |
| cd/m² | Luminancia o brillo |
| Gama de color | Espacio reproducible; calibración controla precisión |

Un monitor 24 pulgadas de 1920×1080 tiene aproximadamente 92 PPI: raíz cuadrada de 1920²+1080² dividida por 24. A 60 Hz cada refresco dura unos 16,7 ms. Pantalla de 120 Hz requiere refrescos más frecuentes, pero aplicación y GPU deben suministrar cuadros. Resolución nativa ofrece representación directa; escalado de interfaz aumenta legibilidad sin necesariamente bajar resolución.

HDMI y DisplayPort negocian capacidades entre fuente, cable y pantalla; EDID comunica modos admitidos. Un adaptador puede ser pasivo o activo y tener límites de resolución/refresco. USB-C puede transportar vídeo mediante modo alternativo u otras soluciones si ambos extremos lo permiten. En ausencia de señal comprobar entrada seleccionada, cable, alimentación, fuente, resolución soportada y política de multi-monitor; no asumir que el conector físicamente compatible garantiza todas las funciones.

## 6. Digitalización

Escáneres planos, de alimentación y de códigos capturan información física. CCD o CIS son tecnologías de captura; resolución óptica se distingue de interpolada. DPI/PPI de escaneo describe muestras espaciales; profundidad de color bits por píxel; formato de salida depende de finalidad. Escanear a resolución excesiva aumenta volumen sin aportar detalle si supera óptica/original.

Una hoja A4 a 300 ppp tiene aproximadamente 2480×3508 píxeles; en escala de grises de 8 bits ocupa unos 8,30 MiB sin compresión. OCR reconoce texto en imagen y permite búsqueda y edición, pero puede introducir errores. ICR se asocia a reconocimiento más avanzado de escritura; OMR detecta marcas. Código de barras lineal representa datos por barras; QR es código bidimensional con corrección de errores. Un lector no verifica legitimidad del contenido: cuidado con enlaces de QR no confiables.

PDF/A es familia para preservación documental a largo plazo; un PDF/A puede contener imagen sin texto reconocible y no asegura accesibilidad por sí mismo. TIFF y PNG pueden conservar imagen sin pérdida; JPEG aplica compresión habitualmente con pérdida. Deben respetarse metadatos, calidad, firma y condiciones de copia auténtica si digitalización administrativa. Envío de escaneos con datos personales a servicios no autorizados es inadecuado.

## 7. Elementos de videoconferencia

Una videoconferencia combina captura, codificación, transporte, decodificación, reproducción y control. Los elementos son cámara, micrófono, altavoces/auriculares, pantalla, equipo cliente o terminal de sala y red. Los sistemas de sala pueden incluir cámara PTZ (giro, inclinación, zoom), micrófonos de matriz, control táctil y hardware de cancelación de eco. UVC es clase USB frecuente para vídeo; UAC para audio. Una cámara puede requerir controlador específico para funciones avanzadas.

| Elemento | Aspecto de calidad |
|---|---|
| Cámara | Resolución, FPS, enfoque, campo visual, luz |
| Micrófono | Patrón polar, ganancia, relación señal/ruido |
| Altavoz/auricular | Volumen, inteligibilidad y realimentación |
| Códec | Compresión, latencia, compatibilidad |
| Red | Caudal, latencia, jitter, pérdida de paquetes |
| Aplicación | Identidad, permisos, moderación, accesibilidad |

Vídeo H.264, H.265/HEVC, VP8/VP9 y AV1 son familias de códecs; audio Opus, AAC y otros según sistema. Resolución y cuadros por segundo afectan tasa; vídeo 1080p no exige tasa fija universal: compresión, movimiento, códec y configuraciones influyen. Ancho insuficiente puede provocar reducción adaptativa de calidad o cortes. Jitter es variación de retardo; un buffer puede suavizar a costa de latencia. Pérdida de paquetes afecta audio/vídeo en tiempo real. QoS prioriza tráfico según política pero no crea ancho de banda.

SIP sirve para señalización de sesiones; RTP transporta flujos multimedia, RTCP ofrece información de control; SRTP protege medios. WebRTC es conjunto de tecnologías para comunicaciones en tiempo real en aplicaciones y navegadores; ICE facilita establecimiento con candidatos, STUN ayuda a descubrir conectividad y TURN retransmite cuando no hay camino directo. La arquitectura puede usar MCU (mezcla medios) o SFU (reenvía flujos selectivamente). Un servicio concreto puede utilizar mecanismos propios. El cifrado en tránsito no implica necesariamente extremo a extremo si intermediarios acceden a medios.

### Diagnóstico de problemas de audio/vídeo

Si nadie oye al usuario, verificar silencio físico y en aplicación, micrófono seleccionado, permisos del navegador/SO, entrada detectada y señal. Si eco, usar auriculares, reducir realimentación, verificar cancelación de eco y evitar varios equipos con altavoces activos en misma sala. Si vídeo negro, comprobar obturador, permisos, otro programa usando cámara, conexión/driver, iluminación y fuente. Si imagen entrecortada, revisar estadísticas de red, Wi-Fi frente a cable, carga de CPU/GPU, resolución y otras aplicaciones. Contrastar si fallo afecta a todos o una ubicación.

La organización debe configurar reuniones con autenticación, permisos, sala de espera cuando proceda, control de pantalla compartida, grabación autorizada y tratamiento de datos. Subtítulos, transcripción, navegación por teclado y contraste favorecen accesibilidad; transcripciones pueden contener errores y datos sensibles.

## 8. Ampliación: conexión, flujos de E/S y soporte de equipamiento

### Controladores, buses y clases de dispositivos

Los periféricos modernos suelen describir sus capacidades durante enumeración. En USB, el host asigna dirección y lee descriptores de dispositivo, configuración, interfaz y endpoints. Un dispositivo compuesto puede ofrecer varias funciones, como cámara con micrófono. Los cuatro tipos de transferencia USB son control, bulk, interrupt e isochronous. Control permite configuración; bulk transporta grandes volúmenes con comprobación y reintentos, sin garantizar latencia; interrupt permite consultas periódicas de eventos pequeños, como teclado; isochronous reserva oportunidades temporales para tráfico como audio/vídeo, con compromiso diferente ante errores. Aquí “interrupt” es una clase de transferencia USB, no equivale a que el dispositivo desencadene directamente una interrupción de CPU.

HID es una clase de dispositivos de interfaz humana; UVC y UAC son clases de vídeo y audio; almacenamiento masivo puede usar USB Mass Storage o UASP según soporte. Un hub pasivo alimentado desde bus comparte presupuesto de energía; uno con fuente propia puede disponer de más potencia, pero sigue sujeto a las especificaciones de cada puerto. USB Power Delivery negocia perfiles de alimentación; no toda fuente, cable y equipo permite iguales niveles. Un dock combina conexiones y puede depender del ancho de banda del enlace ascendente; un monitor de alta resolución y una unidad rápida simultáneamente pueden competir por recursos. Para diagnosticar se prueba un dispositivo directamente en puerto conocido y se separa problema de alimentación de problema de enumeración.

### Impresión: tratamiento de trabajos y diagnóstico por capas

En una red de oficina, instalar una cola en cada puesto no es lo mismo que compartir una cola central. Con gestión central, el servidor conserva configuración, permisos y colas; la aplicación cliente envía trabajos con parámetros. Un controlador transforma el documento según el modelo de impresión. Una impresora capaz de interpretar PostScript recibe una descripción de página; otras requieren datos rasterizados. PCL, PostScript, PDF directo y formatos rasterizados pueden coexistir. IPP permite consultar atributos, capacidades y estado de trabajos. IPPS utiliza TLS; el servidor y dispositivos requieren certificados y políticas apropiadas para evitar confiar en endpoints incorrectos.

En Windows se puede consultar el estado de impresoras y trabajos desde Configuración o las herramientas de administración, y mediante Get-Printer y Get-PrintJob de PowerShell cuando disponibles. En CUPS, lpstat muestra estado de colas, lp envía trabajos, cancel cancela trabajos cuando el usuario tiene permisos. Una cola detenida puede ser consecuencia y no causa de error de dispositivo. Reiniciar un servicio sin identificar dependencia puede perder trabajos; en un servidor compartido se considera el impacto y se coordina el cambio.

Hay problemas físicos distintos de los de comunicación. Si una página de prueba generada desde panel de impresora también falla, el problema probablemente no depende del controlador del puesto. Desplazamiento o imágenes repetidas pueden apuntar a consumible o componentes de transporte/fijación. Si una impresión sale con caracteres extraños solo desde cierta aplicación, comparar otro documento, formato y driver antes de reemplazar hardware. Si imprime desde otro equipo, comprobar permisos de cola y configuración del cliente. Si todos fallan, probar resolución de nombre, conectividad, estado del dispositivo y servicio compartido.

En gestión de costes importa distinguir velocidad nominal, número de páginas recomendado mensual y ciclo máximo; el coste por página incluye consumibles y mantenimiento, no solo el precio de adquisición. Para 15 000 páginas al mes y cartuchos de rendimiento declarado de 5 000 páginas, la estimación simple es tres cartuchos, pero cobertura, limpiezas, calibraciones y mezcla de páginas alteran el resultado. En impresión confidencial se autentica al usuario para liberar trabajo; evitar conservar datos en disco del dispositivo más tiempo del necesario.

### Almacenamiento: mecanismos y cálculos

Los HDD se organizan físicamente con platos, cabezales y pistas; la dirección LBA presenta un espacio de bloques lógico al sistema. La latencia rotacional media es media vuelta: en un disco de 7200 rpm, una vuelta dura 60/7200 = 8,33 ms y la espera rotacional media es 4,17 ms. A esto se añaden tiempo de búsqueda, transferencia, controlador y cola. Por ello una unidad que ofrece buen caudal secuencial puede rendir mal en accesos dispersos de 4 KiB.

Una celda NAND puede almacenar distintos números de bits: SLC (uno), MLC en uso habitual de mercado (dos), TLC (tres), QLC (cuatro). Mayor densidad proporciona capacidad, con compromisos de resistencia y prestaciones. Un controlador traduce direcciones lógicas a páginas físicas (FTL), gestiona desgaste y bloques defectuosos; la programación y borrado tienen granularidades distintas. La amplificación de escritura expresa escrituras físicas respecto a las lógicas. La especificación TBW describe volumen total escrito bajo condiciones del fabricante, no una fecha de fallo garantizada. Una caché pseudo-SLC puede acelerar escrituras iniciales; cuando se agota, transferencia sostenida puede caer. En SSD NVMe, múltiples colas facilitan paralelismo, aunque el rendimiento de cargas pequeñas depende de latencia y profundidad de cola.

Ejemplo: se copian 40 GiB a través de un dispositivo que mantiene 80 MiB/s. 40 × 1024 / 80 = 512 s, 8 min 32 s aproximadamente. Si la unidad tiene velocidad inicial de 400 MiB/s pero tras 8 GiB cae a 80 MiB/s, tiempo calculado por tramos = 8192/400 + 32768/80 = 430,08 s. El caudal medio se calcula dividiendo total por tiempo total, no promediando directamente las dos velocidades.

En almacenamiento de red, un NAS presenta ficheros mediante protocolos como SMB o NFS; un SAN presenta bloques a clientes autorizados, por ejemplo mediante Fibre Channel o iSCSI. Un sistema de ficheros sobre bloques compartidos requiere coordinación para acceso concurrente; no montar simultáneamente un sistema de ficheros ordinario de solo un host en varios servidores esperando coherencia. Una instantánea conserva una vista lógica de un estado, frecuentemente mediante copy-on-write; puede depender de la misma unidad, no sustituye respaldo independiente. El bloque IV desarrollará RAID, copias y administración de almacenamiento.

### Escaneo, monitores y vídeo: calidad medida y percibida

Una pantalla de color puede recibir señales RGB o YCbCr. En vídeo, submuestreo de crominancia reduce resolución de color frente a luminancia, habitual en compresión; 4:4:4 conserva la resolución completa de los tres componentes, mientras 4:2:0 reduce las muestras de crominancia. Para texto fino y escritorio, diferencias pueden ser perceptibles. HDR implica rango dinámico, requisitos de señal, pantalla y contenido; no significa únicamente más píxeles. La profundidad de 8 bits por canal permite 256 niveles por componente; 10 bits, 1024. El perfil de color y funciones de transferencia ayudan a representar tonos correctamente. Si una pantalla se ve borrosa, comprobar resolución nativa, escalado, nitidez, señal y configuración antes de asumir fallo del panel.

En digitalización, resolución debe ajustarse al fin. Escanear un A4 a 600 ppp genera aproximadamente cuatro veces los píxeles que a 300 ppp, porque aumenta por dos cada dimensión. Si un documento de 20 páginas escaneado a 300 ppp en color ocupa aproximadamente 25 MiB sin compresión por página, se necesitan 500 MiB antes de comprimir. Una resolución mayor no recupera detalles perdidos del original. Se recomienda controlar inclinación, recorte, legibilidad de sellos y bordes, páginas omitidas, anverso y reverso y correspondencia con índice. OCR requiere especial atención a números de identificación y códigos: confundir O con 0 puede invalidar búsquedas. Digitalización de archivo administrativo y escaneo interno no son necesariamente el mismo procedimiento jurídico.

### Diseño de una sala de videoconferencia

Una sala con ocho asistentes necesita cobertura de audio inteligible y vídeo suficiente del interlocutor, no simplemente cámara de máxima resolución. Se evalúa distancia, acústica, ruido de climatización, iluminación frontal, ángulo de visión, accesibilidad y posibilidad de conectar portátil invitado. Micrófonos omnidireccionales captan alrededor; cardioides priorizan una dirección; matrices pueden utilizar beamforming para orientar captación. Ganancia demasiado alta amplifica ruido y puede saturar. Cancelación de eco acústico estima y elimina contribución del sonido reproducido a lo captado; supresión de ruido trata otros elementos, y control automático de ganancia ajusta nivel. No son la misma técnica.

Para una llamada multipunto, un cliente con varios flujos recibe y procesa diferentes tasas. Un SFU puede entregar una capa de vídeo distinta según pantalla y capacidad; en MCU se mezclan medios y se reciben composiciones. Si se reservan 3 Mbit/s de subida para vídeo principal, 0,1 para audio y 1,5 para compartir pantalla, suma orientativa 4,6 Mbit/s antes de sobrecarga; se necesita margen, y el consumo de bajada puede diferir. Es importante medir ambas direcciones. Una red con elevado ancho de banda pero jitter o pérdida significativa puede producir problemas de conversación. Los controles de red y NAT deben permitir solo flujos autorizados según documentación de la plataforma, evitando abrir todos los puertos como solución genérica.

Pruebas de aceptación: llamada a usuario remoto, comunicación bidireccional, compartir contenido, alternar fuente, reproducir subtítulos si procede, ajustar volumen y verificar recuperación tras desconexión. Asegurar acceso autenticado, permisos de moderación y grabación, cartelería o aviso cuando corresponda, y cumplir política de tratamiento de datos. Registrar conexiones y procedimiento de uso breve para reducir incidencias recurrentes.

## 9. Periféricos y almacenamiento en detalle: tecnologías, rendimiento y mantenimiento

### Interfaces físicas, conectores y transmisión

Los periféricos pueden intercambiar datos serial o paralelo. En RS-232 se usan niveles de señal y parámetros como velocidad, bits de datos, paridad y bits de parada; hay configuraciones 8N1 y mecanismos de control de flujo. Si emisor y receptor difieren en velocidad o paridad, se reciben caracteres erróneos. PS/2 es interfaz tradicional de teclado/ratón, no debe asumirse conexión en caliente. Puerto paralelo Centronics se usó en impresoras y evoluciones IEEE 1284; su presencia en equipos actuales es limitada. USB sustituyó muchas interfaces mediante bus serie, detección y clases estándar. La forma física no determina protocolo: USB-C puede transportar USB 2.0 o USB 3.x/USB4, modos alternativos y alimentación según capacidades; DisplayPort, Thunderbolt y USB4 pueden usar conector similar. Cable con soporte de carga no garantiza altas tasas de datos ni vídeo. USB usa topología de árbol con host, hubs y dispositivos; un hub no multiplica caudal de enlace ascendente. En diagnóstico, comprobar si el fallo sucede solo al usar todos puertos de dock, si la fuente de alimentación negocia potencia suficiente y si controlador del host admite funciones requeridas. Los dispositivos Plug and Play pueden necesitar permisos, políticas y firmware compatibles.

En HDMI y DisplayPort la señal se negocia según especificaciones de extremos, resolución, profundidad de color, frecuencia y ancho de banda. Adaptadores pasivos dependen de que origen pueda emitir señal compatible; activos convierten protocolo con electrónica y pueden tener alimentación y límites propios. DVI-D digital no es igual que DVI-I que incluye señales analógicas en determinadas configuraciones; VGA es analógico y necesita conversión activa desde determinadas fuentes digitales. EDID informa capacidades de pantalla; si adaptador altera esa información, el sistema puede ofrecer modos erróneos. HDCP protege ciertos contenidos comerciales; problema de reproducción protegida no equivale a falta general de vídeo. Una pantalla con entrada adecuada debe tener cable suficiente y configuración de frecuencia/resolución compatible.

### Tecnologías de almacenamiento y fiabilidad

Los discos magnéticos tienen partes mecánicas; su tiempo de acceso incluye búsqueda y latencia rotacional. La fragmentación de ficheros puede aumentar desplazamientos físicos y empeorar lecturas secuenciales; en SSD la posición física tiene menor impacto mecánico y desfragmentar innecesariamente puede generar escrituras adicionales. Los SSD almacenan páginas NAND y borran bloques de mayor tamaño. Al actualizar una página, controlador puede escribir nueva ubicación, marcar antigua inválida y realizar recolección de basura. Reserva de bloques y nivelación de desgaste equilibran escrituras. TRIM/instrucciones de descarte indican bloques lógicos no utilizados; no garantizan borrado inmediato ni recuperación imposible. Un SSD puede tener caché DRAM para tabla de traducción o mecanismos alternativos, y caché pseudo-SLC para escrituras. Una unidad anunciada con 7000 MB/s secuenciales no asegura esa tasa al copiar muchos archivos pequeños, ni si se conecta por interfaz inferior. IOPS y profundidad de cola deben interpretarse junto a tamaño de operación y latencia; 5000 IOPS de 4 KiB ≈19,53 MiB/s, mientras 5000 IOPS de 128 KiB ≈625 MiB/s teóricos. Latencia media y percentiles revelan retrasos; un promedio de 4 ms puede ocultar operaciones de 200 ms.

Medios ópticos: CD, DVD y Blu-ray tienen capacidades variables según formato, número de capas y grabación. CD-ROM de uso típico ~650/700 MB, DVD monocapa ~4,7 GB decimales y Blu-ray monocapa ~25 GB; los formatos grabables R suelen escribirse una vez y RW/RE permiten regrabación según soporte. No equiparar capacidad de disco de doble capa con doble cara. La cinta magnética ofrece acceso secuencial, gran capacidad y archivo offline; restaurar un archivo aislado puede requerir posicionamiento y montaje. Capacidades nativas y comprimidas de cinta dependen de compresibilidad, no garantía para datos ya comprimidos o cifrados. Tarjetas SD tienen clases de velocidad bajo condiciones definidas; clasificación de escritura sostenida no es igual a IOPS de pequeños archivos. Una memoria flash USB puede usar componentes y controlador de calidad variable; no se recomienda como único soporte de archivos importantes. El medio de almacenamiento y sistema de ficheros son conceptos independientes: un SSD puede particionarse con GPT y formatearse NTFS, ext4 o exFAT según uso. GPT incluye tabla primaria y de respaldo y GUID, MBR tiene tabla histórica con límites relacionados con campos y tamaño de sector. Una partición es región lógica, volumen es unidad de almacenamiento gestionada por sistema, y punto de montaje expone sistema de ficheros. Copiar un archivo no equivale a clonar partición o disco; imagen de disco puede incluir estructuras de arranque y datos no visibles.

### Impresión, digitalización y calidad: casos de oficina pública

El ciclo electrofotográfico de impresora láser comienza con carga del tambor; láser o LED modifica cargas para formar imagen latente, se aplica tóner, se transfiere al papel, se fija mediante fusor y se limpia/descarga tambor. Cada componente produce fallos distintos. Imagen tenue puede relacionarse con tóner bajo, ajustes de ahorro, tambor o alimentación; líneas y manchas pueden asociarse a suciedad y desgaste; manchas que se desprenden sugieren fijación incompatible con temperatura o tipo de papel. Un atasco recurrente en misma bandeja puede deberse a rodillos, guías, humedad o formato mal configurado. No intervenir en fusor caliente ni manipular alta tensión. En inyección de tinta, cabezales térmicos o piezoeléctricos expulsan gotas; boquillas obstruidas causan bandas y pueden requerir limpieza/alineación conforme a manual. La impresión a color utiliza modelo sustractivo CMYK en muchos dispositivos: mezcla tintas, distinta de RGB aditivo de pantalla. Un perfil ICC ayuda a traducir espacios de color; monitor calibrado y papel influyen en correspondencia. Un escáner con 600 dpi ópticos no mejora capturando artificialmente 4800 dpi interpolados; interpolación calcula muestras adicionales a partir de existentes.

Un servicio de digitalización de expedientes debe definir resolución, orientación, profundidad, formato, metadatos y calidad. Para documento de texto, 300 ppp suelen ser punto de partida técnico, pero requisitos de copia auténtica y original determinan configuración. Escaneo dúplex con ADF agiliza lotes, pero revisar dobles alimentaciones, páginas en blanco eliminadas indebidamente y documentos de tamaños distintos. El OCR produce capa de texto y permite búsqueda; una copia jurídicamente auténtica exige procedimiento autorizado, no exactitud del OCR por sí sola. Un PDF de imagen puede tener OCR invisible y seguir con barreras de lectura si orden, encabezados, tablas o alternativas no se han definido. Aplicar revisión de integridad, legibilidad y correspondencia documental; conservar o devolver originales conforme a norma.

### Equipamiento de sala y pruebas multimedia

Las cámaras pueden usar sensor CMOS u otra tecnología; exposición, iluminación, enfoque, resolución y ángulo afectan calidad más que solo megapíxeles. Cámara PTZ facilita encuadre remoto, pero mueve campo visual y puede grabar zona no prevista, por lo que configurar privacidad y controles. FPS describe cuadros capturados cada segundo; frecuencia de pantalla Hz es refresco de panel. En audio, patrón polar y distancia afectan captación; un micrófono de solapa favorece voz cercana, y matriz con beamforming puede cubrir mesa. Cancelación de eco usa señal reproducida como referencia; supresión de ruido trata ruidos ambientales, y ganancia automática compensa niveles, pero puede amplificar ruido. Una videoconferencia exige interacción bidireccional: optimizar audio y latencia es prioritario frente a resolución máxima. RTP/RTCP, SIP y WebRTC tienen funciones diferenciadas; no toda videollamada usa idéntica arquitectura. STUN ayuda a descubrir dirección y conectividad, TURN retransmite, ICE organiza candidatos y comprobaciones. Un entorno con proxy o filtrado restrictivo puede exigir configuración autorizada según servicio; no abrir indiscriminadamente firewall. En pruebas, comprobar llamada interna y externa, compartición de pantalla, cambios de entrada/salida, funciones de accesibilidad y adecuación de permisos. Registrar métricas de pérdida, jitter, latencia y tasa real, sin capturar audio privado innecesariamente.

## 10. Autoevaluación

1. ¿USB-C define automáticamente velocidad y función de vídeo? No, el conector no determina todas las capacidades.
2. ¿Qué diferencia hay entre spooler y controlador? Cola/gestión de trabajos frente a adaptación al dispositivo.
3. ¿Qué medio utiliza acceso típicamente secuencial para archivo? Cinta.
4. ¿Cuánto tarda idealmente transferir 2 GB a 200 Mbit/s? 80 s.
5. ¿Qué diferencia hay entre 60 Hz y 60 FPS? Refresco de pantalla frente a cuadros producidos por fuente.
6. ¿OCR garantiza texto perfecto? No; requiere revisión.
7. ¿Qué función tiene TURN? Retransmitir tráfico cuando conexión directa no es viable.
8. ¿Una videollamada cifrada en tránsito tiene necesariamente cifrado de extremo a extremo? No.
9. ¿Formatear un SSD borra de manera segura todos sus datos? No necesariamente.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b2_2](https://github.com/gabrilov/tai/blob/main/md/b2_2.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Métodos de transferencia y sincronización (UCP-Periférico)

**E/S Programada (Sondeo, Polling o Espera activa)**

En este método, la CPU asume el control absoluto de la operación de entrada/salida. Es el procesador quien, mediante la ejecución de un programa (software), se encarga tanto de la sincronización como de la transferencia de los datos.
- **Funcionamiento**: El procesador lee constantemente el registro de estado del controlador del periférico para comprobar si el dispositivo está listo para transferir. Si no lo está, permanece en un bucle de espera (espera activa) hasta que el bit de estado cambie.
- **Ventajas**: Requiere muy poco hardware adicional. Es sencillo de implementar para tareas simples y permite transferencias a gran velocidad si el periférico es rápido.
- **Desventajas**: Ineficiencia extrema para sistemas multitarea, ya que bloquea la CPU impidiendo que realice otras tareas mientras espera al periférico.

**E/S por Interrupciones**

Este método delega la sincronización en el hardware, liberando a la CPU de la espera activa.
- **Funcionamiento**: Cuando un periférico está listo para transmitir, activa una línea física llamada "Línea de Petición de Interrupción" (IRQ). Al recibir la señal, la CPU suspende temporalmente la ejecución del programa actual, guarda su contexto y salta a ejecutar una rutina específica denominada Rutina de Tratamiento de Interrupciones (RTI). Una vez finalizada la transferencia en la RTI, el procesador retoma el programa donde lo dejó.
- **Tipos de Interrupciones**:
- **Hardware Externas**: Generadas por dispositivos periféricos (teclado, ratón, disco).
- **Hardware Internas**: Producidas por la propia CPU ante eventos anómalos.
- **Software**: Producidas por la ejecución de instrucciones específicas (trap o llamadas al sistema).

**Acceso Directo a Memoria (DMA)**

El DMA (Direct Memory Access) es un método avanzado donde un controlador especializado (DMAc) gestiona la transferencia de datos directamente entre el periférico y la Memoria Principal (RAM) sin intervención constante de la CPU.
- **Funcionamiento**: La CPU solo interviene al principio (para inicializar el controlador con la dirección de memoria y el número de bytes) y al final de la transferencia de un bloque completo de datos.
- **Modos de operación del DMA**:
- **Modo Ráfaga**: El controlador de DMA toma el control del bus del sistema y no lo libera hasta que se completa la transferencia de todo el bloque de datos.
- **Robo de Ciclo**: El DMA solicita el control del bus por un único ciclo de reloj para transferir una palabra y luego lo libera, repitiendo el proceso según sea necesario.
- **Modo Transparente**: El DMA accede al bus de datos únicamente en los ciclos en los que la CPU no lo está utilizando, evitando interferir en el procesamiento.

### Interfaces serie y paralelo clásicas

**Puerto Serie (RS-232 / COM)**

El puerto serie es una interfaz de comunicaciones de datos digitales en la que la información se transmite **bit a bit** de forma secuencial. En los sistemas operativos Windows, estos puertos se identifican lógicamente como **COM1, COM2, etc.**.
- **Características técnicas**:
- **Transmisión**: Asíncrona (no requiere una señal de reloj externa compartida).
- **Conector físico**: Habitualmente un conector **DB-9 macho** en el chasis del PC, aunque antiguamente se utilizaba el DB-25 macho.
- **Uso**: Periféricos que manejan pocos datos, como módems externos antiguos, ratones serie o consolas de administración de routers.
- **El controlador UART (Universal Asynchronous Receiver/Transmitter)**:
    Es el circuito integrado encargado de gestionar la transmisión. Sus funciones principales son manejar las interrupciones, delimitar las tramas, controlar la paridad y realizar la conversión serie-paralelo (y viceversa).

```ascii
Evolución de la UART
│
├── Sin Buffer (Más lentas)
│   ├── 8250
│   └── 16450
│
└── Con Buffer (Mejor rendimiento)
    ├── 16550A (Buffer de 16 bytes)
    └── 16750 (Buffer de 64 bytes)
```

### FireWire (IEEE 1394): versiones 400, 800, s1600 y s3200

**Características fundamentales para el examen**

Para superar las preguntas de este bloque, debes memorizar las capacidades que lo distinguían del USB tradicional:
- **Arquitectura Peer-to-Peer**: A diferencia del USB (maestro-esclavo), FireWire permite la conexión de dispositivos entre sí sin necesidad de un host o procesador central.
- **Conexión en caliente (Hot-plug)**: Permite conectar y desconectar periféricos sin necesidad de reiniciar el equipo.
- **Suministro de energía**: Los dispositivos FireWire pueden consumir o proporcionar hasta 45 vatios de potencia eléctrica.
- **Topología**: Permite la conexión de hasta 63 dispositivos en la misma cadena o bus.
- **Isocronismo**: Garantiza la distribución de datos en sintonía, lo que la convirtió en la interfaz preferida para audio y vídeo digital.

**Clasificación de versiones y velocidades**

La normativa ha evolucionado a través de diferentes estándares, aumentando la tasa de transferencia en cada revisión:

```ascii
FireWire (IEEE 1394)
│
├── 1394a (FireWire 400)
│   └── Velocidad: 400 Mbps
│
└── 1394b (FireWire 800 y sucesores)
    ├── FireWire 800: 800 Mbps
    ├── s1600: 1.6 Gbps
    └── s3200: 3.2 Gbps
```

| Versión | Estándar IEEE | Tasa de Transferencia (Teórica) | Características |
| --- | --- | --- | --- |
| **FireWire 400** | 1394a | 400 Mbps (50 MB/s) | Utiliza cables de hasta 4.5 metros. |
| **FireWire 800** | 1394b | 800 Mbps (100 MB/s) | Introducido en 2002; compatible hacia atrás con 1394a. |
| **s1600** | 1394b | 1.6 Gbps (200 MB/s) | Utiliza el mismo conector de 9 pines que el FW800. |
| **s3200** | 1394b | 3.2 Gbps (400 MB/s) | Máxima evolución del estándar antes de su obsolescencia. |

### Thunderbolt: tecnología óptica y evolución

**Características técnicas fundamentales**

Para un opositor de TAI, es esencial identificar Thunderbolt no solo por su velocidad, sino por sus capacidades de gestión de bus:
- **Multidifusión y protocolos múltiples**: Permite la transmisión simultánea de datos y video (basado en el protocolo **DisplayPort**) a través de un único canal físico.
- **Conexión en serie (Daisy-Chaining)**: Permite conectar varios dispositivos periféricos en serie compartiendo un mismo canal físico de gran ancho de banda.
- **Transferencia bidireccional y Full Duplex**: Los datos viajan en ambos sentidos de forma simultánea sin pérdida de rendimiento.
- **Sustitución en caliente (Hot-swap)**: Permite la conexión y desconexión de dispositivos sin necesidad de reiniciar el equipo.
- **Implementación de Calidad de Servicio (QoS)**: Prioriza el tráfico según la necesidad del periférico conectado.

### Hot-plug y Hot-swap (Conexión en caliente)

**Concepto de Hot-swap**

El **Hot-swap** o "sustitución en caliente" va un paso más allá, refiriéndose a la capacidad de reemplazar componentes que están fallando o que necesitan ser actualizados mientras el sistema continúa procesando datos. Es una característica vital en el mantenimiento de arreglos **RAID**, donde un disco averiado puede ser extraído y sustituido por uno nuevo sin apagar el servidor.
- **Hot-spare**: Un concepto relacionado es el disco de reserva (hot-spare), que son unidades preinstaladas en el sistema que se activan de forma automática e inmediata tras el fallo de un disco en el RAID para iniciar la reconstrucción de los datos.

### Parámetros técnicos: resolución, velocidad y memoria intermedia

**Resolución (ppp/dpi)**

La resolución es el parámetro que indica la calidad y nitidez con la que se imprimen los datos en el papel. 
- **Definición técnica**: Se define como el número de puntos de una imagen que el dispositivo es capaz de captar o representar en un área determinada. 
- **Unidades de medida**: Se expresa habitualmente en **ppp** (puntos por pulgada cuadrada) o su equivalente en inglés, **dpi** (dots per inch). 
- **Formatos de expresión**: Una resolución indicada como "HxV ppp" señala que existen H puntos por cada pulgada en horizontal y V puntos en vertical; si solo aparece una cifra, ambas resoluciones coinciden. 
- **Valores por tecnología**: Mientras que las impresoras matriciales oscilan entre los 150 y 300 ppp, las de inyección de tinta alcanzan habitualmente los 600 dpi, y las láser ofrecen las mayores resoluciones del mercado.

**Memoria intermedia (Buffer)**

El buffer es una memoria interna de la impresora fundamental para la gestión de la comunicación con el ordenador. 
- **Propósito principal**: Sirve para compensar la diferencia de velocidad entre el ordenador (que envía los datos rápidamente) y la impresora (que los procesa y plasma lentamente). 
- **Ventaja operativa**: Una vez que el buffer está lleno, el ordenador queda liberado para realizar otras tareas mientras el periférico termina el trabajo de impresión. 
- **Overflow**: En impresoras de altas prestaciones como las láser, el buffer puede ser de varios MB, pero si la cantidad de información enviada es excesiva, puede producirse un error de desbordamiento o overflow. 
- **Flujo de datos**: En el proceso de impresión, los códigos (como los ASCII) se almacenan primero en el buffer para que el procesador interno de la impresora los interprete y ejecute.

### Impresión 3D: tecnologías FDM, SLA y SLS

**Otras tecnologías de fabricación aditiva**

Para ser exhaustivos, es importante mencionar otras variantes tecnológicas recogidas en el temario técnico,,:
- **DLP (Digital Light Processing)**: Similar a la SLA, pero utiliza un proyector de luz digital en lugar de un láser para curar la resina, lo que suele ser más rápido.
- **SLM (Selective Laser Melting)**: Variante de SLS que utiliza metales en polvo para crear piezas metálicas muy resistentes.
- **EBM (Electron Beam Melting)**: Emplea un haz de electrones en vacío para fundir polvo metálico, técnica usada en la industria aeroespacial.
- **LOM (Laminated Object Manufacturing)**: Construye objetos cortando y uniendo capas de material laminado, como papel o plástico.

### Almacenamiento Óptico: CD, DVD y Blu-Ray

El almacenamiento óptico se basa en la utilización de un haz láser para leer o grabar marcas físicas en la superficie de un disco plástico con una capa reflectante. En el examen de TAI, es fundamental dominar la evolución de estas tecnologías, centrándose en la densidad de los datos y las longitudes de onda de los láseres empleados.

```ascii
Almacenamiento Óptico
│
├── CD (Compact Disc)
│   ├── Láser infrarrojo (780 nm)
│   └── Capacidad: ~700 MB
│
├── DVD (Digital Versatile Disc)
│   ├── Láser rojo (650 nm)
│   └── Capacidad: 4,7 GB - 17 GB
│
└── Blu-Ray Disc
    ├── Láser azul-violeta (405 nm)
    └── Capacidad: 25 GB - 128 GB
```

**Digital Versatile Disc (DVD)**

El DVD es una evolución del CD que aumenta la densidad de datos reduciendo el tamaño de los pits y la distancia entre pistas. Requiere un láser de menor longitud de onda y mayor precisión.
- **Velocidad de transferencia (1x)**: Equivale a **1350 KBps** (aproximadamente 9 veces la velocidad de un CD 1x).
- **Configuraciones de capas y caras**:

| Formato | Caras | Capas | Capacidad Total |
| --- | --- | --- | --- |
| **DVD-5** | 1 | 1 | 4,7 GB |
| **DVD-9** | 1 | 2 | 8,5 GB |
| **DVD-10** | 2 | 1+1 | 9,4 GB |
| **DVD-14** | 2 | 1+2 | 13,24 GB |
| **DVD-18** | 2 | 2+2 | 17 GB |

**Blu-Ray Disc y el Láser Azul**

El Blu-Ray es el sucesor del DVD y utiliza un haz de **láser azul-violeta**. Su menor longitud de onda (405 nm) permite un enfoque mucho más preciso, logrando una densidad de almacenamiento masiva en el mismo tamaño físico de 12 cm.
- **Capacidad por capa**: Almacena **25 GB** por cada capa.
- **Variantes**:
- **Capa simple**: 25 GB.
- **Doble capa**: 50 GB.
- **Triple capa (XL)**: 100 GB.
- **Cuádruple capa**: 128 GB.
- **Resistencia**: Incorpora capas protectoras más robustas contra ralladuras para evitar errores de lectura por la alta densidad de los datos.

### La tarjeta gráfica (GPU)

La tarjeta de vídeo o tarjeta gráfica es el componente hardware, compuesto por un conjunto de circuitos electrónicos, encargado de procesar los datos de salida provenientes de la CPU y convertirlos en información visual representable en un monitor. Actualmente, estas tarjetas se consideran sistemas computacionales en sí mismos, ya que disponen de su propia unidad de procesamiento, memoria y sistemas de refrigeración.

```ascii
Componentes de la Tarjeta Gráfica
│
├── GPU (Unidad de Procesamiento Gráfico)
│   └── Aceleración y coprocesamiento de datos.
│
├── Memoria de Vídeo (VRAM)
│   └── Almacenamiento de la imagen a mostrar.
│
├── Convertidores de Señal
│   ├── RAMDAC (Digital a Analógico).
│   └── LUTDAC (Tablas de color).
│
└── Interfaces de Salida
    └── VGA, DVI, HDMI, DisplayPort.
```

**El RAMDAC y la conversión de señal**

El **RAMDAC** (Random Access Memory Digital To Analog Converter) es el componente crítico encargado de transformar las señales digitales con las que trabaja el ordenador en señales analógicas que puedan ser interpretadas por monitores antiguos o de tecnología analógica.
- **Funcionamiento**: Los niveles de tensión generados por los convertidores (uno para cada color básico RGB) se determinan comparando la señal digital con una tabla de voltajes. 
- **Rendimiento**: Se recomienda un RAMDAC con una frecuencia superior a 135 MHz para garantizar una buena calidad de imagen.
- **Fórmula técnica**: El ancho de banda necesario para el RAMDAC se puede estimar mediante:
    Ancho\ de\ Banda\ (MHz) = Píxeles\ (X) × Píxeles\ (Y) × Frecuencia\ de\ refresco × 1.5.
- **LUTDAC**: Complementa al RAMDAC seleccionando el color de una tabla de colores (Look Up Table) y convirtiéndolo a información analógica mediante un transformador.

**Interfaces y buses de conexión**

La evolución de los puertos para tarjetas gráficas busca aumentar el ancho de banda para satisfacer las demandas multimedia.
- **AGP (Accelerated Graphics Port)**: Es un puerto de 32 bits diseñado **exclusivamente** para tarjetas gráficas. Se conecta directamente al chipset de la placa base, dándole prioridad frente a otros dispositivos. Alcanza hasta 2 GB/s en su modo 8X.
- **PCI Express (PCIe)**: Es el estándar actual. Utiliza un sistema de interconexión serie punto a punto. El modo **PCIe x16** es el utilizado por las tarjetas gráficas, ofreciendo anchos de banda de hasta 8000 MB/s (bidireccional en versión 1.0) y superiores en versiones 2.0, 3.0 y 4.0.

### Escáner y digitalización

**Fundamentos técnicos y funcionamiento**

El proceso de digitalización sigue una cadena de transformación desde la captura física hasta la entrega de datos al bus del sistema:

1.  **Iluminación**: Una fuente luminosa (tradicionalmente un tubo de xenón) ilumina progresivamente el original situado sobre el cristal.

2.  **Proyección**: La imagen reflejada se conduce a través de espejos y lentes de precisión hacia el sensor.

3.  **Captación (CCD)**: El dispositivo CCD (Charge-Coupled Device) contiene sensores que cuantifican la intensidad y calidad de la luz reflejada.

4.  **Conversión (DAC)**: Un conversor analógico-digital transforma los valores de intensidad eléctrica en bits.

5.  **Fusión de color**: El software del sistema realiza la fusión de los canales primarios (Rojo, Verde y Azul - RGB) para formar cada píxel de la imagen final.

**Clasificación de tipos de escáner**

Para el examen de TAI, es vital distinguir las aplicaciones específicas de cada tipo, especialmente los de tambor y cama plana:

| Tipo de Escáner | Resolución / Calidad | Uso Principal / Características |
| --- | --- | --- |
| **Cama plana (Mesa)** | Doméstico / Profesional | El más común. Capta textos, imágenes y objetos 3D. |
| **De tambor (Rotativo)** | Muy alta (~4000 PPP) | Ámbito profesional/diseño gráfico. Escaneo por modelos CYMK/RGB punto por punto. |
| **De mano** | Baja (~400 PPP) | Económicos. Requieren arrastre manual a velocidad uniforme. |
| **De transparencias** | Especializada | Captación de películas, diapositivas y negativos. |
| **Digitalizadores de vídeo** | Conversión electrónica | Crean imágenes electrónicas a partir de fuentes de vídeo analógicas. |

**Fuentes:** [USB-IF, especificaciones y documentación](https://www.usb.org/documents); [CUPS](https://openprinting.github.io/cups/); [Microsoft, impresión y dispositivos](https://learn.microsoft.com/en-us/windows-hardware/drivers/print/); [IETF, RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550); [W3C, WebRTC](https://www.w3.org/TR/webrtc/); [IETF, ICE RFC 8445](https://www.rfc-editor.org/rfc/rfc8445).
