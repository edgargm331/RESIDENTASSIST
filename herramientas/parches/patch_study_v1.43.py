# -*- coding: utf-8 -*-
"""Study v1.43: TyO R3 bloque 4 (oncología ortopédica) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.42<', 'id="ver-pill">v1.43<', 1), ('id="about-ver">v1.42<', 'id="about-ver">v1.43<', 1), ('Resident Study v1.42 · Offline', 'Resident Study v1.43 · Offline', 1),
    ('version: "1.42", cacheName: "study-v1.42"', 'version: "1.43", cacheName: "study-v1.43"', 1), ("tests: 84", "tests: 85", 1),
    ("Autodiagnóstico (84 pruebas)", "Autodiagnóstico (85 pruebas)", 1), ("Ejecutar pruebas (84)", "Ejecutar pruebas (85)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.42";', 'const CACHE_NAME = "study-v1.43";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("85. v1.43 TyO R3 bloque 4, oncología ortopédica, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.42 abre", "ok('Study v1.43 abre", 1), ("ok('Study v1.42: cambia a MI", "ok('Study v1.43: cambia a MI", 1), ("caches.open('study-v1.42')", "caches.open('study-v1.43')", 1),
    ("ok('Study: caché study-v1.42 contiene", "ok('Study: caché study-v1.43 contiene", 1), ("ok('Study v1.42: deep-link", "ok('Study v1.43: deep-link", 1), ("autodiagnóstico 84/84'", "autodiagnóstico 85/85'", 1), ("stV10.res === '85/85'", "stV10.res === '86/86'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.42",', 'appName: "Resident Study",\n          version: "v1.43",', 1), ('"525 videoclases", "84 pruebas"]', '"525 videoclases", "85 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.42 | 84 |", "| study | Resident Study | v1.43 | 85 |", 1), ('; van 85: TyO R1, R2 y R3 bloques 1 a 3; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 90: TyO R1, R2 y R3 bloques 1 a 4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
