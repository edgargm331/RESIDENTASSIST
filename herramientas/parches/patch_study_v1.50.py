# -*- coding: utf-8 -*-
"""Study v1.50: TyO R4 bloque 4 (subespecialidades) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.49<', 'id="ver-pill">v1.50<', 1), ('id="about-ver">v1.49<', 'id="about-ver">v1.50<', 1), ('Resident Study v1.49 · Offline', 'Resident Study v1.50 · Offline', 1),
    ('version: "1.49", cacheName: "study-v1.49"', 'version: "1.50", cacheName: "study-v1.50"', 1), ("tests: 91", "tests: 92", 1),
    ("Autodiagnóstico (91 pruebas)", "Autodiagnóstico (92 pruebas)", 1), ("Ejecutar pruebas (91)", "Ejecutar pruebas (92)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.49";', 'const CACHE_NAME = "study-v1.50";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("92. v1.50 TyO R4 bloque 4, subespecialidades, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.49 abre", "ok('Study v1.50 abre", 1), ("ok('Study v1.49: cambia a MI", "ok('Study v1.50: cambia a MI", 1), ("caches.open('study-v1.49')", "caches.open('study-v1.50')", 1),
    ("ok('Study: caché study-v1.49 contiene", "ok('Study: caché study-v1.50 contiene", 1), ("ok('Study v1.49: deep-link", "ok('Study v1.50: deep-link", 1), ("autodiagnóstico 91/91'", "autodiagnóstico 92/92'", 1), ("stV10.res === '92/92'", "stV10.res === '93/93'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.49",', 'appName: "Resident Study",\n          version: "v1.50",', 1), ('"525 videoclases", "91 pruebas"]', '"525 videoclases", "92 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.49 | 91 |", "| study | Resident Study | v1.50 | 92 |", 1), ('; van 120: TyO R1, R2, R3 y R4 bloques 1 a 3; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 125: TyO R1, R2, R3 y R4 bloques 1 a 4; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
