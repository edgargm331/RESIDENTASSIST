// sw.js — Service Worker de Ritmo v2.1 (residentassist.app/apps/ritmo/)
// Ritmo son varios archivos y nunca debe mezclar uno nuevo con uno viejo: la instalación baja el juego completo (con ?v=<versión>)
// y lo propio ya no cambia dentro de esa caché. Lo que se ve sin internet es siempre ese juego completo.
const CACHE = 'ritmo-v2.1';
const V = '?v=2.1';
const ASSETS = ['./', 'index.html', 'styles.css' + V, 'motor.js' + V, 'app.js' + V, 'vistas.js' + V, 'selftest.js' + V, 'manifest.json', 'icon.svg', 'icon-180.png', 'icon-192.png', 'icon-512.png', '../../core/ra-ds-1.0.css', '../../fonts/crimson-pro.woff2', '../../fonts/commissioner.woff2', '../../core/ra-ritmo-1.0.js?v=1.0.1'];

self.addEventListener('install', e => {
  // cache: 'reload' = directo del servidor, sin lo que el navegador tenga guardado de la versión anterior
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS.map(a => new Request(a, { cache: 'reload' })))));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  // Solo borra cachés de su propio prefijo ("ritmo-"): en residentassist.app
  // el origen es compartido con el Hub y las demás apps, y cada una gestiona
  // su propio Service Worker y caché (ver CLAUDE.md).
  e.waitUntil(
    caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ritmo-') && k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

const conLimite = (req, ms) => {
  const c = new AbortController(), t = setTimeout(() => c.abort(), ms);
  return fetch(req, { signal: c.signal }).finally(() => clearTimeout(t));
};

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;

  e.respondWith(caches.open(CACHE).then(async cache => {
    if (e.request.mode === 'navigate') {
      // La página: primero la red, pero con mala señal (sótanos, elevadores) no espera más de 2.5 s. No se guarda: si la red se
      // corta antes de bajar los demás archivos de una versión nueva, sin internet abre el juego completo anterior.
      try { return await conLimite(e.request, 2500); }
      catch { return (await cache.match('./')) || Response.error(); }
    }
    const guardado = await cache.match(e.request);
    if (!guardado) return fetch(e.request);
    // Lo compartido (/core/ y /fonts/) sale de la caché y se refresca detrás, como en las demás apps; lo propio no se refresca
    if (!url.pathname.includes('/apps/ritmo/')) {
      e.waitUntil(fetch(e.request).then(r => (r && r.ok && r.type === 'basic' ? cache.put(e.request, r) : null)).catch(() => null));
    }
    return guardado;
  }));
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  var target = (e.notification && e.notification.data && e.notification.data.url) || './';
  e.waitUntil(clients.matchAll({ type: 'window' }).then(cs => (cs[0] && cs[0].navigate ? cs[0].navigate(target).then(c => c.focus()) : clients.openWindow(target))));
});
