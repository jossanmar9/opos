# Tema 6. Sociedad de la información, identidad y firma electrónica

**Programa:** sociedad de la información; identidad y firma electrónica, régimen jurídico; DNI electrónico; Agenda Digital para España.

## 1. Sociedad de la información

Las tecnologías de información y comunicaciones permiten crear, procesar, compartir y reutilizar información a escala. En la Administración, su valor no reside únicamente en digitalizar formularios: permite interoperabilidad, servicios proactivos, trazabilidad, acceso remoto y simplificación de procedimientos. También genera riesgos de exclusión digital, dependencia tecnológica, concentración de datos, ciberataques y usos discriminatorios.

La Ley 34/2002 (LSSI) regula servicios de la sociedad de la información y contratación electrónica. Se consideran, en términos legales, servicios prestados normalmente a título oneroso, a distancia, por vía electrónica y a petición individual del destinatario, incluyendo actividades económicas financiadas indirectamente. La norma aborda información general del prestador, contratación electrónica, comunicaciones comerciales, obligaciones de determinados intermediarios y régimen sancionador. No todos los servicios públicos electrónicos son por sí mismos servicios económicos sujetos a LSSI.

La contratación electrónica tiene validez cuando concurren requisitos generales; no es necesario acuerdo previo sobre empleo de medios electrónicos. La LSSI establece obligaciones de información antes y después del contrato y reglas para comunicaciones comerciales. Las cookies y dispositivos de almacenamiento o acceso a información del equipo del usuario requieren consentimiento informado salvo supuestos técnicos exceptuados por art. 22.2.

## 2. Identidad, autenticación, firma y autorización

| Concepto | Pregunta que responde |
|---|---|
| Identificación | ¿Quién declara ser el sujeto? |
| Autenticación | ¿Puede demostrarlo mediante credencial? |
| Autorización | ¿Qué puede hacer tras autenticarse? |
| Firma electrónica | ¿Cómo vincula identidad y voluntad al documento? |
| Sello electrónico | ¿Cómo acredita origen e integridad una persona jurídica? |
| Sello de tiempo | ¿Cómo se vinculan datos a una fecha y hora? |

Los factores de autenticación son conocimiento (contraseña/PIN), posesión (tarjeta o llave) e inherencia (biometría). MFA combina factores independientes; dos contraseñas no son dos factores. Un certificado digital vincula datos de validación con una identidad conforme a la política del prestador. No contiene necesariamente la clave privada; esta debe permanecer bajo control autorizado.

La criptografía asimétrica usa pares de claves. Para firmar se calcula resumen criptográfico del documento y se genera firma con clave privada; la validación usa clave pública, documento original, cadena de confianza y comprobaciones de vigencia, revocación y políticas. Cambiar documento invalida integridad de la firma. Firmar no cifra por defecto el documento; la confidencialidad requiere mecanismo de cifrado independiente.

## 3. Régimen jurídico: eIDAS

El Reglamento (UE) 910/2014 (eIDAS) armoniza identificación electrónica y servicios de confianza. El Reglamento (UE) 2024/1183 lo modifica para establecer marco europeo de identidad digital, incluida cartera europea de identidad digital. La Ley 6/2020 complementa eIDAS en España y deroga la antigua Ley 59/2003. Conviene estudiar definiciones y efectos jurídicos del texto consolidado.

| Firma | Requisitos esenciales |
|---|---|
| Electrónica | Datos asociados a otros datos utilizados por firmante para firmar |
| Avanzada | Vinculada de forma única, identifica, bajo control del firmante con alto nivel de confianza y detecta cambios posteriores |
| Cualificada | Avanzada, creada con dispositivo cualificado y basada en certificado cualificado |

No puede negarse efecto jurídico o admisibilidad como prueba a una firma por ser electrónica o no cualificada. La cualificada tiene efecto equivalente a firma manuscrita en eIDAS. Ello no significa que toda firma no cualificada carezca de validez. La identificación electrónica en eIDAS tiene niveles bajo, sustancial y alto; no corresponden automáticamente a categorías ENS básica, media y alta.

Los sellos electrónicos se vinculan a personas jurídicas, acreditando origen e integridad. El sello de tiempo cualificado se beneficia de presunción de exactitud de fecha/hora e integridad de datos vinculados. Otros servicios de confianza incluyen entrega electrónica certificada, autenticación de sitios web, conservación y, tras reforma eIDAS, nuevos servicios como acreditaciones electrónicas de atributos y archivo electrónico. Los prestadores cualificados cumplen requisitos específicos, supervisión y figuran en listas de confianza.

Los certificados tienen períodos de validez y pueden ser revocados; la validación puede consultar listas CRL o protocolo OCSP. Los formatos habituales de firma son CAdES (estructuras CMS), XAdES (XML), PAdES (PDF) y contenedores ASiC. Una firma con sello temporal y evidencias de validación permite preservar verificabilidad a largo plazo conforme a perfiles y conservación adecuada.

## 4. Ley 39/2015 y firma en procedimientos

La Ley 39/2015 distingue sistemas de identificación (art. 9) y firma (art. 10), incluyendo sistemas basados en certificados cualificados de firma o sello y otros admitidos con requisitos legales. La regla del art. 11 es suficiente identificación para actuaciones ordinarias. Se requiere firma para formular solicitudes, presentar declaraciones responsables o comunicaciones, interponer recursos, desistir de acciones y renunciar a derechos.

Las Administraciones pueden usar sello electrónico y código seguro de verificación para actuaciones administrativas automatizadas (Ley 40/2015, arts. 41-42). Para actuaciones del personal, se emplean sistemas de firma del titular del órgano o empleado público conforme art. 43. El CSV permite cotejar autenticidad de copia mediante acceso a sede, no significa que el documento deba quedar accesible públicamente sin control cuando contenga datos protegidos.

La cartera europea de identidad digital permite acreditar identidad y atributos de forma interoperable y selectiva, conforme a eIDAS modificado. No debe confundirse con una mera fotografía de un documento ni con una contraseña compartida; su implantación y aceptación siguen disposiciones y plazos europeos.

## 5. DNI electrónico

El DNI acredita identidad y datos personales, incluida nacionalidad española en los términos normativos. El Real Decreto 255/2025 regula el DNI en versiones física y digital y deroga al RD 1553/2005. La Dirección General de la Policía se ocupa de expedición en los términos previstos. El DNIe físico incorpora chip y certificados para autenticación y firma cuando proceda. Sus claves privadas quedan protegidas en dispositivo; el acceso exige PIN y condiciones de uso.

Debe distinguirse la vigencia del documento y la de sus certificados, que pueden caducar antes. El portal oficial del DNIe publica procedimientos de renovación, desbloqueo y actualización. Con carácter general, la validez del documento varía según edad (dos años para menores de cinco; cinco entre cinco y menos de treinta; diez entre treinta y menos de setenta; permanente a partir de setenta), con excepciones normativas. La versión digital del DNI tiene sus propios supuestos y fases de aceptación regulados; no presumir equivalencia universal de una captura de pantalla.

Ejemplo de soporte: si un usuario puede leer el DNI pero falla la firma, comprobar lector, controladores/middleware, certificados y estado de PIN, reloj del sistema, compatibilidad del navegador o cliente de firma; no solicitar nunca transmisión de PIN ni clave privada. Si el certificado está revocado, no resolver ignorando comprobación de confianza.

## 6. Agenda Digital para España

La Agenda Digital para España de 2013 fue marco de políticas de TIC, conectividad, economía digital, administración electrónica, confianza digital, investigación y competencias. España Digital 2025 y su actualización España Digital 2026 continúan y reorganizan objetivos de transformación digital. Distinguir iniciativas por periodo: no memorizar indicadores de una agenda histórica como si fueran metas actuales.

La estrategia incluye conectividad y despliegue de redes, capacitación, ciberseguridad, digitalización de empresas y Administraciones, economía del dato, inteligencia artificial y servicios digitales. Se relaciona con la Década Digital europea y sus objetivos de competencias, infraestructuras, digitalización empresarial y servicios públicos. En sector público se materializa mediante plataformas comunes, atención multicanal, automatización, accesibilidad y gestión segura del dato.

## 7. Infraestructura de confianza e identidad digital: funcionamiento y régimen

### Servicios electrónicos y obligaciones de prestadores

La LSSI se aplica a prestadores establecidos en España y contempla supuestos relativos a quienes prestan desde otros territorios conforme a reglas de ámbito. Un servicio de sociedad de información se presta habitualmente a distancia, por vía electrónica, a petición individual y con actividad económica, incluso si destinatario no paga directamente (por ejemplo, servicio financiado por publicidad). Conversación telefónica vocal, servicios sin tratamiento electrónico o difusión televisiva tradicional no se convierten automáticamente en servicios a petición individual. Distinguir LSSI de regulación de protección de datos, consumo, propiedad intelectual y Reglamento europeo de Servicios Digitales, que pueden resultar aplicables conjuntamente bajo sus propios ámbitos.

El art. 10 LSSI exige hacer accesible información general del prestador, como denominación, domicilio, contacto, datos registrales y fiscales y otros previstos según actividad; los precios informados deben incluir claridad sobre impuestos y gastos aplicables. Las comunicaciones comerciales deben poder identificarse y señalar remitente en términos de ley; el art. 21 prohíbe envíos publicitarios por correo u otro medio equivalente no solicitados o autorizados con excepción legal para relación contractual previa, datos obtenidos lícitamente y productos o servicios similares propios, siempre con mecanismo sencillo y gratuito de oposición. No confundir ese supuesto con permiso para vender bases de contactos a terceros. Los dispositivos de almacenamiento y acceso a información del equipo terminal requieren información y consentimiento salvo operaciones necesarias para transmisión o servicio expresamente solicitado, como ciertas cookies técnicas. Consentimiento no se presume por mera navegación si no cumple condiciones legales aplicables.

Los contratos electrónicos producen efectos previstos en ordenamiento si concurren consentimiento y requisitos necesarios. El art. 27 establece información previa, entre ella trámites para celebrar contrato, archivo del documento electrónico y accesibilidad, medios para identificar y corregir errores y lengua; art. 28 confirmación de recepción de aceptación en supuestos regulados. Se contemplan excepciones y normas de lugar de celebración; preservar pruebas de contratación requiere guardar versión de condiciones aceptadas, evidencias y plazos adecuados, no solo una fecha en una tabla editable. Las personas consumidoras tienen además protección de normativa específica.

### Infraestructura de clave pública y validación

Una PKI integra autoridades de certificación, políticas, procedimientos de registro, emisión, distribución, suspensión/revocación y validación de certificados. La autoridad de registro comprueba identidad y atributos conforme a política; la autoridad de certificación firma certificados con su clave privada. El certificado X.509 contiene campos como sujeto, emisor, número de serie, período de validez, clave pública y extensiones (usos de clave, restricciones, nombres alternativos). La firma del emisor permite verificar integridad del certificado y vinculación bajo confianza establecida. Un certificado raíz es ancla de confianza configurada; los intermedios encadenan emisor con raíz. No basta que certificado esté firmado por alguien: el validador ha de confiar en cadena y propósito, verificar algoritmos, fechas, revocación, restricciones y políticas.

Un par de claves sirve a determinadas operaciones. Firmar consiste en generar evidencia criptográfica mediante clave privada y datos o representación hash según algoritmo; verificar es comprobar con clave pública. Cifrado de clave pública permite, en esquemas compatibles, proteger datos para destinatario poseedor de clave privada; en sistemas híbridos se combina con clave simétrica por eficiencia. No todos algoritmos de firma sirven para cifrar ni al contrario. Hash criptográfico convierte entrada arbitraria en resumen de longitud fija y procura resistencia a preimagen y colisiones; no permite recuperar documento y no prueba identidad sin mecanismo adicional. HMAC usa secreto compartido para integridad y autenticidad entre quienes lo poseen, no ofrece mismas propiedades probatorias de firma asimétrica porque cualquiera con secreto puede producir valor. Un documento firmado puede ser perfectamente legible.

Revocación informa de pérdida de validez antes de caducidad, por compromiso de clave, cese u otras causas de política. CRL es lista firmada con números de serie revocados y fechas; OCSP consulta estado de certificado bajo protocolo. Un servicio de validación puede utilizar evidencias archivadas, listas de confianza y tiempo de validación. Certificado caducado al consultar no implica automáticamente que toda firma creada antes de caducidad sea inválida. La validación a fecha de firma requiere evidencia de existencia en ese momento, estado de certificado y algoritmos/políticas aceptados. Un sello de tiempo asocia huella a instante firmado por servicio de confianza; no acredita por sí voluntad de una persona. Firma a largo plazo incorpora evidencias de certificación y tiempo y puede añadir nuevos sellos antes de obsolescencia criptográfica. PAdES es adecuado para PDF, XAdES para XML, CAdES para CMS; contenedores ASiC pueden reunir varios objetos y firmas. Distinguir firma envuelta, envolvente y separada: según formato, firma está dentro del documento, engloba datos o se conserva aparte y necesita original exacto.

### Identificación europea y servicios de confianza

eIDAS distingue prestadores y servicios cualificados de no cualificados. La calificación requiere evaluación y supervisión conforme al Reglamento; las listas nacionales de confianza identifican servicios con estatus cualificado. No equivale a que cualquier certificado de sitio HTTPS sea certificado cualificado de firma. La firma de persona física manifiesta acción del firmante, mientras sello de persona jurídica aporta presunción para origen e integridad en servicios cualificados; un sello no sustituye automáticamente voluntad personal requerida por procedimiento. Los servicios de entrega electrónica certificada aportan evidencias del envío y recepción y, en versión cualificada, presunciones previstas por eIDAS. El sello de tiempo cualificado asegura precisión temporal e integridad de vínculo de datos en términos normativos. Autenticación de sitio web vincula sitio con información identificativa conforme al certificado; el uso de TLS por sí solo no asegura aprobación de negocio ni ausencia de fraude.

La reforma eIDAS 2 (Reglamento 2024/1183) configura la cartera europea de identidad digital para facilitar identificación, presentación de datos personales de identificación y atributos, y firma electrónica conforme a marco. La divulgación selectiva busca revelar solo atributos necesarios, por ejemplo acreditar mayoría de edad sin difundir fecha completa cuando no se requiere. Las partes usuarias de cartera tienen obligaciones dentro del Reglamento, que se desarrolla mediante actos de ejecución y calendarios. No confundir cartera con autenticación de un proveedor comercial general ni con depósito público ilimitado de datos. Los niveles bajo, sustancial y alto se vinculan a confianza en identidad y mecanismos según Reglamento de Ejecución 2015/1502, no a categoría del sistema de información ENS.

La Ley 6/2020 complementa eIDAS sobre efectos probatorios, verificación de identidad, vigencia de certificados, actuación de prestadores y supervisión, entre otros. El art. 3 regula efectos jurídicos de documentos electrónicos en conexión con legislación procesal. Los prestadores cualificados cuentan con obligaciones específicas de conservación, seguridad y responsabilidad según normas. Una firma avanzada no se vuelve cualificada únicamente por utilizar certificado cualificado si no cumple el requisito de dispositivo cualificado. La validez probatoria se distingue de admisión por un trámite concreto: Administración establece sistemas admitidos conforme a arts. 9 y 10 Ley 39/2015 y normas correspondientes.

### DNI físico y versión digital

RD 255/2025 regula naturaleza, funciones, expedición, validez, renovación y versión digital de DNI. La Dirección General de Policía gestiona expedición; el documento identifica a persona titular y acredita nacionalidad española en términos de norma. La versión física contiene elementos de seguridad y soporte para funciones electrónicas conforme a características y condiciones. El DNI es obligatorio desde los catorce años para españoles residentes en España y para residentes en extranjero que se trasladen por tiempo no inferior a seis meses según regulación. Es personal e intransferible, y su titular debe custodiarlo y comunicar sustracción o extravío en términos previstos. La vigencia del documento y vigencia de certificados son diferentes; documentación oficial de DNIe informa de actualización y puntos de expedición. La versión digital se realiza con infraestructura gestionada por Policía y dispositivo móvil, con pruebas de identidad conforme a procedimiento y efectos previstos; comprobar calendarios y alcance de aceptación, sin asumir que una copia fotográfica tiene equivalencia. La identificación presencial mediante versión digital no equivale automáticamente a firma digital de documentos.

Caso de soporte: una persona puede autenticarse en sede con certificado y no firmar una solicitud. Verificar diferencia entre certificado de autenticación y firma, compatibilidad del cliente y navegador, política aceptada por sede, cadena y red hacia servicios de validación. Probar documento no sensible y comprobar reloj del equipo. No pedir al usuario que envíe PIN, exporte clave privada, instale certificados raíz desconocidos o desactive validación. Si la credencial está comprometida, seguir canal de revocación y sustitución. La aceptación de certificado se verifica con servicios autorizados, no subiendo documentos a validadores desconocidos.

### Transformación digital y Agenda española

La Agenda Digital de 2013 se organizó en líneas de conectividad, economía digital, administración electrónica, confianza en ámbito digital, I+D+i y capacitación e inclusión. España Digital 2026 actualiza la estrategia de 2020/2025; sus ejes abordan conectividad, 5G, competencias digitales, ciberseguridad, digitalización de Administraciones y empresas, proyectos tractores sectoriales, España como polo audiovisual, economía del dato e IA y garantía de derechos digitales. Las iniciativas se relacionan con el Plan de Recuperación, políticas europeas y programas de actuación específicos. La Década Digital europea define metas en capacidades, infraestructuras seguras y sostenibles, digitalización de empresas y servicios públicos. Para estudiar, separar objetivos políticos de reglas jurídicas de obligatoriedad del trámite electrónico, que nacen principalmente de Leyes 39 y 40/2015 y otras normas. Una actuación digital inclusiva combina acceso en línea, canales de apoyo, identidad accesible, protección de datos y estándares abiertos. Indicadores de avance deben medir uso efectivo, satisfacción, accesibilidad, tiempo de resolución y fiabilidad; número de formularios digitalizados no demuestra por sí solo modernización.

### Documentos electrónicos, confianza en el tiempo y caso de validación

El documento electrónico es información de cualquier naturaleza en forma electrónica; su admisibilidad no se niega por el solo hecho de esa forma. Un documento electrónico administrativo exige las condiciones de la Ley 39/2015 y normas técnicas: contenido, identificación, fecha, referencia y metadatos cuando corresponda, y firma en los casos exigidos. La firma permite asociar datos a firmante bajo política, pero no acredita por sí sola que tenía competencia para dictar acto. Es necesario verificar identidad y rol, tipo de certificado, formato, cadena, estado de revocación, integridad y alcance de lo firmado. En un PDF con varias firmas, cada firma puede cubrir una revisión; cambios posteriores pueden estar permitidos o no en función del formato y política. Evaluar resultado del validador y evidencias; no usar la imagen visible de una rúbrica como prueba criptográfica.

Una copia auténtica emitida por órgano competente garantiza identidad del contenido y órgano conforme a normativa. Si una persona escanea un documento y pega imagen de sello, no obtiene copia auténtica por su sola apariencia. El CSV permite cotejar autenticidad en sede mediante sistema regulado; el código no es necesariamente una firma criptográfica individual del autor. No todos documentos con CSV deben exponerse públicamente: cuando contienen datos protegidos el servicio de cotejo debe aplicar condiciones de seguridad y acceso. Un documento firmado electrónicamente que se imprime pierde la posibilidad de verificar directamente su firma binaria a partir del papel, salvo mecanismos adecuados de cotejo y copia auténtica. Escanear la impresión no reconstruye firma original.

En validación a largo plazo se distinguen instante de creación declarado por firmante y fecha/hora acreditada por servicio de sellado. El reloj del ordenador puede estar desajustado; su fecha no tiene la misma fuerza que sello cualificado. Si un certificado fue válido hasta 30 de junio y firma tiene sello fiable del 15 de mayo, puede verificarse a ese instante si las evidencias demuestran estado adecuado y resto de condiciones. Si no existen pruebas temporales, no se puede asumir firma válida en pasado únicamente porque ahora aparece fecha escrita. Servicios de conservación y archivo deben renovar evidencias cuando algoritmos o formatos dejen de ofrecer garantías suficientes. Esto conecta con ENI y conservación documental del tema 8.

Un ejercicio habitual distingue certificados de servidor, personales y de sello. Un certificado TLS con nombre de dominio acredita sitio a través de cadena de confianza apropiada; no sirve necesariamente para firmar solicitudes como persona física. Un certificado de firma de empleado acredita identidad y atributos conforme a política, y su uso debe respetar funciones. Un sello de órgano se utiliza en actuaciones automatizadas previstas, no para que cualquier técnico asuma voluntad del órgano. Las claves de servidor se custodian en infraestructuras seguras y se renuevan antes de caducidad; los usuarios no deben compartir claves personales. Si se detecta emisión indebida o compromiso, se revoca certificado y se analizan documentos y servicios afectados. Cifrado asegura confidencialidad, firma integridad y evidencia de autenticidad; la política de archivo, autorización y tiempo aporta garantías adicionales. Ninguna tecnología aislada resuelve todos requisitos de confianza.

### Diferencias entre identificación y firma en operaciones concretas

En un único trámite pueden intervenir varias evidencias: autenticación inicial para abrir sesión, comprobación de representación para saber en nombre de quién se actúa, generación de documento con contenido definitivo, firma para acreditar voluntad cuando la ley la exige y registro para acreditar presentación. Si la persona cambia un dato del formulario tras firmarlo, debe generarse de nuevo documento y firma de acuerdo con sistema utilizado; la aplicación debe impedir enviar como firmado contenido distinto. La confirmación de una sesión iniciada horas antes no equivale por sí sola a firma de un documento nuevo. El diseño muestra al firmante información suficiente sobre lo que acepta y conserva vínculo entre identificador de operación, huella o documento firmado, resultado de validación y asiento.

En el caso de solicitud de acceso a información pública, identificación y firma se aplican según normativa y canal; la firma puede consistir en sistemas legalmente admitidos distintos de un certificado personal, siempre con garantías correspondientes. En una consulta de estado que no modifica expediente basta normalmente identificación y autorización. En presentación de recurso está expresamente prevista necesidad de firma en art. 11 LPAC. En emisión de recibo automático, la Administración puede emplear sello o CSV en condiciones previstas. El sistema técnico no debe exigir certificado cualificado en todos los pasos por mera conveniencia, ni omitir firma donde la ley la requiere.

La cadena de confianza es también responsabilidad organizativa. Debe existir inventario de certificados de sedes, sellos, servidores y servicios; responsables, fechas de caducidad, ubicación de claves, política de renovación, alertas y recuperación. Renovar un certificado de sitio puede requerir actualizar la cadena intermedia en servidores y revisar compatibilidad con clientes, sin distribuir claves privadas fuera de canales seguros. Una migración de plataforma de firma exige probar todas las modalidades admitidas, formatos de documento, validación a largo plazo y recuperación de evidencias. La publicación de instrucciones accesibles y canal alternativo de ayuda reduce exclusión digital sin rebajar garantías.

## 8. Seguridad de la identificación, servicios de confianza y despliegue de la Agenda Digital

### Criptografía aplicada a autenticación y firma

La identificación expresa un identificador de sujeto (nombre de usuario, identificador único o certificado); la autenticación verifica que quien lo presenta controla la credencial exigida. Un sistema puede tener varios sujetos con nombres iguales, por lo que la aplicación liga un identificador estable a un registro autorizado. Las credenciales de conocimiento, posesión e inherencia tienen amenazas específicas. Contraseñas deben almacenarse mediante derivación resistente adecuada con sal y parámetros apropiados, no en texto claro ni hash rápido sin protección. Un OTP temporal combina secreto y tiempo según estándar; un código enviado al mismo canal comprometido no proporciona garantía ilimitada. Un certificado con clave privada en tarjeta requiere posesión y, si se exige PIN para uso, conocimiento. La biometría mide características y requiere mecanismos de detección de presentación y protección de plantillas; no es secreto fácilmente reemplazable, y su tratamiento para identificación unívoca tiene condiciones RGPD. La autenticación multifactor reduce riesgo de compromiso de un solo factor, pero no sustituye prevención de phishing, revisión de sesiones y mínimos privilegios.

La firma digital aprovecha funciones criptográficas para vincular datos con clave privada. En esquemas habituales se calcula hash y algoritmo de firma genera evidencia verificable con pública; no expresar universalmente como "cifrar con clave privada", ya que ECDSA y EdDSA no funcionan como cifrado inverso. En RSA las operaciones y rellenos se definen en esquemas de firma específicos; usar implementación estándar. Algoritmos hash como SHA-256 producen resumen de 256 bits y buscan resistencia a colisiones, preimagen y segunda preimagen; una suma de comprobación CRC detecta errores accidentales pero no es firma ni hash resistente ante adversarios. Un certificado X.509 vincula pública e identidad bajo autoridad y política; la extensión keyUsage/extendedKeyUsage delimita usos como firma, autenticación de servidor o cliente según certificado. La clave privada no se distribuye con el certificado ordinario. Un contenedor PKCS#12 puede incluir clave privada y certificados bajo protección; exportarlo requiere autorización, contraseña robusta y custodia. Una tarjeta criptográfica puede impedir extracción de clave, realizar firma internamente y solicitar PIN. Un archivo .cer normalmente contiene certificado público, no prueba posesión de clave privada; una clave .p12 no es equivalente a documento firmado. Una clave de firma comprometida obliga valorar revocación y firmas generadas, y preservar evidencias.

En cifrado híbrido, se cifra documento con clave simétrica aleatoria y se protege esa clave para destinatario con mecanismo de clave pública o acuerdo de claves. La firma de documento no oculta texto. Para dar confidencialidad y firma simultáneas se combinan mecanismos y formatos conforme a política, cuidando orden, metadatos y acceso. Un certificado TLS puede aportar autenticación de extremo servidor y negociar claves de sesión; el candado no confirma legitimidad de todos contenidos, ni cifrado hasta servidor evita que su administrador autorizado lea datos. Cifrado en tránsito y en reposo son controles diferentes. Una sesión de aplicación usa cookies o tokens de sesión; la firma criptográfica de un token asegura integridad bajo clave del emisor, no convierte cada petición del usuario en firma electrónica cualificada ni prueba consentimiento a un contrato. Las sesiones deben tener expiración, protección frente a robo/reutilización y revocación según riesgo.

### eIDAS: reconocimiento transfronterizo y responsabilidad de prestadores

El art. 6 eIDAS establece reconocimiento mutuo de determinados medios de identificación de esquemas notificados para acceso transfronterizo a servicios públicos en línea, conforme a condiciones de nivel y requisitos. La notificación de un esquema por un Estado no convierte automáticamente cualquier contraseña privada en identidad europea. Los niveles bajo, sustancial y alto se basan en grado de confianza, proceso de identificación y autenticación, gestión de credenciales y organización. Si un servicio requiere nivel alto, una identidad de nivel bajo no cumple por presentarse en otro país. Una persona física y su representante son sujetos diferentes; los atributos de representación requieren comprobación apropiada.

Prestador de servicios de confianza puede prestar uno o varios servicios. La cualificación se obtiene conforme a mecanismos de evaluación y supervisión; la lista de confianza informa estado de cada servicio cualificado, no solo reputación del prestador. Un prestador puede ofrecer simultáneamente servicios cualificados y no cualificados. La evaluación de conformidad, notificación a supervisión y requisitos de seguridad se rigen por Reglamento y adaptación nacional. Los certificados cualificados de firma incluyen requisitos de anexo I, los dispositivos de creación cualificada cumplen los del anexo II; la firma avanzada debe satisfacer art. 26 (vinculación única, identificación, control con alto nivel de confianza y detección de cambios). La firma cualificada tiene equivalencia jurídica con manuscrita y reconocimiento en otros Estados miembros conforme a art. 25. Una firma electrónica ordinaria no queda excluida como prueba por formato o falta de cualificación, pero su fuerza y aceptación pueden depender de prueba y requisitos específicos.

Los prestadores cualificados de servicios de confianza tienen requisitos reforzados sobre identidad, personal, fiabilidad de sistemas, protección frente a falsificación, registro y conservación de información según art. 24 y régimen consolidado; se prevén responsabilidades por daños bajo art. 13, con diferencias de carga probatoria en términos legales. En caso de cese del servicio, existen obligaciones de continuidad y conservación según normativa, para que las firmas emitidas no queden sin evidencia. La Ley 6/2020 complementa aspectos nacionales. Suprimir un certificado revocado de un directorio no equivale a invalidar silenciosamente todas firmas anteriores; debe informarse estado y conservar pruebas de validez histórica conforme a política. Una plataforma de validación puede devolver válido, inválido o indeterminado según evidencias; indeterminado exige analizar motivo y no tratar automáticamente como válido.

La reforma eIDAS 2 incorpora cartera europea de identidad digital y servicios adicionales, entre ellos acreditación electrónica de atributos, archivo electrónico y registros electrónicos en los términos del Reglamento. La cartera puede permitir solicitar, obtener, almacenar, combinar y presentar atributos bajo control del usuario y condiciones técnicas, facilitando uso transfronterizo. El sistema debe conocer parte solicitante, finalidad, requisitos y consentimiento/control cuando proceda; una acreditación de titulación o edad no justifica solicitar todos atributos de identidad. Debe distinguirse la autenticación con cartera y la firma basada en servicios y dispositivos cualificados. El marco se desarrolla mediante actos de ejecución y calendarios; la existencia de una norma no significa que todas sedes estén integradas de inmediato. El DNI digital español y la cartera europea son iniciativas con alcance propio, no sinónimos.

### Servicios de confianza, tipos de firma y flujo de documento

En una solicitud de oposición, el interesado se identifica en plataforma, rellena formulario, valida requisitos y anexos, y cuando corresponda firma. El sistema debe generar representación estable del contenido a firmar, mostrarlo al usuario y asegurar que después no se altera. En firma separada, el objeto de firma y documento deben mantenerse relacionados mediante identificadores y huellas; si se sustituye PDF por uno con mismo nombre pero distintos bytes, la firma no verifica. PAdES permite incorporar firmas dentro de PDF, incluidas revisiones sucesivas y perfiles de larga duración. XAdES es adecuado para documentos XML y contempla referencias y transformaciones: es importante validar qué nodo se firma, no suponer que todo contenido visible queda cubierto. CAdES añade atributos y evidencias a estructuras CMS. ASiC agrupa archivos y objetos de firma según perfiles. La selección de formato depende de NTI, política de firma, servicio y conservación. Una firma dibujada en pantalla puede ser evidencia electrónica en contexto, pero no es por sí una firma digital criptográfica cualificada.

Un sello electrónico de persona jurídica ofrece evidencia de origen e integridad en sus condiciones. La Ley 40/2015 permite en actuación automatizada medios de firma administrativa definidos, sello o CSV, y exige determinar órganos responsables. Un certificado de sello no expresa por sí la voluntad individual de un ministro, funcionario o ciudadano. El sello de tiempo cualificado presume exactitud temporal e integridad de vínculo de datos en términos eIDAS, pero no demuestra que interesado leyó contenido. Servicio de entrega electrónica certificada proporciona evidencia de envío y recepción en condiciones legales, no debe confundirse con DEHú y notificación administrativa, cuya eficacia depende de LPAC. Un correo firmado y certificado puede acreditar determinados hechos sin satisfacer por sí los requisitos jurídicos de notificación del acto administrativo. La interoperabilidad de identidad, firma y evidencia requiere estándares, metadatos, políticas y cadenas de confianza, además de seguridad de aplicación.

### Agenda Digital: dimensiones y proyectos de transformación

La Agenda Digital para España de 2013 estableció líneas sobre economía y sociedad digital, competencia, innovación, comunicaciones y administración. Las estrategias España Digital 2025 y España Digital 2026 se organizan en torno a transformación de infraestructuras, economía y personas, con iniciativas de conectividad, despliegue 5G, competencias, ciberseguridad, digitalización del sector público y empresarial, sectores estratégicos, economía de datos e IA, audiovisual y derechos digitales. Los programas concretos tienen instrumentos, financiación y objetivos propios; no mezclar un indicador de plan histórico con actual. El Plan de Digitalización de las Administraciones Públicas 2021–2025 fue un marco relevante del Plan de Recuperación, con impulso a servicios digitales, automatización, espacios de datos, infraestructuras y proyectos sectoriales. La Década Digital europea se articula con metas y seguimiento de capacidades digitales, infraestructura, empresas y servicios públicos. No supone por sí que se elimine atención presencial ni que cualquier ciudadano esté obligado a usar certificado.

La transformación tiene dimensiones técnicas y organizativas. Digitalizar consiste en convertir información a formato digital; automatizar ejecuta tareas con menor intervención humana; transformar procesos implica rediseñar trámites, eliminar cargas, interoperar y mejorar experiencia de personas. Escanear formulario de papel y solicitarlo firmado y enviado por correo puede ser digitalización parcial sin interoperabilidad ni mejor trazabilidad. Un servicio integrado ofrece identidad común, formularios accesibles, consulta de datos autorizada, asiento y seguimiento, notificación y archivo. Se debe evaluar conectividad de zonas rurales, competencias digitales, accesibilidad y asistencia, evitar dependencia de proveedor y mantener seguridad y protección de datos. Objetivo de una modernización no es solo aumentar número de aplicaciones, sino reducir barreras y tiempos con garantías. Un técnico TAI participa en implantación, inventario, soporte, pruebas, formación y continuidad; la titularidad de decisiones y finalidad del tratamiento permanece en órganos competentes.

## 9. Autoevaluación

1. ¿Firmar electrónicamente garantiza confidencialidad por sí solo? No.
2. ¿Qué efecto jurídico específico tiene una firma cualificada? Equivalencia a manuscrita.
3. ¿Qué nivel de eIDAS es equivalente automáticamente a ENS alto? Ninguno.
4. ¿Se exige siempre firma para consultar expediente? No; regla general es identificación suficiente salvo casos legales.
5. ¿Un PIN y una contraseña forman MFA de dos factores? No, ambos son conocimiento.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b1_6](https://github.com/gabrilov/tai/blob/main/md/b1_6.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Conceptos fundamentales de la Ley 34/2002: El servicio de la sociedad de la información y el pres...

**El Servicio de la Sociedad de la Información (SSI)**

El concepto de SSI es el eje central que determina el ámbito de aplicación de la ley. Se define de forma amplia en el **Anexo de Definiciones** de la propia norma:

Para que un servicio sea considerado SSI, debe cumplir simultáneamente cuatro requisitos técnicos y económicos:

1.  **A distancia**: Sin presencia física simultánea de las partes.
2.  **Por vía electrónica**: Enviado y recibido mediante equipos de tratamiento y almacenamiento de datos conectados a redes de telecomunicaciones.
3.  **A petición individual**: El destinatario decide cuándo y qué recibe (excluyendo, por ejemplo, la televisión convencional).
4.  **Actividad económica**: Debe representar un negocio para el prestador, aunque el usuario final no pague directamente (ej. servicios financiados por publicidad).

| Ejemplos de SSI incluidos | Servicios excluidos de la LSSI |
| --- | --- |
| Contratación de bienes o servicios online. | Telefonía vocal, fax o télex. |
| Gestión de subastas y mercados virtuales. | Intercambio de correo electrónico sin fin económico. |
| Suministro de información por vía telemática. | Radiodifusión televisiva o sonora tradicional. |
| Envío de comunicaciones comerciales (publicidad). | Teletexto y guías electrónicas de programas. |

**El Prestador de Servicios**

La ley define al prestador en función del servicio que ofrece:

**Criterios de establecimiento en España (Artículo 2):**
Un prestador está sujeto a la ley española cuando su residencia o domicilio social se encuentre en territorio español, siempre que coincida con el lugar donde se centralice la gestión administrativa. Se presume el establecimiento si el prestador está inscrito en el Registro Mercantil u otro registro público español necesario para su personalidad jurídica.

**Importante para el examen**: El mero uso de servidores o medios tecnológicos situados en España **no determina por sí solo** que el prestador esté establecido en el país.

### Protección en la contratación electrónica y comunicaciones comerciales (spam)

**Comunicaciones comerciales por vía electrónica**

La LSSI-CE busca un equilibrio entre el impulso de la actividad comercial y la protección de la privacidad del usuario, estableciendo requisitos estrictos para la identificación y envío de publicidad.

**Requisitos de identificación (Artículo 20):**

En el caso de ofertas promocionales (descuentos, premios) o concursos, deben estar claramente identificados y sus condiciones de acceso deben ser fáciles y claras.

**Prohibición de comunicaciones no solicitadas (Artículo 21 - Spam):**

Es uno de los artículos más importantes para el examen. Establece el modelo de **"Opt-in"** (consentimiento previo) como regla general.

**Estructura de requisitos para el envío de publicidad:**

```ascii
Requisitos del envío publicitario
│
├── Identificación: Debe incluir la palabra "publicidad" o "publi".
│
├── Transparencia: Identificar claramente al anunciante.
│
├── Derecho de Oposición: Incluir una dirección de correo válida para darse de baja.
│
└── Gratuidad: El procedimiento para revocar el consentimiento debe ser gratuito.
```

**Derechos de los destinatarios y uso de Cookies**

El artículo 22 regula el derecho de revocación y el uso de dispositivos de almacenamiento de datos, aspecto técnico crítico para el perfil TAI.

**Derecho de revocación:** El destinatario puede revocar su consentimiento en cualquier momento mediante una simple notificación. El prestador debe habilitar procedimientos sencillos y gratuitos, incluyendo obligatoriamente una dirección electrónica para este fin.

**Uso de Cookies (Artículo 22.2):**

**Excepción técnica:** No se requiere consentimiento para el almacenamiento de índole técnica con el solo fin de efectuar la transmisión de una comunicación o para prestar un servicio expresamente solicitado por el usuario.

**Contratación por vía electrónica**

La Ley garantiza que los contratos celebrados por medios digitales tengan la misma validez que los tradicionales, siempre que concurran los elementos esenciales del contrato (consentimiento, objeto y causa).

**Validez y eficacia (Artículo 23):**

**Obligaciones previas a la contratación (Artículo 27):**

Antes de iniciar el proceso, el prestador debe informar de forma permanente, fácil y gratuita sobre:

1.  Los trámites que deben seguirse para celebrar el contrato.
2.  Si va a archivar el documento electrónico y si será accesible.
3.  Los medios técnicos para identificar y corregir errores en la introducción de datos.
4.  La lengua o lenguas en que podrá formalizarse.

**Información posterior a la celebración (Artículo 28):**

Es un foco de examen recurrente debido al plazo temporal establecido.

**Lugar de celebración del contrato (Artículo 29):**

Es vital distinguir si interviene o no un consumidor.

| Tipo de contrato | Lugar de celebración |
| --- | --- |
| **Con Consumidor** | Lugar en que el consumidor tenga su residencia habitual. |
| **Entre Empresas/Profesionales** | En defecto de pacto, lugar en que esté establecido el prestador de servicios. |

### Formatos de firma electrónica: Estándares CAdES (binario), XAdES (XML) y PAdES (PDF)

En el ámbito de la Administración Pública española, los formatos de firma electrónica se rigen por la **Norma Técnica de Interoperabilidad (NTI) de Política de Firma y Sello Electrónicos**, la cual asegura que las firmas basadas en certificados sean seguras e interoperables entre distintas organizaciones. Estos formatos están alineados con la Decisión de Ejecución (UE) 2015/1506 y el Reglamento eIDAS.

```ascii
Formatos de Firma AdES (Advanced Electronic Signatures)
│
├── CAdES: Basado en CMS. Ideal para datos binarios y ficheros grandes.
│
├── XAdES: Basado en XML. Estructura flexible para documentos estructurados.
│
└── PAdES: Basado en PDF. El más usable para el ciudadano y documentos legibles.
```

**Formato CAdES (CMS Advanced Electronic Signatures)**

El formato CAdES amplía las especificaciones del estándar **CMS** (Cryptographic Message Syntax) para permitir firmas avanzadas con información adicional de validación.
- **Uso principal**: Es el formato natural para objetos de datos binarios. Es especialmente apropiado para firmar ficheros de gran tamaño.
- **Tipos según la ubicación del contenido**:
- **CAdES attached/implicit (implícita)**: El fichero de firma envuelve el contenido original; para acceder a este último es necesario interpretar la firma.
- **CAdES detached/explicit (explícita)**: El contenido firmado y la firma constituyen ficheros independientes.
- **Algoritmos**: Soporta la familia SHA-2, siendo el recomendado por la Suite @firma el algoritmo **SHA512withRSA**.

**Formato XAdES (XML Advanced Electronic Signatures)**

XAdES amplía el estándar XML-DSig, definiendo estructuras que incorporan información adicional para facilitar la validación técnica y legal del documento XML.
- **Uso principal**: Es el formato natural para documentos con sintaxis XML y procesos de intercambio automático (B2B).
- **Modalidades de ubicación (Artículo III.4.4 NTI)**:

    1.  **XAdES enveloped**: La firma se inserta dentro de la propia estructura XML del documento firmado.
    2.  **XAdES enveloping**: Los datos firmados se encapsulan dentro del objeto de firma (normalmente codificados en Base64).
    3.  **XAdES internally detached**: Firma y contenido comparten la misma estructura XML como nodos independientes al mismo nivel.
    4.  **XAdES externally detached**: La firma hace referencia a un documento externo mediante una URL, aunque este modo no se recomienda por problemas de interoperabilidad.
- **Estructuras Manifest**: Permiten firmar una lista de referencias externas sin incluir los datos en la firma, lo que optimiza el manejo de grandes volúmenes de información.

### Infraestructura de Clave Pública (PKI): Jerarquía de autoridades de certificación, CA Raíz y cert...

**Autoridades de Certificación (AC) y Roles**

La **Autoridad de Certificación (AC)** es el órgano competente para la expedición y gestión de certificados electrónicos, actuando como prestador cualificado de servicios de confianza.
- **AC Raíz (Ancla de confianza):** Es el punto de confianza máximo del sistema. Su certificado es autofirmado y permite que terceros reconozcan la eficacia de todos los certificados de la jerarquía. En la DGP, la "AC Raíz 2" solo emite certificados para sí misma, para sus AC subordinadas y para las autoridades de validación.
- **AC Subordinadas:** Son las encargadas de la emisión directa de los certificados a los titulares finales (funcionarios, dispositivos o entidades externas).
- **Autoridad de Registro (AR):** Actúa como intermediario entre el usuario final y la AC. Su función principal es comprobar exhaustivamente la identidad del solicitante y garantizar que la información de la solicitud sea veraz y completa.
- **Autoridad de Validación (AV):** Provee información sobre la vigencia de los certificados emitidos (estado de revocación) sin necesidad de acceder a las listas de certificados revocados (CRL), generalmente mediante el protocolo OCSP.

### El certificado electrónico X.509 v3

**Campos principales de un certificado X.509 v3**

| Campo | Descripción |
| --- | --- |
| **Versión** | Indica la versión del estándar (V3 para los certificados actuales). |
| **Número de serie** | Identificador único y no secuencial asignado por la AC emisora. |
| **Algoritmo de firma** | El algoritmo usado por la AC para firmar el certificado (ej. sha256WithRSAEncryption). |
| **Emisor (Issuer)** | Nombre distintivo (DN) de la AC que ha emitido el certificado. |
| **Validez** | Periodo de tiempo (inicio y fin) durante el cual el certificado es válido. |
| **Sujeto (Subject)** | Identificación unívoca del titular del certificado (incluye nombre, NIF/DNI). |
| **Clave Pública** | La clave del titular y el algoritmo asociado (RSA de 2048 bits para usuarios). |
| **Extensiones** | Campos adicionales como Key Usage (uso de la clave) o Certificate Policies. |

### Protocolos de validación del estado de certificados: OCSP y CRL

**Listas de Revocación de Certificados (CRL)**

La **CRL** (Certificate Revocation List) es una lista firmada electrónicamente por el prestador que contiene de forma exclusiva las relaciones de certificados que han sido revocados o suspendidos, pero que aún no han alcanzado su fecha de caducidad.
- **Estándar técnico**: Se utiliza comúnmente el formato **X.509 versión 2**.
- **CRL Indirectas**: En infraestructuras complejas como la de la DGP, se emite una CRL indirecta completa que identifica todos los certificados revocados no caducados de toda la infraestructura.
- **Frecuencia de actualización**: Es vital para la seguridad. En la DGP, las AC subordinadas actualizan su CRL cada **23 horas** (incluso si no hay cambios) y la AC Raíz cada **3 meses**.

**Online Certificate Status Protocol (OCSP)**

El protocolo **OCSP** permite determinar el estado actual de un certificado electrónico a solicitud de un tercero sin necesidad de procesar las CRL completas.
- **Funcionamiento técnico**: Un cliente OCSP envía una petición a la Autoridad de Validación (AV) sobre un certificado específico. La AV consulta su base de datos y responde vía **HTTP (Puerto 80)**.
- **Respuestas posibles (RFC 6960)**:
    1.  **Good (Válido)**: Respuesta positiva; indica que el certificado no está revocado (aunque no garantiza que fuera emitido o esté en plazo).
    2.  **Revoked (Revocado)**: El certificado no es válido.
    3.  **Unknown (Desconocido)**: La petición corresponde a una AC emisora no reconocida por el respondedor.
- **Ligereza**: A diferencia de las CRL, los mensajes OCSP son de muy pequeño tamaño (unas pocas decenas de bytes), lo que los hace ideales para validaciones rápidas.

### Seguridad hardware: Módulos de Seguridad Hardware (HSM) y Dispositivos Cualificados de Creación d...

**Módulos de Seguridad Hardware (HSM)**

Un **HSM** (Hardware Security Module) es un dispositivo físico especializado que realiza funciones criptográficas y almacena claves en modo seguro. En la Infraestructura de Clave Pública (PKI) de la Dirección General de la Policía (DGP), los HSM son el corazón del sistema.

**Características y usos de los HSM en la PKI:**
- **Generación de claves de Autoridad**: Los pares de claves de la AC Raíz y las AC Subordinadas se generan obligatoriamente en módulos de hardware criptográficos.
- **Protección física**: Están diseñados para ser resistentes a la manipulación física (tamper-resistant) y detectan intentos de intrusión.
- **Control Multipersona (k de n)**: La activación de la clave privada de una AC en un HSM requiere la intervención simultánea de varios operadores (por ejemplo, 3 de un grupo de administradores) para evitar acciones malintencionadas individuales.
- **Estándares de certificación**: Deben cumplir perfiles de protección normalizados como **FIPS 140-2 Nivel 3** o superior, o **Common Criteria** (ISO 15408).

**Dispositivos Cualificados de Creación de Firma (QSCD)**

El QSCD (Qualified Signature Creation Device) es el hardware que utiliza el firmante final (como el chip del DNIe) para aplicar sus datos de creación de firma.

**Reproducción literal del Artículo 3 del Reglamento eIDAS:**

**Requisitos de seguridad (Anexo II eIDAS):**
Un QSCD debe garantizar por medios técnicos y de procedimiento que:

1.  La **confidencialidad** de los datos de creación de firma está asegurada.
2.  Los datos de creación de firma solo aparecen **una vez** en la práctica.
3.  Los datos no pueden ser hallados por **deducción** y la firma está protegida contra la falsificación con la tecnología disponible.
4.  El firmante legítimo puede proteger los datos de forma fiable frente a su utilización por otros.
5.  El dispositivo **no alterará los datos** que deben firmarse ni impedirá que se muestren al firmante antes de firmar.

**Gestión de dispositivos a distancia (Firma en la nube)**

Una de las grandes novedades de la Ley 6/2020 y el Reglamento eIDAS 2 es la regulación de la firma remota.
- **Firma a distancia**: El QSCD es gestionado por un prestador cualificado de servicios de confianza en nombre del firmante.
- **Control exclusivo**: El prestador debe aplicar mecanismos que garanticen que el entorno es fiable y que el usuario mantiene el control exclusivo de sus claves.
- **Duplicación**: A diferencia de las tarjetas físicas, en la firma remota el prestador puede duplicar los datos de creación de firma únicamente para **copia de seguridad**, siempre que mantenga el mismo nivel de seguridad.

### Software y Middleware: Librerías PKCS#11, proveedores CSP y el sistema operativo del chip

**El Sistema Operativo del Chip (DNIeOS)**

La funcionalidad de la tarjeta se desarrolla e implementa a través de su sistema operativo, el cual gestiona los recursos de hardware y las operaciones de bajo nivel del chip.
- **Versión actual**: El DNIe utiliza el sistema operativo **DNIe v4.0** (correspondiente a la versión comercial DNIe 3.0).
- **Funciones principales**: Implementa el sistema de archivos (jerarquía de directorios DF y EF), gestiona el control de acceso mediante PIN/biometría y ejecuta los algoritmos criptográficos (RSA, SHA, AES).
- **Arquitectura de archivos**: El sistema operativo prevé una estructura de ficheros acorde a la recomendación **PKCS#15** de RSA, lo que facilita la interoperabilidad con aplicaciones estándar.

**Librerías PKCS#11 y Proveedores CSP**

Dependiendo del sistema operativo, el DNIe utiliza diferentes interfaces de programación (API) para integrarse en el almacén de certificados.
- **PKCS#11 (Public-Key Cryptography Standards #11)**:
- Es el estándar internacional (Cryptoki) para la interfaz de dispositivos criptográficos.
- Es el módulo utilizado obligatoriamente en entornos **UNIX, Linux y macOS**.
- En Windows, es utilizado principalmente por aplicaciones que gestionan su propio almacén de certificados, como **Mozilla Firefox**.
- **CSP (Cryptographic Service Provider) / Minidriver**:
- Es el modelo de controlador específico para sistemas **Microsoft Windows**.
- Permite que el DNIe sea reconocido como un dispositivo **Plug & Play** a través de la arquitectura CAPI (Cryptography Application Programming Interface).
- Facilita la integración nativa con Internet Explorer, Microsoft Edge y Google Chrome.

**Fuentes:** [Ley 34/2002](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758); [Ley 6/2020](https://www.boe.es/buscar/act.php?id=BOE-A-2020-14046); [eIDAS](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32014R0910); [Reglamento 2024/1183](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32024R1183); [RD 255/2025](https://www.boe.es/eli/es/rd/2025/04/01/255); [DNI electrónico](https://www.dnielectronico.es/); [España Digital](https://espanadigital.gob.es/).

