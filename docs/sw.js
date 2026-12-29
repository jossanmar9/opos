/* Only cache same-origin public portal resources. No video, credentials or private APIs. */
const CACHE='opos-public-study-v2',BASE=new URL('./',self.location.href);
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(['./','guia-estudio/','herramientas-estudio/','repaso-inteligente/','biblioteca/','recursos-estudio/','herramientas/temas.json','repaso/tarjetas.json','repaso/glosario.json','repaso/esquemas.json'].map(p=>new URL(p,BASE))))));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url);
 if(e.request.method!=='GET'||u.origin!==BASE.origin||!u.pathname.startsWith(BASE.pathname)||/\.pdf$|\.zip$/i.test(u.pathname)||e.request.headers.has('range'))return;
 e.respondWith((async()=>{let cache=await caches.open(CACHE);try{const r=await fetch(e.request);if(r.ok&&r.type==='basic')await cache.put(e.request,r.clone());return r}catch{const hit=await cache.match(e.request);if(hit)return hit;if(e.request.mode==='navigate')return new Response('<!doctype html><meta charset="utf-8"><title>Sin conexión</title><h1>Esta página no está guardada</h1><p>Conéctate para descargarla o vuelve a la biblioteca.</p><a href="'+new URL('biblioteca/',BASE)+'">Mi biblioteca</a>',{headers:{'Content-Type':'text/html;charset=utf-8'}});return Response.error()}})());
});
