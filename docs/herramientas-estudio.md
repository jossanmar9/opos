# Herramientas de estudio

Organiza tu preparación de TAI y Ayuntamiento de Castellón. Tu progreso se guarda en este navegador, sin cuentas ni conexión con un servidor.

[Plan automático y diagnóstico](mi-preparacion.md){ .md-button .md-button--primary } [Cuaderno del opositor](recta-final.md){ .md-button }

<div id="study-tools">

<div class="st-hero">
  <div><h2>Tu espacio de estudio</h2><p>Elige un itinerario, registra el trabajo y revisa lo que todavía te cuesta.</p></div>
  <a class="md-button md-button--primary st-youtube" href="https://www.youtube.com/channel/UCQdb8SIyJadEbzgrVyjQJ0w" target="_blank" rel="noopener noreferrer">Sesiones Pomodoro en YouTube</a>
</div>

<p class="st-hint">El canal de YouTube contiene sesiones de concentración; se abre en otra pestaña. No hay temporizador integrado. Registra aquí los minutos que hayas estudiado.</p>
<div class="st-controls"><label for="st-exam">Oposición</label><select id="st-exam"><option value="all">Ambas oposiciones</option><option value="tai">TAI 2026</option><option value="cas">Ayuntamiento de Castellón 2026</option></select><button type="button" id="st-focus" aria-pressed="false">Modo concentración</button></div>
<div class="st-metrics" aria-live="polite">
 <div><span>Temas dominados</span><strong id="st-dominated">0 / 52</strong></div>
 <div><span>Estudio esta semana</span><strong id="st-hours">0 min</strong></div>
 <div><span>Repasos y tarjetas pendientes</span><strong id="st-due">0</strong></div>
 <div><span>Errores de test</span><strong id="st-misses">0</strong></div>
</div>
<nav class="st-tabs" aria-label="Herramientas de estudio">
 <button type="button" data-panel="progress" aria-pressed="true">Progreso</button><button type="button" data-panel="plan" aria-pressed="false">Planificador</button><button type="button" data-panel="review" aria-pressed="false">Repasos</button><button type="button" data-panel="cards" aria-pressed="false">Tarjetas</button><button type="button" data-panel="errors" aria-pressed="false">Errores y estadísticas</button><button type="button" data-panel="resources" aria-pressed="false">Plantillas y consejos</button>
</nav>
<p id="st-message" role="status" class="st-message"></p>
<noscript><p>Activa JavaScript para utilizar las herramientas interactivas.</p></noscript>

<section data-section="progress">
 <h2>Progreso del temario</h2><p>Marca en estudio, necesita repaso o dominado según lo que seas capaz de explicar sin consultar. Los estados son autoevaluaciones; no indican una nota de examen.</p>
 <div class="st-controls"><label for="st-search">Buscar tema</label><input id="st-search" type="search" placeholder="Ej. redes, SQL…"><label for="st-filter">Estado</label><select id="st-filter"><option value="all">Todos</option><option value="pending">Pendiente</option><option value="studying">En estudio</option><option value="review">Necesita repaso</option><option value="mastered">Dominado</option></select></div>
 <progress id="st-progress" max="52" value="0" aria-label="Temas dominados"></progress><p id="st-progress-label"></p>
 <div id="st-topics" class="st-list"></div>
</section>
<section data-section="plan" hidden>
 <h2>Planificador y horas de estudio</h2>
 <p>Registra sesiones reales, no el tiempo que tenías previsto dedicar. Las franjas pueden ajustarse a tu jornada.</p>
 <div class="st-grid">
 <div class="st-card"><h3>Plan semanal</h3><div class="st-controls"><button id="st-prev-week" type="button">← Anterior</button><strong id="st-week"></strong><button id="st-next-week" type="button">Siguiente →</button><button id="st-this-week" type="button">Esta semana</button></div>
 <form id="st-plan-form" class="st-form"><label>Fecha<input id="st-plan-date" type="date" required></label><label>Tema<select id="st-plan-topic" required></select></label><label>Objetivo<input id="st-plan-goal" maxlength="160" placeholder="Ej. explicar DORA sin mirar" required></label><label>Minutos previstos<input id="st-plan-min" type="number" min="5" max="600" value="50" required></label><button type="submit">Añadir tarea</button></form>
 <div id="st-plan-list" class="st-list"></div></div>
 <div class="st-card"><h3>Registrar sesión</h3><form id="st-log-form" class="st-form"><label>Fecha<input id="st-log-date" type="date" required></label><label>Tema<select id="st-log-topic" required></select></label><label>Tipo de trabajo<select id="st-log-kind"><option>Teoría</option><option>Repaso</option><option>Test</option><option>Laboratorio</option><option>Simulacro</option></select></label><label>Minutos reales<input id="st-log-min" type="number" min="1" max="720" value="50" required></label><button type="submit">Guardar sesión</button></form>
 <div id="st-log-list" class="st-list"></div></div>
 </div>
</section>
<section data-section="review" hidden>
 <h2>Calendario de repasos</h2><p>Cuando marques un tema en estudio o dominado se programa un repaso inicial. Al recordar sin mirar, el intervalo crece: 1, 3, 7, 14 y 30 días. Si fallas, vuelve a empezar. Puedes cambiar la próxima fecha.</p>
 <label for="st-review-filter">Ver</label> <select id="st-review-filter"><option value="due">Pendientes hasta hoy</option><option value="all">Todos los programados</option></select>
 <div id="st-review-list" class="st-list"></div>
</section>
<section data-section="cards" hidden>
 <h2>Tarjetas de memorización</h2><p><a class="md-button" href="../repaso-inteligente/">Banco de 1.560 tarjetas por tema</a></p><p>Intenta responder antes de revelar la solución. Las tarjetas iniciales son ejemplos; añade las tuyas según los errores que detectes.</p>
 <div class="st-card st-flash"><div id="st-card-count"></div><div id="st-card-question"></div><div id="st-card-answer" hidden></div><div class="st-controls"><button type="button" id="st-reveal">Mostrar respuesta</button><button type="button" id="st-card-fail" hidden>No lo recordaba</button><button type="button" id="st-card-pass" hidden>Lo recordaba</button><button type="button" id="st-card-skip">Saltar</button></div></div>
 <div class="st-grid">
 <div class="st-card"><h3>Crear tarjeta</h3><form class="st-form" id="st-card-form"><label>Tema<select id="st-card-topic" required></select></label><label>Pregunta<textarea id="st-card-front" rows="2" maxlength="300" required></textarea></label><label>Respuesta<textarea id="st-card-back" rows="3" maxlength="900" required></textarea></label><button type="submit">Guardar tarjeta</button></form></div>
 <div class="st-card"><h3>Mis tarjetas</h3><div id="st-card-list" class="st-list"></div></div></div>
</section>
<section data-section="errors" hidden>
 <h2>Errores y resultados de tests</h2><p>Consulta los fallos guardados por los entrenamientos de cada oposición. Las estadísticas por tema y bloque cuentan los intentos evaluables de las sesiones realizadas a partir de esta actualización; los totales históricos incluyen las sesiones anteriores que sigan guardadas.</p>
 <div class="st-controls"><a class="md-button" href="../tai-2026/practica/#errores">Repasar fallos TAI</a><a class="md-button" href="../castellon-2026/entrenament/#retry">Repasar fallos Castellón</a></div>
 <div id="st-test-summary" class="st-metrics"></div><h3>Rendimiento por bloque y tema</h3><div id="st-test-stats" class="st-list"></div>
 <h3>Cuaderno de errores automático</h3><div id="st-auto-errors" class="st-list"></div>
 <h3>Mis notas de error</h3><form class="st-form" id="st-error-form"><label>Tema<select id="st-error-topic" required></select></label><label>Qué confundí<textarea id="st-error-what" rows="2" maxlength="500" required></textarea></label><label>Corrección y regla para recordarlo<textarea id="st-error-fix" maxlength="900" rows="3" required></textarea></label><button type="submit">Guardar anotación</button></form><div id="st-my-errors" class="st-list"></div>
</section>
<section data-section="resources" hidden>
 <h2>Plantillas y consejos</h2><p>Recursos para imprimir o guardar como PDF desde el navegador.</p>
 <div class="st-controls"><a class="md-button" href="../herramientas/plantillas.html" target="_blank" rel="noopener">Plantillas Cornell y plan semanal</a><a class="md-button" href="../guia-estudio/">Guía de estudio completa</a></div>
 <h3>Lista de comprobación diaria</h3><div id="st-checklist" class="st-list"></div>
 <h3>Antes y durante el examen</h3><ul><li>Comprueba las bases de la convocatoria, el tipo de prueba y la penalización vigente.</li><li>Lee el enunciado entero; señala palabras como «excepto», «incorrecta» o «siempre».</li><li>Descarta opciones por motivos concretos, no por intuiciones sobre la longitud de las respuestas.</li><li>Marca las dudas, distribuye el tiempo y reserva unos minutos para revisar.</li><li>En desarrollo, estructura la respuesta en concepto, explicación, ejemplo y conclusión.</li></ul>
 <h3>Guardar una copia de tu organización</h3><p>Exporta o importa el progreso de estas herramientas (temas, sesiones, tareas, tarjetas y notas). Los historiales de los dos entrenamientos no se incluyen en esta copia. Para realizar una copia integral, utiliza <a href="../biblioteca/">Mi biblioteca</a>. Importar sustituye los datos de estas herramientas tras confirmación.</p>
 <div class="st-controls"><button type="button" id="st-export">Exportar JSON</button><label class="st-upload">Importar JSON<input type="file" id="st-import" accept=".json,application/json"></label><button type="button" id="st-reset">Restablecer herramientas</button></div>
</section>
</div>
