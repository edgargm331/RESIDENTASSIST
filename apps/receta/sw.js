// sw.js — Service Worker Offline-First para Recetario v1.62 (residentassist.app/apps/receta/)
// Candado LFPDPPP: solo cachea activos estáticos del mismo origen por GET; CERO caché de API o POST.

const CACHE_NAME = "receta-assist-v1.62";
const CACHE_PREFIX = "receta-assist-";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./catalogo.js",
  "./plantillas.js",
  "./jspdf.umd.min.js",
  "../../core/ra-core-1.1.js",
  "../../core/ra-cie10-1.0.js",
  "../../core/ra-hc-1.0.js",
  "../../core/ra-hc-ui-1.0.js",
  "../../core/ra-fhir-r4-1.0.js"
];
const OPTIONAL_ASSETS = ["./selftest.js", "./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js", "../../core/ra-ritmo-1.0.js", "../../core/ra-cloud-1.0.js", "../../core/ra-qr-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];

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
  if (url.pathname.startsWith("/api/") || url.pathname.includes("/api/")) return false;
  return true;
}

function isCacheable(urlLike, resp, isPage) {
  if (!resp || resp.status !== 200 || resp.type !== "basic" || resp.redirected) return false;
  let path = "";
  try {
    path = new URL(urlLike, self.location.href).pathname.toLowerCase();
  } catch {
    return false;
  }
  const type = String((resp.headers && resp.headers.get("Content-Type")) || "").toLowerCase();
  if (isPage || path.endsWith("/") || path.endsWith(".html")) return type.includes("text/html");
  if (type.includes("application/json") && !path.endsWith(".json")) return false;
  return true;
}

function fetchWithTimeout(req, ms = 2500) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  return fetch(req, { signal: controller.signal }).finally(() => clearTimeout(timer));
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const coreEntries = [];
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "): se conserva la versión guardada.");
        }
        const buf = await resp.arrayBuffer();
        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);
      }
      const cache = await caches.open(CACHE_NAME);
      for (const [asset, resp] of coreEntries) {
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          const isHtml = asset.endsWith("/") || asset.endsWith(".html");
          if (isCacheable(asset, resp, isHtml)) await cache.put(asset, resp);
        })
      );
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith(CACHE_PREFIX) && k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (event) => {
  if (event.data && event.data.type === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (!shouldCacheRequest(req)) return;

  if (req.mode === "navigate") {
    event.respondWith(
      caches.open(CACHE_NAME).then(async (cache) => {
        try {
          const netResp = await fetchWithTimeout(req, 2500);
          if (isCacheable(req.url, netResp, true)) {
            cache.put(req, netResp.clone());
            return netResp;
          }
        } catch {
          // Modo offline
        }
        return (
          (await cache.match(req, { ignoreSearch: true })) ||
          (await cache.match("./index.html")) ||
          new Response("Recetario sin conexión. Ábrelo una vez con internet para completar el caché.", {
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
      if (cached) {
        fetchWithTimeout(req, 2500)
          .then((net) => {
            if (isCacheable(req.url, net, false)) cache.put(req, net.clone());
          })
          .catch(() => {});
        return cached;
      }
      try {
        const net = await fetchWithTimeout(req, 4000);
        if (isCacheable(req.url, net, false)) cache.put(req, net.clone());
        return net;
      } catch {
        return new Response("", { status: 504 });
      }
    })
  );
});
