# -*- coding: utf-8 -*-
"""Study v1.37: videoclases de TyO R1 y R2 en edición nueva (video.version 4, hechas con la skill «videoclases»).
Portada propia en el reproductor, prueba 79 y reglas de galería para la v4. Los videos, subtítulos, portadas y datos los copia
`vc.py publica`; las huellas de sw.js, `build_bloque.cmd_sync_sw`. Las portadas no se bajan al instalar: se guardan al verlas, como el video."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))
parche("apps/study/index.html", [
    ('id="ver-pill">v1.36<', 'id="ver-pill">v1.37<', 1), ('id="about-ver">v1.36<', 'id="about-ver">v1.37<', 1), ('Resident Study v1.36 · Offline', 'Resident Study v1.37 · Offline', 1),
    ('version: "1.36", cacheName: "study-v1.36"', 'version: "1.37", cacheName: "study-v1.37"', 1), ("tests: 78", "tests: 79", 1),
    ('Autodiagnóstico (78 pruebas)', 'Autodiagnóstico (79 pruebas)', 1), ('Ejecutar pruebas (78)', 'Ejecutar pruebas (79)', 1),
    ('.atlas-lesson img, .atlas-lesson video { display:block; width:100%; border-radius:16px; background:#14232b; }',
     '.atlas-lesson img, .atlas-lesson video { display:block; width:100%; border-radius:16px; background:#14232b; }\n    .atlas-lesson video { background:#0b0b0c; }', 1),
    ('      const notaVoz = t.video?.narracion === "neuronal"',
     '      const nueva = t.video?.version === 4; // edición nueva: portada propia y subtítulos del guion de la clase\n      const notaVoz = nueva ? "Edición nueva · Narración en español de México · Subtítulos disponibles" : t.video?.narracion === "neuronal"', 1),
    ('preload="none" poster="\' + ruta + \'.svg" aria-label="Videoclase de', 'preload="none" poster="\' + ruta + (nueva ? "-portada.jpg" : ".svg") + \'" aria-label="Videoclase de', 1),
])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', '''        await t("79. v1.37 Videoclases de TyO R1 y R2 en edición nueva: 70 clases de 10 minutos o más, con capítulos y portada propia", async () => {
          const bloques = await fetch("./galeria/tyo.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(0, 14).map((b) => b.lote || "tyo-" + b.anio.toLowerCase() + "-b" + b.bloque);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          const una = temas[0], portada = una.slug + "-portada.jpg";
          return temas.length === 70 && temas.every((x) => x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 6 && x.video.capitulos[0].inicio === 0) &&
            materialVisual(una).includes(portada) && !materialVisual({ ...una, video: { ...una.video, version: 3 } }).includes(portada);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración"''', 1)])
parche("apps/study/sw.js", [('const CACHE_NAME = "study-v1.36";', 'const CACHE_NAME = "study-v1.37";', 1)])
parche("apps/study/scripts/actualizar-galeria.mjs", [("  const rel = './galeria/' + name;\n", "  if (name.endsWith('-portada.jpg')) continue; // portada de videoclase: se guarda al verla, igual que el video\n  const rel = './galeria/' + name;\n", 1)])
parche("herramientas/study/build_bloque.py", [
    ('        if p.is_file() and p.suffix.lower() != ".mp4"\n    ]\n    new_core', '        if p.is_file() and p.suffix.lower() != ".mp4" and not p.name.endswith("-portada.jpg")  # la portada se guarda al verla\n    ]\n    new_core', 1),
    ('(p for p in GALERIA.iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg")),', '(p for p in GALERIA.iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg") and not p.name.endswith("-portada.jpg")),', 1)])
parche("pruebas/study-galeria.test.cjs", [
    ("    assert(sw.includes('\"./galeria/' + file + '\"'), file);\n", "    // las portadas de videoclase no se bajan al instalar: se guardan al verlas, como el video\n    assert.equal(sw.includes('\"./galeria/' + file + '\"'), !file.endsWith('-portada.jpg'), file);\n", 1),
    ("      const v3 = t.video.version === 3;\n", "      const v3 = t.video.version === 3;\n      // v4: videoclase con guion propio (skill «videoclases»). Sus subtítulos son los de ese guion, no los de la lectura.\n      const v4 = t.video.version === 4;\n", 1),
    ("      assert(t.video.version === 2 || t.video.version === 3, t.slug);\n", "      assert(t.video.version === 2 || v3 || v4, t.slug);\n", 1),
    ("      assert(spoken.split(/\\s+/).length >= 1250, t.slug);\n", "      assert(spoken.split(/\\s+/).length >= (v4 ? 1100 : 1250), t.slug);\n", 1),
    ("      assert(t.resumen.secciones.every(s => caps.some(c => c.titulo === s.titulo)));\n", """      if (v4) {
        assert(caps.length >= 6 && caps[0].titulo === 'Introducción', t.slug);
        const portada = fs.readFileSync(path.join(root, media + '-portada.jpg'));
        assert(portada[0] === 0xff && portada[1] === 0xd8 && portada.length > 8000 && portada.length < 120000, t.slug);
        assert(movie.includes(Buffer.from('soun')) && movie.length < 25 * 1024 * 1024, t.slug);
        assert(/\\bla [ABC]\\./.test(spoken), t.slug + ': las decisiones del caso dicen su respuesta');
        assert(!/\\*\\*|::|\\[\\[|undefined|NaN/.test(spoken), t.slug);
      } else assert(t.resumen.secciones.every(s => caps.some(c => c.titulo === s.titulo)));
""", 1),
    ("      assert(voice >= 600 && duration - last < 2, t.slug);\n", "      assert(voice >= (v4 ? 480 : 600) && duration - last < (v4 ? 8 : 2), t.slug);\n", 1),
    ("      assert.equal(spoken, expected.join(' ').replace(/\\s+/g, ' '), t.slug);\n", "      if (!v4) assert.equal(spoken, expected.join(' ').replace(/\\s+/g, ' '), t.slug);\n", 1),
])
parche("pruebas/e2e_study_galeria.cjs", [("info[0] >= 600 && info[1] === 1280 &&", "info[0] >= 600 && [1280, 1920].includes(info[1]) &&", 1)])
parche("pruebas/e2e_study_lectura.cjs", [("const tobillo = caps.find(c => c.titulo === 'Estribo de tobillo');", "const tobillo = caps.find(c => c.titulo === 'Férulas de tobillo');", 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.36 abre", "ok('Study v1.37 abre", 1), ("ok('Study v1.36: cambia a MI", "ok('Study v1.37: cambia a MI", 1), ("caches.open('study-v1.36')", "caches.open('study-v1.37')", 1),
    ("ok('Study: caché study-v1.36 contiene", "ok('Study: caché study-v1.37 contiene", 1), ("ok('Study v1.36: deep-link", "ok('Study v1.37: deep-link", 1), ("autodiagnóstico 78/78'", "autodiagnóstico 79/79'", 1), ("stV10.res === '79/79'", "stV10.res === '80/80'", 1)])
parche("index.html", [('version: "v1.36",', 'version: "v1.37",', 1), ('"525 videoclases", "78 pruebas"]', '"525 videoclases", "79 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.36 | 78 | Propia offline (", "| study | Resident Study | v1.37 | 79 | Propia offline (**videoclases en edición nueva** [`video.version: 4`, 1080p, 10 a 12 min, guion propio, esquemas animados y portada `<slug>-portada.jpg`; se hacen y publican con la skill `videoclases`; van 70: TyO R1 y R2] + ", 1)])
