# -*- coding: utf-8 -*-
"""Study v1.48: TyO R4 bloque 2 (reconstrucción: deformidades, Ilizarov, Masquelet, secuelas congénitas y Charcot) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.47<', 'id="ver-pill">v1.48<', 1), ('id="about-ver">v1.47<', 'id="about-ver">v1.48<', 1), ('Resident Study v1.47 · Offline', 'Resident Study v1.48 · Offline', 1),
    ('version: "1.47", cacheName: "study-v1.47"', 'version: "1.48", cacheName: "study-v1.48"', 1), ("tests: 89", "tests: 90", 1),
    ("Autodiagnóstico (89 pruebas)", "Autodiagnóstico (90 pruebas)", 1), ("Ejecutar pruebas (89)", "Ejecutar pruebas (90)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.47";', 'const CACHE_NAME = "study-v1.48";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("90. v1.48 TyO R4 bloque 2, reconstrucción: deformidades, Ilizarov, Masquelet, secuelas congénitas y Charcot, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.47 abre", "ok('Study v1.48 abre", 1), ("ok('Study v1.47: cambia a MI", "ok('Study v1.48: cambia a MI", 1), ("caches.open('study-v1.47')", "caches.open('study-v1.48')", 1),
    ("ok('Study: caché study-v1.47 contiene", "ok('Study: caché study-v1.48 contiene", 1), ("ok('Study v1.47: deep-link", "ok('Study v1.48: deep-link", 1), ("autodiagnóstico 89/89'", "autodiagnóstico 90/90'", 1), ("stV10.res === '90/90'", "stV10.res === '91/91'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.47",', 'appName: "Resident Study",\n          version: "v1.48",', 1), ('"525 videoclases", "89 pruebas"]', '"525 videoclases", "90 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.47 | 89 |", "| study | Resident Study | v1.48 | 90 |", 1), ('; van 110: TyO R1, R2, R3 y R4 bloque 1; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 115: TyO R1, R2, R3 y R4 bloques 1 y 2; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
