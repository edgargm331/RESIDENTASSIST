# -*- coding: utf-8 -*-
"""Hub v0.17: tarjeta de USMLE Assist v1.0 (20 módulos activos) y su caso en pruebas/e2e_ra.cjs.
Uso: python herramientas/parches/patch_hub_v0.17_usmle.py   (desde la raíz del repo)"""
import io, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def leer(p):
    with io.open(os.path.join(RAIZ, p), encoding="utf-8", newline="") as f:
        return f.read()

def escribir(p, s):
    with io.open(os.path.join(RAIZ, p), "w", encoding="utf-8", newline="") as f:
        f.write(s)

def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    if n != veces:
        sys.exit("FALLA rep: se esperaban %d y hay %d de:\n%s" % (veces, n, viejo[:160]))
    return s.replace(viejo, nuevo)

# ---------------------------------------------------------------- index.html (Hub)
h = leer("index.html")
h = rep(h, '<span class="ver-pill">v0.16</span>', '<span class="ver-pill">v0.17</span>', 1)
h = rep(h, 'color:var(--gold-text)">v0.16</span>', 'color:var(--gold-text)">v0.17</span>', 1)
h = rep(h, '<b id="stat-live">19</b>', '<b id="stat-live">20</b>', 1)
h = rep(h, 'id="pill-live">Activas (19)</button>', 'id="pill-live">Activas (20)</button>', 1)
h = rep(h, '''          keywords: ["enarm", "examen", "nacional", "aspirantes", "residencias", "simulacro", "casos", "seriados", "perlas", "srs", "gpc", "nom", "cifrhs"]
        }
      ];''', '''          keywords: ["enarm", "examen", "nacional", "aspirantes", "residencias", "simulacro", "casos", "seriados", "perlas", "srs", "gpc", "nom", "cifrhs"]
        },
        {
          id: "usmle",
          name: "Preparación USMLE (EE. UU.)",
          appName: "USMLE Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/usmle/",
          icon: "./apps/usmle/icon.svg",
          desc: "Preparación offline para el USMLE Step 2 CK con el formato oficial 2026: bloques de 30 minutos con candado, bolsa de descanso, preguntas en inglés con guías de EE. UU. citadas, perlas con repaso espaciado SM-2 y diagnóstico por disciplina y sistema. No afiliado a la FSMB ni al NBME · banco en borrador.",
          tags: ["Step 2 CK · bloques de 30 min", "Simulacros · SRS", "54 pruebas"],
          keywords: ["usmle", "step", "step 2", "ck", "nbme", "fsmb", "ecfmg", "eeuu", "estados unidos", "ingles", "simulacro", "bloques", "perlas", "srs", "match"]
        }
      ];''', 1)
escribir("index.html", h)

sw = leer("sw.js")
sw = rep(sw, 'const CACHE_NAME = "resident-assist-hub-v0.16";', 'const CACHE_NAME = "resident-assist-hub-v0.17";', 1)
escribir("sw.js", sw)

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = leer("pruebas/e2e_ra.cjs")
e = rep(e, "// Resident Assist v0.16: Hub + 19 apps en un solo origen", "// Resident Assist v0.17: Hub + 20 apps en un solo origen", 1)
e = rep(e, "ok('Hub v0.16 con 19 activas', info.live === '19' && /v0.16/.test(info.ver), info.live + ' ' + info.ver);",
        "ok('Hub v0.17 con 20 activas', info.live === '20' && /v0.17/.test(info.ver), info.live + ' ' + info.ver);", 1)
e = rep(e, "'receta', 'tyo', 'study', 'enarm']) ok('Hub enlaza ./apps/' + id + '/'", "'receta', 'tyo', 'study', 'enarm', 'usmle']) ok('Hub enlaza ./apps/' + id + '/'", 1)
e = rep(e, "'resident-assist-hub-v0.16'", "'resident-assist-hub-v0.17'", 2)
e = rep(e, "ok('Hub: la caché v0.16 contiene /core/ra-cie10-1.0.js'", "ok('Hub: la caché v0.17 contiene /core/ra-cie10-1.0.js'", 1)
e = rep(e, "  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)\n", """  // USMLE Assist v1.0: tarjeta en Hub, autodiagnóstico 54/54, caché usmle-v1.0 (index, esquema, núcleo y 7 JSON), sin red y solo ra_v1_usmle_*
  ok('Hub muestra la tarjeta de USMLE Assist', /USMLE Assist/i.test(nuevas) && /Preparación USMLE/i.test(nuevas));
  {
    const usPage = await page('/apps/usmle/');
    await usPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const usInfo = await usPage.evaluate(() => ({ title: document.title }));
    ok('USMLE v1.0 abre en apps/usmle/', /USMLE Assist/.test(usInfo.title), JSON.stringify(usInfo));
    const usSelf = await usPage.evaluate(async () => { try { const r = await window.USMLE_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('USMLE: autodiagnóstico 54/54 + integridad', usSelf === '55/55', String(usSelf));
    await usPage.reload(); await usPage.waitForTimeout(800);
    await usPage.evaluate(() => navigator.serviceWorker.ready);
    await usPage.waitForTimeout(600);
    const usCache = await usPage.evaluate(async () => { try { return (await (await caches.open('usmle-v1.0')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('USMLE: caché usmle-v1.0 con index, esquema, núcleo y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/apps/usmle/data/manifest-index.json', '/apps/usmle/data/med.json', '/apps/usmle/data/perlas-us.json'].every((x) => usCache.includes(x) || usCache.includes(x + 'index.html')), usCache.join(', '));
    await ctx.setOffline(true);
    let usOff = 'sin datos';
    try { await usPage.reload(); await usPage.waitForTimeout(800); usOff = await usPage.evaluate(() => document.title); } catch (x) { usOff = 'error: ' + x.message; }
    await ctx.setOffline(false);
    ok('USMLE sin red: recarga desde la caché', /USMLE Assist/.test(usOff), usOff);
    const usSucias = await usPage.evaluate(() => Object.keys(localStorage).filter((k) => /usmle/.test(k) && !k.startsWith('ra_v1_usmle_')));
    ok('USMLE no escribe claves fuera de ra_v1_usmle_*', usSucias.length === 0, usSucias.join(', '));
  }
  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)
""", 1)
escribir("pruebas/e2e_ra.cjs", e)
print("OK · Hub v0.17 con USMLE Assist v1.0 y caso en la E2E")
