# Tema 8. Accesibilidad, diseño universal, usabilidad y desarrollo seguro

**Programa:** accesibilidad y diseño universal, usabilidad de tecnologías, productos y servicios, confidencialidad y disponibilidad en puestos de usuario, seguridad durante el desarrollo.

## 1. Accesibilidad, inclusión y diseño universal

Accesibilidad es la posibilidad de que personas con distintas capacidades utilicen sistemas, información y servicios en condiciones adecuadas, con o sin ayudas técnicas. Afecta a discapacidad visual, auditiva, motora, cognitiva y otras situaciones permanentes, temporales o circunstanciales. Una persona con mano inmovilizada, bajo ruido ambiente o leyendo al sol puede necesitar alternativas que también benefician a personas con discapacidad. No se limita a añadir texto alternativo al final del desarrollo.

Diseño universal busca productos, entornos, programas y servicios utilizables por el mayor número de personas desde su concepción, sin requerir adaptaciones específicas siempre que sea posible. No excluye ayudas técnicas cuando sean necesarias. Los siete principios clásicos del diseño universal incluyen uso equitativo, flexibilidad, simplicidad e intuición, información perceptible, tolerancia al error, bajo esfuerzo físico y dimensiones/espacio apropiados. Ejemplo: una sede ofrece navegación mediante teclado y ratón, textos claros, documentos etiquetados, mensajes de error comprensibles, alternativas a mecanismos gestuales y posibilidad de revisar datos antes de enviar.

Usabilidad mide eficacia (alcanzar objetivo), eficiencia (recursos empleados) y satisfacción en contexto de uso. La experiencia de usuario (UX) abarca percepciones, expectativas y experiencia antes, durante y después. Accesibilidad y usabilidad se solapan pero no son idénticas. Un formulario puede cumplir contraste y teclado y, aun así, 40 campos innecesarios dificultan la tarea. Una interfaz intuitiva para usuarios videntes puede resultar inaccesible a lectores de pantalla. Inclusión considera diferencias lingüísticas, económicas, geográficas, tecnológicas y de habilidades. No se sustituye accesibilidad por la posibilidad de llamar por teléfono, si el canal digital es obligatorio o debe ser accesible.

El Real Decreto Legislativo 1/2013 regula derechos de personas con discapacidad y su inclusión social; el diseño para todas las personas y ajustes razonables forman parte de ese marco. La Directiva (UE) 2016/2102 aborda accesibilidad de sitios web y aplicaciones móviles de organismos del sector público. En España, RD 1112/2018 desarrolla obligaciones de accesibilidad en ese ámbito. La Ley 11/2023 incorpora, entre otras materias, requisitos europeos de accesibilidad de determinados productos y servicios (Directiva 2019/882); su ámbito no se confunde con el de RD 1112/2018.

## 2. Marco público, estándares y declaración

El RD 1112/2018 exige considerar accesibilidad a lo largo del diseño, gestión, mantenimiento y actualización. Su ámbito alcanza sitios y aplicaciones móviles de entidades obligadas, con exclusiones y condiciones específicas que deben comprobarse en texto consolidado: ciertos contenidos de terceros no controlados, contenidos archivados que cumplan condiciones, determinados contenidos multimedia y otros supuestos previstos. Una excepción no autoriza excluir todo el sitio si solo afecta una parte. La carga desproporcionada requiere valoración y justificación conforme a norma, no invocarla por comodidad.

El artículo 6 vincula presunción de conformidad a normas armonizadas referenciadas en DOUE. Según el Portal de Administración Electrónica, el estándar aplicable a fecha de consulta es EN 301 549 v3.2.1 (2021-03), versión española UNE-EN 301 549:2022, que incorpora requisitos web basados en WCAG 2.1 y otros requisitos para documentos no web, software y productos TIC. WCAG 2.2 existe como recomendación W3C y añade criterios de accesibilidad, pero no se debe confundir automáticamente con versión armonizada exigible. Consultar actualización oficial cuando se prepare examen o contrato.

La declaración de accesibilidad indica estado de conformidad, contenidos no accesibles, razones, alternativas cuando proceda, preparación/revisión, mecanismos de comunicación y procedimiento de aplicación. Se utiliza modelo previsto y se mantiene actualizada. RD 1112/2018 establece mecanismos para comunicar incumplimientos/problemas y solicitar información accesible, procedimientos de reclamación, unidades responsables, revisión y seguimiento. El Observatorio de Accesibilidad Web (OAW) proporciona seguimiento y herramientas. La revisión manual y con usuarios resulta necesaria incluso cuando se emplea seguimiento simplificado automático. Las contrataciones TIC deben incluir requisitos comprobables, criterios de aceptación y evidencia de conformidad, no solo una promesa comercial.

## 3. WCAG: principios y niveles

WCAG estructura accesibilidad en cuatro principios: perceptible, operable, comprensible y robusto (POUR). Cada principio contiene pautas y criterios de conformidad testables, de niveles A, AA y AAA. Para nivel AA se satisfacen los criterios A y AA aplicables, y los requisitos de conformidad sobre páginas y procesos completos. AAA añade requisitos de mayor exigencia; no es sensato afirmar nivel superior basándose en un único criterio. Las técnicas suficientes son métodos documentados, pero no necesariamente única forma de satisfacer criterio.

| Principio | Ejemplo de criterio y control |
|---|---|
| Perceptible | Texto alternativo, subtítulos, contraste y reflujo |
| Operable | Teclado, foco visible, navegación y control de tiempo |
| Comprensible | Idioma, etiquetas, errores y comportamiento predecible |
| Robusto | Nombre, rol y valor expuestos a agentes y ayudas |

Perceptible: ofrecer alternativa textual a imagen informativa, alt="" en imágenes puramente decorativas, subtítulos en video con audio, audiodescripción cuando corresponda y alternativas para medios. No transmitir un estado exclusivamente por color. Contraste de texto nivel AA (WCAG 2.1 criterio 1.4.3): al menos 4,5:1 en texto normal y 3:1 en texto grande, con excepciones. Texto grande corresponde a aproximadamente 18 pt normal o 14 pt negrita según criterio. 1.4.11 exige contraste no textual 3:1 para componentes visuales/gráficos relevantes con excepciones. El contraste se calcula (L1+0,05)/(L2+0,05), luminancias relativas mayor y menor. Negro puro sobre blanco puro resulta 21:1. L1=0,4 y L2=0,1 produce 3:1, no cumple contraste AA de texto normal.

El contenido debe permitir aumento de texto hasta 200% sin pérdida de contenido/función según criterio 1.4.4 (con excepciones) y reflujo a anchura equivalente a 320 píxeles CSS para contenido vertical según 1.4.10, sin desplazamiento bidimensional salvo elementos que lo requieren, como ciertos mapas o tablas. 1.4.12 exige tolerar ajustes de espaciado de texto específicos. No fijar altura rígida que recorte contenido al aumentar tamaño. Para información compleja, usar estructura, tablas semánticas y resúmenes adecuados.

Operable: todas las funciones deben poder utilizarse con teclado salvo las que dependan intrínsecamente de trayectoria del movimiento. No atrapar foco; en modal, gestionar foco dentro mientras está activa, ofrecer cierre y devolver foco al control disparador. Orden de foco lógico, posibilidad de saltar bloques repetidos, títulos que describen página y foco visible. Evitar destellos que superen límites de seguridad. Si hay límite temporal, permitir ajuste, ampliación o desactivación cuando aplique. Un tiempo de autenticación impone equilibrio con seguridad; justificar requisitos esenciales y ofrecer advertencia y mecanismos adecuados.

Comprensible: declarar idioma de página y cambios de idioma cuando corresponda, mantener navegación consistente, no iniciar cambios inesperados al recibir foco o cambiar selección, proporcionar etiquetas e instrucciones, detectar errores y explicarlos en texto. Para operaciones con efectos jurídicos, financieros o sobre datos, permitir reversibilidad, comprobación o revisión/confirmación en las condiciones del criterio 3.3.4. No limitar aviso a borde rojo: relacionar mensaje con campo mediante mecanismos semánticos y permitir localizar error.

Robusto: HTML semántico y nombre/rol/valor expuestos programáticamente permiten a lector de pantalla interpretar interfaz. WCAG 2.1 incluye criterio de procesamiento 4.1.1 en su versión aplicable, marcado obsoleto y retirado en WCAG 2.2; no estudiar ambas como si sus criterios fueran idénticos. WCAG 2.2 añade entre otros criterios de foco no oculto, movimientos de arrastre con alternativa, tamaño objetivo mínimo 24x24 píxeles CSS en 2.5.8 con excepciones, ayuda coherente, entrada redundante y autenticación accesible, con distintos niveles. Verificar número, nivel y excepciones directamente en recomendación.

## 4. Accesibilidad de interfaces y documentos

WAI-ARIA añade roles, estados y propiedades cuando semántica nativa no basta. La prioridad es utilizar elemento nativo adecuado. aria-label da nombre cuando no hay texto visible adecuado; aria-labelledby relaciona con otro elemento; aria-describedby añade descripción; aria-expanded anuncia si región se abre; aria-live comunica cambios dinámicos cuando procede. ARIA no implementa teclado por sí sola: un div role=button sigue necesitando comportamiento de botón. No añadir roles contradictorios a semántica nativa. aria-hidden no debe ocultar un control enfocable a tecnología de asistencia.

```html
<label for="correo">Correo electrónico</label>
<input id="correo" name="correo" type="email"
       aria-describedby="ayuda" required>
<p id="ayuda">Introduce una dirección válida.</p>
<div id="resultado" role="status"></div>
<button type="submit">Guardar</button>
```

En caso de error, actualizar mensaje, marcar aria-invalid="true" y asociarlo; al corregir, quitar estado incorrecto. role=status permite anuncio no intrusivo de estado. No anunciar cada pulsación si genera ruido. Un lector puede leer por encabezados, enlaces o landmarks; el orden del DOM debe concordar con orden visual. En una tabla grande se definen encabezados claros. Las imágenes complejas necesitan descripción suficiente en contexto y no un alt kilométrico sin estructura.

Un PDF accesible no se logra solo justificando texto ni con OCR. Necesita texto seleccionable, estructura etiquetada, orden de lectura, idioma, títulos, marcadores cuando proceda, alternativas a imágenes, tablas con encabezados y formularios correctamente etiquetados. PDF/UA (familia ISO 14289) establece requisitos para PDF accesible; un PDF basado en imágenes escaneadas sin capa textual obliga a OCR y revisión humana; incluso con OCR puede no tener estructura. El generador de documentos debe seleccionar herramientas capaces de producir etiquetas y comprobarlas. Documentos Word/ODF requieren estilos semánticos, alternativas y comprobación de accesibilidad antes de exportar. No declarar conformidad sin prueba.

Las pruebas automáticas (axe, herramientas de navegador, observatorio) encuentran incidencias detectables por reglas, como ausencia de nombre o posibles problemas de contraste, pero no evalúan correctamente calidad de alt, orden lógico, claridad de instrucciones ni completitud de flujo. Prueba manual: recorrer con Tab/Shift+Tab/Enter/Espacio y flechas según widget, comprobar foco, zoom 200%, reflujo, lector NVDA/VoiceOver/Orca según plataforma y texto alternativo. Evaluar estados dinámicos, mensajes, autenticación, confirmación y error. Usuarios reales y pruebas con ayudas técnicas revelan problemas que una lista no cubre.

## 5. Usabilidad y experiencia de usuario

ISO 9241-11 relaciona usabilidad con eficacia, eficiencia y satisfacción en contexto. El diseño centrado en personas (familia ISO 9241-210) investiga usuarios, tareas y entorno, identifica requisitos, produce diseños y evalúa iterativamente. Entrevistas, observación y análisis de registros identifican necesidades; prototipos de baja fidelidad validan estructura; pruebas de tareas revelan dónde se pierde usuario. No confundir preferencias declaradas con capacidad de completar tarea.

Las heurísticas de Nielsen proporcionan guía: visibilidad del estado, correspondencia con mundo real, control y libertad, consistencia, prevención de errores, reconocimiento antes que recuerdo, flexibilidad/eficiencia, diseño sencillo, recuperación ante errores y ayuda/documentación. Se evalúan concretamente: tras enviar solicitud mostrar «recibida» solo si servidor confirmó; impedir doble envío accidental mediante clave de idempotencia; permitir revisar antes de presentación; usar vocabulario administrativo explicado; ofrecer ayuda en contexto.

Ejemplo de prueba: diez participantes intentan encontrar y descargar justificante, ocho completan sin ayuda. Eficacia de éxito 80%. Tiempo mediano de quienes completan 95 s; dos abandonos deben documentarse y no ocultarse al calcular tiempo. Número de errores y satisfacción recogida por instrumento apropiado completan evaluación. Probar con diversidad de dispositivos y capacidades; no generalizar resultados de una muestra mínima a toda la población. Una métrica de clics por sí sola no indica facilidad ni accesibilidad.

## 6. Seguridad de información en el puesto de usuario

Confidencialidad implica acceso autorizado; integridad que datos y funciones no se alteren indebidamente; disponibilidad que estén accesibles cuando se necesitan. Autenticidad y trazabilidad complementan CIA; el ENS (RD 311/2022) incluye además conservación y requisitos relacionados en su ámbito. Amenaza es posible causa de daño; vulnerabilidad debilidad; riesgo combina probabilidad y consecuencias según método. Un portátil robado es evento, no disponer de cifrado una vulnerabilidad, exposición de datos consecuencia. Cifrado reduce exposición, pero una sesión desbloqueada puede mostrar datos aun con disco cifrado.

Controles preventivos: inventario y configuración segura, mínimo privilegio, separación cuenta administrativa y ordinaria, parches, firewall, protección endpoint, bloqueo automático, MFA, cifrado de disco, políticas de aplicaciones y dispositivos externos, protección de correo/navegación. Contraseñas únicas y gestores autorizados, no reutilizar credenciales; MFA resistente a phishing cuando disponible. Evitar guardar expedientes en nubes personales y soportes sin permiso. Filtros de pantalla y escritorio limpio protegen confidencialidad física. DLP puede detectar salidas no autorizadas, con gobernanza y proporcionalidad.

Controles de disponibilidad: copias de seguridad/versionado de información autorizada, redundancia de recursos, procedimientos de soporte, actualizaciones probadas, recuperación y alternativa de acceso. RPO es pérdida máxima de datos tolerada expresada en tiempo; RTO tiempo objetivo de recuperación. Si RPO 4 h, respaldo diario por sí solo normalmente no satisface aunque la restauración tarde 20 minutos. Backup y sincronización no son sinónimos: borrar/cifrar puede propagarse a sincronización. Necesitar versiones protegidas y pruebas de restauración. En endpoint corporativo, mantener datos en almacenamiento autorizado evita dependencia del único disco local.

Ante sospecha de phishing, no introducir credenciales ni abrir adjuntos, reportar por canal establecido y preservar evidencias; ante malware seguir procedimiento de aislamiento y comunicación, no borrar registros ni improvisar. El soporte remoto requiere autorización, trazabilidad y herramientas corporativas; verificar identidad del solicitante, usar acceso temporal de mínimo privilegio y no pedir contraseñas de usuario. La privacidad se integra con RGPD/LOPDGDD: minimización, privacidad desde diseño y control de finalidad.

## 7. Seguridad en ciclo de desarrollo

La seguridad debe incorporarse desde requisitos hasta retirada del sistema. Amenazas se analizan mediante flujos de datos, activos, fronteras de confianza y escenarios. STRIDE clasifica suplantación, manipulación, repudio, divulgación, denegación de servicio y elevación de privilegios. El análisis prioriza riesgos y controles verificables. NIST SSDF SP 800-218 propone preparar organización, proteger software, producir software bien asegurado y responder a vulnerabilidades. OWASP ASVS sirve para requisitos verificables de seguridad de aplicaciones; OWASP Top 10 presenta categorías de riesgo, no certificación ni checklist exhaustiva. La versión 2025 debe distinguirse de listas previas; consultar fuente oficial.

Los controles fundamentales son autenticación robusta, autorización de mínimo privilegio y por objeto, validación de entradas, parametrización de SQL, codificación contextual de salida, protección CSRF, sesiones seguras, cifrado en tránsito y persistencia de datos sensibles según riesgo. Hash criptográfico no es cifrado reversible. Contraseñas se almacenan mediante función de derivación adecuada, sal aleatoria y parámetros de coste, por ejemplo Argon2id según política y biblioteca; no mediante SHA-256 simple ni cifrado reversible ordinario.

SQL injection aparece al interpretar datos como instrucciones. Evitar concatenación, parametrizar y reducir permisos. XSS se produce al ejecutar contenido no confiable como script; escapar por contexto, preferir textContent y HTML seguro si se admite formato, CSP como defensa adicional. CSRF induce envío autenticado no deseado; tokens antifalsificación, SameSite y validación de origen en contextos adecuados. SSRF hace que servidor acceda a destinos no previstos; usar listas de destinos, controles de red y evitar confiar en redirecciones arbitrarias. Control de acceso roto aparece cuando se consulta objeto ajeno cambiando identificador; verificar permisos cada solicitud. Una ruta no publicada no es control de acceso.

Carga de archivos: validar tamaño, extensión y contenido real de acuerdo con finalidad, renombrar desde servidor, almacenar fuera de ejecución directa, aplicar análisis y permisos, evitar rutas proporcionadas por cliente. Deserialización de objetos no confiables puede inducir comportamiento o consumo no previsto; usar formatos sencillos y esquemas permitidos. Limitar tiempo, memoria, tamaño y tasa para proteger disponibilidad. Fallar de forma segura: si autorización no puede verificarse, denegar en vez de conceder por defecto.

En DevSecOps integrar SAST (análisis de código/artefactos no ejecutados), DAST (pruebas dinámicas sobre aplicación en entorno autorizado), SCA (dependencias y licencias/vulnerabilidades), detección de secretos, revisión de configuración, pruebas de seguridad y firma/procedencia de artefactos. Las alertas necesitan priorización por exposición y explotabilidad, no ignorarlas ni interpretar ausencia como seguridad. SBOM lista componentes/versiones; no demuestra que estén corregidos. Si dependencia vulnerable, identificar sistemas afectados, evaluar actualización, probar y desplegar, monitorizar y documentar excepción temporal si imprescindible. Una vulnerabilidad se corrige también en rama y artefacto distribuidos, no solo en código principal.

## 8. Caso práctico de revisión conjunta

Una sede ofrece solicitud con CAPTCHA visual sin alternativa, menú inaccesible por teclado, mensajes en rojo sin texto, token de acceso expuesto en almacenamiento de navegador, endpoint que devuelve expedientes de cualquier unidad y una única copia local de justificantes. Problemas: accesibilidad perceptible/operable/comprensible; autenticación y persistencia inseguras; autorización por objeto; falta resiliencia. Priorizar el acceso indebido y riesgo de pérdida, corregir diseño y validar todo el flujo.

Solución: autenticación accesible y alternativas compatibles con política, menú nativo con foco, mensajes textuales asociados; sesión protegida según modelo, verificación de unidad y rol en servidor, DTO mínimo; almacenamiento autorizado, backups probados y recuperación; revisión manual y automática. Criterios de aceptación: usuario solo con teclado completa solicitud; lector anuncia errores; consulta de expediente ajeno rechazada aun con ID conocido; prueba de caída demuestra recuperación dentro del objetivo. Evidencias se documentan sin exponer datos reales.

## 9. Autoevaluación razonada

- ¿AA implica todos los A aplicables? Sí.
- ¿Contraste AA normal 3:1 es suficiente? No; normalmente 4,5:1.
- ¿WCAG 2.2 sustituye automáticamente norma armonizada? No, verificar referencias oficiales.
- ¿ARIA da automáticamente interacción de teclado? No.
- ¿Qué significa RPO? Pérdida máxima de datos tolerada expresada como tiempo.
- ¿Una copia sincronizada siempre es backup? No, puede propagar modificaciones.
- ¿SAST analiza aplicación en ejecución? No, eso caracteriza DAST.
- ¿Autorizar por objeto es necesario si usuario inició sesión? Sí.
- ¿Un PDF con texto seleccionable es automáticamente accesible? No, requiere estructura y otras comprobaciones.

## Laboratorio. Auditoría de accesibilidad y amenazas

### Inventario de tareas y escenarios

Una sede tiene inicio, autenticación, consulta de expediente, formulario de aportación documental y descarga de justificante. La auditoría selecciona muestra representativa de páginas y estados, incluye procesos completos desde acceso a confirmación, no solo portada. Se registran navegador, herramienta de asistencia, fecha y versión. Para cada hallazgo se indica pantalla, criterio, evidencia, impacto, pasos y propuesta. La conformidad se evalúa con conjunto aplicable de requisitos y método autorizado; una nota automática 98/100 no es declaración de conformidad.

Prueba de teclado: abrir menú con Tab y Enter, navegar opciones, cerrar con Escape si el patrón lo prevé; el foco no desaparece ni pasa detrás de modal. En modal que confirma acción, nombre accesible y texto explican efecto, botón cancelar disponible, foco inicial razonable y retorno al disparador al cerrar. Para una acción destructiva puede enfocarse opción menos peligrosa según diseño. Sin ratón completa la operación. Verificar indicador de foco y no oculto por cabecera fija o banners; reexaminar al 200% zoom.

Prueba de lector: recorrer encabezados; si hay tres h1 meramente decorativos y saltos arbitrarios, revisar estructura; formularios deben anunciar etiqueta, requerido y error cuando corresponde. Iconos de estado con alt "icono.jpg" no comunican significado; iconos puramente decorativos se ocultan a árbol accesible, los informativos requieren nombre. Un botón de solo icono de lupa necesita nombre «Buscar», no solo tooltip invisible al teclado. El idioma de un documento en valenciano puede marcarse lang="ca-valencia" conforme a etiqueta lingüística adecuada y texto español lang="es"; importante que lector pronuncie contenido apropiadamente cuando lo soporte.

### Contraste, reflujo y alternativas

Se analizan tres pares hipotéticos de luminancia: blanco 1 vs fondo 0,1 produce 1,05/0,15=7:1; texto con 0,25 sobre blanco produce 1,05/0,30=3,5:1 (falla AA de texto normal, cumple texto grande si aplican criterios ordinarios); fondo 0,2 frente a borde 0,44 da 0,49/0,25=1,96:1, no cumple 3:1 para elemento visual que requiere contraste. No estimar por nombre de color. En interfaz con estados verde/rojo, acompañar con texto «Correcto»/«Error» y semántica. En gráfica de barras, usar etiquetas/valores y patrones además de colores.

A 320 px CSS, una tabla de 14 columnas puede necesitar desplazamiento bidimensional por naturaleza, pero menú, botones, campos y texto circundante deben refluir. Ofrecer vista compacta o tabla accesible con encabezados si es viable. No ocultar columnas esenciales solo para cumplir ancho. Para PDF con tabla compleja, etiquetar y probar orden de lectura, ofrecer formato HTML/CSV pertinente como complemento, sin afirmar automáticamente que alternativa exime obligaciones.

### Amenazas y controles por frontera

Activos: credenciales, expedientes, justificantes, servicio de consulta y registro de auditoría. Fronteras: dispositivo usuario, Internet, gateway, aplicación, BD, proveedor externo de firma, almacén PDF. Para cada una se plantea STRIDE. Suplantación: sesión robada; control MFA, expiración y cookies seguras. Manipulación: parámetro de unidad alterado; validar contra identidad y reglas de servidor. Repudio: usuario niega envío; auditoría con hora fiable, correlación y protección, sin suponer que un simple log prueba voluntad jurídica. Divulgación: documento ajeno; control por objeto y DTO mínimo. Denegación: carga excesiva; límites, colas, protección y recuperación. Elevación: usuario intenta función admin; autorización central de mínimo privilegio y pruebas.

En evaluación de riesgo, ejemplo cualitativo: probabilidad media y impacto alto por acceso a expedientes de terceros produce prioridad significativa conforme a matriz de organización. No usar cifra falsa de probabilidad exacta. Registrar responsable, medidas, riesgo residual y fecha de revisión. Un control que reduce impacto como cifrado de backup no evita pérdida por borrado; incluir disponibilidad separadamente. El desarrollo seguro presenta controles en requisito, diseño, implementación, pruebas y operación.

### Verificación de controles en un entorno autorizado

Caso de acceso: usuario A pertenece a unidad 1 y expediente 10; usuario B unidad 2 expediente 20. A consulta 10, éxito; A intenta 20, denegación según política; anónimo intenta 10, rechazo; A intenta modificar 10 sin permiso de edición, rechazo; administrador con permiso específico actúa y deja evidencia. Se comprueba no solo código HTTP sino que datos y estado no se filtren/modifiquen bajo rechazo. Pruebas sobre API de pruebas, no contra sistemas reales sin autorización.

Caso de entrada: probar texto con apóstrofos, caracteres internacionales, longitud máxima y superior, datos de tipo inesperado y ausencia de campo. Consultas parametrizadas deben almacenar o buscar texto permitido sin reinterpretar instrucciones. Pruebas de XSS se realizan mediante strings inocuas y verificación de renderizado literal; no insertar HTML no confiable como activo. Caso de indisponibilidad: simular servicio externo caído y comprobar timeout, estado de espera, reintento controlado y mensaje accesible; no mostrar formulario bloqueado indefinidamente.

Caso de secretos: revisar que token no aparece en commit, logs ni respuesta; si se expone, revocar/rotar y evaluar alcance. Eliminarlo de última versión no revoca copias anteriores. Caso de restauración: recuperar respaldo de entorno de pruebas, verificar recuentos, integridad, acceso legítimo y tiempo. Si RTO objetivo 1 h y RPO 2 h, backup más reciente de hace 45 min y restauración en 35 min cumplen objetivos bajo esas condiciones, pero prueba debe incluir configuración y dependencias, no solo base de datos. El riesgo real se reevalúa periódicamente.


## Profundización. Protección de puestos, requisitos y evidencias

### Clasificación y ciclo de información

Un puesto de usuario no solo contiene archivos visibles: caché de navegador, adjuntos temporales, historial, logs, portapapeles, thumbnails, credenciales de sesión, copias locales y documentos recientes pueden contener información. La clasificación determina medidas y acceso. Un expediente con datos sensibles no debe exportarse a carpeta de descargas compartida ni enviarse por correo indiscriminadamente. El cifrado completo de disco protege almacenamiento apagado/bloqueado conforme a configuración, no la información a la que accede sesión comprometida. El cifrado de archivo y permisos complementan por finalidad. El uso de dispositivos extraíbles debe ajustarse a políticas; no asumir que antivirus por sí solo evita filtración.

En la retirada de equipo, revocar identidad del dispositivo, retirar certificados/tokens, realizar borrado seguro según soporte y procedimiento y gestionar inventario. En SSD, sobrescribir archivo individual no garantiza que todas copias internas se eliminen; usar métodos validados de saneamiento, borrado criptográfico cuando sea apropiado o destrucción controlada según política. Los respaldos se conservan según retención y protección; retirar dato de producción no implica borrado instantáneo en todas las copias, debe existir procedimiento. No eliminar información administrativa sin base de conservación y autorización.

Mínimo privilegio exige permisos de trabajo y roles temporales para administración. Separación de funciones evita que quien crea solicitud apruebe también si procedimiento lo prohíbe. La revisión de permisos detecta cuentas de baja, grupos antiguos y privilegios heredados. Acceso remoto usa canal seguro, MFA, registro y alcance definido; comprobar consentimiento/avisos para soporte, evitar enviar contenido sensible por canales personales. Un usuario con rol de soporte no debe leer todos archivos simplemente porque puede administrar equipo. El control de identidad y acceso se combina con proceso organizativo.

### Arquitectura de seguridad y decisiones de desarrollo

Defensa en profundidad utiliza controles independientes: validación, autorización, consultas parametrizadas, aislamiento de red, cifrado, logging, detección y recuperación. Si un control falla, otro limita impacto. Fail-safe defaults deniega sin autorización explícita. Segregación de redes reduce alcance de compromiso, pero no se confía en usuario por estar dentro de red interna. Zero Trust se orienta a verificar explícitamente, mínimo privilegio y asumir posibilidad de compromiso; no es producto único. Principio de economía de mecanismos favorece diseños simples y revisables. La minimización reduce datos innecesarios y superficie.

Ejemplo de flujo: servidor recibe token, verifica proveedor y audiencia, determina identidad, evalúa permiso de objeto, valida transición y utiliza transacción. Si el directorio de permisos no está disponible, un cache de autorización con TTL y revocación diseñado explícitamente puede mantener operación según riesgo; no «permit all». Una decisión de disponibilidad y seguridad se documenta. Para operaciones de alto riesgo puede exigirse autenticación reciente o segundo factor reforzado según política; para usuario con tecnología de asistencia debe existir método accesible compatible.

Se registran eventos de autenticación, cambios de rol, acceso a recursos críticos, modificaciones y rechazos, con hora sincronizada y trazabilidad. No registrar contraseña, token, DNI completo ni cuerpo sensible si no es necesario. Logs se protegen contra modificación y acceso; establecer retención, monitoreo y alertas. Distinguir auditabilidad de observabilidad de rendimiento: un tracing detallado puede exponer datos si no hay filtros. Cada requisito de seguridad tiene prueba/evidencia: control de acceso (matriz de tests), cifrado (configuración y verificación de certificados), backup (registro restauración), actualizaciones (inventario de versiones y tiempos), accesibilidad (revisión técnica y de tareas).

### Documentos generados por aplicaciones

La accesibilidad se extiende a documentos producidos por procedimientos. Si un sistema genera un justificante PDF a partir de plantilla, incluir idioma, encabezados, etiquetado y orden, texto real y códigos con alternativa comprensible. Un QR puede complementar, no ser único medio para verificar si hay código textual accesible. Para firma digital, distinguir validez criptográfica y accesibilidad documental: firmar no añade automáticamente etiquetas, y editar tras firma puede invalidarla. Se debe generar documento accesible antes de firma con controles adecuados. Un escaneo histórico puede necesitar alternativa accesible o tratamiento conforme al ámbito y excepciones RD 1112/2018; revisar alcance, no declarar exclusión general.

Un procedimiento de solicitud de información accesible no se resuelve simplemente con un enlace al mismo documento inaccesible. Registrar solicitud, comprobar alcance y responder por canal apropiado conforme a norma y plazo aplicable. La declaración de accesibilidad no es publicidad; reconoce limitaciones y alternativas, mecanismos y revisión. Una auditoría detecta problemas y se priorizan según bloqueo de tarea y severidad; no dejar críticos solo porque afectan pocas páginas. Combinar corregir plantilla común con contenido específico, añadir pruebas de regresión para no reproducir fallos.


**Fuentes:** [RD 1112/2018](https://www.boe.es/buscar/act.php?id=BOE-A-2018-12699); [estándares PAe](https://administracionelectronica.gob.es/estrategias/accesibilidad/implantacion-rd-1112-2018/estandares-aplicacion); [WCAG 2.1](https://www.w3.org/TR/WCAG21/); [WCAG 2.2](https://www.w3.org/TR/WCAG22/); [WAI-ARIA](https://www.w3.org/TR/wai-aria/); [ENS](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191); [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final); [OWASP Top 10](https://owasp.org/projects/top-ten/); [OWASP ASVS](https://asvs.owasp.org/).
