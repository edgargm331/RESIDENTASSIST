# -*- coding: utf-8 -*-
"""Study v1.44: TyO R3 bloque 5 (mano, nervio y microcirugía) en edición nueva: 5 clases. Escrito por `vc.py version` (skill «videoclases»): videos, subtítulos,
portadas y datos los copia `vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`; la lista del médico, `vc.py lista tyo --simple`."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.43<', 'id="ver-pill">v1.44<', 1), ('id="about-ver">v1.43<', 'id="about-ver">v1.44<', 1), ('Resident Study v1.43 · Offline', 'Resident Study v1.44 · Offline', 1),
    ('version: "1.43", cacheName: "study-v1.43"', 'version: "1.44", cacheName: "study-v1.44"', 1), ("tests: 85", "tests: 86", 1),
    ("Autodiagnóstico (85 pruebas)", "Autodiagnóstico (86 pruebas)", 1), ("Ejecutar pruebas (85)", "Ejecutar pruebas (86)", 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.43";', 'const CACHE_NAME = "study-v1.44";', 1)])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', """        await t("86. v1.44 TyO R3 bloque 5, mano, nervio y microcirugía, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b5.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración\"""", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.43 abre", "ok('Study v1.44 abre", 1), ("ok('Study v1.43: cambia a MI", "ok('Study v1.44: cambia a MI", 1), ("caches.open('study-v1.43')", "caches.open('study-v1.44')", 1),
    ("ok('Study: caché study-v1.43 contiene", "ok('Study: caché study-v1.44 contiene", 1), ("ok('Study v1.43: deep-link", "ok('Study v1.44: deep-link", 1), ("autodiagnóstico 85/85'", "autodiagnóstico 86/86'", 1), ("stV10.res === '86/86'", "stV10.res === '87/87'", 1)])
parche("index.html", [('appName: "Resident Study",\n          version: "v1.43",', 'appName: "Resident Study",\n          version: "v1.44",', 1), ('"525 videoclases", "85 pruebas"]', '"525 videoclases", "86 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.43 | 85 |", "| study | Resident Study | v1.44 | 86 |", 1), ('; van 90: TyO R1, R2 y R3 bloques 1 a 4; la lista está en `docs/VIDEOCLASES-TYO.md`]', '; van 95: TyO R1, R2 y R3 bloques 1 a 5; la lista está en `docs/VIDEOCLASES-TYO.md`]', 1)])
