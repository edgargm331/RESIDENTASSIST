# -*- coding: utf-8 -*-
"""Study v1.46: TyO R3 bloque 7 (rehabilitación, ERAS, investigación, seguridad y bioética) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.45<', 'id="ver-pill">v1.46<', 1), ('id="about-ver">v1.45<', 'id="about-ver">v1.46<', 1), ('Resident Study v1.45 · Offline', 'Resident Study v1.46 · Offline', 1),
    ('version: "1.45", cacheName: "study-v1.45"', 'version: "1.46", cacheName: "study-v1.46"', 1), ("tests: 87", "tests: 88", 1),
    ("Autodiagnóstico (87 pruebas)", "Autodiagnóstico (88 pruebas)", 1), ("Ejecutar pruebas (87)", "Ejecutar pruebas (88)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.45";', 'const CACHE_NAME = "study-v1.46";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("88. v1.46 TyO R3 bloque 7, rehabilitación, ERAS, investigación, seguridad y bioética, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b7.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.45 abre", "ok('Study v1.46 abre", 1), ("ok('Study v1.45: cambia a MI", "ok('Study v1.46: cambia a MI", 1), ("caches.open('study-v1.45')", "caches.open('study-v1.46')", 1),
    ("ok('Study: caché study-v1.45 contiene", "ok('Study: caché study-v1.46 contiene", 1), ("ok('Study v1.45: deep-link", "ok('Study v1.46: deep-link", 1), ("autodiagnóstico 87/87'", "autodiagnóstico 88/88'", 1), ("stV10.res === '88/88'", "stV10.res === '89/89'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.45",', 'appName: "Resident Study",\n          version: "v1.46",', 1), ('"525 videoclases", "87 pruebas"]', '"525 videoclases", "88 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.45 | 87 |", "| study | Resident Study | v1.46 | 88 |", 1), ('; van 100: TyO R1, R2 y R3 bloques 1 a 6; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 105: TyO R1, R2 y R3; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
