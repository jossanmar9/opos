# Tema 1. Informática básica y arquitectura de ordenadores

**Programa:** informática básica; representación y comunicación de la información; elementos, características y funciones de un sistema de información; arquitectura de ordenadores y componentes internos de los equipos microinformáticos.

## 1. Informática y sistemas de información

La informática estudia el tratamiento automatizado de la información mediante sistemas de computación. Un dato es una representación de un hecho (un código postal, una fecha, una medida); la información resulta al interpretar datos en contexto. El conocimiento permite extraer conclusiones y actuar. Un sistema de información no se reduce a un ordenador: combina personas, procedimientos, datos, software, hardware, comunicaciones y controles para alcanzar un objetivo.

El hardware es el conjunto de componentes físicos; el software comprende instrucciones y recursos lógicos; el firmware es software de bajo nivel asociado al funcionamiento de un dispositivo, normalmente almacenado en memoria no volátil. El sistema informático ejecuta entradas, procesamiento, almacenamiento y salidas. En una aplicación de gestión de incidencias, un formulario captura información, el servidor valida y guarda, la base de datos conserva estado y la interfaz permite consultar y resolver.

| Elemento | Función y ejemplo |
|---|---|
| Entrada | Captura: teclado, lector, sensor |
| Procesamiento | Transformación mediante CPU y otros procesadores |
| Almacenamiento | Conservación temporal o persistente |
| Salida | Presentación: pantalla, impresora |
| Comunicaciones | Intercambio con otros sistemas |
| Personas y procedimientos | Uso, operación, reglas y responsabilidades |

Los sistemas pueden ser transaccionales (registran operaciones), de apoyo a decisiones (analizan información), de gestión documental o colaborativos, entre otros. Deben evaluarse rendimiento, fiabilidad, disponibilidad, mantenibilidad, escalabilidad, seguridad, interoperabilidad y accesibilidad. Alta disponibilidad reduce interrupciones, mientras que tolerancia a fallos busca seguir funcionando frente a averías concretas. Escalabilidad vertical amplía recursos de un equipo; horizontal incorpora otros nodos.

## 2. Unidades y sistemas de numeración

El bit representa dos estados y el byte equivale a ocho bits. Una palabra de máquina depende de arquitectura. Con n bits pueden representarse 2^n combinaciones. No confundir b (bit) con B (byte). Los prefijos decimales se basan en potencias de diez y los binarios IEC en potencias de dos.

| Decimal | Binario | Valor binario |
|---|---|---:|
| 1 kB = 1.000 B | 1 KiB | 1.024 B |
| 1 MB = 1.000.000 B | 1 MiB | 1.048.576 B |
| 1 GB = 10^9 B | 1 GiB | 1.073.741.824 B |
| 1 TB = 10^12 B | 1 TiB | 1.099.511.627.776 B |

Un SSD anunciado como 1 TB contiene aproximadamente 931,32 GiB antes de espacios reservados y estructuras de sistema de archivos. Una conexión de 100 Mbit/s transporta teóricamente 12,5 MB/s, sin contar sobrecarga, congestión ni otros límites. Para descargar 500 MB a 100 Mbit/s idealmente se necesitan 40 segundos: 500 × 8 / 100.

### Conversión de bases

La representación posicional usa una base b; cada dígito multiplica una potencia de b según posición. Binario tiene símbolos 0,1; octal 0-7; hexadecimal 0-9 y A-F. Decimal 173 = binario 10101101 porque 128+32+8+4+1=173. Agrupar de derecha a izquierda en bloques de cuatro bits permite obtener hexadecimal: 1010 1101 = AD. Agrupar de tres bits da octal: 010 101 101 = 255.

Para pasar un entero decimal a binario se divide sucesivamente entre dos y se leen restos desde el último al primero. Para fracciones se multiplica parte fraccionaria por base y se toma sucesivamente parte entera: 0,625 decimal produce 0,101 binario (0,5 + 0,125). No todas las fracciones decimales son exactas en binario; 0,1 es periódica.

### Enteros con y sin signo

En binario sin signo, n bits cubren de 0 a 2^n−1. En complemento a dos, de −2^(n−1) a 2^(n−1)−1. Para representar −5 en ocho bits, 5 = 00000101; se invierten bits (11111010) y se suma uno (11111011). En ocho bits, −128 a 127. Suma de 127+1 no cabe como entero con signo de ocho bits; puede detectarse desbordamiento o producirse otro comportamiento según arquitectura y lenguaje. El acarreo y el desbordamiento con signo no son el mismo indicador.

Otras representaciones históricas son signo y magnitud y complemento a uno, con dos representaciones de cero. BCD codifica cada dígito decimal en cuatro bits; 59 se representa como 0101 1001, diferente de 00111011 (59 binario).

### Reales y lógica digital

IEEE 754 define formatos de coma flotante. En precisión simple (binary32) hay 1 bit de signo, 8 de exponente con sesgo 127 y 23 de fracción; en doble (binary64), 1, 11 y 52 respectivamente, con sesgo 1023. Existen ceros, subnormales, infinitos y NaN. No asumir exactitud decimal: cálculos monetarios suelen requerir aritmética decimal o enteros en unidad mínima.

Las operaciones booleanas elementales son AND (ambos), OR (alguno), NOT (inversión), XOR (distintos), NAND y NOR. AND con una máscara permite conservar bits; OR permite activarlos; XOR permite alternarlos. Los desplazamientos de bits permiten multiplicar/dividir por potencias de dos con cautela respecto a signo y desbordamiento.

| A | B | AND | OR | XOR |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

## 3. Representación de texto, imagen y sonido

ASCII clásico usa siete bits (128 códigos). Una codificación de ocho bits amplía repertorio, pero no existe un único ASCII extendido. ISO-8859-1 y Windows-1252 no son idénticos. Unicode asigna puntos de código independientes de su codificación. UTF-8 emplea uno a cuatro bytes por valor escalar y es compatible con ASCII en su rango básico; UTF-16 usa una o dos unidades de 16 bits; UTF-32 usa una de 32 bits. BOM puede indicar orden de bytes en UTF-16/32 y es opcional, con matices, en UTF-8. Un carácter visual puede componerse de varios puntos de código (por ejemplo, letra más acento combinante); longitud en bytes, puntos de código y grafemas no coinciden necesariamente.

Una imagen rasterizada contiene píxeles. La resolución se expresa en dimensiones; la profundidad de color determina combinaciones (24 bits RGB: 8 por canal, hasta 16.777.216 colores). Una imagen 1920 × 1080 a 24 bpp sin compresión ocupa 6.220.800 bytes, aproximadamente 5,93 MiB, sin cabeceras ni relleno. Una vectorial se define mediante figuras y parámetros y puede escalarse sin pixelación por la propia representación geométrica. PNG usa compresión sin pérdida; JPEG es habitualmente con pérdida; SVG es vectorial basado en XML.

El sonido digital resulta de muestrear una señal analógica y cuantizar amplitudes. Frecuencia de muestreo (Hz) indica muestras por segundo; profundidad indica bits por muestra. Teorema de muestreo: para señal limitada en banda, frecuencia mayor que dos veces componente de máxima frecuencia permite reconstrucción ideal. Audio PCM estéreo de 44,1 kHz y 16 bits tiene tasa 44.100 × 16 × 2 = 1.411.200 bit/s. Diez segundos ocupan 1.764.000 bytes sin cabecera. MP3/AAC emplean típicamente compresión con pérdida; FLAC sin pérdida. Códec codifica/decodifica; contenedor agrupa pistas y metadatos. Un archivo MP4 puede contener vídeo y audio codificados de distintas maneras.

## 4. Comunicación de la información

Un sistema de comunicación incluye emisor, receptor, mensaje, medio, código y protocolo. El emisor codifica y transmite; el receptor recibe y decodifica. Ruido e interferencias pueden alterar señal. Ancho de banda físico se expresa en Hz y la capacidad o tasa de datos en bit/s. Latencia es tiempo de demora; rendimiento efectivo (throughput) es tasa real. Simplex permite un sentido, semidúplex alterna sentidos, dúplex completo simultáneos. Transmisión serie envía bits sucesivos por canal; paralela varios en canales.

La modulación adapta información a señal portadora; los sistemas digitales pueden transmitir símbolos que representan uno o varios bits. Baudio mide símbolos por segundo, no necesariamente bits por segundo. Los mecanismos de detección de errores incluyen paridad (detecta número impar de bits erróneos en el conjunto), checksum y CRC; códigos correctores como ECC permiten corregir determinados errores. ECC no sustituye copias ni detección de corrupción de extremo a extremo.

El modelo por capas separa responsabilidades, interfaces y protocolos. Una aplicación no necesita conocer detalles físicos de cada enlace; encapsulación añade información de control. Los modelos OSI y TCP/IP se estudian con mayor profundidad en el bloque IV. La información también debe protegerse: cifrado aporta confidencialidad, autenticación acredita identidad, controles de integridad detectan alteraciones, copias favorecen recuperación.

## 5. Arquitectura del ordenador

El modelo de Von Neumann comparte memoria de instrucciones y datos; el modelo Harvard separa memorias o caminos. Muchos equipos actuales combinan memoria principal común con cachés separadas de instrucciones y datos (Harvard modificada). Un sistema de computador incluye procesador, memoria, interfaces de entrada/salida y vías de comunicación. El programa almacenado permite ejecutar distintos algoritmos sin modificar cableado.

La CPU incluye unidad de control, unidad aritmético-lógica (ALU), registros y unidades funcionales. El contador de programa (PC/IP) localiza la siguiente instrucción; el registro de instrucción contiene la instrucción en ejecución en modelos didácticos; SP apunta a la pila; registros generales almacenan operandos. La unidad de control coordina búsqueda, decodificación y ejecución; la ALU efectúa operaciones aritméticas y lógicas. La FPU y unidades SIMD aceleran cálculos específicos.

El ciclo de instrucción busca instrucción en memoria, la decodifica, obtiene operandos, ejecuta y escribe resultado según arquitectura. El pipeline solapa etapas; puede sufrir dependencias de datos, saltos y conflictos estructurales. Predicción de saltos, ejecución fuera de orden y múltiples unidades mejoran rendimiento; no todas las instrucciones duran un ciclo.

| Concepto | Significado |
|---|---|
| ISA | Instrucciones y estado visible al software |
| Microarquitectura | Implementación concreta de la ISA |
| RISC / CISC | Enfoques de conjuntos de instrucciones; no garantizan rendimiento por sí mismos |
| Núcleo | Unidad de ejecución con estado y recursos propios |
| SMT | Varios hilos lógicos que comparten recursos de un núcleo |
| SIMD | Una instrucción opera sobre varios elementos |

x86-64 y ARM son familias de arquitecturas; no son sistemas operativos. 64 bits no significa automáticamente el doble de rendimiento. Frecuencia GHz mide ciclos por segundo; importan instrucciones por ciclo, paralelismo, latencia y tipo de carga. Tiempo de CPU simplificado = instrucciones × ciclos por instrucción / frecuencia. Si se ejecutan 2.000 millones de instrucciones a CPI 1,5 y 3 GHz, resultan 1 segundo ideal de CPU. La GPU dispone de numerosos recursos para paralelismo masivo (gráficos y cómputo); una NPU acelera operaciones de redes neuronales.

## 6. Memoria y buses

La jerarquía busca equilibrar tamaño, velocidad y coste. Registros y cachés son rápidos y pequeños; RAM mayor capacidad y menor velocidad; almacenamiento persistente conserva datos sin alimentación. La SRAM, típica en caché, evita refresco periódico; DRAM, memoria RAM principal, requiere refresco. La ROM clásica es de solo lectura; EEPROM y flash pueden reprogramarse. Memoria volátil pierde contenido al desconectar alimentación.

| Tipo | Característica |
|---|---|
| L1 / L2 / L3 | Caché de niveles; latencia y tamaño dependen del diseño |
| DDR SDRAM | Memoria principal sincronizada, transferencias por ambos flancos |
| ECC | Detección/corrección de ciertos errores; requiere soporte del sistema |
| Flash NAND | Memoria persistente usada en SSD |
| Memoria virtual | Abstracción de direcciones, con apoyo MMU y sistema operativo |

Localidad temporal significa reutilización cercana en tiempo; espacial, acceso cercano en dirección. Acierto de caché evita acceso a nivel inferior; fallo trae datos y puede reemplazar línea. Políticas write-through y write-back difieren en momento de escritura a nivel inferior. La coherencia mantiene consistencia entre cachés según protocolo. Una tasa de aciertos alta no elimina latencia de fallos.

DDR se comercializa en MT/s (millones de transferencias por segundo), no necesariamente MHz. Un canal convencional de 64 bits a 3200 MT/s tiene ancho teórico de 25,6 GB/s; dos canales comparables pueden duplicarlo, sin garantizar rendimiento real. DIMM y SO-DIMM son formatos físicos; generaciones DDR no son intercambiables.

Los buses conceptuales son de datos, direcciones y control. Si hay 32 bits de dirección y direccionamiento por byte, el espacio teórico es 2^32 bytes = 4 GiB; direccionamiento físico real, virtual y límites de plataforma pueden diferir. PCI Express es enlace serie punto a punto por carriles (lanes), con generaciones, negociación y codificación; ancho x1/x4/x8/x16 indica carriles, no tamaño efectivo del conector siempre. DMA permite transferencia entre dispositivo y memoria con intervención limitada de CPU, bajo control de hardware y software.

## 7. Componentes internos y montaje

La placa base conecta CPU, RAM, chipset, conectores y firmware. Socket y chipset deben ser compatibles con procesador, BIOS/UEFI y memoria. TPM almacena y realiza operaciones criptográficas, apoya arranque medido y protección de claves; Secure Boot verifica firmas de componentes autorizados en arranque, no cifra disco. BIOS legado inicia hardware y arranque; UEFI ofrece entorno de firmware moderno, con gestor de arranque y variables. GPT define particionado moderno; MBR tiene límites de diseño e historia. UEFI/GPT suelen usarse juntos, no son sinónimos.

Los discos HDD usan platos magnéticos y partes mecánicas; SSD usan flash y controlador, con baja latencia. SATA es interfaz de almacenamiento; NVMe es protocolo optimizado para memoria no volátil sobre PCIe. M.2 es formato/conector y puede admitir SATA o PCIe según equipo. No comprar un NVMe solo porque existe ranura M.2: verificar compatibilidad, longitud y carriles. RAID y copias se amplían en bloque IV.

La fuente de alimentación transforma energía de red en tensiones de equipos, con potencia y eficiencia. TDP orienta diseño térmico, no equivale necesariamente a consumo eléctrico máximo. Refrigeración por aire o líquido evacua calor; comprobar ventilación, pasta térmica y compatibilidad. La tarjeta gráfica integrada comparte recursos o memoria según plataforma; la dedicada suele disponer de VRAM propia.

En mantenimiento se trabaja con el equipo apagado y desconectado, protección antiestática, documentación de fabricante y sin abrir fuentes de alimentación. Seguir diagnóstico: verificar alimentación y POST, señales acústicas/LED, conexiones y cambios recientes; aislar componentes, comprobar UEFI y memoria, revisar SMART de almacenamiento y temperaturas. No actualizar firmware sin motivo, alimentación estable y procedimiento de recuperación.

## 8. Ampliación: circuitos digitales y representación a nivel de máquina

### Aritmética binaria y codificaciones

La suma binaria sigue reglas equivalentes a las decimales, pero se produce acarreo cuando dos unos coinciden en una columna. Por ejemplo, 1011 + 0110 = 10001: 11 + 6 = 17. Si se trabaja con cuatro bits sin signo, solo se conservan los cuatro bits inferiores y el acarreo permite advertir que el resultado no cabe. Un sumador completo acepta dos bits y un acarreo de entrada y genera dos salidas: suma y acarreo. Varios sumadores conectados forman circuitos de varios bits. La resta puede implementarse con la suma del complemento a dos del sustraendo: en ocho bits, 9 − 5 = 00001001 + 11111011 = 1 00000100; se descarta acarreo exterior para obtener 4. La interpretación de los mismos bits depende del tipo de dato: 11111111 significa 255 sin signo, −1 en complemento a dos o un patrón de ocho indicadores booleanos.

Los bits también se numeran por posición. Si el menos significativo es el 0, la máscara hexadecimal 0x08 (00001000) selecciona el bit 3. Para comprobar si está activo se calcula AND con esa máscara y se comprueba si el resultado es distinto de cero; para activarlo, OR; para desactivarlo, AND con la máscara complementada respecto a la longitud; para alternarlo, XOR. Un registro de control de un dispositivo puede agrupar varias opciones en una sola palabra. No confundir desplazamiento lógico, que introduce ceros, con aritmético a la derecha, que en representaciones habituales con signo replica el bit de signo.

Un ejemplo de punto flotante: 5,75 = 101,11 en binario = 1,0111 × 2². En binary32 el signo es 0, el exponente almacenado es 129 (10000001), y los bits de fracción son 0111000... . El uno anterior a la coma es implícito para números normales; no se aplica a todos los patrones especiales. Un entero de 32 bits no dispone del mismo rango ni de la misma precisión que un float de 32 bits. Cuando los números son muy grandes, la separación entre valores representables aumenta. Comparar resultados aproximados requiere una tolerancia adecuada al cálculo, no asumir que dos operaciones matemáticamente equivalentes dan siempre la misma representación binaria.

El orden de bytes de un entero multibyte es otra cuestión diferente de la numeración de bits. El entero 0x12345678, almacenado desde la dirección menor, queda 12 34 56 78 en big endian y 78 56 34 12 en little endian. Un formato de red o fichero debe establecer el orden para que otro equipo lo interprete correctamente. En redes, el orden de bytes convencional para numerosos campos es big endian; no deducirlo de cómo se muestran los números en pantalla. El intercambio portable requiere además especificar anchura, representación de signo y alineación de los campos.

### Lógica combinacional y secuencial

Un circuito combinacional produce salidas que dependen de entradas actuales. Multiplexores seleccionan una entrada entre varias mediante señales de selección; decodificadores activan salidas correspondientes a un código; comparadores determinan relaciones; sumadores y ALU calculan. NAND y NOR son funcionalmente completas: una red de cualquiera de ellas puede realizar toda función booleana. Las leyes de De Morgan transforman NOT(A AND B) en NOT A OR NOT B, y NOT(A OR B) en NOT A AND NOT B. Son útiles al simplificar condiciones negativas en software y al diseñar circuitos.

Los circuitos secuenciales incorporan estado. Un biestable almacena un bit; registros agrupan bits y contadores avanzan según entradas y reloj. En sistemas síncronos los cambios de estado se coordinan por reloj. El límite de frecuencia depende, entre otros aspectos, del tiempo necesario para que se estabilicen señales y de los requisitos de temporización. Frecuencia de reloj no es velocidad de propagación física de toda señal, ni ancho de bus.

### Arquitectura: acceso a recursos y ejecución

Una arquitectura especifica modos de direccionamiento, registros visibles, instrucciones y reglas de acceso. Direccionamiento inmediato incluye el operando en la instrucción; directo hace referencia a una ubicación; indirecto obtiene la dirección mediante otro registro o memoria; relativo expresa desplazamiento respecto de una base, frecuente en saltos y acceso a estructuras. La pila organiza datos en orden LIFO y se usa para marcos de llamadas, conservación de registros y valores temporales. Las convenciones de llamada definen cómo se pasan argumentos y cómo se retorna, y dependen de arquitectura y ABI. Un compilador traduce código a instrucciones; el enlazador resuelve símbolos y combina módulos; el cargador prepara el ejecutable en memoria. Una instrucción de máquina no es una línea de alto nivel.

La interacción CPU-dispositivos se realiza por acceso a registros de E/S, interrupciones y transferencia de bloques. En sondeo (polling), el software consulta periódicamente estado; consume recursos si se consulta demasiado, pero puede ser adecuado para ciertas cargas. Una interrupción notifica un evento y permite ejecutar un manejador; suele conservarse el contexto necesario para continuar después. Una excepción surge de ejecución de instrucciones (por ejemplo, fallo de página); una interrupción de dispositivo puede ser asíncrona. DMA libera de copiar dato a dato a la CPU, aunque esta configura transferencia y recibe notificación de completitud. Una IOMMU puede traducir y restringir accesos de dispositivos a memoria. El acceso mapeado en memoria utiliza direcciones para registros de periféricos, no significa que esos registros funcionen como RAM ordinaria.

### Memoria: organización y rendimiento

Una línea de caché es la unidad típica de transferencia entre niveles. Una caché directa permite a cada bloque una sola ubicación; una totalmente asociativa permite cualquier línea; conjuntos asociativos representan compromiso. Se requieren etiquetas para distinguir qué dirección ocupa una línea y bits de validez; write-back necesita registrar si la copia fue modificada. Un fallo puede ser compulsorio (primera referencia), de capacidad o de conflicto. Si un acceso en caché cuesta 2 ns y un fallo añade 70 ns, con tasa de fallos del 5 % el tiempo medio es 2 + 0,05 × 70 = 5,5 ns. Aumentar caché no acelera siempre: patrones de acceso, tamaño del conjunto de trabajo y latencia importan.

Los módulos DRAM operan mediante bancos, filas y columnas. Leer requiere activar fila y seleccionar columnas; temporizaciones distintas afectan al rendimiento. CL expresa latencia de columna en ciclos de reloj de memoria, no nanosegundos directamente: con DDR-3200, reloj de 1600 MHz y CL16, aproximadamente 10 ns de latencia CAS nominal. El ancho de banda teórico depende de canales y transferencias, y no incluye todas las limitaciones. El sistema puede tener varios controladores de memoria y regiones de acceso de diferente coste (NUMA). En servidores es importante respetar la distribución de módulos recomendada para activar canales y fiabilidad.

### Rendimiento, disponibilidad y dimensionamiento

La ley de Amdahl muestra el límite de acelerar solo una parte de una tarea. Si un 80 % se acelera cuatro veces y el 20 % no cambia, el tiempo relativo es 0,2 + 0,8/4 = 0,4; aceleración global = 2,5, no cuatro. Un cuello de botella puede desplazarse de CPU a disco, red o memoria. Medir utilización sin contexto puede engañar: un único hilo saturado puede aparecer como baja utilización total en un equipo de muchos núcleos. Analizar tiempos efectivos, colas, esperas, rendimiento por operación y errores.

Fiabilidad se relaciona con funcionamiento sin avería durante un período; disponibilidad con probabilidad de encontrar servicio operativo. Bajo un modelo simplificado de reparación y fallos, disponibilidad = MTBF/(MTBF+MTTR). Si tiempo medio entre fallos es 990 h y tiempo medio de reparación 10 h, disponibilidad aproximada = 99 %. La redundancia no equivale a copia de seguridad: dos componentes capaces de prestar servicio pueden perder los mismos datos por error común. La mantenibilidad mejora al usar componentes identificados, repuestos, procedimientos de diagnóstico y documentación.

### Caso de dimensionamiento de un puesto de soporte

Un equipo recibe un nuevo SSD, memoria y dos monitores. Antes de adquirirlos se verifica placa, socket y firmware; ranura de almacenamiento compatible y posibilidad de compartir carriles con otros puertos; generación y capacidad máxima de memoria y distribución por ranuras; resolución, refresh y conectores gráficos; potencia de fuente y refrigeración. Se realiza inventario, copia y plan de reversión. Tras montaje se verifica detección en firmware, sistema operativo, salud de unidades, estabilidad bajo carga y comportamiento de aplicaciones. Un equipo que reconoce 32 GiB en firmware pero menos en el sistema puede tener reservas de hardware, edición de SO, arquitectura o configuración de arranque; no concluir inmediatamente que un módulo está roto. Se prueban hipótesis modificando una variable y registrando resultado.

## 9. Fundamentos de sistemas de información, comunicaciones y microarquitectura

### Ciclo de vida y calidad de un sistema de información

Un sistema de información puede analizarse como ciclo de adquisición, validación, almacenamiento, procesamiento, distribución y conservación. En adquisición, las fuentes pueden ser formularios, sensores, aplicaciones o intercambio con otra organización. Validar sintaxis no garantiza exactitud: una fecha con formato correcto puede ser imposible o incoherente con hechos y reglas de negocio. El procesamiento transforma datos aplicando algoritmos, reglas y cálculos; la información resultante se entrega a usuarios o sistemas según necesidad. Un sistema de incidencias registra centro, identificador y hora; calcula cumplimiento de un acuerdo de nivel de servicio (SLA) según reglas, y ofrece informes. Para ser fiable, las marcas temporales deben estar sincronizadas, el estado debe reflejar transiciones permitidas y los informes deben interpretar correctamente intervalos, exclusiones y equipos. Si se modifican reglas de cómputo, una comparación histórica puede quedar distorsionada. La calidad del dato (exactitud, completitud, coherencia, oportunidad, unicidad y validez) afecta valor del sistema, no solo su velocidad.

El sistema de información abarca personas, procesos y recursos; un sistema informático es soporte técnico que automatiza parte de ese sistema. Un puesto cliente puede ejecutar aplicación local, o navegador conectado a servidor; arquitecturas cliente-servidor separan petición y prestación, y sistemas distribuidos componen varios nodos con comunicación y fallos independientes. Una aplicación en tres capas separa presentación, lógica y persistencia de datos; esto no obliga a que existan tres máquinas físicas, porque capa lógica y nivel de despliegue no son equivalentes. En arquitectura centralizada, gestión de recursos en un centro facilita control pero puede concentrar riesgo; sistemas distribuidos aumentan flexibilidad y escalabilidad con complejidad de sincronización, coherencia y red. La disponibilidad de servicio se mide desde perspectiva del usuario (puede completar su operación), no únicamente porque servidores responden ping. La interoperabilidad necesita acuerdos organizativos, semántica y estándares técnicos.

### Operaciones booleanas, representación y cálculos adicionales

La escritura hexadecimal se utiliza para resumir patrones: cada dígito representa exactamente cuatro bits. Para convertir 347 decimal a hexadecimal se divide entre 16: 347=21×16+11 (B), 21=1×16+5, 1=0×16+1; se obtiene 15B. En binario, 0001 0101 1011; al suprimir ceros iniciales, 101011011. Para pasar 0x2F.8 a decimal, 2×16 + 15 + 8/16 = 47,5. El formato de ancho fijo requiere ceros o extensión de signo según representación. Si −12 en ocho bits es 11110100, representarlo en dieciséis exige repetir bit de signo: 11111111 11110100. Añadir ceros por delante lo interpretaría como +244. Para un entero sin signo de ocho bits 244 se extiende con ceros. Los lenguajes y procesadores definen conversiones, saturación, truncamiento y comportamiento ante desbordamiento de maneras distintas; no presupongas que todos tienen aritmética modular para enteros con signo.

En lógica combinacional, una expresión F=(A AND B) OR (NOT A AND C) se interpreta como multiplexor: si A es 1, salida B; si A es 0, C. En permisos de acceso, podría representar selección entre dos reglas, pero en sistemas reales cada regla debe incluir condiciones propias de autorización. Las leyes de absorción A OR (A AND B)=A y A AND (A OR B)=A reducen circuitos. XOR sirve para detectar diferencia y también calcular paridad. Si se transmite 1011001 (cuatro unos), un bit de paridad par sería 0; si se invierte un bit, paridad pasa a impar y se detecta error, pero si se invierten dos puede no detectarse. La distancia de Hamming mide posiciones diferentes entre códigos; un código de distancia mínima d detecta hasta d−1 errores y corrige hasta floor((d−1)/2) en condiciones ideales de decodificación. No confundir código de detección con cifrado; ni CRC con autenticación criptográfica.

Unicode no equivale a UTF-8. Para texto "Año", A usa 1 byte en UTF-8; ñ U+00F1 usa dos; o usa uno: 4 bytes, 3 puntos de código y tres grafemas si se usa forma compuesta. En forma descompuesta, n y tilde combinante son dos puntos de código; la representación binaria difiere aunque se vea igual. Normalización NFC/NFD ayuda a comparar cuando el dominio lo requiere; no modificar texto firmado o contraseña arbitrariamente. UTF-16 representa puntos fuera del plano multilingüe básico mediante pares sustitutos. Un byte-order mark puede indicar codificación/endianness en ciertos formatos; no convertir ficheros sin verificar y preservar evidencia si tienen firma. Texto visual, carácter, unidad de código y byte requieren distinción.

Una imagen de 3840×2160 con 32 bits por píxel ocupa 33.177.600 bytes (31,64 MiB) antes de compresión. Si un vídeo sin comprimir de esa imagen se produce a 30 FPS, tasa de datos sería 995.328.000 B/s, aproximadamente 995 MB/s, sin audio ni metadatos. Compresión de vídeo explota redundancia espacial y temporal; cuadros I son intraframe, P/B predicen según diseño de códec; el contenedor agrupa pistas. Un archivo de 180 segundos codificado a tasa media total de 8 Mbit/s ocupa unos 180 MB, sin sobrecarga. Audio PCM mono 48 kHz, 24 bits, duración 60 s: 8.640.000 B. Aumentar frecuencia no recupera señal previamente perdida; una conversión requiere remuestreo con filtrado adecuado. Las relaciones de compresión dependen de contenido y calidad elegida, no de extensión de fichero por sí sola.

### Microarquitectura y recursos de placa base

La unidad de ejecución de una CPU no siempre corresponde a un único ciclo. Instrucciones de una ISA pueden decodificarse en microoperaciones (según implementación), ejecutarse fuera de orden y retirarse manteniendo comportamiento arquitectónico. Pipeline ideal de k etapas permite solapar k instrucciones, pero una instrucción individual atraviesa varias etapas. Riesgos de datos incluyen dependencia verdadera (RAW, lectura después de escritura), y falsas en determinadas arquitecturas (WAR, WAW); renombrado de registros puede reducir dependencias falsas. Predicción de saltos intenta evitar vaciar pipeline; fallo de predicción descarta trabajo especulativo. La ejecución especulativa requiere mitigaciones de seguridad específicas porque estado microarquitectónico puede revelar información a través de canales laterales, aunque estado arquitectónico se restaure. CPU con más IPC o núcleos no es universalmente mejor: programa secuencial depende de rendimiento de hilo, memoria y ramas; compilación paralela y virtualización aprovechan más núcleos.

La memoria se conecta mediante controlador integrado o dedicado según plataforma. Un canal de 64 bits transmite 8 B por transferencia; DDR5 puede organizar módulos con subcanales, por lo que cálculos deben atender ancho efectivo. PCIe es enlace serie dúplex por carriles; una tasa en GT/s no equivale a GB/s porque codificación y ancho afectan datos útiles. Por ejemplo, PCIe 3.0 con 8 GT/s por carril y codificación 128b/130b tiene aproximadamente 985 MB/s por carril en una dirección antes de otras sobrecargas; x4 ≈3,94 GB/s. PCIe x16 ofrece más carriles, pero una ranura físicamente x16 puede estar cableada x4. La negociación puede operar a generación inferior si algún componente limita. El chipset proporciona conectividad adicional y enlaza al procesador bajo diseño concreto; no confundir socket, chipset e ISA. Un SSD NVMe en M.2 puede compartir carriles con otros puertos. En montaje, planificar expansión y comprobar documentación de placa. Un TPM puede ser discreto o integrado como implementación de firmware; sus funciones dependen de plataforma. Arranque seguro verifica firmas conforme a configuración; arranque medido registra mediciones de componentes en mecanismos como TPM para comprobación, no necesariamente impide arrancar. La seguridad derivada depende de gestión de claves, política y demás medidas.

## 10. Ejercicios resueltos y autoevaluación

1. Convertir 0x7F a decimal. 7×16+15=127.
2. ¿Cuánto ocupa una matriz de 1024×768 píxeles a 32 bpp sin compresión? 3.145.728 B = 3 MiB.
3. ¿Cuál es el rango de 16 bits con complemento a dos? −32.768 a 32.767.
4. Si CPU de 2,5 GHz ejecuta 5.000 millones de instrucciones a CPI 1,2, ¿tiempo ideal? 2,4 s.
5. ¿M.2 equivale a NVMe? No, formato frente a protocolo.
6. ¿Qué diferencia hay entre RAM y SSD? RAM principal volátil y rápida; SSD persistente.
7. ¿Secure Boot garantiza confidencialidad de archivos? No; verifica cadena de arranque conforme a configuración.
8. ¿Un símbolo transmite necesariamente un bit? No; depende de modulación.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b2_1](https://github.com/gabrilov/tai/blob/main/md/b2_1.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Álgebra de Boole

**CONCEPTO Y APLICACIÓN EN LA INFORMÁTICA BÁSICA**

El Álgebra de Boole es un sistema matemático que se utiliza para representar y operar con valores lógicos que solo pueden adoptar dos estados: **0 (Falso/Bajo)** y **1 (Verdadero/Alto)**.
- **Implementación física:** En los ordenadores, estos estados corresponden a niveles de tensión eléctrica bien diferenciados (habitualmente 0 y 5 voltios).
- **Uso en la CPU:** La **Unidad Aritmético-Lógica (ALU)** utiliza las reglas del Álgebra de Boole para tomar decisiones lógicas y realizar comparaciones que permiten al procesador ejecutar instrucciones.
- **Nivel de abstracción:** Se sitúa en el nivel de **circuito lógico**, donde la combinación de componentes electrónicos como diodos y transistores forman las puertas lógicas.

**RELACIÓN CON OTROS CONCEPTOS DE LA ARQUITECTURA**

El Álgebra de Boole no está aislada; se integra en el funcionamiento del procesador a través de:
- **Registros de Estado (Flags):** Tras una operación lógica, se activan ciertos bits (flags). Por ejemplo, el **ZF (Zero Flag)** se pone a 1 si el resultado de una operación AND o XOR es cero.
- **Bit de Paridad:** Se utiliza para la detección de errores. Si el número de "1" en un conjunto de bits es impar, el bit de paridad se establece para que el total sea par (paridad par) o impar (paridad impar), basándose en lógica booleana.
- **Complementos (Negativos):** El **Complemento a 1 (Ca1)** se obtiene aplicando la operación NOT (invertir unos por ceros) a todo el número binario.

### Taxonomía de Flynn para sistemas paralelos

Esta clasificación, propuesta por Michael J. Flynn en 1966, es el estándar para categorizar las arquitecturas de los computadores en función del número de flujos de instrucciones y flujos de datos que pueden procesar de forma simultánea.

**LAS CUATRO CATEGORÍAS DE FLYNN**

La tabla clasifica las arquitecturas según sus flujos de instrucciones y datos:

| Siglas | Nombre Técnico | Descripción Funcional |
| --- | --- | --- |
| **SISD** | Single Instruction, Single Data | Un flujo de instrucciones sobre un único flujo de datos (arquitectura secuencial clásica). |
| **SIMD** | Single Instruction, Multiple Data | Una única instrucción actúa sobre múltiples flujos de datos simultáneamente. |
| **MISD** | Multiple Instruction, Single Data | Múltiples instrucciones operan simultáneamente sobre un único flujo de datos. |
| **MIMD** | Multiple Instruction, Multiple Data | Varias unidades funcionales realizan diferentes operaciones sobre diferentes datos de forma concurrente. |

### DESARROLLO DE LAS ARQUITECTURAS

**MIMD (Multiple Instruction, Multiple Data)**

Esta es la arquitectura de los sistemas paralelos modernos, donde múltiples procesadores autónomos ejecutan simultáneamente diferentes instrucciones sobre diferentes datos.
- **Sistemas Multiprocesador:** Aquellos en los que todas las CPU pueden compartir la memoria (modelo **SMP** - Symmetric MultiProcessing) o tener memorias separadas.
- **Taxonomía de Tanenbaum:** Dentro del grupo MIMD, el autor Andrew Tanenbaum realizó una subclasificación más detallada basada en la forma en que los procesadores se comunican y comparten la memoria.
- **Multithreading:** Tecnologías modernas como el Hyper-threading de Intel permiten que un único núcleo físico ejecute varios hilos (MIMD a nivel lógico), presentando varios procesadores lógicos por núcleo físico, que comparten recursos.

### Evolución de las generaciones de ordenadores

El salto entre generaciones ha venido marcado siempre por tres factores clave: la miniaturización de los componentes, la mayor fiabilidad (incremento del tiempo entre fallos) y la superior velocidad de cálculo.

**ESCALAS DE INTEGRACIÓN (DATOS PARA EL TEST)**

Es común que pregunten por las siglas de integración en la placa base o microprocesadores. Memoriza esta jerarquía:
- **SSI** (Small Scale Integration): Pequeña escala.
- **MSI** (Medium Scale Integration): Media escala.
- **LSI** (Large Scale Integration): Gran escala.
- **VLSI** (Very Large Scale Integration): Muy gran escala..

El ENIAC utilizaba válvulas de vacío; la incorporación del microprocesador facilitó la difusión posterior de los ordenadores personales.

### LA UNIDAD DE CONTROL (UC)

**Componentes de la Unidad de Control:**

- **Reloj:** Es un circuito oscilador que genera pulsos eléctricos a intervalos constantes (frecuencia en GHz). Sincroniza todas las operaciones del procesador y marca el ritmo de ejecución.
- **Decodificador:** Recibe la instrucción que está en el Registro de Instrucción (RI) y extrae su código de operación (CO). Su función es identificar qué tarea debe realizar el ordenador.
- **Secuenciador:** Basándose en la información del decodificador y los impulsos del reloj, genera micro-órdenes elementales que activan los distintos componentes de la máquina paso a paso.
- **Contador de Programa (CP):** Almacena la **dirección** de memoria de la próxima instrucción que se va a ejecutar. **Ojo opositor:** En el examen suelen preguntar si el CP contiene la instrucción; la respuesta es NO, contiene la dirección.
- **Registro de Instrucción (RI):** Almacena la instrucción que se está ejecutando en ese preciso momento.

### Componentes internos de la CPU (ALU, UC, Registros fundamentales

**REGISTROS FUNDAMENTALES DEL PROCESADOR**

Los registros son las celdas de memoria de más alta velocidad dentro del sistema, situándose en la cima de la jerarquía de memoria.

| Siglas | Nombre Técnico | Función Principal |
| --- | --- | --- |
| **PC / CP** | Contador de Programa | Contiene la dirección de la siguiente instrucción. |
| **IR / RI** | Registro de Instrucción | Contiene la instrucción en curso de ejecución. |
| **MAR / RDM** | Registro Dirección de Memoria | Almacena la dirección de memoria a la que se va a acceder. |
| **MBR / RIM** | Registro Intercambio de Memoria | Almacena el dato o instrucción que se lee o escribe en memoria. |
| **AC** | Acumulador | Guarda el resultado de la última operación de la ALU. |
| **FLAGS** | Registro de Estado | Indica condiciones como Acarreo (CF), Cero (ZF) o Desbordamiento (OF). |

**EL CICLO DE INSTRUCCIÓN (FETCH-EXECUTE)**

Para procesar una instrucción, la CPU sigue una secuencia lógica que debes dominar para la parte práctica del examen:

1.  **Fase de Búsqueda (Fetch):** El CP envía la dirección al RDM; se lee la memoria y el dato pasa al RIM y de ahí al RI; finalmente el CP se incrementa.
 
2.  **Decodificación:** La UC identifica la operación a realizar a través del decodificador.
 
3.  **Lectura de Operandos:** Si la instrucción lo requiere, se buscan los datos necesarios en registros o memoria.
 
4.  **Ejecución:** El secuenciador activa la ALU para operar con los datos.
 
5.  **Escritura:** El resultado se guarda en el Acumulador o se envía de vuelta a la memoria principal.

**TIPOS DE ARQUITECTURAS DE CPU (RISC VS CISC)**

Es vital conocer la clasificación basada en el juego de instrucciones (ISC):
- **CISC (Complex Instruction Set Computer):** Conjuntos amplios de instrucciones complejas. Se necesitan varios ciclos de reloj para ejecutar una instrucción. Ejemplo: Intel 80386.
- **RISC (Reduced Instruction Set Computer):** Conjunto reducido de instrucciones muy simples. Cada instrucción suele ejecutarse en un solo ciclo de reloj. Son más rápidas y eficientes. Ejemplo: PowerPC.

Estudia con especial atención el **Contador de Programa (CP)** y el **Registro de Instrucción (RI)**; confundirlos es el error más común del opositor en el examen de TAI. ¡Mucho éxito en tu estudio!

Este epígrafe del Bloque 2 es fundamental, ya que los tribunales suelen plantear preguntas técnicas muy específicas sobre las diferencias entre la lógica cableada y la microprogramada, así como la gestión de los registros y ciclos de reloj. Para tu examen, es vital no solo conocer las definiciones, sino también las "trampas" habituales que veremos en los puntos clave de repaso.

**EL JUEGO DE INSTRUCCIONES (ISC)**

Antes de entrar en la comparativa, debemos definir qué estamos clasificando. El **Set de Instrucciones** o **ISC (Instruction Set Computer)** es el conjunto de órdenes elementales que un microprocesador es capaz de entender y ejecutar directamente. 
- Cada instrucción realiza una función elemental con un número fijo de operandos y una codificación unívoca.
- El ISC es el lenguaje nativo del hardware, al que deben traducirse los lenguajes de alto nivel mediante compiladores.
- La clasificación principal de las CPUs modernas se basa precisamente en cómo es este conjunto de instrucciones: **CISC** o **RISC**.

**TABLA COMPARATIVA: CISC VS. RISC**

Para facilitar tu memorización de cara al test, utiliza este esquema comparativo:

| Característica | CISC (Complex) | RISC (Reduced) |
| --- | --- | --- |
| **Instrucciones** | Muchas y complejas (tamaño variable). | Pocas y simples (tamaño fijo). |
| **Lógica de Control** | Microprogramada (en memoria de control). | Cableada (directamente en hardware). |
| **Ciclos de Reloj** | Varios ciclos por instrucción. | Idealmente un ciclo por instrucción. |
| **Registros** | Pocos registros de propósito general. | Muchos registros de propósito general. |
| **Acceso a Memoria** | Muchas instrucciones pueden acceder a memoria. | Solo instrucciones Load y Store. |
| **Rendimiento** | Énfasis en la complejidad del software. | Énfasis en la velocidad del hardware. |

### ARQUITECTURA CISC (COMPLEX INSTRUCTION SET COMPUTER)

**Características Técnicas de CISC**

- **Instrucciones Complejas:** Dispone de instrucciones que realizan tareas potentes, lo que reduce el número total de líneas en un programa.
- **Microprogramación:** La mayoría de los procesadores CISC utilizan lógica **microprogramada**, donde las instrucciones se descomponen internamente en microórdenes almacenadas en una memoria de control.
- **Ciclos de Reloj:** Debido a su complejidad, una única instrucción CISC suele requerir **varios ciclos de reloj** para completarse.
- **Memoria:** Permite operaciones complejas directamente entre posiciones de memoria, sin obligar a pasar siempre por los registros internos.
- **Ejemplos Clásicos:** Microprocesadores como el Intel 8088, 286, 386 y 486, así como la familia Motorola 68000.

### ARQUITECTURA RISC (REDUCED INSTRUCTION SET COMPUTER)

**Características Técnicas de RISC**

- **Instrucciones Sencillas y Fijas:** Utiliza un conjunto reducido de instrucciones, todas con el mismo tamaño y formato, lo que agiliza la decodificación.
- **Lógica Cableada:** A diferencia de CISC, RISC implementa las instrucciones directamente por **hardware (lógica cableada)**, eliminando la necesidad de microprogramación y ganando velocidad.
- **Un ciclo por instrucción:** El objetivo de diseño es que cada instrucción se ejecute en **un solo ciclo de reloj**.
- **Arquitectura Load/Store:** Solo las instrucciones específicas de carga (load) y almacenamiento (store) acceden a la memoria principal; el resto de las operaciones se realizan exclusivamente entre **registros de propósito general**.
- **Gran número de registros:** Para minimizar el acceso a la memoria (que es más lenta), los procesadores RISC integran una gran cantidad de registros internos.
- **Segmentación (Pipelining):** Esta arquitectura es ideal para técnicas de segmentación, permitiendo solapar la ejecución de varias instrucciones al dividirlas en etapas.

### Métricas de rendimiento (MIPS, FLOPS)

**EL RELOJ DEL SISTEMA: LA BASE DEL RENDIMIENTO**

Antes de hablar de MIPS o FLOPS, debemos entender el componente que marca el ritmo: el **reloj (clock)**.
- **Definición:** Es un circuito oscilador que genera impulsos eléctricos a intervalos constantes, sincronizando todas las operaciones de la CPU.
- **Frecuencia (F):** Es el número de ciclos que se repiten por segundo y se mide en **Hercios (Hz)**. Actualmente, los procesadores operan en el rango de los **Gigahercios (GHz)**, lo que equivale a miles de millones de ciclos por segundo.
- **Periodo (T) o Ciclo de Reloj:** Es el tiempo que dura un solo ciclo. Es la inversa de la frecuencia (T = 1/F). Por ejemplo, en un procesador de 1 GHz, el ciclo de reloj es de 1 nanosegundo (ns).
- **Relación con el rendimiento:** Un procesador puede tener una frecuencia más baja que otro pero ser más potente si es capaz de realizar más microinstrucciones en cada ciclo.

**MIPS (MILLONES DE INSTRUCCIONES POR SEGUNDO)**

El **MIPS** es la unidad tradicional para medir la capacidad de procesamiento de un computador en términos de su lenguaje máquina.
- **Concepto:** Indica cuántos millones de instrucciones es capaz de ejecutar la CPU en un segundo.
- **Cálculo:** Se obtiene dividiendo la frecuencia de reloj entre el número de ciclos necesarios para ejecutar una instrucción media.
- Ejemplo de examen: Si un microprocesador a 1 GHz ejecuta una instrucción típica en 5 ciclos de reloj, su capacidad es de **200 MIPS** (1.000 MHz / 5).
- **Limitación:** Los MIPS no son una medida comparativa perfecta entre diferentes arquitecturas, ya que una instrucción en un procesador **CISC** (complejo) realiza más trabajo que una en un procesador **RISC** (reducido).

**FLOPS (OPERACIONES EN COMA FLOTANTE POR SEGUNDO)**

Cuando el ordenador realiza cálculos científicos o matemáticos complejos (trigonometría, logaritmos, números fraccionarios), se utiliza la unidad **FLOPS**.
- **Concepto:** Mide el rendimiento de la **FPU (Unidad de Coma Flotante)** o coprocesador matemático, contando cuántas operaciones de este tipo se realizan por segundo.
- **MFLOPS:** Es el múltiplo más común en los enunciados de examen, refiriéndose a **millones** de operaciones en coma flotante por segundo.
- **Escala de magnitud:** Al igual que el byte, sigue la escala internacional:
- **Gigaflops (GFLOPS):** 10^9 operaciones.
- **Teraflops (TFLOPS):** 10^{12} operaciones.
- **Petaflops (PFLOPS):** 10^{15} operaciones (común en supercomputadores como el Marenostrum).

**MÉTRICAS AVANZADAS: CPI E IPC**

Para un análisis técnico exhaustivo (nivel GSI o preguntas difíciles de TAI), debemos manejar el **CPI** y el **IPC**.
- **CPI (Cycles Per Instruction):** Indica el número de ciclos de reloj promedio que requiere el micro para completar una instrucción. Valores típicos oscilan entre 1 y 20.
- **IPC (Instructions Per Cycle):** Es la inversa del CPI. Indica cuántas instrucciones se completan en un solo ciclo de reloj. Gracias a técnicas como el **Pipelining** (segmentación), los procesadores modernos pueden alcanzar un IPC cercano o superior a 1 al solapar etapas de ejecución.
- **Fórmula Maestra:** MIPS = IPC × Frecuencia de reloj (en MHz).

**Fuentes:** [NIST, prefijos binarios](https://pml.nist.gov/cuu/Units/binary.html); [Unicode, UTF y BOM](https://www.unicode.org/faq/utf_bom.html); [Intel, manuales de arquitectura](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html); [UEFI Forum](https://uefi.org/specifications); [NVM Express](https://nvmexpress.org/specifications/).
