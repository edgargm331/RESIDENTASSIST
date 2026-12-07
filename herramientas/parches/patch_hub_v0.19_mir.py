# -*- coding: utf-8 -*-
"""Hub v0.19: tarjeta de MIR Assist v1.0 (21 módulos activos) y su caso en pruebas/e2e_ra.cjs.
Uso: python herramientas/parches/patch_hub_v0.19_mir.py   (desde la raíz del repo)"""
import io, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def leer(p):
    with io.open(os.path.join(RAIZ, p), encoding="utf-8", newline="") as f:
        return f.read()

def escribir(p, s):
    with io.open(os.path.join(RAIZ, p), "w", encoding="utf-8", newline="") as f:
        f.write(s)

def rep(s, viejo, nuevo, veces):
    if "\r\n" in s:   # el archivo usa CRLF: los textos del parche se escriben con LF
        viejo, nuevo = viejo.replace("\n", "\r\n"), nuevo.replace("\n", "\r\n")
    n = s.count(viejo)
    if n != veces:
        sys.exit("FALLA rep: se esperaban %d y hay %d de:\n%s" % (veces, n, viejo[:160]))
    return s.replace(viejo, nuevo)

# ---------------------------------------------------------------- index.html (Hub)
h = leer("index.html")
h = rep(h, '<span class="ver-pill">v0.18</span>', '<span class="ver-pill">v0.19</span>', 1)
h = rep(h, 'color:var(--gold-text)">v0.18</span>', 'color:var(--gold-text)">v0.19</span>', 1)
h = rep(h, '<b id="stat-live">20</b>', '<b id="stat-live">21</b>', 1)
h = rep(h, 'id="pill-live">Activas (20)</button>', 'id="pill-live">Activas (21)</button>', 1)
h = rep(h, '''"ecfmg", "eeuu", "estados unidos", "ingles", "simulacro", "bloques", "perlas", "srs", "match"]
        }
      ];''', '''"ecfmg", "eeuu", "estados unidos", "ingles", "simulacro", "bloques", "perlas", "srs", "match"]
        },
        {
          id: "mir",
          name: "Preparación MIR (España)",
          appName: "MIR Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/mir/",
          icon: "./apps/mir/icon.svg",
          desc: "Preparación offline para el MIR con el formato de la convocatoria 2026: 200 preguntas + 10 de reserva, 4 opciones, 4 h 30 min y puntuación +3/−1 con netas; botón «Dejar en blanco», análisis «¿te convino arriesgar?», plan de estudio sincronizado con Ritmo, perlas SM-2 y diagnóstico por área y asignatura. No pertenece al Ministerio de Sanidad · banco en borrador.",
          tags: ["210 · 4 h 30 · −1/3", "Simulacros · SRS", "70 pruebas"],
          keywords: ["mir", "espana", "españa", "ministerio", "sanidad", "residencia", "netas", "simulacro", "penalizacion", "perlas", "srs", "semfyc", "sego", "aep"]
        }
      ];''', 1)
escribir("index.html", h)

sw = leer("sw.js")
sw = rep(sw, 'const CACHE_NAME = "resident-assist-hub-v0.18";', 'const CACHE_NAME = "resident-assist-hub-v0.19";', 1)
escribir("sw.js", sw)

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = leer("pruebas/e2e_ra.cjs")
e = rep(e, "ok('Hub v0.18 con 20 activas', info.live === '20' && /v0.18/.test(info.ver), info.live + ' ' + info.ver);",
        "ok('Hub v0.19 con 21 activas', info.live === '21' && /v0.19/.test(info.ver), info.live + ' ' + info.ver);", 1)
e = rep(e, "'study', 'enarm', 'usmle']) ok('Hub enlaza ./apps/' + id + '/'", "'study', 'enarm', 'usmle', 'mir']) ok('Hub enlaza ./apps/' + id + '/'", 1)
e = rep(e, "'resident-assist-hub-v0.18'", "'resident-assist-hub-v0.19'", 2)
e = rep(e, "ok('Hub: la caché v0.18 contiene", "ok('Hub: la caché v0.19 contiene", 1)
e = rep(e, "  // USMLE Assist v1.0: tarjeta en Hub,", """  // MIR Assist v1.0: tarjeta en Hub, autodiagnóstico 70/70, caché mir-v1.0 (index, esquema, núcleo y bancos), sin red y solo ra_v1_mir_*
  ok('Hub muestra la tarjeta de MIR Assist', /MIR Assist/i.test(nuevas) && /Preparación MIR/i.test(nuevas));
  {
    const mirPage = await page('/apps/mir/');
    await mirPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const mirInfo = await mirPage.evaluate(() => ({ title: document.title }));
    ok('MIR v1.0 abre en apps/mir/', /MIR Assist/.test(mirInfo.title), JSON.stringify(mirInfo));
    const mirSelf = await mirPage.evaluate(async () => { try { const r = await window.MIR_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('MIR: autodiagnóstico 70/70 + integridad', mirSelf === '71/71', String(mirSelf));
    await mirPage.reload(); await mirPage.waitForTimeout(800);
    await mirPage.evaluate(() => navigator.serviceWorker.ready);
    await mirPage.waitForTimeout(600);
    const mirCache = await mirPage.evaluate(async () => { try { return (await (await caches.open('mir-v1.0')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('MIR: caché mir-v1.0 con index, esquema, núcleo y bancos', ['/apps/mir/', '/apps/mir/mir-schema-1.0.js', '/core/ra-core-1.1.js', '/apps/mir/data/manifest-index.json', '/apps/mir/data/med.json', '/apps/mir/data/perlas-es.json'].every((x) => mirCache.includes(x) || mirCache.includes(x + 'index.html')), mirCache.join(', '));
    await ctx.setOffline(true);
    let mirOff = 'sin datos';
    try { await mirPage.reload(); await mirPage.waitForTimeout(800); mirOff = await mirPage.evaluate(() => document.title); } catch (x) { mirOff = 'error: ' + x.message; }
    await ctx.setOffline(false);
    ok('MIR sin red: recarga desde la caché', /MIR Assist/.test(mirOff), mirOff);
    const mirSucias = await mirPage.evaluate(() => Object.keys(localStorage).filter((k) => /(^|_)mir_/.test(k) && !k.startsWith('ra_v1_mir_')));
    ok('MIR no escribe claves fuera de ra_v1_mir_*', mirSucias.length === 0, mirSucias.join(', '));
  }
  // USMLE Assist v1.0: tarjeta en Hub,""", 1)
escribir("pruebas/e2e_ra.cjs", e)
print("OK · Hub v0.19 con MIR Assist v1.0 y caso en la E2E")
