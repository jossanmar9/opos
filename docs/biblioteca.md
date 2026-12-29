# Mi biblioteca

Personaliza la lectura, guarda temas favoritos y prepara el estudio sin conexión. Todo se guarda en tu navegador.

<div id="portal-library">
<div class="plus-grid">
<section class="plus-card"><h2>Lectura</h2><label>Tamaño de texto <select id="pl-size"><option value="normal">Normal</option><option value="large">Grande</option><option value="xl">Muy grande</option></select></label><p>El tamaño se aplica a los temarios de este portal.</p></section>
<section class="plus-card"><h2>Cuenta atrás</h2><label for="pl-date">Fecha de examen (opcional)</label><input id="pl-date" type="date"><button id="pl-clear-date" type="button">Quitar fecha</button><strong id="pl-countdown"></strong><p>Introduce la fecha indicada por las bases, no una estimación del portal.</p></section>
<section class="plus-card"><h2>Estudio sin conexión</h2><p>Guarda las 52 páginas de teoría y recursos básicos. Los PDF grandes y vídeos externos no se descargan automáticamente.</p><button id="pl-offline" type="button">Guardar temarios sin conexión</button><p id="pl-offline-status" role="status"></p><button id="pl-install" type="button" hidden>Instalar aplicación</button><p>También puedes usar la opción de instalación del navegador, si es compatible.</p></section>
<section class="plus-card"><h2>Copia integral de progreso</h2><p>Incluye las dos aplicaciones de tests, herramientas, tarjetas y favoritos. Importar sustituye esos datos tras pedir confirmación.</p><button id="pl-export" type="button">Exportar copia</button><label>Importar copia<input id="pl-import" type="file" accept=".json,application/json"></label><p id="pl-backup-status" role="status"></p></section>
</div>
<h2>Temas favoritos</h2><p>Abre un tema y pulsa «Guardar favorito» encima del texto. No modifica su estado de estudio.</p><div id="pl-favorites"></div>
<h2>Continuar donde lo dejaste</h2><div id="pl-recent"></div>
</div>
