# Tema 7. Aplicaciones web, marcado, navegadores y lenguajes de script

**Programa:** desarrollo front-end y servidor, multiplataforma y multidispositivo, HTML, XML y derivados, navegadores y lenguajes de programación web y scripting.

## 1. Arquitectura de una aplicación web

Una aplicación web expone interfaz accesible mediante un agente usuario (normalmente navegador) que intercambia recursos con servidores por HTTP/HTTPS. Su carácter multiplataforma deriva de estándares de intercambio y representación, no de que todos los dispositivos ejecuten idéntico código sin diferencias. La aplicación combina estructura (HTML), presentación (CSS) y comportamiento (JavaScript), datos y servicios de backend. Un portal estático entrega archivos preparados; uno dinámico genera contenido a partir de datos y lógica.

En renderizado del servidor (SSR) la respuesta incluye HTML ya generado; permite primer contenido temprano y uso sin JavaScript para ciertas operaciones. En client-side rendering (CSR) el navegador ejecuta JavaScript que construye interfaz y consume API. Una Single Page Application actualiza vistas sin recargar documento completo en cada navegación; debe gestionar historial, foco, accesibilidad y errores de red. Static Site Generation prepara páginas durante compilación; la hidratación añade comportamiento a HTML previamente renderizado. Una aplicación híbrida combina técnicas. No identificar SPA con PWA ni SSR con una tecnología específica.

El frontend proporciona interacción y feedback, pero backend aplica seguridad y reglas definitivas. Una validación visual no impide envío directo de una petición modificada. El servidor controla identidad, acceso, integridad, límites e idempotencia. Una aplicación web puede ofrecer contenido offline con service worker y recursos cacheados, pero no puede considerar completada una operación de servidor hasta recibir confirmación fiable. Las Progressive Web Apps usan tecnologías web, manifiesto, service workers según necesidades y contexto seguro; la instalación y capacidades dependen del navegador/plataforma.

## 2. HTML: documento y semántica

HTML (HyperText Markup Language) describe estructura y significado de documentos. El estándar HTML Living Standard de WHATWG evoluciona continuamente. HTML no es lenguaje de programación general: etiquetas representan elementos y atributos configuran propiedades. DOCTYPE html activa modo estándar en navegador; html contiene head y body. head reúne metadatos: título, codificación, viewport, enlaces a estilos; body contiene contenido. El atributo lang ayuda a tecnología de asistencia.

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport"
        content="width=device-width, initial-scale=1">
  <title>Consulta de incidencias</title>
  <link rel="stylesheet" href="estilo.css">
</head>
<body>
  <header><h1>Incidencias</h1></header>
  <main>
    <form action="/buscar" method="get">
      <label for="codigo">Código</label>
      <input id="codigo" name="codigo" required>
      <button type="submit">Consultar</button>
    </form>
  </main>
</body>
</html>
```

Elementos semánticos header, nav, main, article, section, aside y footer ayudan a organizar estructura. h1-h6 definen niveles de encabezado, no tamaños decorativos. p párrafo; ul/ol y li listas; a enlace con href; button ejecuta acción; img representa imagen, alt comunica su propósito. Un enlace navega y un botón ejecuta acción: simularlos mediante div puede perder teclado y roles. id identifica elemento de forma única en documento; class agrupa para estilos y otras selecciones. Los atributos data-* sirven para datos personalizados, no para secretos.

En un formulario, action indica destino y method GET o POST (entre otros contextos definidos por HTML). name determina nombre del campo enviado; id vincula label, no basta para envío. Un campo disabled normalmente no se incluye, readonly puede enviarse. Checkbox no marcado normalmente se omite; radio con mismo name permite seleccionar una opción. required, pattern, minlength y type=email apoyan validación local, que backend debe repetir. GET añade datos a query de URL, apropiado para búsqueda no sensible; POST envía cuerpo, pero sin HTTPS no es confidencial. La codificación application/x-www-form-urlencoded y multipart/form-data difieren; esta última se utiliza para archivos. File input no valida contenido real por extensión.

Tablas describen datos tabulares: caption título, thead/tbody, th encabezado, td celda, scope para asociación básica. No utilizarlas como herramienta de maquetación. Los elementos de multimedia audio/video admiten controles y pistas textuales mediante track. Los documentos pueden incluir SVG en línea (vectorial, integrable en DOM) o canvas para gráficos dibujados mediante API, que exige alternativas accesibles. Los elementos vacíos como input, img y br no tienen contenido en HTML. El parser HTML tolera errores según reglas de recuperación; no equivale a XML bien formado.

## 3. CSS, cascada y adaptación

CSS (Cascading Style Sheets) presenta documentos mediante reglas selector { propiedad: valor; }. Un selector de tipo elige elementos por etiqueta; clase mediante punto; id mediante #; atributos mediante corchetes; pseudoclases :focus, :hover, :checked describen estados; pseudoelementos ::before/::after partes virtuales. La cascada resuelve conflictos por origen, importancia, capas, especificidad y orden conforme al estándar. En una comparación de reglas de mismo origen, importancia y capa, id tiene mayor especificidad que clase, y clase más que tipo. No asumir que última regla gana siempre; !important y capas modifican precedencia. Herencia transmite ciertas propiedades (color, fuente), no todas (margen).

Modelo de caja: contenido, padding, borde y margen. Con box-sizing: content-box, width 200px, padding lateral 10px y borde 2px por lado, ancho de borde es 224px; con border-box, width 200px incluye padding y borde, contenido 176px. margin queda fuera. Unidades px CSS no son siempre píxel físico; rem depende de tamaño raíz, em del contexto tipográfico, % del referente de propiedad, vw/vh de viewport (con variantes modernas), fr de espacio en grid.

Flexbox distribuye elementos en una dimensión principal y transversal; justify-content actúa en eje principal, align-items en transversal. Grid define filas y columnas y permite diseño bidimensional. Position static es flujo normal; relative desplaza relativamente conservando hueco; absolute sale del flujo y se posiciona respecto a bloque contenedor; fixed normalmente se fija a viewport; sticky alterna comportamiento relacionado con desplazamiento y límites del contenedor. Z-index depende de contextos de apilamiento, no de máximo global.

```css
* { box-sizing: border-box; }
main { max-width: 72rem; margin: auto; padding: 1rem; }
.tarjetas {
  display: grid;
  grid-template-columns:
    repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
  gap: 1rem;
}
@media (max-width: 40rem) {
  nav { display: flex; flex-wrap: wrap; }
}
:focus-visible { outline: 3px solid #125a9c; }
```

El grid crea columnas adaptativas sin anchura fija que desborde pantallas pequeñas. Media queries responden a anchura u otras características (prefers-reduced-motion, orientación, etc.), container queries al contenedor. Diseño responsive adapta fluidamente; adaptativo puede elegir variantes prediseñadas. Mobile-first empieza por restricciones pequeñas y añade mejoras mediante media queries. Usar imágenes con srcset/sizes y picture para resolución o recorte, evitar cargar archivos gigantes en móvil. El contenido debe permitir zoom y reflujo, no bloquearlo. Diferenciar orientación, DPR y tamaño ventana; no inferir si hay ratón por ancho de pantalla.

## 4. Navegadores, DOM y ejecución

Un navegador reúne interfaz, motor de red, parser HTML/CSS, motor de renderizado y motor JavaScript. Blink (Chromium), Gecko (Firefox) y WebKit (Safari) son motores de renderizado; V8, SpiderMonkey y JavaScriptCore motores JavaScript. No confundir navegador con motor: varios navegadores pueden usar Chromium y Blink. Los estándares se implementan con ritmos distintos; comprobar compatibilidad de cada API y usar mejora progresiva o detección de características, no solo user-agent.

El parser HTML construye DOM (Document Object Model), árbol de nodos representable y manipulable por APIs. CSS produce estructuras de estilo; el navegador calcula estilos, layout (geometría), pintura y composición. Cambiar clase puede invalidar estilos; medir layout tras modificar repetidamente puede forzar cálculo síncrono. Agrupar lecturas y escrituras reduce coste. Defer en script clásico retrasa ejecución hasta que DOM se ha parseado, conserva orden entre scripts defer; async ejecuta cuando está disponible sin garantía de orden de documentos, y módulos tienen comportamiento diferido por defecto salvo configuración. No detener análisis con recursos innecesarios.

El DOM expone querySelector, getElementById, createElement, append y textContent. Evento posee target (origen) y currentTarget (manejador actual). Captura recorre desde ancestros hacia destino; bubbling sube según tipo de evento. Delegación instala un manejador en contenedor para elementos dinámicos. preventDefault cancela comportamiento predeterminado si es cancelable, stopPropagation limita propagación; no son equivalentes. En formularios escuchar submit, no solo clic, cubre activación por teclado.

```javascript
const form = document.querySelector("form");
form.addEventListener("submit", (event) => {
  const entrada = document.querySelector("#codigo");
  if (!entrada.value.trim()) {
    event.preventDefault();
    entrada.setCustomValidity("Introduce un código");
    entrada.reportValidity();
  }
});
document.querySelector("#codigo")
  .addEventListener("input", (e) => {
    e.target.setCustomValidity("");
  });
```

Ejemplo de mejora local; servidor valida de nuevo. Para mostrar texto de usuario usar textContent en lugar de innerHTML cuando no se requiere HTML. La inserción de HTML no confiable puede originar XSS. Los motores modernos aíslan sitios y procesos en diversos grados; la sandbox del navegador limita acceso a recursos, no garantiza que el sitio sea seguro.

## 5. JavaScript y lenguajes de script

JavaScript implementa ECMAScript y tiene tipado dinámico, funciones de primera clase, objetos, prototipos y módulos. Tipos primitivos: undefined, null, boolean, string, symbol, number, bigint; los demás valores ordinarios son objetos. Number usa coma flotante binary64; BigInt representa enteros arbitrarios sujetos a recursos y no se mezcla directamente en operaciones aritméticas con Number. typeof null devuelve "object" por peculiaridad histórica. NaN no es igual a sí mismo según ===; Number.isNaN comprueba específicamente.

let y const tienen ámbito de bloque, var ámbito de función y reglas de hoisting distintas. Const impide reasignar binding, no mutar objeto. == realiza conversiones, === evita coerciones de igualdad abstracta. Los operadores ?? y || difieren: ?? elige alternativa si null/undefined; || si valor falsy, incluidos 0 y cadena vacía. ?. permite acceso opcional ante null/undefined, no reemplaza validación de dominio. Arrow functions no definen su propio this léxico ni arguments como funciones tradicionales; usar según necesidad.

Arrays y objetos permiten manipular colecciones mediante map (transformar), filter (seleccionar), reduce (acumular), find (primer coincidente), forEach (recorrer sin mapa de resultados). Desestructuración extrae valores; spread copia superficialmente elementos o propiedades. JSON.parse convierte texto JSON válido; JSON.stringify serializa valores admitidos, no funciones ni referencias circulares y BigInt sin tratamiento. Módulos ES import/export separan responsabilidades. TypeScript añade comprobación estática y transforma a JavaScript; tipos no validan por sí mismos JSON recibido en runtime.

El event loop ejecuta código de tareas y microtareas conforme al entorno. Una Promise representa resultado futuro; then registra continuación; async devuelve Promise y await suspende función hasta resolución o rechazo sin bloquear necesariamente hilo. Un fragmento síncrono intensivo bloquea respuesta de interfaz; Web Workers ejecutan tareas aparte mediante mensajes, sin acceso directo al DOM. Promise.all falla al rechazar alguna promesa, no cancela automáticamente otras. AbortController puede cancelar solicitudes si API lo admite.

```javascript
async function cargar(id, salida) {
  salida.textContent = "Cargando...";
  try {
    const url = "/api/tickets/" + encodeURIComponent(id);
    const r = await fetch(url);
    if (!r.ok) throw new Error("HTTP " + r.status);
    const ticket = await r.json();
    salida.textContent = ticket.estado;
  } catch (e) {
    salida.textContent = "No se pudo consultar";
  }
}
```

fetch rechaza ante ciertos errores de red/cancelación, no automáticamente por HTTP 404 o 500: comprobar ok/status. En una interfaz real validar estructura de respuesta, manejar 401/403, evitar que respuesta tardía sobrescriba consulta nueva y anunciar cambios accesibles. Node.js ejecuta JavaScript fuera del navegador con APIs distintas y puede servir HTTP. PHP se usa en servidor, Python con Django/Flask/FastAPI, Ruby con Rails, Java con Jakarta/Spring, C# con ASP.NET Core. Shell scripts automatizan despliegue y tareas de administración. Cliente no tiene acceso directo a filesystem arbitrario, credenciales de servidor ni base de datos privada.

## 6. XML y sus derivaciones

XML (Extensible Markup Language) define sintaxis para crear vocabularios estructurados. Un documento bien formado tiene elemento raíz único, etiquetas anidadas correctamente, nombres sensibles a mayúscula y atributos entre comillas. Las entidades predefinidas representan caracteres reservados (&amp;, &lt;, &gt;, &apos;, &quot;). CDATA conserva texto con caracteres de marcado salvo terminador. XML no define significado de etiquetas por sí mismo; vocabulario o esquema lo hace. La declaración XML indica versión y codificación si procede.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<e:expediente xmlns:e="urn:ejemplo:exp"
              id="17">
  <e:estado>abierto</e:estado>
  <e:documento tipo="solicitud"/>
</e:expediente>
```

El prefijo e se vincula a URI del namespace. Namespaces distinguen nombres de vocabularios distintos, no obligan a que URI corresponda a página accesible. Namespace por defecto se aplica a nombres de elementos sin prefijo, no a atributos sin prefijo en general. DTD define estructura y entidades; XSD define tipos simples/complejos, restricciones, cardinalidad minOccurs/maxOccurs, secuencia/elección y namespaces. Bien formado no significa válido respecto a un esquema. Relax NG es otra opción de validación.

DOM XML carga árbol y permite navegar/modificar; SAX emite eventos en streaming con menor memoria para documentos grandes y procesamiento secuencial; StAX ofrece modelo pull en Java. XPath selecciona nodos y valores mediante expresiones, por ejemplo /e:expediente/e:estado con namespace e registrado; XSLT transforma XML en XML, HTML o texto usando plantillas; XQuery consulta documentos XML. XML Signature y XML Encryption abordan firma/cifrado de partes conforme a estándares. XHTML representa HTML en sintaxis XML; SVG gráficos vectoriales; MathML fórmulas; RSS y Atom sindicación; SOAP mensajes y WSDL contratos. XSL-FO describe formatos para composición de documentos, con procesadores PDF.

Una configuración de parser insegura puede resolver entidades externas y acceder a recursos locales o de red, provocar XXE o consumo excesivo por expansión de entidades. Deshabilitar DTD/entidades externas y acceso remoto cuando no se necesitan, limitar tamaño y profundidad, validar con esquemas confiables y actualizar bibliotecas. No confiar en extensión .xml o Content-Type. JSON, alternativa común en API, tiene objetos/arrays y tipos string, number, boolean, null; no namespaces nativos ni atributo/elemento diferenciados. YAML puede ser útil para configuración pero necesita loaders seguros.

## 7. Backend, cookies, orígenes y datos

El backend recibe petición, enruta, valida, autoriza, invoca lógica y devuelve representación. Servidores como Nginx y Apache HTTP Server pueden entregar archivos y actuar de proxy. PHP-FPM gestiona procesos PHP mediante FastCGI; un servidor Node/Python/Java/.NET puede recibir peticiones reenviadas. Las plantillas generan HTML y deben escapar texto según contexto. La conexión a base usa pool y consultas parametrizadas. Las tareas de larga duración se encolan y se informa estado, sin bloquear indefinidamente petición.

El mismo origen se define por esquema, host y puerto. Same-origin policy restringe ciertas lecturas/accesos cruzados. CORS permite al servidor autorizar lecturas cross-origin mediante cabeceras; para algunas peticiones navegador envía OPTIONS preflight. CORS no reemplaza autenticación ni bloquea todas las peticiones de otros orígenes, y servidores no navegadores no están sujetos a política del navegador. Evitar permitir orígenes arbitrarios con credenciales. Cookie se envía según dominio, ruta, atributos y política del navegador; Secure limita envío a canales seguros, HttpOnly dificulta acceso desde JS, SameSite controla envío cross-site (con matices). Ninguno sustituye todos los controles de sesión.

sessionStorage se asocia a origen y contexto de pestaña; localStorage persiste por origen bajo condiciones del navegador y es accesible desde scripts; IndexedDB almacena datos estructurados asíncronos. No almacenar credenciales sensibles indiscriminadamente. Caché HTTP difiere de Cache API controlada por service worker. Un service worker intercepta solicitudes en alcance autorizado y puede servir recursos offline; tiene ciclo install/activate y actualización que debe gestionar versiones. Limpiar caché antigua sin eliminar datos de usuario esenciales.

## 8. Caso práctico multidispositivo

Un formulario de consulta de expediente ofrece etiqueta y campo de código, respuesta del servidor renderizada si no hay JavaScript; si está disponible, fetch actualiza una región de resultados. La URL GET no contiene DNI ni otros datos que deban mantenerse fuera de historial y logs; para consultas sensibles se diseña canal y campos adecuados. Vista usa grid adaptable y tabla con resumen y encabezados. Al cargar se muestra estado; si error, se conserva entrada y ofrece reintento. Si se restaura conexión tras uso offline, se informa si datos son antiguos. Backend verifica acceso al expediente, limita solicitudes y entrega DTO sin campos innecesarios.

Se prueba en pantalla estrecha y ancha, zoom, teclado, lector de pantalla, navegador con JS deshabilitado, conexión lenta y estados 401/403/404/500. Se inspecciona consola, pestaña Network y tiempos, y se verifica que una petición manual no permite acceso ilegal. Compatibilidad no significa que todos visualicen idéntica composición píxel a píxel; la función y accesibilidad son prioritarias.

## 9. Autoevaluación razonada

- ¿HTML y CSS son lenguajes de programación general? No, marcado y estilos respectivamente.
- ¿Qué diferencia id y name en formulario? Identificación DOM/asociación frente a campo enviado.
- ¿Una validación required protege al servidor? No.
- ¿Qué diferencia XML bien formado y válido? Sintaxis correcta y conformidad con esquema.
- ¿Qué hace XSLT? Transforma documentos XML.
- ¿fetch rechaza automáticamente en 404? No, comprobar estado.
- ¿Qué distingue Same-origin de CORS? Restricción del agente y permiso explícito de lectura cruzada.
- ¿CSS content-box cuenta padding dentro de width? No.
- ¿Qué función cumple un service worker? Interceptación y gestión de recursos en su ámbito, entre otros usos.

## Laboratorio. Formulario web, API y diagnóstico

### Envío, codificación y respuesta

Una interfaz permite buscar avisos por categoría y texto. El formulario GET utiliza campos name=categoria y name=q. Si q contiene espacios o caracteres especiales, el agente codifica valores para URL; el servidor utiliza parser de query y valida longitud y categoría permitida. No construir URL reinsertando entrada sin codificar. URLSearchParams genera parámetros; encodeURIComponent sirve para un componente, no para una URL completa sin analizar. Para crear aviso, POST con JSON y Content-Type application/json, autenticación y protección CSRF según modelo. Un formulario tradicional y API pueden compartir servicio de negocio pero adaptan entradas/salidas distintas.

```javascript
const params = new URLSearchParams({
  categoria: "soporte",
  q: "pantalla y red"
});
const respuesta = await fetch("/api/avisos?" + params);
if (!respuesta.ok) {
  throw new Error("Fallo HTTP " + respuesta.status);
}
const avisos = await respuesta.json();
```

El fragmento requiere entorno de módulo/función async para await. URLSearchParams codifica valores, no garantiza que el backend autorice filtros. Para datos personales no usar query indiscriminadamente, porque URLs se conservan en historial, referer o logs. HTTPS protege red, no todos los lugares de almacenamiento. JSON debe serializarse como datos; no evaluarlo con eval.

### Construcción segura de una lista

```javascript
function mostrarAvisos(lista, contenedor) {
  contenedor.replaceChildren();
  for (const aviso of lista) {
    const li = document.createElement("li");
    li.textContent = aviso.titulo;
    contenedor.append(li);
  }
}
```

La función inserta títulos como texto, no código. Si un título contiene caracteres de marcado, se muestran literalmente. En aplicación verificar que lista sea array, cada aviso tenga título de tipo string y longitud, y que solo contenga campos permitidos. Enlaces necesitan validar esquema y destino; textContent no protege un href inseguro. Si hay HTML enriquecido autorizado, utilizar sanitizador mantenido con política restrictiva; no inventar reemplazo de caracteres sin comprender contextos de atributo, URL, CSS y script.

Un servidor de ejemplo puede separar ruta, servicio y repositorio: GET /api/avisos valida categoría con allowlist, limita tamaño de q, consulta por parámetros, filtra visibilidad según identidad y retorna DTO paginado. Un servicio backend que devuelve 500 con stack trace puede exponer rutas y configuración; enviar identificador de incidencia y registrar detalle en entorno autorizado. El frontend muestra error y conserva entrada.

### XML: esquema y transformación

```xml
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
 <xs:element name="aviso">
  <xs:complexType>
   <xs:sequence>
    <xs:element name="titulo" type="xs:string"/>
    <xs:element name="fecha" type="xs:date"/>
   </xs:sequence>
   <xs:attribute name="id" type="xs:positiveInteger"
                 use="required"/>
  </xs:complexType>
 </xs:element>
</xs:schema>
```

El esquema simplificado exige raíz aviso con título seguido de fecha, atributo id positivo. <aviso id="7"><titulo>Corte</titulo><fecha>2026-11-02</fecha></aviso> satisface; fecha 02/11/2026 no es xs:date de ese formato; id -3 no es positivo; invertir orden de elementos viola xs:sequence. Un documento puede estar perfectamente anidado y no cumplir esquema. En producción, agregar restricciones de longitud y namespace si contrato lo requiere. La validación no controla identidad ni permisos de negocio.

XPath /aviso/titulo selecciona elemento; string(/aviso/titulo) obtiene valor textual en contexto XPath compatible. /aviso/@id selecciona atributo. //titulo selecciona descendientes de cualquier nivel; puede encontrar más nodos que una ruta específica. Una plantilla XSLT puede convertir avisos a HTML con xsl:for-each y xsl:value-of, escapando texto según procesador y modo de salida. No permitir que documentos entrantes elijan hojas de estilo remotas sin política.

### CSS específico y eventos

Si una regla .aviso {color: navy;} y otra #urgente {color:red;} se aplican al mismo elemento, gana selector de id en igualdad de origen/capa/importancia. Si dos reglas de clase iguales compiten, en condiciones equivalentes gana la última. Colocar !important para todo destruye capacidad de composición; preferir estilos por componentes con especificidad moderada. Los callbacks asociados a resize continuo pueden ejecutar demasiadas veces; usar CSS responsive cuando sea posible, y throttling/debounce para cálculo específico. Debounce espera intervalo tras última entrada, throttle limita frecuencia durante flujo continuo. No usar ambos como sustituto de control de tasa del servidor.

Una petición de autocompletado "re" tarda 700 ms y "red" 100 ms. Si se muestran al resolver, resultados de "re" pueden sobrescribir "red". Cancelar petición anterior con AbortController cuando procede, o guardar identificador creciente y descartar respuestas obsoletas. Aunque se cancele en cliente, servidor pudo comenzar operación; para mutaciones se necesita idempotencia. Para ayuda de asistencia, anunciar número de resultados cuando se estabiliza y mantener foco en campo.

### DevTools y proceso de diagnóstico

Si la UI no funciona en móvil pero en escritorio sí, comprobar viewport, red, consola, compatibilidad de API, tamaño de recursos y layout real; emulación ayuda, pero no sustituye dispositivo. Network muestra métodos, códigos, timings y payloads (no copiar tokens o datos sensibles). Elements permite inspeccionar DOM y estilos calculados. Performance analiza tareas largas, layout y paint; Accessibility inspecciona árbol accesible. Storage muestra cookies, caches y almacenamiento; revisar que credenciales no se persistan inadecuadamente. Si el servidor devuelve CORS error en navegador pero curl funciona, comprobar Origin, preflight y cabeceras; no recomendar desactivar seguridad del navegador. Si una página carga lenta por 5 MB de imágenes, medir y usar variantes optimizadas antes de introducir complejidad de framework.


## Profundización. Ciclo de una página, herramientas y compatibilidad

Un documento HTML referencia estilo, script, fuente e imágenes. El navegador recibe HTML y descubre recursos a medida que parsea, puede priorizar CSS para presentar sin cambios bruscos, y ejecuta scripts según atributos y tipo. La métrica LCP representa momento de renderizado de gran elemento de contenido relevante en viewport según definición de métrica; INP evalúa latencia de interacción a lo largo de visita; CLS cuantifica cambios inesperados de layout. Estas métricas de experiencia no reemplazan medir tarea completada ni accesibilidad. Reservar dimensiones de imágenes reduce cambios de disposición, reducir JS inicial evita tareas largas y usar fuentes apropiadas evita texto invisible. No optimizar eliminando foco o etiquetas.

Los recursos se almacenan según reglas HTTP, ETag y Cache-Control. Si estilo.css cambia y cliente conserva caché larga, usar archivo con huella de contenido y referenciar desde HTML actualizado. Service worker necesita estrategia: cache-first para recursos inmutables, network-first para ciertos datos actualizables, stale-while-revalidate cuando es aceptable mostrar versión previa mientras actualiza. No cachear resultados personales en almacén compartido ni operar offline con permisos caducados. En versión nueva, migrar/limpiar caches de forma segura; trabajadores antiguos pueden controlar pestañas hasta activación conforme a ciclo de vida.

### Formularios y sesión

Un control select con option value="1" establece valor técnico distinto de texto visible. Un campo input type=number puede aceptar formato según agente, pero backend debe validar rango y tipo. Los inputs ocultos pueden modificarse; usuario puede alterar parámetros. Al recibir POST, una aplicación de servidor puede aplicar patrón Post/Redirect/Get para evitar reenvío accidental al recargar, con 303 al recurso que muestra resultado. Esto no sustituye idempotencia frente a doble clic o reintentos de red. Para adjuntos multipart, asignar límites de tamaño antes de procesar toda petición, evitar nombres como ruta real y verificar naturaleza de archivo por biblioteca. Si subida se divide en partes, definir identificación de sesión, integridad, expiración y autorización.

Cookie, sesión y token representan cuestiones distintas. Un identificador opaco de sesión apunta a estado servidor; JWT puede contener claims verificables. En navegador, enviar cookies automáticamente crea necesidad de antifalsificación en operaciones mutadoras. SameSite distingue sitio en términos del agente, no origen exacto; same-origin incluye puerto, subdominios pueden ser same-site pero distintos orígenes. HttpOnly impide acceso JS normal, no evita envío automático ni todas consecuencias de XSS. CSP limita fuentes de scripts y otros recursos y puede reducir impacto, no sustituye codificación/contexto. No usar unsafe-inline indiscriminadamente; establecer política apropiada, probar y ajustar sin bloquear mecanismos requeridos de accesibilidad.

### Internacionalización y localización

Internacionalización (i18n) prepara código y diseño para idiomas/regiones sin reescribir lógica; localización (l10n) adapta textos, fecha, formatos, moneda y mensajes al contexto. No concatenar frases asumiendo orden gramatical fijo; realizar traducciones completas con variables identificadas y tratamiento de plural. En castellano y otras lenguas, interfaces pueden expandir texto; evitar cajas ajustadas a longitud inglesa. Para árabe u otras escrituras de derecha a izquierda se utiliza dir adecuado y propiedades CSS lógicas (margin-inline, padding-block). Los datos persistidos mantienen formato inequívoco independiente de representación: fecha en ISO/valor temporal, número decimal sin separador localizado en JSON, formato visual con Intl.NumberFormat o mecanismos backend. Un código postal conserva ceros iniciales.

Ejemplo: usuario ve 02/12/2026 según locale español, el servicio transmite "2026-12-02" para fecha de calendario sin hora; un instante de evento se transmite con zona o UTC según contrato y se presenta en zona del usuario. No convertir una fecha de calendario a instante medianoche UTC sin considerar cambio de día en otras zonas. Ordenar cadenas alfabéticamente depende de locale/collation; no suponer que comparar unidades Unicode produce orden lingüístico esperado. Las traducciones pueden requerir validación accesible de nombre/idioma y documentación de cambios.

### Estructura de proyecto web

Una aplicación puede tener public/ para estáticos, src/ para módulos, tests/, templates/ si SSR, config y scripts. El gestor npm define dependencias en package.json y lockfile; bundler transforma módulos, minifica y divide chunks. Transpilación adapta sintaxis a objetivo, polyfills implementan APIs faltantes cuando posible; no toda función puede simularse de forma segura o completa. La minificación reduce bytes, no es protección de fuente o secretos: todo código cliente puede inspeccionarse. Un sourcemap facilita depuración pero puede exponer código fuente y rutas, publicar según política. Variables de entorno usadas en compilación frontend pueden quedar embebidas en JS; ninguna clave privada de servidor debe pasar ahí.

Separar compilación cliente y backend facilita despliegue, pero dependencias de contrato requieren pruebas. Un cambio de nombre de campo debe coordinar API y UI con compatibilidad durante despliegue. Un framework como React, Vue o Angular gestiona componentes mediante modelos propios; no reemplaza conocimientos de HTML, CSS, DOM y HTTP. SSR/CSR y routing afectan historial, links directos y títulos. Tras navegación SPA, actualizar título y gestionar foco para que usuarios de asistencia perciban cambio; no confiar solo en animación. Las aplicaciones deben soportar errores de recurso: si API falla, mostrar estado distinguible de lista vacía. Una selección vacía puede ser éxito válido; un error exige acción o reintento.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_7](https://github.com/gabrilov/tai/blob/main/md/b3_7.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Frameworks y bibliotecas de desarrollo front-end

**Bibliotecas de JavaScript**

Las bibliotecas de JavaScript consisten típicamente en uno o más archivos que contienen funciones personalizadas diseñadas para acelerar o habilitar la escritura de funcionalidades estandarizadas.
- **jQuery:** Es una de las bibliotecas más extendidas para el desarrollo front-end. Su propósito principal es simplificar la interacción con los documentos HTML (manipulación del DOM), el manejo de eventos, la ejecución de animaciones y la implementación de peticiones mediante la tecnología AJAX. Permite lograr interactividad compleja escribiendo una cantidad de código significativamente menor al requerido empleando JavaScript puro, al mismo tiempo que soluciona los problemas de compatibilidad cruzada entre diferentes navegadores.
- **React:** Es una biblioteca fundamentalmente orientada a la creación de interfaces de usuario. Su arquitectura se basa en la creación de componentes reutilizables y en la utilización de un DOM virtual en memoria que optimiza drásticamente el proceso de renderizado y las actualizaciones visuales en la interfaz.
- **Knockout:** Constituye una biblioteca ligera que facilita la construcción de interfaces dinámicas. Permite minimizar la duplicación de elementos del DOM mediante el uso de plantillas predefinidas y vincula de forma directa los elementos HTML con objetos de datos subyacentes en JavaScript sin requerir de transformaciones adicionales como JSX.

**Frameworks de CSS**

Los frameworks de CSS son bibliotecas preprocesadas destinadas a simplificar y asegurar el cumplimiento de los estándares en el diseño y la maquetación de las páginas web. Se incorporan en el proyecto, de manera análoga a cualquier otro recurso, como hojas de estilo externas referenciadas mediante la etiqueta HTML `<link>`.
- **Bootstrap:** Es el framework de CSS con mayor implantación en la industria y en el desarrollo de la Administración Pública. Facilita enormemente el Diseño Web Responsivo (RWD) mediante la provisión de un sistema de rejilla (grid system) flexible y a una extensa colección de componentes preestilizados (como botones, formularios o paneles).
- Otros frameworks o utilidades relevantes en el ámbito de las hojas de estilo incluyen herramientas como Tailwind, Foundation, Blueprint, Cascade Framework y Materialize.

### Diseño adaptable con Flexbox y Grid

**CSS Grid Layout**

CSS Grid Layout (o simplemente Grid) es el primer sistema de maquetación de CSS creado de forma nativa para resolver problemas de diseño bidimensional. Esto implica que posee la capacidad de controlar simultáneamente la disposición de filas y columnas, transformando radicalmente la forma de diseñar interfaces gráficas web.

Un elemento del DOM se convierte en un contenedor de cuadrícula al aplicar la propiedad `display` con el valor `grid` o `inline-grid`. Este sistema incorpora una terminología técnica específica indispensable:
- **Líneas de cuadrícula (Grid Lines):** Son las líneas divisorias (verticales u horizontales) que estructuran el esqueleto de la cuadrícula.
- **Pistas de cuadrícula (Grid Tracks):** Representan el espacio delimitado entre dos líneas de cuadrícula adyacentes, concepto equivalente a una fila o una columna.
- **Celdas de cuadrícula (Grid Cells):** Es la unidad básica y mínima de la cuadrícula, el espacio intersección delimitado por dos líneas de fila y dos líneas de columna adyacentes.
- **Áreas de cuadrícula (Grid Areas):** Es el espacio total rodeado por cuatro líneas de cuadrícula específicas, pudiendo estar compuesto por la agrupación lógica de cualquier número de celdas de cuadrícula.

Las propiedades fundamentales para la construcción de una cuadrícula en el **contenedor padre** incluyen:
- `grid-template-columns` y `grid-template-rows`: Definen explícitamente la cantidad y el tamaño de las pistas (columnas y filas). Admiten longitudes convencionales, porcentajes o la unidad fraccional `fr` exclusiva de Grid, que representa el cálculo matemático de una fracción del espacio libre disponible en el contenedor.
- `gap` (anteriormente `grid-gap`): Establece explícitamente el espacio mínimo de separación estricta entre los elementos de la cuadrícula (el canalón o gutter), incidiendo únicamente en los espacios interiores y no en los bordes exteriores.

El posicionamiento de los **elementos hijos** dentro de la cuadrícula se controla mediante las propiedades `grid-column` y `grid-row`, indicando numéricamente (o por nombre) en qué líneas exactas de cuadrícula comienza y termina la ocupación de dicho elemento.

### Preprocesadores CSS: Sass y Less

**Capacidades y ventajas estructurales**

Tanto Sass como Less comparten un núcleo de funcionalidades diseñadas para agilizar la producción en el front-end y mejorar la mantenibilidad del código.
- **Variables:** Permiten almacenar información transversal (como códigos de colores hexadecimales, tamaños de fuentes o márgenes) bajo un identificador reutilizable. Si la imagen corporativa cambia, el desarrollador solo debe modificar la variable en un único punto centralizado.
- **Anidamiento (Nesting):** Facilita la escritura de selectores reflejando visualmente en el código la misma jerarquía y dependencia estructural que posee el documento HTML (el DOM). Esto elimina la necesidad de reescribir continuamente los selectores padre, minimizando la redundancia.
- **Mixins:** Actúan como plantillas o funciones que agrupan múltiples declaraciones de CSS. Permiten encapsular bloques de propiedades que pueden ser inyectados en diferentes selectores a lo largo del proyecto, aceptando incluso el paso de parámetros para aplicar estilos dinámicos.
- **Parciales e Importaciones:** Permiten fragmentar el código en múltiples archivos pequeños y manejables (parciales) que posteriormente se ensamblan y compilan en una única hoja de estilo CSS final, reduciendo las peticiones HTTP y organizando el entorno de trabajo.
- **Operaciones matemáticas y lógicas:** Posibilitan la ejecución de cálculos aritméticos (sumas, divisiones, porcentajes) directamente sobre las unidades de medida en el código.

**SASS (Syntactically Awesome Style Sheets)**

Sass es el preprocesador más popular y consolidado en la industria del diseño web (apoyado oficialmente por entornos de gran envergadura como Bootstrap a partir de su versión 4). Originalmente fue desarrollado sobre el lenguaje Ruby.

Sass destaca técnicamente por ofrecer una lógica de programación completa, incluyendo la capacidad de crear bucles (iteraciones) y realizar distinciones de casos (condicionales if/else), superando las capacidades puramente estéticas.

Arquitectónicamente, Sass soporta el uso de dos sintaxis diferentes, determinando la extensión del archivo según la opción escogida:
- **Sintaxis SASS (Indentada o extensión `.sass`):** Es la sintaxis original. Prescinde por completo de las llaves `{ }` para crear bloques y de los puntos y comas `;` para finalizar sentencias. Se fundamenta estrictamente en la indentación (tabulaciones) y los saltos de línea para estructurar el código.
- **Sintaxis SCSS (Sassy CSS o extensión `.scss`):** Nació para facilitar la curva de aprendizaje de los diseñadores acostumbrados a CSS. Es un superconjunto directo de CSS, lo que implica que cualquier código CSS válido es también un código SCSS válido. Utiliza obligatoriamente llaves para las agrupaciones y punto y coma al final de cada declaración.

**LESS**

Less es un potente preprocesador de hojas de estilo que se diferencia de Sass en su entorno de ejecución base, ya que fue diseñado para compilarse utilizando el motor de JavaScript.

El código en Less es intrínsecamente un superconjunto de CSS (de forma análoga a la sintaxis SCSS de Sass), por lo que obliga al uso estándar de la sintaxis basada en llaves y puntos y comas, no ofreciendo una alternativa indentada sin símbolos.

A nivel funcional, aunque soporta la creación de variables y el uso intensivo de mixins, la lógica computacional de Less es más limitada que la de Sass. En lugar de ofrecer bucles y estructuras lógicas explícitas como las de los lenguajes de programación, Less se apoya en habilitar condicionales asociados únicamente a la activación de mixins según la situación requerida.

### Compatibilidad entre navegadores y dispositivos

La compatibilidad cruzada (cross-browser compatibility) es la práctica de la ingeniería de software web orientada a asegurar que una página o aplicación funcione correctamente en la mayor cantidad de dispositivos y motores de renderizado posibles. Garantizar esta compatibilidad constituye uno de los mayores retos técnicos del desarrollo web contemporáneo.

A pesar de los esfuerzos de estandarización promovidos por el W3C, cada navegador web utiliza su propio motor de renderizado para interpretar y visualizar el código, lo que provoca que el soporte de características de lenguajes como CSS o HTML no sea implementado de manera uniforme ni simultánea por todos los fabricantes.

**Estrategias de desarrollo compatibles**

Para hacer frente a la disparidad de soporte tecnológico entre navegadores modernos y antiguos (o entornos con recursos limitados), la industria adopta dos estrategias metodológicas fundamentales e inversas entre sí: la mejora progresiva y la degradación elegante.

| **Estrategia arquitectónica** | **Enfoque de diseño** | **Descripción técnica operativa** |
| --- | --- | --- |
| Mejora progresiva (Progressive enhancement) | De abajo hacia arriba (Bottom-up) | Proporciona una base funcional mínima universal y añade características avanzadas si el navegador del cliente lo soporta. |
| Degradación elegante (Graceful degradation) | De arriba hacia abajo (Top-down) | Construye la experiencia completa para navegadores modernos y ofrece una alternativa simplificada para los antiguos. |

**Detección de características y Polyfills**

Históricamente, los desarrolladores empleaban técnicas de detección del navegador (leyendo la cadena User-Agent) y aplicaban técnicas de programación específicas, conocidas como CSS hacks o filtros, para corregir la visualización en motores problemáticos como Internet Explorer. 

En la actualidad, las mejores prácticas de la ingeniería web establecen el uso de la **detección de características** (feature detection). Este modelo no identifica qué navegador está usando el cliente, sino que evalúa mediante código si el entorno local soporta o no la tecnología que se pretende ejecutar.

Para implementar este modelo se utilizan los siguientes recursos técnicos:
- **Directiva `@supports` en CSS:** El estándar CSS3 define la directiva `@supports`, la cual permite a los programadores formular consultas de características (feature queries) especificando directamente en la hoja de estilos bloques de reglas que solo se aplicarán si el navegador admite una función CSS concreta.
- **Polyfills:** Cuando el código CSS o las APIs de HTML5 no son compatibles con versiones antiguas de un navegador, la funcionalidad faltante se inyecta y emula generalmente proporcionando polyfills programados en el lenguaje JavaScript.

### Aplicaciones web progresivas (PWA)

**Características y ventajas arquitectónicas**

El desarrollo de PWA soluciona la fragmentación de mantener códigos fuente distintos para iOS, Android y web de escritorio. Al combinar las virtudes de los ecosistemas web y nativo, proveen una serie de capacidades técnicas muy definidas:

| **Característica / Ventaja** | **Descripción técnica y operativa** |
| --- | --- |
| **Independencia de conectividad** | Gracias a los Service Workers, pueden funcionar sin conexión a Internet (offline) o en redes de mala calidad. |
| **Instalabilidad** | El Web App Manifest permite añadir la aplicación a la pantalla de inicio del dispositivo sin usar un store. |
| **Actualización continua** | Se actualizan de forma transparente en el servidor sin requerir la descarga manual de parches o versiones. |
| **Apariencia nativa** | Capacidad de ejecutarse a pantalla completa, ocultando la interfaz y la barra de direcciones del navegador. |

### Validación de documentos: DTD y XML Schema

**Document Type Definition (DTD)**

Un DTD (Document Type Definition) es un metalenguaje clásico que permite definir las características y restricciones de un vocabulario XML, estableciendo qué elementos pueden anidarse dentro de otros, el número de ocurrencias permitidas y los atributos exigidos.

La sintaxis empleada en la construcción de un DTD es propia y difiere radicalmente del lenguaje XML. Esta solución arquitectónica presenta importantes limitaciones estructurales:
- **Inflexibilidad de validación:** La validación contra un DTD es un proceso de "todo o nada". La validación fallará obligatoria e inmediatamente si cualquier parte del documento XML no coincide con las directrices del DTD.
- **Carencia de tipos de datos avanzados:** Un DTD trata la inmensa mayoría del contenido y los atributos como cadenas de texto plano (Character Data), siendo incapaz de validar de forma nativa estructuras numéricas complejas, expresiones regulares o formatos de fecha estándar.

### XML Schema (XSD)

**Tipos de datos y derivación**

XML Schema proporciona un soporte exhaustivo para tipos de datos primitivos, tales como `xs:string`, `xs:integer`, `xs:decimal`, `xs:float`, `xs:date` y `xs:duration`. 

El aspecto más potente de esta especificación es la capacidad de crear tipos personalizados (user-defined) mediante dos operaciones fundamentales:
- **Restricción (Restriction):** Permite acotar el dominio de un tipo de dato base existente. Se emplea habitualmente para fijar un valor mínimo (`minInclusive`), un valor máximo (`maxInclusive`), o para forzar el cumplimiento de una expresión regular o patrón específico (`pattern`).
- **Extensión (Extension):** Permite añadir nuevas capacidades a un tipo de dato simple, siendo el caso de uso más habitual la incorporación de atributos adicionales a un elemento que únicamente contenía texto.

### Derivaciones relevantes: SVG, MathML y XHTML

**SVG (Scalable Vector Graphics)**

SVG es un lenguaje de marcado derivado de XML diseñado específicamente para la descripción y representación de gráficos vectoriales bidimensionales (2D). Al tratarse de un formato vectorial, las imágenes renderizadas mediante SVG son completamente escalables y no sufren pérdida de calidad al modificar su resolución, a diferencia de los formatos basados en mapas de bits (como JPEG o PNG).

Las características estructurales más importantes de la especificación SVG, estandarizada como recomendación del W3C, son:
- **Tipos de gráficos básicos:** El lenguaje provee etiquetas nativas para definir primitivas geométricas, incluyendo líneas (`line`), polilíneas (`polyline`), polígonos (`polygon`), trazados complejos (`path`), círculos (`circle`), elipses (`ellipse`) y rectángulos (`rect`).
- **Capacidades avanzadas:** SVG permite la agrupación de gráficos, texto e imágenes, soportando de forma nativa la aplicación de máscaras, filtros matemáticos, transformaciones espaciales y animaciones.
- **Integración web:** Los elementos SVG pueden ser estilizados dinámicamente mediante hojas de estilo CSS y su Modelo de Objetos del Documento (DOM) es manipulable en tiempo real a través de rutinas de JavaScript.

### Componentes internos: motor de renderizado, motor JavaScript y gestión de red

**Motor de JavaScript**

El motor de JavaScript (o intérprete de scripts) es el componente encargado de dotar de lógica, interactividad y dinamismo a las aplicaciones web. Su función es transformar el código fuente en JavaScript en código máquina que pueda ser ejecutado rápidamente por el procesador del dispositivo anfitrión.

Históricamente, los navegadores utilizaban intérpretes puros de bajo rendimiento, pero las implementaciones contemporáneas (tales como V8 en la familia Chromium, SpiderMonkey en Firefox y JavaScriptCore en Safari) han abandonado la interpretación directa en favor de la **compilación Just-In-Time (JIT)**. Este enfoque permite que el código se compile a instrucciones nativas en el propio tiempo de ejecución, logrando niveles de rendimiento que se aproximan a los de los lenguajes compilados estáticamente.

Otro aspecto crítico de la arquitectura de este motor es la recolección de basura (Garbage Collection). Motores modernos como V8 emplean recolectores generacionales (como el denominado Orinoco) que ejecutan técnicas de marcado y barrido (mark-and-sweep) de manera concurrente y paralela. Este diseño es vital para minimizar las pausas de ejecución de los scripts y garantizar una experiencia de usuario fluida sin bloqueos visuales.

**Subsistema de gestión de red**

La gestión de red es el módulo del navegador encargado de orquestar todas las comunicaciones externas del agente de usuario mediante la implementación de los protocolos de Internet. Su responsabilidad es amplia y abarca desde la resolución inicial de dominios (DNS) hasta el establecimiento de canales cifrados y la descarga paralela de recursos.

La evolución de la gestión de red en los navegadores ha estado impulsada por el avance drástico de las especificaciones del protocolo HTTP:
- **HTTP/1.1:** Restringía fuertemente el paralelismo al sufrir de problemas de bloqueo de cabeza de línea (Head-of-Line Blocking), donde una solicitud inicial estancada bloqueaba indefectiblemente las peticiones subsiguientes sobre la misma conexión TCP.
- **HTTP/2:** Introdujo la multiplexación binaria sobre una misma conexión, permitiendo que múltiples solicitudes y respuestas se intercalen simultáneamente sin bloqueos de espera, además de añadir la compresión obligatoria de cabeceras (HPACK).
- **HTTP/3:** Representa el rediseño más disruptivo del subsistema de red al abandonar TCP en favor de **QUIC**, un protocolo de transporte eficiente que corre sobre UDP. QUIC integra la seguridad de TLS 1.3 de forma nativa, lo que reduce radicalmente el tiempo de establecimiento de sesión (permitiendo reanudar conexiones con 0-RTT, sin viajes de ida y vuelta de negociación). Su mayor aporte estructural es evitar el Head-of-Line Blocking a nivel de red, dado que la pérdida de un paquete UDP individual solo frena ese flujo de datos en particular, sin colapsar el resto de peticiones simultáneas.

### Estándares web: W3C y WHATWG

**World Wide Web Consortium (W3C)**

El **World Wide Web Consortium (W3C)** es un consorcio internacional fundado en 1994 por Tim Berners-Lee, el creador de la World Wide Web. 

El enfoque histórico del W3C se ha basado en la publicación de versiones definitivas, estáticas y cerradas de las especificaciones (conocidas como snapshots). Bajo este modelo, el W3C generó los estándares clásicos de la web, como HTML 3.2, HTML 4.01 y las especificaciones basadas en XML como XHTML 1.0. 

A principios de la década de los 2000, el W3C decidió centrar sus esfuerzos en el desarrollo de XHTML 2.0, una tecnología que imponía una sintaxis estricta y rompía la retrocompatibilidad con las versiones anteriores de HTML.

**Web Hypertext Application Technology Working Group (WHATWG)**

El **WHATWG** se formó en el año 2004 como una alianza o consorcio promovido por los principales fabricantes de navegadores de la época (Apple, Mozilla y Opera). 

Este grupo surgió como una reacción directa a la decisión del W3C de abandonar el desarrollo de HTML en favor de XHTML 2.0. El WHATWG abogaba por un enfoque diferente basado en dos principios rectores:
1. **Retrocompatibilidad:** Asegurar que las nuevas tecnologías funcionaran con las implementaciones y el código heredado existente en la Web.
2. **Evolución continua:** Un desarrollo adaptado a las necesidades reales de los desarrolladores de aplicaciones web.

Para ello, el WHATWG introdujo el concepto de **Living Standard** (Estándar Vivo). A diferencia de las versiones cerradas del W3C, un Living Standard es un documento dinámico que nunca se considera "terminado"; se actualiza y mejora continuamente, añadiendo nuevas características sin eliminar la funcionalidad antigua.

**Evolución del conflicto de estándares**

El conflicto arquitectónico y filosófico entre ambas organizaciones pasó por diferentes fases:
- **Colaboración inicial (2007):** El W3C reconoció la viabilidad del trabajo del WHATWG y adoptó la especificación "Web Applications 1.0" como punto de partida para su propio grupo de trabajo de HTML5.
- **Divergencia (2011-2012):** Ambas organizaciones llegaron a la conclusión de que tenían objetivos incompatibles. Mientras el W3C deseaba publicar una versión "terminada" de HTML5 para estandarizarla como Recomendación, el WHATWG quería continuar evolucionando la plataforma mediante su Living Standard.
- **Bifurcación:** A partir de 2012, existieron dos estándares paralelos y en ocasiones contradictorios: el HTML5 estático del W3C y el HTML Living Standard del WHATWG.

**El Acuerdo de 2019 (Memorandum of Understanding)**

La existencia de dos especificaciones distintas sobre la misma tecnología resultaba perjudicial para la interoperabilidad de la industria. Esta tensión histórica culminó el 28 de mayo de 2019, cuando el W3C y el WHATWG firmaron un **Memorandum of Understanding (MoU)**.

Este acuerdo redefinió por completo el marco normativo de los estándares web, estableciendo las siguientes directrices:

1. **Autoridad del WHATWG:** El "HTML Living Standard" y el "DOM Living Standard" mantenidos por el WHATWG se establecen como las únicas versiones autoritativas.
2. **Cese de publicación independiente:** El W3C cede el control sobre estas especificaciones y abandona la publicación de documentos independientes (como HTML 5.3 o DOM 4.1).
3. **Endosos y Recomendaciones:** En lugar de crear sus propios borradores, el grupo de trabajo del W3C se encarga de tomar los Review Drafts periódicos (snapshots) del WHATWG y, mediante su proceso interno, endosarlos para convertirlos en **Recomendaciones (REC)** formales del W3C.
4. **Revisiones Horizontales:** El W3C aporta un valor añadido al ecosistema realizando "revisiones horizontales" rigurosas sobre las especificaciones del WHATWG, centrándose en áreas críticas como **accesibilidad, internacionalización, privacidad y seguridad**.

A continuación se presenta un resumen comparativo de ambas entidades y su rol tras el acuerdo de 2019:

| **Atributo** | **W3C (World Wide Web Consortium)** | **WHATWG (Web Hypertext Application Technology Working Group)** |
| --- | --- | --- |
| **Año de origen** | 1994. | 2004. |
| **Impulsores iniciales** | Tim Berners-Lee. | Fabricantes de navegadores (Apple, Mozilla, Opera). |
| **Enfoque de publicación** | Versiones estáticas y cerradas (snapshots). | Evolución continua y retrocompatibilidad (Living Standard). |
| **Documento principal** | Recomendaciones W3C (REC). | Living Standard de HTML y DOM. |
| **Rol actual tras MoU de 2019** | Revisiones horizontales (seguridad, accesibilidad) y endosos. | Desarrollo y mantenimiento autoritativo de HTML y DOM. |

**Fuentes:** [HTML Living Standard](https://html.spec.whatwg.org/); [MDN: tecnologías web](https://developer.mozilla.org/docs/Web); [WCAG y recursos WAI](https://www.w3.org/WAI/); [W3C: XML](https://www.w3.org/TR/xml/); [W3C: XML Schema](https://www.w3.org/XML/Schema); [ECMAScript](https://tc39.es/ecma262/).
