"""Actualiza MIR Assist v1.5 a v1.6. Los 12 bancos nuevos se distribuyen como JSON."""
from pathlib import Path
import json

app = Path("apps/mir")
modulos = ["ritmos", "analitica", "consultas", "exploracion", "guardiamedica", "bases",
           "cirugia", "sentidos", "crecimiento", "reproductiva", "conducta", "metodos"]
cambios = {}


def abrir(ruta):
    global archivo, texto, salto
    archivo = Path(ruta)
    texto = archivo.read_bytes().decode("utf-8")
    salto = "\r\n" if texto.count("\r\n") > texto.count("\n") / 2 else "\n"


def rep(antes, despues, veces=1):
    global texto
    antes, despues = (s.replace("\n", salto) for s in (antes, despues))
    if texto.count(antes) != veces:
        raise ValueError(f"{archivo}: se esperaban {veces} coincidencias de {antes[:90]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


abrir(app / "data/manifest-index.json")
originales = json.loads(texto)["bancos"]
base = '    {\n      "archivo": "perlas-es.json"'
entradas = [dict(archivo=m + ".json", modulo=m, tipo="casos") for m in modulos]
rep(base, "".join("    " + json.dumps(b, indent=2).replace("\n", "\n    ") + ",\n" for b in entradas) + base)
for banco in originales:
    abrir(app / "data" / banco["archivo"])
    rep('"estado": "borrador"', '"estado": "aprobado"')
    rep('"aprobado": null', '"aprobado": "2026-12-22"')

abrir(app / "sw.js")
rep("mir-v1.5", "mir-v1.6")
base = '  "./data/perlas-es.json"'
rep(base, "".join('  "./data/' + m + '.json",\n' for m in modulos) + base)

abrir(app / "index.html")
rep("v1.5", "v1.6", 4)
rep('version: "1.5"', 'version: "1.6"')
rep("76 pruebas", "78 pruebas")
rep("Ejecutar pruebas (76)", "Ejecutar pruebas (78)")
rep("tests: 76", "tests: 78")
rep("Offline · Bancos en revisión clínica", "Offline · Material de estudio")
rep("Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.",
    "La aprobación clínica de esta edición se registró por conjunto el 22 de diciembre de 2026.")
base = "      const D = indexar(bancos, perlas); D.errores = errores;"
rep(base, base + """
      D.aprobado = !errores.length && !!perlas && bancos.length > 0 &&
        bancos.concat(perlas).every((b) => b.estado === "aprobado" && !!b.aprobado);""")
rep("Contenido <b>en revisión clínica</b>", """Contenido <b>' + (D.aprobado ? "con aprobación clínica por conjunto" : "sin aprobación completa verificada") + '</b>""")
rep("function armarSimulacro(D, modo, n, rnd) {", "function armarSimulacro(D, modo, n, rnd, modelo) {")
base = "      // Las 200 puntuables y las 10 de reserva se sortean por separado."
rep(base, """      // A y B usan el mismo motor que el examen aleatorio. Un caso se reserva entero
      // para una sola forma, incluidas las diez preguntas finales de cada una.
      if (modo === "completo" && (modelo === "A" || modelo === "B")) {
        if (n !== M.n || D.errores.length) return [];
        const a = armarSimulacro(D, modo, n, mulberry32(1601));
        const usados = new Set(a.map((x) => x.c));
        const resto = D.casos.filter((c) => !usados.has(c.id));
        const b = armarSimulacro({ casos: resto }, modo, n, mulberry32(1602));
        if (a.length !== n || b.length !== n) return [];
        return modelo === "A" ? a : b;
      }
""" + base)
base = "      openSheet(M.titulo, (disp < M.n ?"
rep(base, """      const modelos = modo === "completo" && armarSimulacro(D, modo, disp, null, "A").length
        ? '<label class="field" style="margin-top:12px">Modelo<select id="sim-modelo"><option value="">Aleatorio</option><option value="A">Modelo A</option><option value="B">Modelo B</option></select></label>' +
          '<p class="cfg-help">A y B son fijos y no comparten casos, ni siquiera en la reserva. El aleatorio mezcla todo el banco.</p>' : "";
""" + base)
base = """        '<label class="field" style="margin-top:12px">Tiempo total (minutos)"""
rep(base, """        modelos + '<label class="field" style="margin-top:12px">Tiempo total (minutos)""")
rep("const items = armarSimulacro(D, modo, disp);", """const modelo = $("sim-modelo")?.value || "";
          const items = armarSimulacro(D, modo, disp, null, modelo);""")
rep("S.sim = nuevoSim(modo, items, minutos); guardarSim(); abrirSim();", """S.sim = nuevoSim(modo, items, minutos);
          if (modelo) S.sim.titulo += " · Modelo " + modelo;
          guardarSim(); abrirSim();""")
rep('card("completo", "210 preguntas', 'card("completo", "Modelos A, B o aleatorio · 210 preguntas')

abrir(app / "selftest.js")
rep("240 casos, 241 preguntas", "420 casos, 421 preguntas")
rep("length === 240 && Object.keys(S.D.rx).length === 241", "length === 420 && Object.keys(S.D.rx).length === 421")
rep('        await t("76. Sin diálogos', """        await t("76. Los modelos A y B incluyen reservas y no comparten casos", () => {
          const a = armarSimulacro(S.D, "completo", 210, null, "A");
          const b = armarSimulacro(S.D, "completo", 210, null, "B");
          const usados = new Set(a.map((x) => x.c));
          return a.length === 210 && b.length === 210 && b.every((x) => !usados.has(x.c)) &&
            new Set(a.concat(b).map((x) => x.rid)).size === 420;
        });
        await t("77. Edición clínica completa con 29 bancos de casos y 24 perlas", () =>
          S.D.aprobado && S.D.bancos.length === 29 && S.D.perlas.length === 24);
        await t("78. Sin diálogos""")

abrir("pruebas/mir-bancos.test.cjs")
rep("y los once nuevos", "y los veintitrés adicionales")
rep("nuevos.length, 11", "nuevos.length, 23")
rep("casos.length, 240", "casos.length, 420")
rep("c.reactivos).length, 241", "c.reactivos).length, 421")
rep("enunciados.size, 210", "enunciados.size, 390")
base = 'test("El examen de 270 minutos'
rep(base, """test("Los modelos A y B se reproducen sin cruces, con casos completos y reservas independientes", () => {
  const vistos = new Set(), preguntas = new Set();
  const modelo = (d, nombre, seed) => motor.armarSimulacro(d, "completo", 210, motor.mulberry32(seed), nombre);
  for (const nombre of ["A", "B"]) {
    const items = modelo(D, nombre, 1);
    assert.equal(items.length, 210);
    assert.deepEqual(items, modelo(D, nombre, 10));
    assert.equal(modelo(motor.indexar(originales), nombre, 5).length, 0);
    assert.equal(modelo({ ...D, errores: ["archivo ausente"] }, nombre, 2).length, 0);
    for (const bloque of [items.slice(0, 200), items.slice(200)]) {
      const areas = {};
      for (let i = 0; i < bloque.length;) {
        const caso = D.caso[bloque[i].c];
        assert.ok(!vistos.has(caso.id), caso.id);
        vistos.add(caso.id);
        for (const r of caso.reactivos) {
          assert.equal(bloque[i++].rid, r.id);
          preguntas.add(r.id);
          areas[caso.area] = (areas[caso.area] || 0) + 1;
        }
      }
      assert.deepEqual(areas, bloque.length === 200
        ? { med: 90, cx: 30, pedi: 20, gyo: 20, psiq: 10, prev: 30 }
        : { med: 5, cx: 2, pedi: 1, gyo: 1, prev: 1 });
    }
  }
  assert.equal(preguntas.size, 420);
});

""" + base)

abrir("pruebas/piloto-herramientas.test.cjs")
rep("  // Fila 124 (14 dic 2026):", """  assert.match(decisiones, /^\\| 126 \\|.*MIR Assist v1\\.6/m, "falta la aprobación por conjunto de MIR v1.6");
  // Fila 124 (14 dic 2026):""")
rep("USMLE y MIR siguen en borrador (pausa fila 123).", "MIR v1.6 se aprueba en la fila 126. USMLE conserva su estado.")
base = '      } else {\n        assert.strictEqual(j.estado, "borrador", '
rep(base, """      } else if (bankApp === "mir") {
        assert.strictEqual(j.estado, "aprobado", b.archivo);
        assert.strictEqual(j.aprobado, "2026-12-22", b.archivo);
        assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, b.archivo);
""" + base)

abrir("pruebas/e2e_ra.cjs")
rep("MIR Assist v1.5, tarjeta", "MIR Assist v1.6, tarjeta")
rep("MIR v1.2 abre", "MIR v1.6 abre")
rep("MIR v1.5 · autodiagnóstico 76/76 + integridad', mirSelf === '77/77'", "MIR v1.6 · autodiagnóstico 78/78 + integridad', mirSelf === '79/79'")
rep("mir-v1.5", "mir-v1.6", 3)
base = "'/apps/mir/data/med.json', "
rep(base, base + "".join("'/apps/mir/data/" + m + ".json', " for m in modulos))
rep("carga 240 casos en 30 asignaturas', /240 casos.*241 preguntas/", "carga 420 casos en 30 asignaturas', /420 casos.*421 preguntas/")
rep("/2 casos.*2 preguntas/.test(mirGen)", "/7 casos.*7 preguntas/.test(mirGen)")

abrir("index.html")
rep('appName: "MIR Assist",\n          version: "v1.5"', 'appName: "MIR Assist",\n          version: "v1.6"')
rep("Preparación offline para el MIR con 240 casos, 241 preguntas en 30 asignaturas y 24 perlas. Simulacro de 200 preguntas y 10 de reserva en 4 h 30 min, puntuación +3/−1, análisis de dudas y plan sincronizado con Ritmo. Bancos en revisión clínica.",
    "Preparación offline para el MIR con 420 casos, 421 preguntas en 30 asignaturas y 24 perlas. Dos simulacros sin casos en común y uno aleatorio. Cada examen completo tiene 200 preguntas y 10 de reserva en 4 h 30 min, con puntuación +3/−1. Aprobación clínica por conjunto.")
rep('"Simulacros · SRS", "76 pruebas"', '"Simulacros · SRS", "78 pruebas"')

abrir("docs/DECISIONES-MEDICO.md")
base = "## Pendientes de decisión (no aplicar hasta que haya fila arriba)"
rep("\n\n" + base, """
| 126 | 22 dic 2026 | MIR Assist v1.6 | Ampliación del banco y aprobación clínica del material de MIR | «vamos a ampliarlo mas, tienes todo aprobado y esta aprobado clinicamente todo el material que generes». Aprobación por conjunto para los 30 archivos de esta edición, incluidos los 180 casos nuevos. Total de 420 casos, 421 preguntas y 24 perlas. Sustituye la pausa de la fila 123 solo para esta edición de MIR. No se documenta una revisión individual de cada pregunta. | MIR Assist v1.6 | Instrucción del titular en el chat y [relación de bancos](revision-mir/LEEME.md) |

""" + base)
abrir("CLAUDE.md")
rep("| mir | MIR Assist | v1.5 | 76 |", "| mir | MIR Assist | v1.6 | 78 |")
rep("240 casos / 241 preguntas en 30 asignaturas + 24 perlas en español de España en revisión clínica (fila 123)",
    "420 casos / 421 preguntas en 30 asignaturas + 24 perlas en español de España con aprobación clínica por conjunto (fila 126), modelos A y B sin casos compartidos")
abrir("README.md")
rep("MIR Assist v1.5 (76 pruebas, 240 casos, 241 preguntas en 30 asignaturas y 24 perlas en revisión clínica. Simulacro de 200 + 10 de reserva en 270 min, Plan y Ritmo)",
    "MIR Assist v1.6 (78 pruebas, 420 casos, 421 preguntas en 30 asignaturas y 24 perlas. Aprobación clínica por conjunto, fila 126. Modelos A y B de 200 + 10 de reserva en 270 min, Plan y Ritmo)")
abrir("docs/Resident-Assist-plan.md")
rep("v1.5 (76 pruebas más integridad, caché `mir-v1.5`). [Bancos en revisión clínica](revision-mir/LEEME.md) según la fila 123.",
    "v1.6 (78 pruebas más integridad, caché `mir-v1.6`). [Bancos con aprobación clínica por conjunto](revision-mir/LEEME.md) según la fila 126. Modelos A y B sin casos compartidos.")
rep("240 casos, 241 preguntas en 30 asignaturas y 24 perlas en español de España.",
    "420 casos, 421 preguntas en 30 asignaturas y 24 perlas en español de España.")
for ruta, contenido in cambios.items():
    ruta.write_bytes(contenido.encode("utf-8"))
