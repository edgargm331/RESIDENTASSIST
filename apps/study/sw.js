/* Resident Study · Service Worker
   Precaché atómico del motor y de todo el contenido publicado (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("study-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "study-v0.1.1";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./manifest.json",
  "./icon.svg",
  "../../core/ra-core-1.1.js",
  "../../core/ra-ds-1.0.css",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "./contenido/modulos.json",
  "./contenido/tyo/temario.json",
  "./contenido/tyo/fractura-cadera.json",
  "./contenido/tyo/fractura-radio-distal.json",
  "./contenido/tyo/fracturas-expuestas.json",
  "./contenido/tyo/sindrome-compartimental.json",
  "./contenido/tyo/politrauma-control-danos.json",
  "./contenido/tyo/lesion-lca.json",
  "./contenido/tyo/lumbalgia-hernia-discal.json",
  "./contenido/tyo/artritis-septica-osteomielitis.json",
  "./contenido/tyo/displasia-cadera.json",
  "./contenido/tyo/tumor-oseo.json"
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
      .then((ks) => Promise.all(ks.filter((k) => k.startsWith("study-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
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
        if (res && res.ok && !res.redirected && url.pathname.indexOf("/apps/study/") !== -1) cache.put(e.request, res.clone());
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
