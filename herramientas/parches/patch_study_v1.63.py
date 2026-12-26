# -*- coding: utf-8 -*-
"""Study v1.63: TyO R2 bloque 3 (ortopedia pediátrica I) en segunda pasada: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.62<', 'id="ver-pill">v1.63<', 1), ('id="about-ver">v1.62<', 'id="about-ver">v1.63<', 1), ('Resident Study v1.62 · Offline', 'Resident Study v1.63 · Offline', 1),
    ('version: "1.62", cacheName: "study-v1.62"', 'version: "1.63", cacheName: "study-v1.63"', 1), ("tests: 104", "tests: 105", 1),
    ("Autodiagnóstico (104 pruebas)", "Autodiagnóstico (105 pruebas)", 1), ("Ejecutar pruebas (104)", "Ejecutar pruebas (105)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.62";', 'const CACHE_NAME = "study-v1.63";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("105. v1.63 TyO R2 bloque 3, ortopedia pediátrica I, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b3.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.62 abre", "ok('Study v1.63 abre", 1), ("ok('Study v1.62: cambia a MI", "ok('Study v1.63: cambia a MI", 1), ("caches.open('study-v1.62')", "caches.open('study-v1.63')", 1),
    ("ok('Study: caché study-v1.62 contiene", "ok('Study: caché study-v1.63 contiene", 1), ("ok('Study v1.62: deep-link", "ok('Study v1.63: deep-link", 1), ("autodiagnóstico 104/104'", "autodiagnóstico 105/105'", 1), ("stV10.res === '105/105'", "stV10.res === '106/106'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.62",', 'appName: "Resident Study",\n          version: "v1.63",', 1), ('"525 videoclases", "104 pruebas"]', '"525 videoclases", "105 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.62 | 104 |", "| study | Resident Study | v1.63 | 105 |", 1), ('; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 140: las 140 de TyO, R1 a R4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
