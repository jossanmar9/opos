# Preguntas desarrollo

[Practica online con 402 preguntas abiertas](../entrenament/index.html)[PDF](../descargues.md).

Redacta la respuesta antes de consultar los criterios orientativos. Amplíalos con la teoría.

## Tema 1. Componentes básicos de un ordenador personal

[Teoría](../temes/01.md)

### 1. Explica la jerarquía de memoria.

??? success "Respuesta orientativa"
    La jerarquía se organiza por proximidad a la CPU, velocidad, capacidad, coste y persistencia. Los registros contienen operandos y resultados inmediatos; las cachés L1, L2 y L3 conservan datos e instrucciones de uso frecuente, generalmente mediante SRAM. La RAM principal (normalmente DRAM) contiene programas y datos activos: pierde su contenido sin alimentación. El SSD o HDD conserva datos persistentemente y ofrece más capacidad pero mayor latencia. La memoria virtual permite abstraer la memoria física; paginar intensamente al disco degrada el rendimiento. Ejemplo: al abrir una aplicación, se carga desde almacenamiento a RAM y la CPU utiliza caché y registros a medida que ejecuta instrucciones.

### 2. ¿Cómo seleccionarías componentes compatibles?

??? success "Respuesta orientativa"
    Partir de la carga prevista, aplicaciones, presupuesto, vida útil y requisitos de seguridad. Verificar zócalo, chipset, lista de CPU y UEFI; tipo y capacidad de memoria, canales y ranuras; formato del chasis y placa; compatibilidad PCIe, SATA o NVMe; consumo, conectores de fuente y refrigeración. Comprobar periféricos y controladores del sistema operativo, garantías y posibilidad de ampliación. Tras montar con protección electrostática, comprobar POST, detección, temperaturas y estabilidad mediante una prueba representativa y registrar la configuración.


## Tema 2. Sistemas operativos Windows

[Teoría](../temes/02.md)

### 3. Explica la gestión de cuentas y permisos.

??? success "Respuesta orientativa"
    La autenticación verifica identidad y la autorización determina qué acciones puede realizar. Las cuentas locales pertenecen al equipo; AD DS centraliza identidades de dominio, grupos y políticas. Entra ID ofrece identidad organizativa en la nube y tiene características distintas. Los SID identifican principales de seguridad. Asignar permisos a grupos según función y mínimo privilegio, con aprobación y revisión. UAC controla elevación administrativa. NTFS aplica ACL al archivo o carpeta y SMB aplica permisos de compartición; al acceder por red se deben satisfacer ambos conjuntos. Revisar acceso efectivo, herencia y pertenencia a grupos y verificar con una cuenta ordinaria.

### 4. Diagnostica una carpeta inaccesible.

??? success "Respuesta orientativa"
    Delimitar si falla un usuario, equipo, carpeta o servicio y recoger el mensaje exacto. Comprobar la ruta UNC, enlace, IP, DNS y conectividad al servicio SMB (habitualmente TCP 445). Verificar identidad, pertenencia a grupos con whoami /groups, permisos NTFS y de compartición, bloqueo, cuota y estado del servidor. Diferenciar fallo de red de acceso denegado. Si falta autorización, tramitarla con el responsable y conceder solo el permiso necesario al grupo adecuado. Probar lectura o escritura según el cometido, registrar actuaciones y cerrar tras verificar con el usuario.


## Tema 3. Redes informáticas básicas

[Teoría](../temes/03.md)

### 5. Describe el diagnóstico de conectividad.

??? success "Respuesta orientativa"
    Recoger síntomas, alcance y momento de aparición; comprobar enlace y adaptador, configuración IP, máscara y puerta de enlace mediante ipconfig /all. Una dirección 169.254.x.x puede indicar falta de concesión DHCP. Comprobar conectividad local y puerta de enlace, resolución con nslookup y acceso al puerto del servicio con Test-NetConnection. No concluir que un servicio funciona solo por un ping correcto. Revisar VLAN, DHCP relay, DNS y firewall según evidencias. Documentar la causa, aplicar cambios autorizados y validar el servicio real.

### 6. Compara TCP y UDP.

??? success "Respuesta orientativa"
    TCP ofrece un flujo de bytes fiable y ordenado mediante conexión, números de secuencia, confirmaciones, retransmisiones y control de flujo y congestión. UDP conserva el concepto de datagrama, con una cabecera menor y sin garantizar entrega, orden ni retransmisión por sí mismo. Puede ser adecuado en comunicaciones sensibles a latencia, consultas sencillas o protocolos que implementan su propia fiabilidad. HTTPS tradicional usa TCP, mientras HTTP/3 usa QUIC sobre UDP. El protocolo se elige por los requisitos, no porque UDP siempre sea más rápido.


## Tema 4. Instalación y mantenimiento de equipos

[Teoría](../temes/04.md)

### 7. Describe la instalación de un equipo.

??? success "Respuesta orientativa"
    Inventariar equipo, licencias, aplicaciones, datos y periféricos; obtener autorización y copia recuperable. Verificar compatibilidad, firmware y requisitos del sistema; preparar montaje con equipo desconectado y medidas ESD. Comprobar POST, detección de componentes y Secure Boot o TPM cuando proceda. Instalar desde medios oficiales, configurar particiones sin destruir datos válidos, instalar controladores y actualizaciones, aplicar cifrado y políticas, unir al dominio si corresponde. Restaurar datos y validar aplicaciones, red, impresión y acceso con cuenta ordinaria; actualizar inventario.

### 8. Diagnostica reinicios bajo carga.

??? success "Respuesta orientativa"
    Reproducir el reinicio bajo condiciones controladas y registrar hora, carga y síntomas. Revisar temperaturas y ventilación, configuración de firmware, controladores recientes y registros del sistema. Kernel-Power 41 indica apagado incorrecto, no demuestra que la fuente esté averiada. Comprobar memoria, almacenamiento y alimentación mediante pruebas autorizadas; no abrir una fuente de alimentación. Aislar una variable por vez, preservar datos, corregir según evidencia y comprobar estabilidad con carga representativa.


## Tema 5. Ofimática y herramientas de productividad

[Teoría](../temes/05.md)

### 9. Explica referencias de hoja de cálculo.

??? success "Respuesta orientativa"
    Las referencias relativas B2 cambian al copiar; las absolutas $B$2 mantienen fila y columna; las mixtas B$2 o $B2 mantienen solo fila o columna. Ejemplo: si B2 contiene cantidad y F1 tarifa, =B2*$F$1 produce el importe manteniendo fija la tarifa; al copiar hacia abajo pasa a =B3*$F$1. Utilizar tipos numéricos correctos, comprobar rangos y criterios y verificar resultados con un cálculo manual.

### 10. Describe buenas prácticas de colaboración.

??? success "Respuesta orientativa"
    Usar un repositorio corporativo autorizado como fuente principal; definir propietario, editores y lectores según el principio de mínimo privilegio. Evitar enlaces públicos para datos internos y comprobar identidad y destinatarios antes de compartir. Utilizar coedición, comentarios, historial de versiones y revisión formal antes de publicar. Proteger información personal, retirar permisos que dejan de ser necesarios y conservar copias independientes según criticidad. Verificar sincronización y resolver conflictos conservando versiones.


## Tema 6. Soporte técnico al usuario

[Teoría](../temes/06.md)

### 11. Describe el ciclo tique.

??? success "Respuesta orientativa"
    Recibir y registrar el aviso con datos mínimos, síntoma, hora, activo y alcance. Clasificar como incidencia o petición, asignar prioridad conforme a impacto y urgencia, diagnosticar y documentar pruebas. Resolver dentro de competencias o escalar al grupo adecuado con evidencias. Informar al usuario y registrar actuaciones, causa si se conoce y cambios. Validar funcionalidad real antes del cierre; revisar recurrencias para gestionar problemas y mejorar el servicio. Nunca incluir contraseñas ni datos personales innecesarios.

### 12. ¿Cómo manejas una incidencia masiva?

??? success "Respuesta orientativa"
    Confirmar si existe causa común y cuál es el alcance, criticidad y alternativa operativa. Crear un registro principal y vincular incidencias relacionadas, priorizar según procedimiento, notificar a responsables y escalar al equipo competente. Mantener comunicación centralizada sobre estado, impacto y alternativas aprobadas. Evitar cambios indiscriminados; documentar evidencias, recuperación y pruebas con usuarios representativos. Tras restablecer, analizar causa y acciones preventivas y cerrar tickets vinculados con confirmación suficiente.


## Tema 7. Copias de seguridad y recuperación de la información

[Teoría](../temes/07.md)

### 13. Compara completa, incremental y diferencial.

??? success "Respuesta orientativa"
    Una copia completa incluye el conjunto seleccionado; simplifica restauración pero requiere más espacio y tiempo de copia. Una incremental convencional contiene cambios desde la copia anterior pertinente; es más pequeña, pero restaurar exige la completa y las incrementales necesarias en orden. Una diferencial contiene cambios acumulados desde la completa; requiere esa completa y la diferencial elegida, y suele crecer hasta la siguiente completa. Comparar consumo, ventana, RPO/RTO y fiabilidad; probar restauraciones y mantener copias protegidas.

### 14. Diseña una estrategia de copias.

??? success "Respuesta orientativa"
    Inventariar datos, servicios y dependencias; fijar RPO y RTO con responsables. Definir frecuencia, tipo de copia, retención y ubicaciones. Aplicar regla 3-2-1: tres copias, dos soportes o sistemas diferenciados y una copia externa, añadiendo protección inmutable u offline cuando proceda. Cifrar y custodiar claves, separar cuentas, limitar permisos y monitorizar errores. Probar restauraciones periódicas en un entorno seguro, medir tiempo y consistencia y corregir incumplimientos. Registrar responsables y procedimientos de recuperación.


## Tema 8. Fundamentos de programación

[Teoría](../temes/08.md)

### 15. Explica las características de un algoritmo.

??? success "Respuesta orientativa"
    Un algoritmo es una secuencia ordenada y bien definida de pasos para resolver un problema. Debe especificar dominio de entradas, operaciones, salidas, precondiciones y condiciones de terminación; ha de ser correcto para las entradas admitidas. La eficiencia se analiza mediante coste temporal y espacial. Puede expresarse en pseudocódigo o diagramas de flujo y luego implementarse en un lenguaje. Comprobar su comportamiento mediante trazas, casos normales, límites y entradas inválidas.

### 16. Diseña un algoritmo para calcular espacio libre.

??? success "Respuesta orientativa"
    Leer capacidad C y uso U en las mismas unidades. Validar C > 0 y 0 ≤ U ≤ C; si no, informar del error sin dividir. Calcular libre = C − U y porcentaje_libre = 100 × libre / C. Mostrar ambos resultados con las unidades apropiadas; si se necesita una alerta, comprobar el umbral. Ejemplo: 500 GB de capacidad y 420 GB ocupados producen 80 GB libres y 16 %. Probar uso cero, uso igual a capacidad y capacidad cero.


## Tema 9. Estructuras de control

[Teoría](../temes/09.md)

### 17. Comparar for y while.

??? success "Respuesta orientativa"
    En Python, for itera sobre los elementos de un iterable, por ejemplo range(5) recorre de 0 a 4. while evalúa una condición antes de cada iteración y puede no ejecutarse nunca; es útil al desconocer cuántas repeticiones serán necesarias. En ambos se debe asegurar progreso o una salida controlada. break termina el bucle interno y continue omite el resto de la iteración. Ejemplos: for para sumar una lista; while para solicitar una opción válida. Probar límites y colección vacía.

### 18. Describe un algoritmo que cuenta incidencias urgentes.

??? success "Respuesta orientativa"
    Inicializar contador a cero. Recorrer la colección de incidencias una por una, comprobar que el estado y la prioridad satisfacen el criterio definido y aumentar contador en uno cuando corresponda. Mostrar el total al finalizar. Si la lista está vacía, devolver cero. Verificar casos sin urgentes, todos urgentes y mezcla, y decidir cómo tratar prioridades inexistentes o inválidas. El contador representa coincidencias; no debe aumentarse fuera de la condición.


## Tema 10. Programación orientada a objetos

[Teoría](../temes/10.md)

### 19. Explica los cuatro principios de POO.

??? success "Respuesta orientativa"
    Abstracción: representar solo los atributos relevantes, como identificador y estado de una incidencia. Encapsulación: agrupar datos y operaciones y controlar cambios mediante métodos que validan reglas. Herencia: una clase especializada reutiliza o redefine comportamiento de una clase base cuando respeta su contrato. Polimorfismo: distintas clases responden a una misma operación con implementaciones propias. No usar herencia solo para compartir código; la composición puede ser más apropiada.

### 20. Modela una incidencia.

??? success "Respuesta orientativa"
    Clase Incidencia con id único, descripción, prioridad, estado, técnico asignado y fechas relevantes. Inicializar estado abierto en __init__. Definir asignar(), cambiar_prioridad() y cerrar() con validaciones de transición y autorización; cerrar debe registrar fecha y resultado de resolución. Mantener listas de comentarios por instancia, no como atributos mutables compartidos. Separar responsabilidades de persistencia e interfaz. Probar transiciones admitidas, duplicidad de identificador y operaciones no autorizadas.


## Tema 11. Bases de datos básicas

[Teoría](../temes/11.md)

### 21. Explica llaves y relaciones.

??? success "Respuesta orientativa"
    Una clave candidata es un conjunto mínimo de atributos que identifica de forma única; se elige una como primaria, que no admite nulos. Una clave foránea referencia una clave válida de otra tabla o de la misma y garantiza integridad referencial. Una relación 1:1 puede modelarse mediante una FK única; 1:N situando la FK en el lado N, por ejemplo equipos referencian departamento; N:M requiere tabla intermedia, por ejemplo usuarios y aplicaciones autorizadas. Definir cardinalidad, obligatoriedad y acciones referenciales según reglas.

### 22. Explica normalización.

??? success "Respuesta orientativa"
    Normalizar reduce redundancia y anomalías de inserción, actualización y borrado. Primera forma normal: atributos con valores atómicos conforme al dominio y sin grupos repetidos. Segunda: atributos no clave dependen de la clave candidata completa, evitando dependencias parciales. Tercera: evitar dependencias transitivas problemáticas de atributos no clave respecto de claves. Ejemplo: separar el nombre y teléfono de departamento en Departamento(id, nombre, telefono) y guardar id_departamento como FK en Equipo. Una desnormalización deliberada exige justificación y control de consistencia.


## Tema 12. Lenguaje SQL básico

[Teoría](../temes/12.md)

### 23. Explica las cuatro operaciones CRUD.

??? success "Respuesta orientativa"
    CRUD representa crear, leer, actualizar y eliminar registros. INSERT INTO equipos(codigo, estado) VALUES ('PC-01','Activo'); SELECT codigo FROM equipos WHERE estado='Activo'; UPDATE equipos SET estado='Baja' WHERE codigo='PC-01'; DELETE FROM equipos WHERE codigo='PC-01' AND estado='Baja'. Comprobar claves y restricciones, acotar UPDATE y DELETE con WHERE, realizar SELECT previo y verificar filas afectadas. Utilizar transacciones, autorización y consultas parametrizadas si interviene entrada externa.

### 24. ¿Cómo obtendrías un recuento por departamento?

??? success "Respuesta orientativa"
    Si cada equipo tiene un id_departamento, SELECT id_departamento, COUNT(*) AS total FROM equipos GROUP BY id_departamento devuelve recuento por identificador. Para incluir departamentos sin equipos: SELECT d.id, d.nombre, COUNT(e.id) AS total FROM departamentos d LEFT JOIN equipos e ON e.id_departamento=d.id GROUP BY d.id,d.nombre. COUNT(e.id) ignora los nulos de las filas sin coincidencia y devuelve cero; COUNT(*) los contaría. Filtrar equipos activos en ON si interesa conservar departamentos sin activos.


## Tema 13. Lenguajes de marcas y desarrollo web básico

[Teoría](../temes/13.md)

### 25. Explica HTML y CSS.

??? success "Respuesta orientativa"
    HTML define estructura y significado: encabezados, main, nav, enlaces, formularios y tablas semánticas. Los atributos identifican elementos o proporcionan información, como href, id, alt y lang. CSS define presentación mediante selectores, propiedades y valores; la cascada resuelve reglas por origen, importancia, capas, especificidad y orden. El modelo de caja comprende contenido, padding, borde y margen. Usar diseño adaptable, contraste, etiquetas accesibles y pruebas con teclado. La validación en servidor sigue siendo necesaria.

### 26. Describe publicación web.

??? success "Respuesta orientativa"
    Preparar archivos y dependencias, comprobar HTML, CSS y accesibilidad, definir entorno de pruebas y producción. Desplegar en servidor autorizado con raíz documental, permisos, DNS, HTTPS y configuración apropiada. Comprobar rutas relativas y absolutas, respuestas HTTP, formularios y recursos en distintos navegadores y dispositivos. Proteger secretos, validar entradas y aplicar autorización en servidor. Mantener historial de versiones, copia y procedimiento de reversión; verificar servicio tras despliegue.


## Tema 14. Desarrollo de aplicaciones sencillas

[Teoría](../temes/14.md)

### 27. Describe el ciclo de vida.

??? success "Respuesta orientativa"
    El ciclo abarca necesidad inicial, requisitos, análisis, diseño, implementación, pruebas, despliegue, operación, mantenimiento y retirada. Los requisitos funcionales describen acciones; los no funcionales, cualidades y restricciones. Definir criterios verificables, validar diseño e implementar con control de versiones. Probar unidades, integración, sistema y aceptación. Desplegar con plan de recuperación, monitorizar y corregir, adaptar o evolucionar la solución. El ciclo puede ser iterativo e incremental, no necesariamente una cascada rígida.

### 28. Diseña pruebas para un umbral del 90%.

??? success "Respuesta orientativa"
    Primero fijar comportamiento: si ≥ 90 % es crítico, 89,99 % no lo es, 90 % y 90,01 % sí. Probar valores representativos y extremos válidos (0 y 100), valores fuera del intervalo y entradas vacías o no numéricas. Especificar unidades y precisión; si el valor se almacena como proporción, 0,9 equivale a 90 %. Comprobar resultado esperado para cada caso, incluir pruebas de regresión cuando se modifica la comparación y documentar contrato.


## Tema 15. Principios básicos de seguridad de la información

[Teoría](../temes/15.md)

### 29. Explica la tríada CIA.

??? success "Respuesta orientativa"
    Confidencialidad: solo las personas autorizadas pueden acceder a datos, mediante permisos, cifrado y clasificación. Integridad: preservar exactitud y evitar modificaciones no autorizadas, con controles de acceso, firmas, validaciones y registros. Disponibilidad: asegurar acceso a recursos cuando sean necesarios, con redundancia, copias, continuidad y pruebas de recuperación. Un expediente enviado por error afecta a confidencialidad, una alteración indebida a integridad y una caída del registro a disponibilidad. En ENS se añaden autenticidad y trazabilidad.

### 30. Describe respuesta ante malware.

??? success "Respuesta orientativa"
    Comunicar la sospecha por el canal oficial y delimitar alcance sin propagar el archivo. Contener conforme a procedimiento, preservar registros y evidencias y coordinar actuaciones con responsables de seguridad. Evitar borrar evidencias o reinstalar sin autorización. Identificar causa y activos afectados, erradicar el componente malicioso y recuperar desde fuentes verificadas en entorno limpio. Validar servicio, permisos y seguridad; valorar posible brecha de datos con el responsable y registrar lecciones aprendidas.


## Tema 16. Protección de datos personales

[Teoría](../temes/16.md)

### 31. Explica principios y bases jurídicas.

??? success "Respuesta orientativa"
    El artículo 5 del RGPD establece licitud, lealtad y transparencia, limitación de finalidad, minimización, exactitud, limitación de conservación, integridad y confidencialidad, y responsabilidad proactiva. El artículo 6 contempla consentimiento, contrato, obligación legal, intereses vitales, misión de interés público o poderes públicos e interés legítimo; este último no se aplica al tratamiento por autoridades públicas en ejercicio de sus funciones. En el ayuntamiento suelen ser pertinentes la obligación legal o misión pública cuando exista fundamento normativo. Deben cumplirse además condiciones especiales del artículo 9 si procede.

### 32. Describe gestión de una violación.

??? success "Respuesta orientativa"
    Una violación de seguridad de datos puede afectar confidencialidad, integridad o disponibilidad. Comunicar sin demora al canal interno, contener conforme a instrucciones, conservar evidencias necesarias y documentar hechos, datos, alcance, efectos y medidas. El responsable evalúa el riesgo: según artículo 33, notifica a la autoridad sin dilación y, si es posible, en 72 horas desde constancia, salvo riesgo improbable; justifica retraso si procede. Artículo 34: informa a afectados sin dilación si existe probable alto riesgo, con excepciones. El DPD asesora y supervisa, no sustituye al responsable.


## Tema 17. Introducción al Esquema Nacional de Seguridad (ENS)

[Teoría](../temes/17.md)

### 33. Explica los siete principios ENS.

??? success "Respuesta orientativa"
    El artículo 4 del RD 311/2022 establece siete principios: seguridad como proceso integral; gestión de seguridad basada en riesgos; prevención, detección, respuesta y conservación; existencia de líneas de defensa; vigilancia continua; reevaluación periódica; y diferenciación de responsabilidades. Aplicarlos implica combinar medidas organizativas, humanas y técnicas, revisar riesgos, capas de seguridad y monitorización, mantener procedimientos y evidencias, y separar funciones de información, servicio, seguridad y sistema. No se trata únicamente de instalar herramientas de protección.

### 34. Explica dimensiones y categorías.

??? success "Respuesta orientativa"
    El anexo I del ENS distingue disponibilidad, autenticidad, integridad, confidencialidad y trazabilidad. Cada dimensión se valora como baja, media o alta según el impacto de su afectación. Si una dimensión es alta, la categoría es alta; sin nivel alto, si alguna es media, categoría media; en el supuesto restante, básica si alguna es baja. No se utiliza una media aritmética. El anexo II selecciona y gradúa medidas según categoría y niveles; la declaración de aplicabilidad documenta las medidas correspondientes.


## Tema 18. La Red SARA y la Administración electrónica

[Teoría](../temes/18.md)

### 35. Explica SARA e interoperabilidad.

??? success "Respuesta orientativa"
    La Red SARA proporciona interconexión de administraciones y acceso a servicios comunes; no es una base única de datos ni otorga permisos por sí sola. El ENI, regulado por RD 4/2010, aborda interoperabilidad organizativa (acuerdos y procesos), semántica (significado compartido de los datos) y técnica (protocolos, formatos y estándares). La conexión exige autorización, finalidad, seguridad y trazabilidad según servicio. Diagnosticar por capas: red, DNS, TLS, identidad, permisos y formatos.

### 36. Diferencia PID, SIR, DIR3, Cl@ve y @firma.

??? success "Respuesta orientativa"
    PID facilita consultas de datos entre administraciones autorizadas; SIR intercambia asientos registrales; DIR3 proporciona códigos comunes de organismos, unidades y oficinas; Cl@ve facilita identificación electrónica y @firma valida certificados y firmas. Distinguir acceso técnico de autorización. Por ejemplo, al fallar un asiento SIR comprobar ruta y código DIR3; para verificar datos por PID comprobar finalidad y habilitación. Registrar incidencias con datos mínimos y escalar al responsable del servicio sin desactivar controles.


