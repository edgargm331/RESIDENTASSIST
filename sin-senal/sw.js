// sw.js de /sin-senal/: guarda solo esta página para que, desde el ícono, abra sin internet y lleve a las apps ya preparadas.
const CACHE_NAME = "sin-senal-v1.0";
const NECESARIO = ["./"];
const EXTRA = ["./manifest.json", "../core/ra-campana-1.0.css", "../core/ra-prepara-1.0.js", "../img/campana/sierra.webp", "../fonts/crimson-pro.woff2", "../fonts/commissioner.woff2", "../apps/mg/icon.svg", "../apps/pedi/icon.svg", "../apps/gyo/icon.svg", "../apps/urg/icon.svg", "../apps/mi/icon.svg", "../apps/cx/icon.svg", "../apps/tyo/icon.svg", "../apps/orl/icon.svg", "../apps/oftalmo/icon.svg", "../apps/derma/icon.svg", "../apps/psiq/icon.svg", "../apps/geri/icon.svg", "../apps/radio/icon.svg", "../apps/uci/icon.svg", "../apps/anest/icon.svg", "../apps/ritmo/icon.svg", "../apps/enarm/icon.svg"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then(async (c) => {
    await c.addAll(NECESARIO);
    await Promise.allSettled(EXTRA.map(async (u) => { const r = await fetch(u, { cache: "no-cache" }); if (r.ok && r.type === "basic" && !r.redirected) await c.put(u, r); }));
  }).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((n) => n.startsWith("sin-senal-") && n !== CACHE_NAME).map((n) => caches.delete(n)))).then(() => self.clients.claim()));
});

// Primero la red (para que un cambio llegue pronto); si tarda más de 2.5 s o no hay señal, lo guardado.
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url); if (e.request.method !== "GET" || u.origin !== self.location.origin) return;
  e.respondWith(caches.open(CACHE_NAME).then(async (c) => {
    const guardado = await c.match(e.request.mode === "navigate" ? "./" : e.request, { ignoreSearch: true }); if (!guardado) return fetch(e.request);
    const corta = new AbortController(), t = setTimeout(() => corta.abort(), 2500);
    try { const r = await fetch(e.request, { signal: corta.signal }); if (r.ok && r.type === "basic" && !r.redirected) await c.put(e.request.mode === "navigate" ? "./" : e.request, r.clone()); return r; } catch (_) { return guardado; } finally { clearTimeout(t); }
  }));
});
