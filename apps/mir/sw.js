/* MIR Assist · Service Worker
   Precaché atómico del motor y de todos los bancos JSON (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("mir-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "mir-v1.10";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./selftest.js",
  "./manifest.json",
  "./icon.svg",
  "./icon-180.png",
  "./mir-schema-1.0.js",
  "../../core/ra-core-1.1.js",
  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../core/ra-sheet-1.0.js",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "./data/manifest-index.json",
  "./data/med.json",
  "./data/cx.json",
  "./data/pedi.json",
  "./data/gyo.json",
  "./data/psiq.json",
  "./data/prev.json",
  "./data/cardiopulmonar.json",
  "./data/digestivometabolico.json",
  "./data/sistemicas.json",
  "./data/clinicamedica.json",
  "./data/quirurgicas.json",
  "./data/especialidades.json",
  "./data/infancia.json",
  "./data/mujer.json",
  "./data/saludmental.json",
  "./data/epidemiologia.json",
  "./data/saludpublica.json",
  "./data/ritmos.json",
  "./data/analitica.json",
  "./data/consultas.json",
  "./data/exploracion.json",
  "./data/guardiamedica.json",
  "./data/bases.json",
  "./data/cirugia.json",
  "./data/sentidos.json",
  "./data/crecimiento.json",
  "./data/reproductiva.json",
  "./data/conducta.json",
  "./data/metodos.json",
  "./data/perlas-es.json"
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
      .then((ks) => Promise.all(ks.filter((k) => k.startsWith("mir-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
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
        if (res && res.ok && !res.redirected && url.pathname.indexOf("/apps/mir/") !== -1) cache.put(e.request, res.clone());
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
