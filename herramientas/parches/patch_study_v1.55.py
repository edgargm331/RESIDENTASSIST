# -*- coding: utf-8 -*-
"""Study v1.55: TyO R1 bloque 2 (exploración, radiología, imagen y valoración preoperatoria) en segunda pasada: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.54<', 'id="ver-pill">v1.55<', 1), ('id="about-ver">v1.54<', 'id="about-ver">v1.55<', 1), ('Resident Study v1.54 · Offline', 'Resident Study v1.55 · Offline', 1),
    ('version: "1.54", cacheName: "study-v1.54"', 'version: "1.55", cacheName: "study-v1.55"', 1), ("tests: 96", "tests: 97", 1),
    ("Autodiagnóstico (96 pruebas)", "Autodiagnóstico (97 pruebas)", 1), ("Ejecutar pruebas (96)", "Ejecutar pruebas (97)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.54";', 'const CACHE_NAME = "study-v1.55";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("97. v1.55 TyO R1 bloque 2, exploración, radiología, imagen y valoración preoperatoria, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.54 abre", "ok('Study v1.55 abre", 1), ("ok('Study v1.54: cambia a MI", "ok('Study v1.55: cambia a MI", 1), ("caches.open('study-v1.54')", "caches.open('study-v1.55')", 1),
    ("ok('Study: caché study-v1.54 contiene", "ok('Study: caché study-v1.55 contiene", 1), ("ok('Study v1.54: deep-link", "ok('Study v1.55: deep-link", 1), ("autodiagnóstico 96/96'", "autodiagnóstico 97/97'", 1), ("stV10.res === '97/97'", "stV10.res === '98/98'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.54",', 'appName: "Resident Study",\n          version: "v1.55",', 1), ('"525 videoclases", "96 pruebas"]', '"525 videoclases", "97 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.54 | 96 |", "| study | Resident Study | v1.55 | 97 |", 1), ('; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
