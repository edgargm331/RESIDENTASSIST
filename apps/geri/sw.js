// sw.js — Service Worker Offline-First para Geri Assist v1.33 (apps/geri/)
// Candado LFPDPPP: solo cachea activos estáticos del mismo origen;
// NUNCA cachea rutas /api/, solicitudes POST ni respuestas externas o redirigidas.

const CACHE_NAME = "geri-assist-v1.33";
const CACHE_PREFIX = "geri-assist-";
const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.2.js", "../../core/ra-scribe-1.2.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-envio-1.0.js", "../../core/ra-hc-ui-1.0.css"];
const OPTIONAL_ASSETS = ["./selftest.js", "./index.html", "./manifest.json", "./icon.svg", "./icon-180.png", "../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-captura-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];

function shouldCacheRequest(request) {
  if (!request || request.method !== "GET") return false;
  let url;
  try {
    url = new URL(request.url);
  } catch (_) {
    return false;
  }
  if (url.protocol !== "https:" && url.protocol !== "http:") return false;
  if (url.origin !== self.location.origin) return false;
  if (url.pathname.startsWith("/api/") || url.pathname.includes("/api/")) return false;
  return true;
}

function isCacheableResponse(urlLike, response, isPage) {
  if (!response || response.status !== 200 || response.type !== "basic" || response.redirected) {
    return false;
  }
  let pathname = "";
  try {
    pathname = new URL(urlLike, self.location.href).pathname;
  } catch (_) {
    return false;
  }
  const contentType = String((response.headers && response.headers.get("Content-Type")) || "").toLowerCase();
  if (isPage || pathname.endsWith("/") || pathname.endsWith(".html")) {
    return contentType.includes("text/html");
  }
  if (contentType.includes("application/json") && !pathname.endsWith(".json")) {
    return false;
  }
  return true;
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const coreEntries = [];
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheableResponse(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "); se conserva el caché previo.");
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
          const isHtml = asset.endsWith(".html");
          if (isCacheableResponse(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((key) => key.startsWith(CACHE_PREFIX) && key !== CACHE_NAME)
            .map((key) => caches.delete(key))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (event) => {
  const data = event && event.data;
  if (!data || typeof data !== "object") return;
  if (data.type === "SKIP_WAITING") {
    self.skipWaiting();
  }
  if (data.type === "PURGE_CACHE") {
    event.waitUntil(
      caches.keys().then((keys) =>
        Promise.all(
          keys
            .filter((key) => key.startsWith(CACHE_PREFIX))
            .map((key) => caches.delete(key))
        )
      )
    );
  }
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (!shouldCacheRequest(req)) return;

  const isPage = req.mode === "navigate";

  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req, { ignoreSearch: true });

      const networkUpdate = fetch(req)
        .then((resp) => {
          if (isCacheableResponse(req.url, resp, isPage)) {
            cache.put(req, resp.clone());
          }
          return resp;
        })
        .catch(() => null);

      if (cached) {
        event.waitUntil(networkUpdate);
        return cached;
      }

      const netResp = await networkUpdate;
      if (netResp) {
        if (!(isPage && !isCacheableResponse(req.url, netResp, true) && (await cache.match("./")))) {
          return netResp;
        }
      }

      if (isPage) {
        return (
          (await cache.match("./")) ||
          (await cache.match("./index.html")) ||
          new Response(
            "Geri Assist sin conexión. Abre la aplicación una vez con internet para completar el caché local.",
            {
              status: 503,
              headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" }
            }
          )
        );
      }

      return new Response("", { status: 504, headers: { "Cache-Control": "no-store" } });
    })
  );
});
