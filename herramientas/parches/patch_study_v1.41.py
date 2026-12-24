# -*- coding: utf-8 -*-
"""Study v1.41: TyO R3 bloque 2 (prótesis primaria de cadera y rodilla) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.40<', 'id="ver-pill">v1.41<', 1), ('id="about-ver">v1.40<', 'id="about-ver">v1.41<', 1), ('Resident Study v1.40 · Offline', 'Resident Study v1.41 · Offline', 1),
    ('version: "1.40", cacheName: "study-v1.40"', 'version: "1.41", cacheName: "study-v1.41"', 1), ("tests: 82", "tests: 83", 1),
    ("Autodiagnóstico (82 pruebas)", "Autodiagnóstico (83 pruebas)", 1), ("Ejecutar pruebas (82)", "Ejecutar pruebas (83)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.40";', 'const CACHE_NAME = "study-v1.41";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("83. v1.41 TyO R3 bloque 2, prótesis primaria de cadera y rodilla, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.40 abre", "ok('Study v1.41 abre", 1), ("ok('Study v1.40: cambia a MI", "ok('Study v1.41: cambia a MI", 1), ("caches.open('study-v1.40')", "caches.open('study-v1.41')", 1),
    ("ok('Study: caché study-v1.40 contiene", "ok('Study: caché study-v1.41 contiene", 1), ("ok('Study v1.40: deep-link", "ok('Study v1.41: deep-link", 1), ("autodiagnóstico 82/82'", "autodiagnóstico 83/83'", 1), ("stV10.res === '83/83'", "stV10.res === '84/84'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.40",', 'appName: "Resident Study",\n          version: "v1.41",', 1), ('"525 videoclases", "82 pruebas"]', '"525 videoclases", "83 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.40 | 82 |", "| study | Resident Study | v1.41 | 83 |", 1), ('; van 75: TyO R1, R2 y R3 bloque 1; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 80: TyO R1, R2 y R3 bloques 1 y 2; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
