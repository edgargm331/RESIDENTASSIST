// sw.js — Service Worker Offline-First para Resident Assist (residentassist.app)
const CACHE_NAME = "resident-assist-hub-v0.41";
// La página obligatoria es "./": Cloudflare redirige "./index.html" y una página redirigida no abre desde la caché.
const CORE_ASSETS = ["./"];
// Los íconos que pinta el Hub (los de /apps/ no se guardaban y sin internet salían rotos)
const ICONOS = ["anest", "cx", "derma", "enarm", "geri", "gyo", "mg", "mi", "mir", "oftalmo", "orl", "pedi", "psiq", "radio", "receta", "ritmo", "study", "uci", "urg", "usmle"].map((id) => "./apps/" + id + "/icon.svg");
const OPTIONAL_ASSETS = [...ICONOS, "./index.html", "./manifest.json", "./icon.svg", "./icon-180.png", "./favicon.ico", "./img/tyo.svg", "./img/pantallas/hub-oscuro.webp", "./img/pantallas/hub-claro.webp", "./img/pantallas/mg-oscuro.webp", "./img/pantallas/mg-claro.webp", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-sheet-1.0.js", "./core/ra-core-1.2.js", "./core/ra-copiloto-1.0.js", "./core/ra-plans-1.0.js", "./core/ra-cie10-1.0.js", "./core/ra-ritmo-1.0.js", "./core/ra-metrics-1.0.js", "./core/ra-e2ee-1.0.js", "./core/ra-vault-idb-1.0.js", "./core/ra-cloud-1.0.js", "./core/ra-sync-1.0.js", "./core/ra-clinic-1.0.js", "./core/ra-dgis-1.0.js", "./core/ra-fhir-r4-1.0.js", "./core/ra-nom151-1.0.js", "./core/ra-rag-search-1.0.js", "./core/ra-rag-calc-1.0.js", "./herramientas/rag/corpus-study-approved-v1.json", "./inicio/", "./inicio/index.html", "./acceso/", "./acceso/index.html", "./diagnostico/", "./diagnostico/index.html"];

function shouldHandle(request) {
  if (!request || request.method !== "GET") return false;
  let url;
  try { url = new URL(request.url); } catch { return false; }
  if (url.origin !== self.location.origin) return false;
  // Cada especialidad bajo /apps/<slug>/ gestiona su propio Service Worker y caché; el Hub solo guarda el ícono que pinta
  if (url.pathname.includes("/apps/")) return request.mode !== "navigate" && /\/apps\/[a-z]+\/icon\.svg$/.test(url.pathname);
  if (url.pathname.startsWith("/api/")) return false;
  return true;
}

function fetchWithTimeout(req, ms = 2500) {
  const c = new AbortController();
  const t = setTimeout(() => c.abort(), ms);
  return fetch(req, { signal: c.signal }).finally(() => clearTimeout(t));
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {
      await cache.addAll(CORE_ASSETS);
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (a) => {
          const r = await fetch(a, { cache: "no-cache" });
          if (r && r.ok && r.type === "basic" && !r.redirected) await cache.put(a, r);
        })
      );
    })
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("resident-assist-hub-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (e) => {
  if (e.data && e.data.type === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (!shouldHandle(req)) return;

  if (req.mode === "navigate") {
    event.respondWith(
      caches.open(CACHE_NAME).then(async (cache) => {
        try {
          const net = await fetchWithTimeout(req, 2500);
          if (net && net.type === "opaqueredirect") return net; // …/index.html → el navegador sigue a la carpeta
          if (net && net.status === 200 && net.type === "basic") {
            cache.put(req, net.clone());
            return net;
          }
        } catch {}
        return (await cache.match(req, { ignoreSearch: true })) || (await cache.match("./")) || new Response("Resident Assist sin conexión.", { status: 503 });
      })
    );
    return;
  }

  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req, { ignoreSearch: true });
      const netP = fetch(req).then((r) => {
        if (r && r.status === 200 && r.type === "basic") cache.put(req, r.clone());
        return r;
      }).catch(() => null);
      if (cached) { event.waitUntil(netP); return cached; }
      return (await netP) || new Response("", { status: 504 });
    })
  );
});
