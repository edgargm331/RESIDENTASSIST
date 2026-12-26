// sw.js — Service Worker Offline-First para TyO Assist (v88)
// Candado LFPDPPP: solo cachea archivos estáticos del mismo origen; CERO caché de API o POST.
// Al subir de versión (CACHE_NAME), el caché se renueva solo.
//
// v64:
// - La página solo se guarda si de verdad es HTML, y un JSON solo si el archivo es .json.
//   Si por error el servidor publica otra cosa (como pasó el 29 nov 2026 con el puente de
//   Gemini), la app guardada no se reemplaza y la instalación nueva no procede.
// - Solo "./" es obligatorio al instalar; manifest e íconos van como opcionales.
// - No se guardan respuestas redirigidas (Cloudflare redirige /index.html a /).

const CACHE_NAME = "tyo-assist-v88";
const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.2.js", "../../core/ra-scribe-1.2.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"];
const OPTIONAL_ASSETS = ["./selftest.js", "./index.html", "./manifest.json", "./icon.svg", "./icon-180.png", "./icon-192.png", "./icon-512.png", "./icon-maskable-192.png", "./icon-maskable-512.png", "./jspdf.umd.min.js", "./receta-escudo.jpg", "./receta-marca.jpg", "./receta-esquina.jpg", "../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-captura-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2", "./atlas/ao-ota-full.webp", "./atlas/ao-a.webp", "./atlas/ao-b.webp", "./atlas/ao-c.webp", "./atlas/gustilo-full.webp", "./atlas/gustilo-1.webp", "./atlas/gustilo-2.webp", "./atlas/gustilo-3a.webp", "./atlas/gustilo-3b.webp", "./atlas/gustilo-3c.webp", "./atlas/gustilo-ref.webp", "./atlas/tscherne-full.webp", "./atlas/tscherne-0.webp", "./atlas/tscherne-1.webp", "./atlas/tscherne-2.webp", "./atlas/tscherne-3.webp", "./atlas/neer-full.webp", "./atlas/neer-1.webp", "./atlas/neer-2.webp", "./atlas/neer-3.webp", "./atlas/neer-4.webp", "./atlas/mason-full.webp", "./atlas/mason-1.webp", "./atlas/mason-2.webp", "./atlas/mason-3.webp", "./atlas/mason-4.webp", "./atlas/fernandez-full.webp", "./atlas/fernandez-1.webp", "./atlas/fernandez-2.webp", "./atlas/fernandez-3.webp", "./atlas/fernandez-4.webp", "./atlas/fernandez-5.webp", "./atlas/fernandez-ref.webp", "./atlas/herbert-full.webp", "./atlas/herbert-a.webp", "./atlas/herbert-b.webp", "./atlas/herbert-c.webp", "./atlas/herbert-d.webp", "./atlas/tile-full.webp", "./atlas/tile-a.webp", "./atlas/tile-b1.webp", "./atlas/tile-b2.webp", "./atlas/tile-c.webp", "./atlas/garden-full.webp", "./atlas/garden-1.webp", "./atlas/garden-2.webp", "./atlas/garden-3.webp", "./atlas/garden-4.webp", "./atlas/pauwels-full.webp", "./atlas/pauwels-1.webp", "./atlas/pauwels-2.webp", "./atlas/pauwels-3.webp", "./atlas/ao31a-full.webp", "./atlas/ao31a-1.webp", "./atlas/ao31a-2.webp", "./atlas/ao31a-3.webp", "./atlas/pipkin-full.webp", "./atlas/pipkin-1.webp", "./atlas/pipkin-2.webp", "./atlas/pipkin-3.webp", "./atlas/pipkin-4.webp", "./atlas/schatzker-full.webp", "./atlas/schatzker-1.webp", "./atlas/schatzker-2.webp", "./atlas/schatzker-3.webp", "./atlas/schatzker-4.webp", "./atlas/schatzker-5.webp", "./atlas/schatzker-6.webp", "./atlas/ao33-full.webp", "./atlas/ao33-a.webp", "./atlas/ao33-b.webp", "./atlas/ao33-c.webp", "./atlas/ruedi-full.webp", "./atlas/ruedi-1.webp", "./atlas/ruedi-2.webp", "./atlas/ruedi-3.webp", "./atlas/weber-full.webp", "./atlas/weber-a.webp", "./atlas/weber-b.webp", "./atlas/weber-c.webp", "./atlas/lauge-full.webp", "./atlas/lauge-ser.webp", "./atlas/lauge-sad.webp", "./atlas/lauge-per.webp", "./atlas/lauge-pab.webp", "./atlas/sanders-full.webp", "./atlas/sanders-1.webp", "./atlas/sanders-2.webp", "./atlas/sanders-3.webp", "./atlas/sanders-4.webp", "./atlas/hawkins-full.webp", "./atlas/hawkins-1.webp", "./atlas/hawkins-2.webp", "./atlas/hawkins-3.webp", "./atlas/hawkins-4.webp", "./atlas/myerson-full.webp", "./atlas/lisfranc-a.webp", "./atlas/lisfranc-b1.webp", "./atlas/lisfranc-b2.webp", "./atlas/lisfranc-c.webp", "./atlas/salter-full.webp", "./atlas/salter-1.webp", "./atlas/salter-2.webp", "./atlas/salter-3.webp", "./atlas/salter-4.webp", "./atlas/salter-5.webp", "./atlas/salter-ref.webp", "./atlas/gartland-full.webp", "./atlas/gartland-1.webp", "./atlas/gartland-2a.webp", "./atlas/gartland-2b.webp", "./atlas/gartland-3.webp", "./atlas/gartland-4.webp", "./atlas/gartland-ref.webp", "./atlas/aospine-full.webp", "./atlas/spine-a1.webp", "./atlas/spine-a4.webp", "./atlas/spine-b.webp", "./atlas/spine-c.webp", "./atlas/anderson-full.webp", "./atlas/odont-1.webp", "./atlas/odont-2.webp", "./atlas/odont-3.webp"];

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
  if (url.pathname.startsWith("/api/")) return false;
  return true;
}

// ¿Se puede guardar esta respuesta? isPage = navegación o dirección de página ("/" o .html).
function isCacheable(urlLike, resp, isPage) {
  if (!resp || resp.status !== 200 || resp.type !== "basic" || resp.redirected) return false;
  let path = "";
  try { path = new URL(urlLike, self.location.href).pathname; } catch (_) { return false; }
  const type = String((resp.headers && resp.headers.get("Content-Type")) || "").toLowerCase();
  if (isPage || path.endsWith("/") || path.endsWith(".html")) return type.includes("text/html");
  if (type.includes("application/json") && !path.endsWith(".json")) return false;
  return true;
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset === "./" || asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) throw new Error("Recurso crítico inválido: " + asset);
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (isCacheable(asset, resp, false)) {
            await cache.put(asset, resp);
          }
        })
      );
    })
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k.startsWith("tyo-assist-") && k !== CACHE_NAME)
          .map((k) => caches.delete(k))
      )
    ).then(() => self.clients.claim())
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
      if (netResp && !(isPage && !isCacheable(req.url, netResp, true) && (await cache.match("./")))) return netResp;

      if (isPage) {
        return (
          (await cache.match("./")) ||
          (await cache.match("./index.html")) ||
          new Response("TyO Assist sin conexión. Abre la app una vez con internet para completar el caché.", {
            status: 503,
            headers: { "Content-Type": "text/plain; charset=utf-8" }
          })
        );
      }

      return new Response("", { status: 504 });
    })
  );
});
