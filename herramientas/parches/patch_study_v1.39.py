# -*- coding: utf-8 -*-
"""Study v1.39: en la primera visita, tocar un capítulo antes de reproducir también salta (antes empezaba en 0:00).
El video se pide cuando la app aún no queda instalada; al llegar sus datos se ve que no deja saltar y se vuelve a pedir con la app lista."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.38<', 'id="ver-pill">v1.39<', 1), ('id="about-ver">v1.38<', 'id="about-ver">v1.39<', 1), ('Resident Study v1.38 · Offline', 'Resident Study v1.39 · Offline', 1),
    ('version: "1.38", cacheName: "study-v1.38"', 'version: "1.39", cacheName: "study-v1.39"', 1), ("tests: 80", "tests: 81", 1),
    ("Autodiagnóstico (80 pruebas)", "Autodiagnóstico (81 pruebas)", 1), ("Ejecutar pruebas (80)", "Ejecutar pruebas (81)", 1),
    ('''      const admite = (s) => !video.readyState || !video.seekable.length || video.seekable.end(video.seekable.length - 1) >= s;
''', '''      const corto = (s) => video.seekable.length > 0 && video.seekable.end(video.seekable.length - 1) < s; // no deja saltar hasta ahí
''', 1),
    ('''        if (admite(s) || !await volverAPedir(s)) video.currentTime = s;
''', '''        if (!video.readyState && s > 0) video.addEventListener("loadedmetadata", () => {
          if (corto(s)) volverAPedir(s).then((si) => { if (si) video.play().catch(() => {}); });
        }, { once: true });
        if (!video.readyState || !corto(s) || !await volverAPedir(s)) video.currentTime = s;
''', 1),
    ('          get "materialVisual"() { return materialVisual; },\n', '          get "materialVisual"() { return materialVisual; },\n          get "activarClase"() { return activarClase; },\n', 1),
])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.38";', 'const CACHE_NAME = "study-v1.39";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', '''        await t("81. v1.39 En la primera visita, tocar un capítulo antes de reproducir también salta", async () => {
          const caja = document.createElement("details"); caja.open = true;
          caja.innerHTML = '<summary></summary><video></video><button type="button" data-cap-t="90"></button>';
          const v = caja.querySelector("video"); let cargas = 0, listo = 0;
          Object.defineProperties(v, { readyState: { get: () => listo }, seekable: { get: () => ({ length: 1, end: () => 0 }) }, isConnected: { get: () => true } });
          v.load = () => { cargas++; }; v.play = async () => {}; v.scrollIntoView = () => {};
          activarClase({ slug: "prueba-capitulo", video: { version: 4 } }, v);
          caja.querySelector("button").click();
          listo = 1; v.dispatchEvent(new Event("loadedmetadata"));
          await new Promise((f) => setTimeout(f, 60));
          return cargas === (navigator.serviceWorker?.controller ? 1 : 0);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración"''', 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.38 abre", "ok('Study v1.39 abre", 1), ("ok('Study v1.38: cambia a MI", "ok('Study v1.39: cambia a MI", 1), ("caches.open('study-v1.38')", "caches.open('study-v1.39')", 1),
    ("ok('Study: caché study-v1.38 contiene", "ok('Study: caché study-v1.39 contiene", 1), ("ok('Study v1.38: deep-link", "ok('Study v1.39: deep-link", 1), ("autodiagnóstico 80/80'", "autodiagnóstico 81/81'", 1), ("stV10.res === '81/81'", "stV10.res === '82/82'", 1)])
parche("pruebas/e2e_study_video.cjs", [('''  await pg.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 120000 });
''', '''  await pg.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 120000 });
  if (puede) {
    const otro = await b.newContext({ viewport: { width: 390, height: 844 } }), p2 = await otro.newPage(); await p2.goto(base + '#mod=tyo&tema=trauma-expuestas'); await abrirClase(p2);
    const c = await capitulo(p2, 3, 40000); ok('Primera visita: tocar un capítulo sin haber reproducido también salta', c.espera >= 0, JSON.stringify(c)); await otro.close();
  }
''', 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.38",', 'appName: "Resident Study",\n          version: "v1.39",', 1), ('"525 videoclases", "80 pruebas"]', '"525 videoclases", "81 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.38 | 80 |", "| study | Resident Study | v1.39 | 81 |", 1)])
