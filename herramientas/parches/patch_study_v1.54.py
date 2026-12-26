# -*- coding: utf-8 -*-
"""Study v1.54: TyO R1 bloque 1 (las bases) en segunda pasada: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.53<', 'id="ver-pill">v1.54<', 1), ('id="about-ver">v1.53<', 'id="about-ver">v1.54<', 1), ('Resident Study v1.53 · Offline', 'Resident Study v1.54 · Offline', 1),
    ('version: "1.53", cacheName: "study-v1.53"', 'version: "1.54", cacheName: "study-v1.54"', 1), ("tests: 95", "tests: 96", 1),
    ("Autodiagnóstico (95 pruebas)", "Autodiagnóstico (96 pruebas)", 1), ("Ejecutar pruebas (95)", "Ejecutar pruebas (96)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.53";', 'const CACHE_NAME = "study-v1.54";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("96. v1.54 TyO R1 bloque 1, las bases, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.53 abre", "ok('Study v1.54 abre", 1), ("ok('Study v1.53: cambia a MI", "ok('Study v1.54: cambia a MI", 1), ("caches.open('study-v1.53')", "caches.open('study-v1.54')", 1),
    ("ok('Study: caché study-v1.53 contiene", "ok('Study: caché study-v1.54 contiene", 1), ("ok('Study v1.53: deep-link", "ok('Study v1.54: deep-link", 1), ("autodiagnóstico 95/95'", "autodiagnóstico 96/96'", 1), ("stV10.res === '96/96'", "stV10.res === '97/97'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.53",', 'appName: "Resident Study",\n          version: "v1.54",', 1), ('"525 videoclases", "95 pruebas"]', '"525 videoclases", "96 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.53 | 95 |", "| study | Resident Study | v1.54 | 96 |", 1), ('; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
