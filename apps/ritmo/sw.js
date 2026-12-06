const CACHE = 'ritmo-v1.1';
const ASSETS = ['./', 'index.html', 'styles.css', 'app.js', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png', '../../core/ra-ds-1.0.css', '../../fonts/crimson-pro.woff2', '../../fonts/commissioner.woff2', '../../core/ra-ritmo-1.0.js'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)));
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

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;

  e.respondWith(
    fetch(e.request)
      .then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      })
      .catch(() => caches.match(e.request))
  );
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  var target = (e.notification && e.notification.data && e.notification.data.url) || './';
  e.waitUntil(clients.matchAll({ type: 'window' }).then(cs => (cs[0] && cs[0].navigate ? cs[0].navigate(target).then(c => c.focus()) : clients.openWindow(target))));
});
