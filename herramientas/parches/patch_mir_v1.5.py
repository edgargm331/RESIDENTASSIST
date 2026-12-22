"""MIR Assist v1.5 sobre v1.4. Ejecutar desde la raíz del proyecto."""
from pathlib import Path
import json

app = Path("apps/mir")
modulos = ["cardiopulmonar", "digestivometabolico", "sistemicas", "clinicamedica",
           "quirurgicas", "especialidades", "infancia", "mujer", "saludmental",
           "epidemiologia", "saludpublica"]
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
        raise ValueError(f"{archivo}: se esperaban {veces} coincidencias de {antes[:80]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


abrir(app / "data/manifest-index.json")
base = '    {\n      "archivo": "perlas-es.json"'
entradas = [dict(archivo=m + ".json", modulo=m, tipo="casos") for m in modulos]
rep(base, "".join("    " + json.dumps(b, indent=2).replace("\n", "\n    ") + ",\n" for b in entradas) + base)

abrir(app / "sw.js")
rep("mir-v1.4", "mir-v1.5")
base = '  "./data/prev.json",'
rep(base, base + "".join('\n  "./data/' + m + '.json",' for m in modulos))

abrir(app / "index.html")
rep('v1.4</span>', 'v1.5</span>', 2)
rep('MIR Assist v1.4 · Offline · Contenido aprobado', 'MIR Assist v1.5 · Offline · Bancos en revisión clínica')
rep('version: "1.4", cacheName: "mir-v1.4"', 'version: "1.5", cacheName: "mir-v1.5"')
rep('tests: 73', 'tests: 76')
rep('Autodiagnóstico (73 pruebas)', 'Autodiagnóstico (76 pruebas)')
rep('Ejecutar pruebas (73)', 'Ejecutar pruebas (76)')
rep('Contenido <b>aprobado</b> (9 dic 2026): ', 'Contenido <b>en revisión clínica</b> · ')
rep('Una viñeta y una o varias preguntas, con la explicación de cada opción y la guía española o europea citada. Retroalimentación inmediata.',
    'Filtra por área y asignatura. Al responder verás la explicación de cada opción y la referencia del caso.')
rep("""      for (const b of ix.bancos) {
        try {
          const j = await getJSON("./data/" + b.archivo);""",
    """      // Mantener el orden de práctica y el diagnóstico por archivo aunque falle una descarga.
      const datos = await Promise.allSettled(ix.bancos.map((b) => getJSON("./data/" + b.archivo)));
      for (const [i, b] of ix.bancos.entries()) {
        try {
          if (datos[i].status === "rejected") throw datos[i].reason;
          const j = datos[i].value;""")
rep("    boot(false);", "    const inicioBancos = boot(false);")
rep("        await raCargarPruebas();", "        await Promise.all([raCargarPruebas(), inicioBancos]);")

base = '        <div class="chips" id="f-area"></div>'
rep(base, base + '\n        <label class="field" style="margin-top:12px">Asignatura<select id="f-asignatura"></select></label>')
base = '        if (f.area && f.area !== "todas" && c.area !== f.area) return false;'
rep(base, base + '\n        if (f.asignatura && c.asignatura !== f.asignatura) return false;')
base = '      $("f-etq").innerHTML = ETQ.map'
rep(base, """      const asignaturas = [...new Set(filtrarCasos(D, { area: S.fT }, R).map((c) => c.asignatura))];
      asignaturas.sort((a, b) => asigNom(a).localeCompare(asigNom(b), "es"));
      const selector = $("f-asignatura");
      selector.innerHTML = '<option value="">Todas las asignaturas</option>' +
        asignaturas.map((a) => '<option value="' + esc(a) + '">' + esc(asigNom(a)) + '</option>').join("");
      selector.value = S.fE.asignatura || "";
""" + base)
rep('    function bind() {', '''    function bind() {
      $("f-asignatura").addEventListener("change", (ev) => {
        S.fE.asignatura = ev.target.value;
        renderCasos();
      });''')
rep('S.fT = el.dataset.ft; renderCasos();', 'S.fT = el.dataset.ft; delete S.fE.asignatura; renderCasos();')
rep('S.fT = d.bucket; go("casos");', 'S.fT = d.bucket; delete S.fE.asignatura; go("casos");')
base = '      h += "</ul><h4>Referencia</h4><p>" + rich(c.guia_ref) + "</p>";'
rep(base, base + r"""
      for (const url of c.fuentes || []) {
        if (/^https:\/\/[a-z0-9.-]+\//i.test(url)) {
          h += '<p><a target="_blank" rel="noopener noreferrer" href="' + esc(url) + '">Consultar ' + esc(new URL(url).hostname) + '</a></p>';
        }
      }""")
rep("    .fb ul {", "    .fb a { color: var(--gold); overflow-wrap: anywhere; text-decoration: underline; }\n    .fb ul {")

rep("    /* POR PRECISAR: pesos tomados de forma aproximada; ajustar con el análisis de convocatorias. */",
    "    /* Distribución orientativa de práctica, sin cuotas oficiales por área. */")
rep("""      for (const c of barajar(pool, rnd)) {
        if (n >= t) break;
        const k = Math.min(c.reactivos.length, t - n);""",
    """      const orden = barajar(pool, rnd);
      for (let i = 0; i < orden.length && n < t; i++) {
        const restantes = t - n;
        let c = orden[i];
        if (c.reactivos.length > restantes) {
          // Cerrar la cuota con un caso entero cuando esté disponible.
          c = orden.slice(i + 1).find((otro) => otro.reactivos.length === restantes) || c;
        }
        const k = Math.min(c.reactivos.length, restantes);""")
base = '      let grupos = [];\n      if (modo === "errores")'
rep(base, """      // Las 200 puntuables y las 10 de reserva se sortean por separado.
      // Si falta un banco, se mantiene el reparto flexible de los simulacros parciales.
      if (modo === "completo" && n === M.n) {
        const principales = cuotas(RESERVA_DESDE, DIST), totales = cuotas(n, DIST);
        const examen = [], reserva = [];
        for (const area of Object.keys(DIST)) {
          const pool = D.casos.filter((c) => c.area === area);
          const seleccion = tomar(pool, principales[area], rnd);
          const usados = new Set(seleccion.map((g) => g[0].c));
          examen.push(...seleccion);
          reserva.push(...tomar(pool.filter((c) => !usados.has(c.id)), totales[area] - principales[area], rnd));
        }
        const items = barajar(examen, rnd).flat(), extra = barajar(reserva, rnd).flat();
        if (items.length === RESERVA_DESDE && items.length + extra.length === n) return items.concat(extra);
      }
""" + base)

abrir(app / "selftest.js")
rep('        await t("73. Sin diálogos', """        await t("73. Banco real de 240 casos, 241 preguntas y 30 asignaturas con filtros combinables", () => {
          const med = filtrarCasos(S.D, { area: "med", asignatura: "cardiologia" }, {});
          return S.D.casos.length === 240 && Object.keys(S.D.rx).length === 241 &&
            new Set(S.D.casos.map((c) => c.asignatura)).size === 30 && med.length >= 10 &&
            med.every((c) => c.area === "med" && c.asignatura === "cardiologia");
        });
        await t("74. Simulacro real con 200 puntuables y 10 de reserva, sin repetir ni dividir viñetas", () => {
          const items = armarSimulacro(S.D, "completo", 210, mulberry32(37));
          const examen = new Set(items.slice(0, 200).map((x) => x.c));
          const resp = {};
          items.forEach((x, i) => { resp[i] = (S.D.rx[x.rid].r.correcta + (i < 200 ? 0 : 1)) % 4; });
          const nota = calificar({ modo: "completo", items, resp, flags: {}, tpo: {} }, S.D);
          return items.length === 210 && new Set(items.map((x) => x.rid)).size === 210 &&
            items.slice(200).every((x) => !examen.has(x.c)) && nota.netas === 200 && nota.reserva.n === 10;
        });
        await t("75. Preventiva cubre 50 preguntas distintas y los simulacros parciales alcanzan su objetivo", () => {
          const prev = armarSimulacro(S.D, "prev", 50, mulberry32(13));
          return prev.length === 50 && new Set(prev.map((x) => x.rid)).size === 50 &&
            prev.every((x) => S.D.rx[x.rid].c.area === "prev") &&
            armarSimulacro(S.D, "medio").length === 105 && armarSimulacro(S.D, "mini").length === 50;
        });
        await t("76. Sin diálogos""")

abrir("herramientas/bancos/revision_usmle_mir.cjs")
rep('if (app === "usmle" && c.fuentes?.length)', 'if (c.fuentes?.length)')

abrir("index.html")
rep('appName: "MIR Assist",\n          version: "v1.4"', 'appName: "MIR Assist",\n          version: "v1.5"')
rep('Preparación offline para el MIR con el formato de la convocatoria 2026: 200 preguntas + 10 de reserva, 4 opciones, 4 h 30 min y puntuación +3/−1 con netas; botón «Dejar en blanco», análisis «¿te convino arriesgar?», plan de estudio sincronizado con Ritmo, perlas SM-2 y diagnóstico por área y asignatura. No pertenece al Ministerio de Sanidad · contenido clínico aprobado (0 POR PRECISAR).',
    'Preparación offline para el MIR con 240 casos, 241 preguntas en 30 asignaturas y 24 perlas. Simulacro de 200 preguntas y 10 de reserva en 4 h 30 min, puntuación +3/−1, análisis de dudas y plan sincronizado con Ritmo. Bancos en revisión clínica. Sin afiliación al Ministerio de Sanidad.')
rep('"Simulacros · SRS", "73 pruebas"', '"Simulacros · SRS", "76 pruebas"')

abrir("pruebas/e2e_ra.cjs")
rep("MIR Assist v1.2: tarjeta en Hub, autodiagnóstico 71/71, caché mir-v1.4", "MIR Assist v1.5, tarjeta en Hub, autodiagnóstico y caché mir-v1.5")
rep("MIR v1.4: autodiagnóstico 73/73 + integridad', mirSelf === '74/74'", "MIR v1.5 · autodiagnóstico 76/76 + integridad', mirSelf === '77/77'")
rep("mir-v1.4", "mir-v1.5", 2)
base = "'/apps/mir/data/med.json', "
rep(base, base + "".join("'/apps/mir/data/" + m + ".json', " for m in modulos))
base = "    await ctx.setOffline(false);\n    ok('MIR sin red: recarga desde la caché'"
rep(base, """    await mirPage.click('.nav-btn[data-tab="casos"]');
    const mirTodo = await mirPage.textContent('#casos-body [data-practicar]');
    ok('MIR sin red carga 240 casos en 30 asignaturas', /240 casos.*241 preguntas/.test(mirTodo) &&
      await mirPage.locator('#f-asignatura option').count() === 31, mirTodo);
    await mirPage.selectOption('#f-asignatura', 'genetica');
    const mirGen = await mirPage.textContent('#casos-body [data-practicar]');
    await mirPage.click('[data-caso="mir_clinicamedica_c020"]');
    await mirPage.click('#run-body [data-eop="0"]');
    const mirFicha = await mirPage.evaluate(() => document.querySelectorAll('#run-body .fb li').length === 3 &&
      !!document.querySelector('#run-body .fb a[href^="https://www.msdmanuals.com/"]'));
    ok('MIR filtra y explica los casos de genética sin conexión', /2 casos.*2 preguntas/.test(mirGen) && mirFicha, mirGen);
""" + base)

abrir("CLAUDE.md")
rep("| mir | MIR Assist | v1.4 | 73 |", "| mir | MIR Assist | v1.5 | 76 |")
rep("30 casos / 31 preguntas + 24 perlas en español de España **aprobados** fila 118",
    "240 casos / 241 preguntas en 30 asignaturas + 24 perlas en español de España en revisión clínica (fila 123)")
abrir("README.md")
rep("MIR Assist v1.2    (71 pruebas, convocatoria 2026 [210 q / 270 min / +3/−1], Plan + Ritmo y perlas SM-2; contenido aprobado fila 118, 0 POR PRECISAR)",
    "MIR Assist v1.5 (76 pruebas, 240 casos, 241 preguntas en 30 asignaturas y 24 perlas en revisión clínica. Simulacro de 200 + 10 de reserva en 270 min, Plan y Ritmo)")
abrir("docs/Resident-Assist-plan.md")
rep("v1.3 (72 pruebas + integridad = 72, caché `mir-v1.2`; contenido clínico **aprobado** fila 118, `0 POR PRECISAR`; deriva de ENARM v1.4; escritorio con barra lateral y pantalla enfocada centrada): convocatoria 2026",
    "v1.5 (76 pruebas más integridad, caché `mir-v1.5`). [Bancos en revisión clínica](revision-mir/LEEME.md) según la fila 123. Convocatoria 2026")
rep("30 casos / 31 preguntas / 24 perlas en español de España.", "240 casos, 241 preguntas en 30 asignaturas y 24 perlas en español de España.")
for ruta, contenido in cambios.items():
    ruta.write_bytes(contenido.encode("utf-8"))
