# -*- coding: utf-8 -*-
"""Study v1.36: la versión nueva ya se puede instalar. Antes sw.js exigía bajar unos 2,100 archivos (62 MB) de un jalón y el navegador
corta la instalación a los 5 minutos: el teléfono se quedaba en la versión vieja. Ahora instala lo indispensable y completa las lecciones
por partes con la app abierta, reutilizando las que no cambiaron; la edición anterior se conserva hasta terminar."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
def tramo(archivo, ini, fin, nuevo):
    p = R / archivo; s = p.read_bytes().decode("utf-8").replace("\r\n", "\n"); assert s.count(ini) == 1 and s.count(fin) == 1, (archivo, s.count(ini), s.count(fin))
    a, b = s.index(ini), s.index(fin); assert a < b; p.write_bytes((s[:a] + nuevo + s[b:]).encode("utf-8")); print("ok", archivo, "tramo")

# --- service worker ---
parche("apps/study/sw.js", [
    ('const CACHE_NAME = "study-v1.35";', 'const CACHE_NAME = "study-v1.36";', 1), ('  "./icon.svg",\n', '  "./icon.svg",\n  "./icon-180.png",\n', 1),
    ("   Precaché atómico del motor y de todo el contenido publicado (funciona sin internet desde la primera visita).\n",
     "   Se instala en dos partes. Primero, de una vez, lo indispensable: la app, los índices y el banco aprobado. Después, las lecciones, por partes\n   y con la app abierta (mensaje COMPLETAR). En un solo bloque pasaba de los 5 minutos que da el navegador y la versión nueva nunca entraba.\n   Mientras falten lecciones se conserva la edición anterior, y sin internet se usa esa.\n", 1),
    ("const HUELLAS_MULTIMEDIA = {", '// 12 caracteres del SHA-256 de cada lección de texto (JSON, VTT y SVG de ./galeria/), en el orden de CORE_ASSETS.\nconst HUELLAS_TEXTO = "";\n\nconst HUELLAS_MULTIMEDIA = {', 1),
])
tramo("apps/study/sw.js", "async function coincideArchivo(res, esperado) {", "async function limpiarVideosObsoletos() {", '''async function coincideArchivo(res, esperado) {
  if (!esperado || !res || res.status !== 200 || res.redirected) return false;
  const digest = await crypto.subtle.digest("SHA-256", await res.clone().arrayBuffer());
  return Array.from(new Uint8Array(digest), n => n.toString(16).padStart(2, "0")).join("").startsWith(esperado);
}

// Los índices (./galeria/tyo.json…) son parte de lo indispensable; lo demás de la galería son lecciones.
const esLeccion = (ruta) => ruta.startsWith("./galeria/") && !/^\\.\\/galeria\\/[a-z]+\\.json$/.test(ruta);
const esEdicionAnterior = (k) => k.startsWith("study-v") && k !== CACHE_NAME && k !== VIDEO_CACHE;

function huellasDeLecciones() {
  const mapa = new Map();
  let i = 0;
  for (const ruta of CORE_ASSETS) if (esLeccion(ruta)) mapa.set(ruta, HUELLAS_MULTIMEDIA[ruta] || HUELLAS_TEXTO.substr(12 * i++, 12));
  return mapa;
}

async function conseguirLeccion(ruta, huella, anteriores) {
  for (const id of anteriores) {
    try {
      const previa = await caches.match(ruta, { cacheName: id });
      if (await coincideArchivo(previa, huella)) return previa;
    } catch (_) { /* Una caché antigua ilegible se recupera desde el origen. */ }
  }
  const copia = await fetch(ruta, { cache: "no-cache" });
  if (!await coincideArchivo(copia, huella)) throw new Error("Lección incompleta " + ruta);
  return copia;
}

let completando = null;
/* Guarda durante «ms» milisegundos las lecciones que falten y dice cuánto lleva, para que la app pida la parte siguiente.
   Reutiliza de la edición anterior lo que no cambió; cuando no falta nada, borra las ediciones anteriores. */
function completarLecciones(ms) {
  completando = completando || (async () => {
    const cache = await caches.open(CACHE_NAME), fin = Date.now() + ms;
    const anteriores = (await caches.keys()).filter(esEdicionAnterior);
    const huellas = huellasDeLecciones();
    const guardadas = new Set((await cache.keys()).map((r) => new URL(r.url).pathname.split("/galeria/")[1]).filter(Boolean).map((n) => "./galeria/" + n));
    const faltan = [...huellas.keys()].filter((ruta) => !guardadas.has(ruta));
    const total = huellas.size, antes = total - faltan.length;
    let nuevas = 0, fallas = 0;
    // Limitar las copias simultáneas reduce la memoria transitoria en teléfonos.
    async function siguiente() {
      while (faltan.length && fallas < 6 && Date.now() < fin) {
        const ruta = faltan.shift();
        try { await cache.put(ruta, await conseguirLeccion(ruta, huellas.get(ruta), anteriores)); nuevas++; } catch (_) { fallas++; }
      }
    }
    await Promise.all(Array.from({ length: 6 }, siguiente));
    const listo = antes + nuevas === total;
    if (listo) await Promise.all(anteriores.map((k) => caches.delete(k)));
    return { guardadas: antes + nuevas, total, nuevas, listo };
  })().finally(() => { completando = null; });
  return completando;
}

''')
tramo("apps/study/sw.js", 'self.addEventListener("install", (e) => {', "// Los reproductores solicitan intervalos incluso al reproducir desde la caché local.", '''self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS.filter((ruta) => !esLeccion(ruta)))).catch(async (err) => {
    await caches.delete(CACHE_NAME);
    throw err;
  }));
});

self.addEventListener("activate", (e) => {
  // La edición anterior no se borra aquí, sino al completar las lecciones de la nueva.
  e.waitUntil(limpiarVideosObsoletos().then(() => self.clients.claim()));
});

self.addEventListener("message", (e) => {
  if (e.data === "SKIP_WAITING") self.skipWaiting();
  if (e.data && e.data.tipo === "COMPLETAR") {
    e.waitUntil(completarLecciones(Math.min(20000, Number(e.data.ms) || 15000))
      .catch(() => ({ guardadas: 0, total: 0, nuevas: 0, listo: false }))
      .then((r) => { const puerto = e.ports && e.ports[0]; if (puerto) puerto.postMessage(r); }));
  }
});

''')
parche("apps/study/sw.js", [('''      } catch (err) {
        if (e.request.mode === "navigate") {
          const shell = await cache.match("./index.html");
          if (shell) return shell;
        }
        throw err;
''', '''      } catch (err) {
        for (const id of (await caches.keys()).filter(esEdicionAnterior)) {
          const previa = await caches.match(e.request, { cacheName: id, ignoreSearch: true });
          if (previa && !previa.redirected) return previa;
        }
        if (e.request.mode === "navigate") {
          const shell = (await cache.match("./")) || (await cache.match("./index.html"));
          if (shell) return shell;
        }
        throw err;
''', 1)])

# --- la app: pide las partes, dice cuánto lleva y no recarga antes de que la versión nueva tome el control ---
parche("apps/study/index.html", [
    ('id="ver-pill">v1.35<', 'id="ver-pill">v1.36<', 1), ('id="about-ver">v1.35<', 'id="about-ver">v1.36<', 1), ('Resident Study v1.35 · Offline', 'Resident Study v1.36 · Offline', 1),
    ('version: "1.35", cacheName: "study-v1.35"', 'version: "1.36", cacheName: "study-v1.36"', 1), ("tests: 77", "tests: 78", 1),
    ('Autodiagnóstico (77 pruebas)', 'Autodiagnóstico (78 pruebas)', 1), ('Ejecutar pruebas (77)', 'Ejecutar pruebas (78)', 1),
    ('          <p class="cfg-help">Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez.</p>\n', '          <p class="cfg-help" id="sin-internet" role="status" hidden></p>\n          <p class="cfg-help">Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez.</p>\n', 1),
    ('fn: () => { nw.postMessage("SKIP_WAITING"); setTimeout(() => location.reload(), 300); } },', 'fn: () => {\n                  let ya = false;\n                  const recargar = () => { if (!ya) { ya = true; location.reload(); } };\n                  navigator.serviceWorker.addEventListener("controllerchange", recargar);\n                  setTimeout(recargar, 8000);\n                  nw.postMessage("SKIP_WAITING");\n                } },', 1),
    ('''            }
          });
        });
      }).catch(() => {});
    }
  })();
''', '''            }
          });
        });
      }).catch(() => {});
      completarSinInternet();
    }
  })();
''', 1),
    ('          get "leerVideoRate"() { return leerVideoRate; },\n', '          get "leerVideoRate"() { return leerVideoRate; },\n          get "pintarSinInternet"() { return pintarSinInternet; },\n          get "materialVisual"() { return materialVisual; },\n', 1),
    ('    function pausarVideo() {', '''    // Las lecciones para usar sin internet se guardan por partes mientras la app está abierta: el navegador corta una instalación larga.
    function pintarSinInternet(r) {
      const p = $("sin-internet");
      document.documentElement.dataset.sinInternet = r.listo ? "listo" : r.guardadas + "/" + r.total;
      if (!p || !r.total) return;
      p.hidden = false;
      p.textContent = r.listo ? "Todas las lecciones están guardadas para usarse sin internet. Las videoclases se guardan al verlas."
        : "Guardando lecciones para usarlas sin internet: " + r.guardadas.toLocaleString("es-MX") + " de " + r.total.toLocaleString("es-MX") + ". Puedes seguir usando la app.";
    }
    function completarSinInternet() {
      let vacias = 0, espera = 0;
      const pedir = () => {
        clearTimeout(espera);
        navigator.serviceWorker.ready.then((reg) => {
          if (!reg.active) return;
          const canal = new MessageChannel();
          canal.port1.onmessage = (ev) => {
            const r = ev.data || {};
            pintarSinInternet(r);
            if (r.listo) return;
            vacias = r.nuevas ? 0 : vacias + 1;
            if (vacias < 6) espera = setTimeout(pedir, vacias ? 5000 * vacias : 200);
          };
          reg.active.postMessage({ tipo: "COMPLETAR", ms: 15000 }, [canal.port2]);
        }).catch(() => {});
      };
      espera = setTimeout(pedir, 2500);
      window.addEventListener("online", () => { if (document.documentElement.dataset.sinInternet !== "listo") { vacias = 0; pedir(); } });
    }
    function pausarVideo() {''', 1),
])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', '''        await t("78. v1.36 Las lecciones se guardan por partes: cada una tiene su huella y la app dice cuánto lleva", async () => {
          const sw = await fetch("./sw.js", { cache: "no-store" }).then((r) => r.text());
          const rutas = (sw.match(/const CORE_ASSETS = \\[([^\\]]*)\\]/) || ["", ""])[1].match(/"[^"]+"/g).map((x) => x.slice(1, -1));
          const texto = rutas.filter((x) => x.startsWith("./galeria/") && !/^\\.\\/galeria\\/[a-z]+\\.json$/.test(x) && !/\\.(png|jpg)$/.test(x));
          const huellas = (sw.match(/const HUELLAS_TEXTO = "([0-9a-f]*)"/) || ["", ""])[1];
          const antes = document.documentElement.dataset.sinInternet, p = $("sin-internet"), previo = [p.hidden, p.textContent];
          pintarSinInternet({ guardadas: 3, total: 10, listo: false }); const a = p.textContent;
          pintarSinInternet({ guardadas: 10, total: 10, listo: true }); const b = p.textContent;
          p.hidden = previo[0]; p.textContent = previo[1];
          if (antes === undefined) delete document.documentElement.dataset.sinInternet; else document.documentElement.dataset.sinInternet = antes;
          return texto.length > 1000 && huellas.length === texto.length * 12 && /3 de 10/.test(a) && /sin internet/.test(b);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración"''', 1)])

# --- herramientas que regeneran sw.js ---
parche("apps/study/scripts/actualizar-galeria.mjs", [
    ("const vidDigests = {};\n", "const vidDigests = {};\nlet txtDigests = '';\n", 1),
    ("      imgDigests[rel] = createHash('sha256').update(readFileSync(join(dir, name))).digest('hex');\n    }\n", "      imgDigests[rel] = createHash('sha256').update(readFileSync(join(dir, name))).digest('hex');\n    } else if (!/^[a-z]+\\.json$/.test(name)) {\n      txtDigests += createHash('sha256').update(readFileSync(join(dir, name))).digest('hex').slice(0, 12);\n    }\n", 1),
    ("const vidHashes = /const HUELLAS_VIDEO = \\{[^;]*\\};/;\n", "const vidHashes = /const HUELLAS_VIDEO = \\{[^;]*\\};/;\nconst txtHashes = /const HUELLAS_TEXTO = \"[0-9a-f]*\";/;\n", 1),
    ("|| !vidHashes.test(sw)) throw", "|| !vidHashes.test(sw) || !txtHashes.test(sw)) throw", 1),
    ("  .replace(hashes, ", "  .replace(txtHashes, 'const HUELLAS_TEXTO = \"' + txtDigests + '\";')\n  .replace(hashes, ", 1),
])
parche("herramientas/study/build_bloque.py", [("    if version:\n        txt = re.sub(r'const CACHE_NAME = \"study-v[^\"]+\";'", "    # 4. Huella corta de cada lección de texto (./galeria/ sin imágenes ni índices), en el orden de CORE_ASSETS\n    txt_ok = [a for a in galeria_assets if not a.endswith((\".png\", \".jpg\")) and not re.fullmatch(r\"\\./galeria/[a-z]+\\.json\", a)]\n    huellas = \"\".join(hashlib.sha256((GALERIA / a.split(\"/\")[-1]).read_bytes()).hexdigest()[:12] for a in txt_ok)\n    txt, n_txt = re.subn(r'const HUELLAS_TEXTO = \"[0-9a-f]*\";', f'const HUELLAS_TEXTO = \"{huellas}\";', txt)\n    assert n_txt == 1, \"No se halló HUELLAS_TEXTO en sw.js\"\n\n    if version:\n        txt = re.sub(r'const CACHE_NAME = \"study-v[^\"]+\";'", 1)])
parche("index.html", [('version: "v1.35",', 'version: "v1.36",', 1), ('"Audio offline · Plan · Ritmo", "65 pruebas"]', '"Audio offline · Plan · Ritmo", "525 videoclases", "78 pruebas"]', 1)])
