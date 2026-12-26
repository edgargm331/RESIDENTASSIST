# -*- coding: utf-8 -*-
"""Study v1.61: TyO R2 bloque 1 (trauma complejo de miembro superior) en segunda pasada: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.60<', 'id="ver-pill">v1.61<', 1), ('id="about-ver">v1.60<', 'id="about-ver">v1.61<', 1), ('Resident Study v1.60 · Offline', 'Resident Study v1.61 · Offline', 1),
    ('version: "1.60", cacheName: "study-v1.60"', 'version: "1.61", cacheName: "study-v1.61"', 1), ("tests: 102", "tests: 103", 1),
    ("Autodiagnóstico (102 pruebas)", "Autodiagnóstico (103 pruebas)", 1), ("Ejecutar pruebas (102)", "Ejecutar pruebas (103)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.60";', 'const CACHE_NAME = "study-v1.61";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("103. v1.61 TyO R2 bloque 1, trauma complejo de miembro superior, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.60 abre", "ok('Study v1.61 abre", 1), ("ok('Study v1.60: cambia a MI", "ok('Study v1.61: cambia a MI", 1), ("caches.open('study-v1.60')", "caches.open('study-v1.61')", 1),
    ("ok('Study: caché study-v1.60 contiene", "ok('Study: caché study-v1.61 contiene", 1), ("ok('Study v1.60: deep-link", "ok('Study v1.61: deep-link", 1), ("autodiagnóstico 102/102'", "autodiagnóstico 103/103'", 1), ("stV10.res === '103/103'", "stV10.res === '104/104'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.60",', 'appName: "Resident Study",\n          version: "v1.61",', 1), ('"525 videoclases", "102 pruebas"]', '"525 videoclases", "103 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.60 | 102 |", "| study | Resident Study | v1.61 | 103 |", 1), ('; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
