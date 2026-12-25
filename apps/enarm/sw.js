/* ENARM Assist · Service Worker
   Precaché atómico del motor y de todos los bancos JSON (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("enarm-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "enarm-v1.26";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./selftest.js",
  "./manifest.json",
  "./icon.svg",
  "./icon-180.png",
  "./enarm-schema-1.1.js",
  "../../core/ra-core-1.1.js",
  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../core/ra-sheet-1.0.js",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "./data/manifest-index.json",
  "./data/mi-alto-rendimiento.json",
  "./data/pedi-alto-rendimiento.json",
  "./data/gyo-alto-rendimiento.json",
  "./data/cx-alto-rendimiento.json",
  "./data/ingles-medico.json",
  "./data/srs-perlas-mx.json",
  "./data/vol1-enarm.json",
  "./data/vol2-enarm.json",
  "./data/vol3-enarm.json",
  "./data/vol4-enarm.json",
  "./data/vol5-enarm.json",
  "./data/vol6-enarm.json",
  "./data/vol7-enarm.json",
  "./data/vol8-enarm.json",
  "./data/vol9-enarm.json",
  "./data/vol10-enarm.json",
  "./data/vol11-enarm.json",
  "./data/srs-perlas-vol1-5.json"
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS)).catch(async (err) => {
    await caches.delete(CACHE_NAME);
    throw err;
  }));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((ks) => Promise.all(ks.filter((k) => k.startsWith("enarm-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (e) => {
  if (e.data === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  e.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const hit = await cache.match(e.request, { ignoreSearch: true });
      if (hit) return hit;
      try {
        const res = await fetch(e.request);
        if (res && res.ok && !res.redirected && url.pathname.indexOf("/apps/enarm/") !== -1) cache.put(e.request, res.clone());
        return res;
      } catch (err) {
        if (e.request.mode === "navigate") {
          const shell = await cache.match("./index.html");
          if (shell) return shell;
        }
        throw err;
      }
    })
  );
});
