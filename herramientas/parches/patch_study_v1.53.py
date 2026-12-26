# -*- coding: utf-8 -*-
"""Study v1.53: TyO R4 bloque 7 (investigación, docencia, liderazgo y certificación) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.52<', 'id="ver-pill">v1.53<', 1), ('id="about-ver">v1.52<', 'id="about-ver">v1.53<', 1), ('Resident Study v1.52 · Offline', 'Resident Study v1.53 · Offline', 1),
    ('version: "1.52", cacheName: "study-v1.52"', 'version: "1.53", cacheName: "study-v1.53"', 1), ("tests: 94", "tests: 95", 1),
    ("Autodiagnóstico (94 pruebas)", "Autodiagnóstico (95 pruebas)", 1), ("Ejecutar pruebas (94)", "Ejecutar pruebas (95)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.52";', 'const CACHE_NAME = "study-v1.53";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("95. v1.53 TyO R4 bloque 7, investigación, docencia, liderazgo y certificación, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b7.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.52 abre", "ok('Study v1.53 abre", 1), ("ok('Study v1.52: cambia a MI", "ok('Study v1.53: cambia a MI", 1), ("caches.open('study-v1.52')", "caches.open('study-v1.53')", 1),
    ("ok('Study: caché study-v1.52 contiene", "ok('Study: caché study-v1.53 contiene", 1), ("ok('Study v1.52: deep-link", "ok('Study v1.53: deep-link", 1), ("autodiagnóstico 94/94'", "autodiagnóstico 95/95'", 1), ("stV10.res === '95/95'", "stV10.res === '96/96'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.52",', 'appName: "Resident Study",\n          version: "v1.53",', 1), ('"525 videoclases", "94 pruebas"]', '"525 videoclases", "95 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.52 | 94 |", "| study | Resident Study | v1.53 | 95 |", 1), ('; van 135: TyO R1, R2, R3 y R4 bloques 1 a 6; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
