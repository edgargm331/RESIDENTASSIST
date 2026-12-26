// sw.js — Service Worker Offline-First para Recetario v1.74 (residentassist.app/apps/receta/)
// Candado LFPDPPP: solo cachea activos estáticos del mismo origen por GET; CERO caché de API o POST.
// La página se guarda como "./" y nunca como "./index.html": Cloudflare lo redirige y la instalación completa fallaba (v1.0 a v1.63).
// Lo propio que cambia con cada versión se pide con ?v=<versión>: con internet, página y catálogo son siempre de la misma versión;
// sin internet se abre el juego completo que quedó instalado. Al subir de versión cambian CACHE_NAME, V y los ?v= de index.html.

const CACHE_NAME = "receta-assist-v1.74";
const V = "?v=1.74";
// Huella de esos archivos (la revisa pruebas/sw-sin-internet.test.cjs). Si uno cambia, sube la versión: con la misma, el teléfono ya no lo pide.
// catalogo.js c28ceeb6383e · plantillas.js 0a7fcc18e123 · selftest.js fb22aef6e3b9 · principal.js 9d47efa0de09 · principal.css 9cae84e22e1b
const CACHE_PREFIX = "receta-assist-";
const CORE_ASSETS = [
  "./",
  "./catalogo.js" + V,
  "./plantillas.js" + V,
  "./principal.js" + V,
  "./principal.css" + V,
  "./jspdf.umd.min.js",
  "../../core/ra-core-1.1.js",
  "../../core/ra-cie10-1.0.js",
  "../../core/ra-hc-1.0.js",
  "../../core/ra-hc-ui-1.0.js",
  "../../core/ra-fhir-r4-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../core/ra-sheet-1.0.js",
  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-cloud-1.0.js",
  "../../core/ra-qr-1.0.js",
  "../../core/ra-captura-1.0.js"
];
// Los íconos de las apps que se abren desde la página principal
const ICONOS = ["mg", "pedi", "gyo", "mi", "cx", "tyo", "urg", "anest", "uci", "psiq", "geri", "orl", "oftalmo", "derma", "radio", "enarm", "study", "ritmo"].map((a) => "../" + a + "/icon.svg");
const OPTIONAL_ASSETS = [...ICONOS, "./selftest.js" + V, "./manifest.json", "./icon.svg", "./icon-180.png", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];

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
  if (url.pathname.startsWith("/cdn-cgi/")) return false; // lo que Cloudflare agrega por su cuenta no es de la app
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
      // Todos a la vez, y nada se guarda hasta tener el juego completo
      const coreEntries = await Promise.all(CORE_ASSETS.map(async (asset) => {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "): se conserva la versión guardada.");
        }
        const buf = await resp.arrayBuffer();
        return [asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })];
      }));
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

// La página: primero la red, sin esperar más de 2.5 s con mala señal. No se guarda suelta: sin internet abre el juego completo instalado.
async function abrirPagina(req) {
  let net = null;
  try {
    net = await fetchWithTimeout(req, 2500);
    if (net.type === "opaqueredirect" || isCacheable(req.url, net, true)) return net;
  } catch {
    // Modo offline o señal lenta
  }
  const cache = await caches.open(CACHE_NAME);
  return (
    (await cache.match("./")) ||
    net ||
    new Response("Recetario sin conexión. Ábrelo una vez con internet para completar el caché.", {
      status: 503,
      headers: { "Content-Type": "text/plain; charset=utf-8" }
    })
  );
}

// Los archivos: de la caché si es exactamente ese (con su versión); si no está, de la red; y si no hay red o el servidor contesta
// con error, el guardado de otra versión antes que nada.
async function traerArchivo(event, req) {
  const cache = await caches.open(CACHE_NAME);
  const { search, searchParams } = new URL(req.url);
  const conVersion = searchParams.has("v");
  const cached = await cache.match(req);
  if (cached) {
    if (!conVersion) event.waitUntil(refrescar(cache, req));
    return cached;
  }
  let net = null;
  try {
    net = await fetch(req);
  } catch {
    // Modo offline
  }
  if (net && net.ok) {
    // Los de otra versión no se guardan aquí: cada caché lleva un solo juego
    if ((!conVersion || search === V) && isCacheable(req.url, net, false)) event.waitUntil(cache.put(req, net.clone()));
    return net;
  }
  return (await cache.match(req, { ignoreSearch: true })) || net || new Response("", { status: 504 });
}

async function refrescar(cache, req) {
  try {
    const net = await fetchWithTimeout(req, 2500);
    if (isCacheable(req.url, net, false)) await cache.put(req, net);
  } catch {
    // Sin red: se queda lo guardado
  }
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (!shouldCacheRequest(req)) return;
  event.respondWith(req.mode === "navigate" ? abrirPagina(req) : traerArchivo(event, req));
});
