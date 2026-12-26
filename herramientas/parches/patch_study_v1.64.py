# -*- coding: utf-8 -*-
"""Study v1.64: TyO R2 bloque 4 (Ortopedia Pediátrica II) en segunda pasada: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.63<', 'id="ver-pill">v1.64<', 1), ('id="about-ver">v1.63<', 'id="about-ver">v1.64<', 1), ('Resident Study v1.63 · Offline', 'Resident Study v1.64 · Offline', 1),
    ('version: "1.63", cacheName: "study-v1.63"', 'version: "1.64", cacheName: "study-v1.64"', 1), ("tests: 105", "tests: 106", 1),
    ("Autodiagnóstico (105 pruebas)", "Autodiagnóstico (106 pruebas)", 1), ("Ejecutar pruebas (105)", "Ejecutar pruebas (106)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.63";', 'const CACHE_NAME = "study-v1.64";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("106. v1.64 TyO R2 bloque 4, Ortopedia Pediátrica II, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.63 abre", "ok('Study v1.64 abre", 1), ("ok('Study v1.63: cambia a MI", "ok('Study v1.64: cambia a MI", 1), ("caches.open('study-v1.63')", "caches.open('study-v1.64')", 1),
    ("ok('Study: caché study-v1.63 contiene", "ok('Study: caché study-v1.64 contiene", 1), ("ok('Study v1.63: deep-link", "ok('Study v1.64: deep-link", 1), ("autodiagnóstico 105/105'", "autodiagnóstico 106/106'", 1), ("stV10.res === '106/106'", "stV10.res === '107/107'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.63",', 'appName: "Resident Study",\n          version: "v1.64",', 1), ('"525 videoclases", "105 pruebas"]', '"525 videoclases", "106 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.63 | 105 |", "| study | Resident Study | v1.64 | 106 |", 1), ('; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
