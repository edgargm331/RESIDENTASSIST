# -*- coding: utf-8 -*-
"""Study v1.52: TyO R4 bloque 6 (gestión, calidad y marco legal) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.51<', 'id="ver-pill">v1.52<', 1), ('id="about-ver">v1.51<', 'id="about-ver">v1.52<', 1), ('Resident Study v1.51 · Offline', 'Resident Study v1.52 · Offline', 1),
    ('version: "1.51", cacheName: "study-v1.51"', 'version: "1.52", cacheName: "study-v1.52"', 1), ("tests: 93", "tests: 94", 1),
    ("Autodiagnóstico (93 pruebas)", "Autodiagnóstico (94 pruebas)", 1), ("Ejecutar pruebas (93)", "Ejecutar pruebas (94)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.51";', 'const CACHE_NAME = "study-v1.52";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("94. v1.52 TyO R4 bloque 6, gestión, calidad y marco legal, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b6.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.51 abre", "ok('Study v1.52 abre", 1), ("ok('Study v1.51: cambia a MI", "ok('Study v1.52: cambia a MI", 1), ("caches.open('study-v1.51')", "caches.open('study-v1.52')", 1),
    ("ok('Study: caché study-v1.51 contiene", "ok('Study: caché study-v1.52 contiene", 1), ("ok('Study v1.51: deep-link", "ok('Study v1.52: deep-link", 1), ("autodiagnóstico 93/93'", "autodiagnóstico 94/94'", 1), ("stV10.res === '94/94'", "stV10.res === '95/95'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.51",', 'appName: "Resident Study",\n          version: "v1.52",', 1), ('"525 videoclases", "93 pruebas"]', '"525 videoclases", "94 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.51 | 93 |", "| study | Resident Study | v1.52 | 94 |", 1), ('; van 130: TyO R1, R2, R3 y R4 bloques 1 a 5; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 135: TyO R1, R2, R3 y R4 bloques 1 a 6; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
