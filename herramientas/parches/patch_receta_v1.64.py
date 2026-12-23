# -*- coding: utf-8 -*-
"""Recetario v1.64 · Abre sin internet también en residentassist.app.

Cloudflare contesta `/apps/receta/index.html` con una redirección a `/apps/receta/`. El service worker lo tenía entre los archivos
obligatorios y rechaza (bien) lo redirigido, así que la instalación fallaba entera: en el sitio publicado el Recetario nunca quedó
guardado, de la v1.0 a la v1.63. Con los servidores locales no se veía porque no redirigen. Un solo cambio, en `sw.js`:
- La página se guarda como "./" (como Psiq, Urg, Geri, Anest, TyO y Ritmo) y se abre desde ahí con cualquier dirección.
- Todo lo que la página pide al abrir pasa a obligatorio: o queda completo o se queda la versión anterior.
- Como el guardado empieza a funcionar por primera vez, el catálogo, las plantillas y las pruebas se piden con `?v=<versión>`: con
  internet la página nueva trae siempre SU catálogo (nunca uno viejo de la caché) y sin internet abre el juego completo instalado.
- Un archivo que no está guardado ya no se corta a los 4 s con mala señal, y la instalación baja los archivos a la vez, no en fila.
- Si el servidor contesta con error, se usa el catálogo guardado en vez de quedarse sin él.
- La barra «Nueva versión del Recetario lista» se estrena con esto: ahora sale aunque la descarga haya empezado antes de que la página
  escuche, y «Actualizar» recarga cuando la versión nueva ya tomó el control. Con red lenta podía no salir nunca, o dejar la versión a
  medias y colgar la siguiente apertura (medido con 400 ms de espera por archivo). Con una receta sin emitir, pregunta primero.
- `sw.js` lleva la huella de catálogo, plantillas y pruebas: si uno cambia sin subir la versión, la guardia falla (el teléfono no lo
  volvería a pedir).
Sin claves nuevas, sin cambios clínicos ni de pantalla. +1 prueba (172). Guardia permanente: pruebas/sw-sin-internet.test.cjs (corre en
GitHub e imita la redirección) y pruebas/e2e_sin_internet.cjs (navegador real; con BASE=https://residentassist.app revisa lo publicado).

Uso:  python herramientas/parches/patch_receta_v1.64.py
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

# ---------- La página ----------
d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.63</span></h1>', '<h1>Recetario <span class="spec-pill">v1.64</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (171 pruebas)", "Autodiagnóstico determinístico (172 pruebas)", 1)
d.rep("Ejecutar pruebas (171)</button>", "Ejecutar pruebas (172)</button>", 1)
d.rep('  <script src="./catalogo.js"></script>\n  <script src="./plantillas.js"></script>\n',
      '  <script src="./catalogo.js?v=1.64"></script>\n  <script src="./plantillas.js?v=1.64"></script>\n', 1)
d.rep('          s.src = "./selftest.js";\n', '          s.src = "./selftest.js?v=1.64";\n', 1)
d.rep("<span>Nueva versión del Recetario lista.</span>", "<span>Nueva versión del Recetario lista. Guarda lo que tengas abierto.</span>", 1)
d.rep('''        navigator.serviceWorker.register("./sw.js").then((reg) => {
          reg.addEventListener("updatefound", () => {
            const nw = reg.installing;
            if (!nw) return;
            nw.addEventListener("statechange", () => {
              if (nw.state === "installed" && navigator.serviceWorker.controller) {
                $("pwa-update-bar").classList.remove("hidden");
                $("btn-pwa-reload").onclick = () => { nw.postMessage({ type: "SKIP_WAITING" }); window.location.reload(); };
              }
            });
          });
        }).catch(() => {});
''', '''        /* v1.64 · Se recarga cuando la versión nueva ya tomó el control: hacerlo antes, con red lenta, la dejaba a medias. */
        const swNueva = (nw) => {
          if (!navigator.serviceWorker.controller) return; /* primera vez: no hay nada que actualizar */
          const boton = $("btn-pwa-reload");
          $("pwa-update-bar").classList.remove("hidden");
          boton.onclick = async () => {
            if (rxDraftItems.length && !(await appConfirm("Actualizar ahora", "Tienes una receta sin emitir y se borraría. Cancela para emitirla primero, o confirma para actualizar de todos modos."))) return;
            boton.disabled = true;
            boton.textContent = "Actualizando…";
            let ya = false;
            const recargar = () => { if (!ya) { ya = true; window.location.reload(); } };
            navigator.serviceWorker.addEventListener("controllerchange", recargar);
            setTimeout(recargar, 8000);
            nw.postMessage({ type: "SKIP_WAITING" });
          };
        };
        const swVigilar = (nw) => {
          if (!nw) return;
          if (nw.state === "installed") { swNueva(nw); return; }
          nw.addEventListener("statechange", () => { if (nw.state === "installed") swNueva(nw); });
        };
        navigator.serviceWorker.register("./sw.js").then((reg) => {
          swVigilar(reg.waiting); /* quedó lista en otra visita */
          swVigilar(reg.installing); /* la descarga empezó antes de llegar aquí */
          reg.addEventListener("updatefound", () => swVigilar(reg.installing));
        }).catch(() => {});
''', 1)
d.save()

# ---------- El service worker ----------
HUELLAS = {"catalogo.js": "c28ceeb6383e", "plantillas.js": "6cc670f3014e", "selftest.js": "2e7458edbee3"}  # sha256 (saltos LF), 12 letras
w = Doc("apps/receta/sw.js")
w.rep("// sw.js — Service Worker Offline-First para Recetario v1.63 (residentassist.app/apps/receta/)\n",
      "// sw.js — Service Worker Offline-First para Recetario v1.64 (residentassist.app/apps/receta/)\n", 1)
w.rep('''
const CACHE_NAME = "receta-assist-v1.63";
''', '''// La página se guarda como "./" y nunca como "./index.html": Cloudflare lo redirige y la instalación completa fallaba (v1.0 a v1.63).
// Lo propio que cambia con cada versión se pide con ?v=<versión>: con internet, página y catálogo son siempre de la misma versión;
// sin internet se abre el juego completo que quedó instalado. Al subir de versión cambian CACHE_NAME, V y los ?v= de index.html.

const CACHE_NAME = "receta-assist-v1.64";
const V = "?v=1.64";
// Huella de esos archivos (la revisa pruebas/sw-sin-internet.test.cjs). Si uno cambia, sube la versión: con la misma, el teléfono ya no lo pide.
// catalogo.js %(catalogo.js)s · plantillas.js %(plantillas.js)s · selftest.js %(selftest.js)s
''' % HUELLAS, 1)
w.rep('''  "./",
  "./index.html",
  "./catalogo.js",
  "./plantillas.js",
''', '''  "./",
  "./catalogo.js" + V,
  "./plantillas.js" + V,
''', 1)
w.rep('''  "../../core/ra-fhir-r4-1.0.js"
];
const OPTIONAL_ASSETS = ["./selftest.js", "./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js", "../../core/ra-ritmo-1.0.js", "../../core/ra-cloud-1.0.js", "../../core/ra-qr-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];
''', '''  "../../core/ra-fhir-r4-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../core/ra-sheet-1.0.js",
  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-cloud-1.0.js",
  "../../core/ra-qr-1.0.js"
];
const OPTIONAL_ASSETS = ["./selftest.js" + V, "./manifest.json", "./icon.svg", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];
''', 1)
w.rep('''      const coreEntries = [];
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "): se conserva la versión guardada.");
        }
        const buf = await resp.arrayBuffer();
        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);
      }
''', '''      // Todos a la vez, y nada se guarda hasta tener el juego completo
      const coreEntries = await Promise.all(CORE_ASSETS.map(async (asset) => {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "): se conserva la versión guardada.");
        }
        const buf = await resp.arrayBuffer();
        return [asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })];
      }));
''', 1)
w.rep('''  if (url.pathname.startsWith("/api/") || url.pathname.includes("/api/")) return false;
  return true;
''', '''  if (url.pathname.startsWith("/api/") || url.pathname.includes("/api/")) return false;
  if (url.pathname.startsWith("/cdn-cgi/")) return false; // lo que Cloudflare agrega por su cuenta no es de la app
  return true;
''', 1)
i = w.txt.index('self.addEventListener("fetch", (event) => {')
w.txt = w.txt[:i] + '''// La página: primero la red, sin esperar más de 2.5 s con mala señal. No se guarda suelta: sin internet abre el juego completo instalado.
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
'''
w.save()

# ---------- Autodiagnóstico ----------
s = Doc("apps/receta/selftest.js")
s.rep('''            fechaHoraLocal("2026-12-22").fecha === "2026-12-22" && fechaHoraLocal("2026-12-22").hora === "" && fechaHoraLocal("").fecha === "" && fechaHoraLocal(null).fecha === "";
        });
''', '''            fechaHoraLocal("2026-12-22").fecha === "2026-12-22" && fechaHoraLocal("2026-12-22").hora === "" && fechaHoraLocal("").fecha === "" && fechaHoraLocal(null).fecha === "";
        });
        t("172. v1.64 Sin internet: la página, el catálogo, las plantillas y estas pruebas son de la misma versión (nunca una página nueva con un catálogo viejo)", () => {
          const v = document.querySelector("h1 .spec-pill").textContent.trim().replace(/^v/, "");
          const pedidos = Array.from(document.scripts).map((x) => x.getAttribute("src") || "");
          return /^\\d+\\.\\d+$/.test(v) && ["catalogo.js", "plantillas.js", "selftest.js"].every((f) => {
            const suyos = pedidos.filter((x) => x.indexOf("./" + f) === 0);
            return suyos.length >= 1 && suyos.every((x) => x === "./" + f + "?v=" + v);
          });
        });
''', 1)
s.save()

# ---------- Hub, pruebas y documentos ----------
h = Doc("index.html")
h.rep('          version: "v1.63",\n', '          version: "v1.64",\n', 1)
h.rep('"CIE-10 offline", "171 pruebas"],', '"CIE-10 offline", "172 pruebas"],', 1)
h.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("ok('Recetario v1.63: ", "ok('Recetario v1.64: ", 1)
e.rep("y 171/171 pruebas (Consultorio Lite", "y 172/172 pruebas (Consultorio Lite", 1)
e.rep("/171\\/171 pruebas aprobadas/.test(recSelfTxt)", "/172\\/172 pruebas aprobadas/.test(recSelfTxt)", 1)
e.rep("caches.open('receta-assist-v1.63')", "caches.open('receta-assist-v1.64')", 1)
e.rep("ok('Recetario: caché receta-assist-v1.34 incluye", "ok('Recetario: su caché incluye", 1)
e.rep("return !(await caches.keys()).includes('receta-assist-v1.31');", "return !(await caches.keys()).some((k) => k.startsWith('receta-assist-')) && !(await navigator.serviceWorker.getRegistration());", 1)
# La actividad de Ritmo sale en «Ahora» o en «Lo que sigue» según la hora en que se corra la prueba: se leen las dos (antes, por precedencia, solo una)
e.rep("const actsTxt = (document.getElementById('daySections') || {}).textContent || '' + ((document.getElementById('nowCard') || {}).textContent || '');",
      "const actsTxt = ['daySections', 'nowCard'].map((x) => (document.getElementById(x) || {}).textContent || '').join(' ');", 1)
e.save()

f = Doc("pruebas/e2e_fase_d.cjs")
f.rep("ctx.route('**/apps/receta/selftest.js',", "ctx.route('**/apps/receta/selftest.js*',", 1)
f.save()

l = Doc("pruebas/LEEME.md")
l.rep("- `e2e_receta_fecha_hc.cjs` (22 dic 2026):", "- `sw-sin-internet.test.cjs` y `e2e_sin_internet.cjs` (23 dic 2026): el Hub y cada app quedan guardados y abren sin internet tal como los sirve Cloudflare, que redirige `…/index.html` a la carpeta (el Recetario exigía ese archivo y nunca se guardó en el sitio publicado, v1.0 a v1.63; con un servidor que no redirige no se nota). El primero corre en GitHub con red y caché simuladas, y revisa además que no falte ningún archivo que la página pida. El segundo usa un navegador real (`RA_BROWSER=webkit` = Safari) con su propio servidor: corta internet y vuelve a abrir cada app, hace una receta completa sin red y ensaya una versión nueva con red lenta. **Después de publicar algo que toque un `sw.js`:** `BASE=https://residentassist.app node pruebas/e2e_sin_internet.cjs`.\n- `e2e_receta_fecha_hc.cjs` (22 dic 2026):", 1)
l.save()

m = Doc("README.md")
m.rep("Recetario v1.33     (138 pruebas,", "Recetario v1.64     (172 pruebas,", 1)
m.save()

# El plan tiene renglones con saltos distintos: se edita por bytes
f = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
b = io.open(f, "rb").read()
v, x = "| Recetario | `apps/receta/` | v1.34 (139 pruebas,".encode("utf-8"), "| Recetario | `apps/receta/` | v1.64 (172 pruebas, abre sin internet también en el sitio publicado,".encode("utf-8")
assert b.count(v) == 1
io.open(f, "wb").write(b.replace(v, x))
print("ok docs/Resident-Assist-plan.md")

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.63 | 171 | Propia offline-first (", "| receta | Recetario | v1.64 | 172 | Propia offline-first (abre sin internet también en el sitio publicado: la página se guarda como `./` porque Cloudflare redirige `index.html`, y catálogo, plantillas y pruebas se piden con `?v=<versión>` [v1.64] + ", 1)
c.save()

r = Doc(".claude/rules/apps.md")
r.rep("- Al subir versión: textos visibles, configuración de la app, `CACHE_NAME` en `sw.js`,",
      "- **Sin internet:** Cloudflare redirige `…/index.html` a la carpeta; en `sw.js` la página obligatoria es `\"./\"` y sin red se cae en `cache.match(\"./\")`, nunca en `\"./index.html\"`. Lo vigila `pruebas/sw-sin-internet.test.cjs` (corre en GitHub) y, en navegador, `pruebas/e2e_sin_internet.cjs`; con `BASE=https://residentassist.app` revisa lo publicado.\n"
      "- **receta:** al subir versión cambian también `V` y las huellas en `sw.js`, y los tres `?v=` de `index.html` (catálogo, plantillas y pruebas). Cualquier cambio en `catalogo.js`, `plantillas.js` o `selftest.js` obliga a subir versión: con la misma, el teléfono ya no los vuelve a pedir.\n"
      "- Al subir versión: textos visibles, configuración de la app, `CACHE_NAME` en `sw.js`,", 1)
r.save()
