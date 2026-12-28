# Resúmenes y esquemas de los 18 temas

Material de repaso del temario. Consulta la teoría completa para ampliar los conceptos y la normativa.

## Tema 1. Componentes del ordenador

[Teoría completa](../temes/01.md)

### Resumen

El hardware es la parte física; el software son las instrucciones. La CPU ejecuta instrucciones mediante la unidad de control, la unidad aritmética y lógica y los registros. La RAM es volátil; la memoria caché acelera el acceso a datos. HDD y SSD son almacenamiento persistente. La placa base conecta componentes; hay que comprobar zócalo, RAM, interfaces, alimentación y refrigeración.

### Esquema de memorización

CPU  →  registros  →  cae ♫ RAM ♫ SSD/HDD (jerarquía de velocidad). Periféricos: entrada, salida y mixtos. Equipos: sobremesa, portátil, servidor y estación de trabajo.

### Puntos clave para el examen

1 byte = 8 bits.1 GiB = 1024 MIB. No confundir RAM con capacidad de disco.

---

## Tema 2. Windows

[Teoría completa](../temes/02.md)

### Resumen

El sistema operativo gestiona procesos, memoria, dispositivos y archivos. Las cuentas pueden ser locales o de dominio. Active Directory centraliza identidades y las GPO aplican configuraciones. UAC controla la elevación de privilegios. NTFS permite permisos detallados; SMB comparta recursos por red.

### Esquema de memorización

Identidad • autenticación • grupos • permisos. Diagnóstico: Administrador de tareas de Visor de eventos • Servicios • Administrador de dispositivos.

### Puntos clave para el examen

En acceso remoto intervienen permisos de compartición y NTFS. SFC comprueba archivos del sistema; DISM puede reparar la imagen.

---

## Tema 3. Redes

[Teoría completa](../temes/03.md)

### Resumen

Una LAN conecta equipos en un ámbito local. El switch conmuta tramas según MAC; el router encaminó paquetes entre redes. TCP proporciona transporte fiable y UDP no garantiza entrega. DHCP asigna configuración IP; DNS resuelve nombres. La puerta de enlace permite acceder a otras redes.

### Esquema de memorización

OSI: física  →  enlace  →  red  →  transporte  →  sesión ♫ presentación Garantía aplicación. Diagnóstico: enlace ± IP  →  puerta de enlace  →  DNS  →  servici.

### Puntos clave para el examen

IPv4/24: 256 direcciones, habitualmente 254 hosts. DNS 53, DHCP 67/68 UDP, HTTP 80, HTTPS 443, SMB 445, SSH 22. IP 169.254.x.x: posible fallo DHCP .

---

## Tema 4. Instalación y mantenimiento

[Teoría completa](../temes/04.md)

### Resumen

El mantenimiento preventivo evita averías; el correctivo las resuelve. Antes del montaje hay que verificar compatibilidad y protegerse de descargas electroestáticas. UEFI inicializa el hardware y facilita el arranque. Los controladores permiten al sistema comunicarse con dispositivos.

### Esquema de memorización

Inventario ± copia  →  montaje ♫ POST ♫ UEFI 300.506,05 instalación ± driverso Garantía actualizaciones ± pruebas  →  documentación.

### Puntos clave para el examen

No reinstalar antes de diagnosticar. Revisar SMART, temperaturas, RAM, registros y alimentación. Prever reversión de cambios.

---

## Tema 5. Ofimática

[Teoría completa](../temes/05.md)

### Resumen

Los estilos estructuran documentos y permiten generar índices. Las hojas de cálculo utilizan fórmulas, funciones, filtros y tablas dinámicas. SMTP envía correo electrónico; IMAP sincroniza mensajes; POP3 los recupera. El trabajo colaborativo requira permisos y control de versiones.

### Esquema de memorización

Texto: estilos  →  índice  →  revisión  →  PDF. Cálculo: datos ♫ fórmula  →  filtro  →  informe. Correo: Para / CC/ CCO .

### Puntos clave para el examen

A1 relativa; $A$1 absoluta; $A1 y A$1 mixtas. CCO evita mostrar destinatarios entre sí. Sincronización no equivale a copia.

---

## Tema 6. Apoyo técnico

[Teoría completa](../temes/06.md)

### Resumen

Una incidencia es una interrupción o degradación; una petición de servicio es una solicitud habitual. La prioridad depende del impacto y la urgencia. Los SLA definían objetivos de servicio. Hay que comunicar con claridad, verificar identidades y documentar las actuaciones.

### Esquema de memorización

Recepción • registro • clasificación • priorización • diagnóstico • resolución/ escalado • validación • cierre.

### Puntos clave para el examen

Nivel 1: primera atención; nivel 2: especialización; nivel 3: conocimiento avanzado. No pedir contraseñas ni códigos MFA .

---

## Tema 7. Copias de seguridad

[Teoría completa](../temes/07.md)

### Resumen

La copia completa incluye todos los datos seleccionados; la incremental, los cambios desde la anterior copia; la diferencial, los cambios desde la última completa. RPO mide la pérdida temporal admisible; RTO, el tiempo objetivo de recuperación.

### Esquema de memorización

Restauración: completa sola; completa + cadena incremental; completa + última diferencial. Planificación  →  ejecución ± verificación 300.506,05 prueba de restauración.

### Puntos clave para el examen

3-2-1: Tres copias, dos medios o sistemas diferenciados, una externa. RAID y sincronización no sustituyen una copia independiente.

---

## Tema 8. Fundamentos de programación

[Teoría completa](../temes/08.md)

### Resumen

Un algoritmo es una secuencia terminada y definida de pasos. Se representa con pseudocódigo o diagramas de flujo. Variables almacenan valores; constantes representan valores que no deberían variar. Tipo habitual: entero, real, booleano, cadena y colecciones.

### Esquema de memorización

Entrada  →  proceso  →  salida. Diagrama: oval inicio/fi; rectángulo proceso; rombe decisión; paralelogramo entrada/eixida.

### Puntos clave para el examen

Asignación no es comparación. Python=asignar, ==compara, % calcula residuo. Validar conversiones y entradas.

---

## Tema 9. Estructuras de control

[Teoría completa](../temes/09.md)

### Resumen

La secuencia ejecuta instrucciones en orden. Los condicionales seleccionan ramas; los buclees repiten operaciones. Fuera es útil para recorrer elementos; while para repetir mientras se cumpla una condición. Contadores y acumuladores permiten calcular estadísticas.

### Esquema de memorización

Secuencia  →  if/elif/else μ for/while. Patrons: inicialización  →  condición  →  actualización ± resultado.

### Puntos clave para el examen

range(n) va de 0 a n-1. break ix del bucle; sigue pasando a la siguiente iteración. Probar límites y evitar buclees infinitos.

---

## Tema 10. Orientación a objetos

[Teoría completa](../temes/10.md)

### Resumen

Una clase definix estructura y comportamiento; un objeto es una instancia. Los atributos representan estado y los métodos operaciones. La abstracción simplifica; la encapsulación controlal acceso; la herencia reutiliza especializaciones; el polimorfismo permite comportamientos diferentes con una interfaz común.

### Esquema de memorización

Clase  →  instancia ± atributos + métodos. Herencia: es un. Composición: tiene uno.

### Puntos clave para el examen

Python self referencia la instancia; init inicializa. Evitar colecciones mutables compartidas accidentalmente como atributos de clase.

---

## Tema 11. Bases de datos

[Teoría completa](../temes/11.md)

### Resumen

Una base de datos organiza información; SGBD gestiona acceso e integridad. Una tabla contiene registros y campos. La clave primaria identifica unívocamente; la foránea referencia una clave de otra tabla o de la misma. La normalización reduce redundancia y anomalías.

### Esquema de memorización

1:1  →  1:N  →  N:M (tabla intermedia). 1FN: valores atómicos; 2FN: sin dependencias parciales de claves candidatas; 3FN: elimina dependencias transitativas problemáticas .

### Puntos clave para el examen

NULL no es cero ni cadena vacía. ACID: atomicidad, consistencia, aislamiento y durabilidad. Los índices aceleran consultas pero tienen coste.

---

## Tema 12. SQL

[Teoría completa](../temes/12.md)

### Resumen

SELECT consulta, INSERT inserix, UPDATE modifica y DELETE elimina registros. WHERE filtra filas; GROUP BY agrupa; HAVING filtra grupos; ORDER BY ordena. INNER JOIN devuelve coincidencias; LEFT JOIN conserva todas las filas de la izquierda.

### Esquema de memorización

Orden lógico simplificado: FROM/JOIN Garantía WHERE ircunstancias GROUP BY ircunstancias HAVING 08496606 SELECT ircunstancias ORDER BY. CRUD: INSERT, SELECT, UPDATE, DELETE.

### Puntos clave para el examen

SELECT*FROM equipos WHERE ramo >=16; UPDATE equipos SET ramo=32 WHERE id=1; NULL se comprueba con IS NULL. Verificar WHERE antes de modificar o eliminar.

---

## Tema 13. HTML y CSS

[Teoría completa](../temes/13.md)

### Resumen

HTML describe la estructura y la semántica; CSS controla la presentación. Un documento contiene head y body. Los enlaces utilizan href y las imágenes src y alto. CSS combina selectores, propiedades y valores; la cascada resuelve conflictos según diversos criterios.

### Esquema de memorización

Cliente HTTP(S) ¥ servidor  →  HTML/CSS. Caja CSS: contenido  →  padding Garantía border  →  margin.

### Puntos clave para el examen

Selectores: elemento, .clase, #id. Rutas relativas dependen de la ubicación del documento. HTTP 404: recurso no encontrado; 403: acceso rechazado. Formularios con labels.

---

## Tema 14. Desarrollo de aplicaciones

[Teoría completa](../temes/14.md)

### Resumen

El ciclo de vida compran requisitos, planificación, diseño, implementación, pruebas, despliegue y mantenimiento. Los requisitos funcionales describen que hace el sistema; los no funcionales, cualidades y restricciones. Las pruebas detectan defectos; la depuración investiga y corregix causas.

### Esquema de memorización

Requisitos • diseño • código ♫ pruebas  →  despliegue  →  mantenimiento. Pruebas: unitarias  Cifracción Garantía sistema  →  aceptación.

### Puntos clave para el examen

Probar casos normales, erróneos y límites. Git registra versiones. README explica instalar y usar; comentarios explican decisiones no evidentes.

---

## Tema 15. Seguridad de la información

[Teoría completa](../temes/15.md)

### Resumen

Confidencialidad limita el acceso; integridad protegie contra alteraciones; disponibilidad garantizca acceso cuando es necesario. Amenaza, vulnerabilidad y riesgo son conceptos diferentes. Contraseñas únicas, MFA y mínimo privilegio reducen riesgos. Malware incluye virus, gusanos y ranosomware.

### Esquema de memorización

CIA μ controles preventivos/detectivos/correctivos. Phishing: detectar  →  no interactuar ± verificar por canal independiente  →  comunicar.

### Puntos clave para el examen

MFA combina categorías de factores. HTTPS no garantiza legitimidad del lugar. Ante incidentes, preservar evidencias y seguir el procedimiento.

---

## Tema 16. Protección de datos

[Teoría completa](../temes/16.md)

### Resumen

RGPD (UE 2016/679) y LO 3/2018 regulan datos personales. El responsable determina finalidades y medios; el encargado trata por cuenta. Principios: solicitud, lealtad, transparencia, finalidad, minimización, exactitud, conservación, integridad/ confidencialidad y responsabilidad proactiva.

### Esquema de memorización

Art.4 definiciones; 5 principios; 6 bases jurídicas; 9 categorías especiales; 15 plasum22 derechos; 25 diseño; 32 seguridad; 33081.634 violaciones; 37 DPD .

### Puntos clave para el examen

Derechos: acceso, rectificación, supresión, limitación, portabilidad, oposición y protección ante determinadas decisiones automatizadas. Respuesta: un mes, prorrogable dos. Notificación de violación cuando proceda: 72 h si es posible; afectados: alto riesgo. Confidencialidad incluso después del trabajo.

---

## Tema 17. ENS

[Teoría completa](../temes/17.md)

### Resumen

RD 311/2022 regula el ENS. Se aplica al sector público y a los proveedores en los términos de la norma. Los principios incluyen seguridad integral, riesgos, prevención/detección/responsista/conservación, líneas de defensa, vigilancia continua, reevaluación y diferenciación de responsabilidades.

### Esquema de memorización

Dimensiones D-A-I-C-T: disponibilidad, autenticidad, integridad, confidencialidad, trazabilidad. Anexo I: categorías; II: medidas org/op/mp; III: auditoría.

### Puntos clave para el examen

Categoría según el nivel máximo, no la media. Responsables: información, servicio, seguridad y sistema. Auditoría ordinaria media/alta al menos cada dos años; básica al menos autoevaluación.

---

## Tema 18. Red SARA

[Teoría completa](../temes/18.md)

### Resumen

SARA interconecta administraciones y facilita servicios comunes. No es una base de datos ni concede permisos automáticos. El ENI regula interoperabilidad organizativa, semántica y técnica. Las leyes 39/2015 y 40/2015 y el RD 203/2021 enmarcan la Administración electrónica.

### Esquema de memorización

Ciudadanía  →  Internet  →  sede electrónica  →  sistema municipal ♫ SARA CODE servicios autorizados. PID: datos; SIR: registros; DIR3: unidades; Cl@ve: identidad; @firma: validación; DEHú: notificaciones.

### Puntos clave para el examen

Ley 39/2015: art. 14 obligación electrónica, 16 registros, 28 documentos, 43 notificaciones. Ley 40/2015: 38 sede, 155 transmisiones, 156 ENS/ENI. Diez días naturales sin acceso a notificación obligatoria o escogida: rechazo según art. 43.2 .

