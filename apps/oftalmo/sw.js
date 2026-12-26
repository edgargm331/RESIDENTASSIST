// sw.js — Service Worker Offline-First para Oftalmo Assist v1.30 (Núcleo Resident Assist)
// Candado LFPDPPP: solo cachea archivos estáticos del mismo origen; CERO caché de API o POST.

const CACHE_NAME = "oftalmo-assist-v1.30";
const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.2.js", "../../core/ra-scribe-1.2.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-envio-1.0.js", "../../core/ra-hc-ui-1.0.css"]; // el núcleo va en la instalación atómica
const OPTIONAL_ASSETS = ["./selftest.js", "./manifest.json", "./icon.svg", "./icon-180.png", "../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-captura-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];

function shouldCacheRequest(request) {
  if (!request || request.method !== "GET") return false;
  let url;
  try {
    url = new URL(request.url);
  } catch {
    return false;
  }
  if (url.protocol !== "https:" && url.protocol !== "http:") return false;
  if (url.origin !== self.location.origin) return false;
  if (url.pathname.startsWith("/api/")) return false;
  return true;
}

function fetchWithTimeout(req, ms = 2500) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  return fetch(req, { signal: controller.signal }).finally(() => clearTimeout(timer));
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {
      await cache.addAll(CORE_ASSETS);
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (resp && resp.ok && resp.type === "basic") {
            await cache.put(asset, resp);
          }
        })
      );
    })
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((k) => k.startsWith("oftalmo-assist-") && k !== CACHE_NAME)
            .map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (event) => {
  if (event.data && event.data.type === "SKIP_WAITING") {
    self.skipWaiting();
  }
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (!shouldCacheRequest(req)) return;

  if (req.mode === "navigate") {
    event.respondWith(
      caches.open(CACHE_NAME).then(async (cache) => {
        try {
          const netResp = await fetchWithTimeout(req, 2500);
          if (netResp && netResp.status === 200 && netResp.type === "basic") {
            cache.put(req, netResp.clone());
            return netResp;
          }
        } catch {
          // Modo offline o señal lenta
        }
        return (
          (await cache.match(req, { ignoreSearch: true })) ||
          (await cache.match("./index.html")) ||
          new Response("Oftalmo Assist sin conexión. Abre la app una vez con internet para completar el caché.", {
            status: 503,
            headers: { "Content-Type": "text/plain; charset=utf-8" }
          })
        );
      })
    );
    return;
  }

  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req, { ignoreSearch: true });
      const networkPromise = fetch(req)
        .then((resp) => {
          if (resp && resp.status === 200 && resp.type === "basic") {
            cache.put(req, resp.clone());
          }
          return resp;
        })
        .catch(() => null);

      if (cached) {
        event.waitUntil(networkPromise);
        return cached;
      }
      return (await networkPromise) || new Response("", { status: 504 });
    })
  );
});
