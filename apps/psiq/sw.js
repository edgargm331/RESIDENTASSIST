// sw.js — Service Worker Offline-First para Psiq Assist v1.32 (residentassist.app/apps/psiq/)
// Candado LFPDPPP: solo cachea activos estáticos del mismo origen por GET;
// NUNCA cachea /api/ ni solicitudes POST.

const CACHE_NAME = "psiq-assist-v1.32";
const CACHE_PREFIX = "psiq-assist-";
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

function isCacheable(urlLike, resp, isPage) {
  if (!resp || resp.status !== 200 || resp.type !== "basic" || resp.redirected) return false;
  let path = "";
  try {
    path = new URL(urlLike, self.location.href).pathname;
  } catch (_) {
    return false;
  }
  const type = String((resp.headers && resp.headers.get("Content-Type")) || "").toLowerCase();
  if (isPage || path.endsWith("/") || path.endsWith(".html")) return type.includes("text/html");
  if (type.includes("application/json") && !path.endsWith(".json")) return false;
  return true;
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
          if (isCacheable(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })()
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((k) => k.startsWith(CACHE_PREFIX) && k !== CACHE_NAME)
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
  const isPage = req.mode === "navigate";

  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req, { ignoreSearch: true });

      const networkPromise = fetch(req)
        .then((resp) => {
          if (isCacheable(req.url, resp, isPage)) {
            cache.put(req, resp.clone());
          }
          return resp;
        })
        .catch(() => null);

      if (cached) {
        event.waitUntil(networkPromise);
        return cached;
      }

      const netResp = await networkPromise;
      if (netResp && !(isPage && !isCacheable(req.url, netResp, true) && (await cache.match("./")))) {
        return netResp;
      }

      if (isPage) {
        return (
          (await cache.match("./")) ||
          (await cache.match("./index.html")) ||
          new Response(
            "Psiq Assist sin conexión. Abre la app una vez con internet para completar el caché.",
            {
              status: 503,
              headers: { "Content-Type": "text/plain; charset=utf-8" }
            }
          )
        );
      }

      return new Response("", { status: 504 });
    })
  );
});
