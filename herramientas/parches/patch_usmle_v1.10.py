"""Integra los siete bancos de Step 2 CK sobre USMLE Assist v1.9 desde la raíz."""
from pathlib import Path

app = Path("apps/usmle")
modulos = ["ckacute", "ckmedicine", "ckclinic", "ckpediatrics",
           "ckobstetrics", "ckpsychiatry", "cksurgery"]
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
base = '    { "archivo": "surg.json", "modulo": "surg", "tipo": "casos" },'
rep(base, base + "".join(
    '\n    { "archivo": "' + m + '.json", "modulo": "' + m + '", "tipo": "casos" },'
    for m in modulos
))

abrir(app / "sw.js")
rep("usmle-v1.9", "usmle-v1.10")
base = '  "./data/surg.json",'
rep(base, base + "".join('\n  "./data/' + m + '.json",' for m in modulos))

abrir(app / "index.html")
rep('v1.9</span>', 'v1.10</span>', 2)
rep('USMLE Assist v1.9 ·', 'USMLE Assist v1.10 ·')
rep('version: "1.9", cacheName: "usmle-v1.9"', 'version: "1.10", cacheName: "usmle-v1.10"')
rep('tests: 79', 'tests: 81')
rep('Autodiagnóstico (79 pruebas)', 'Autodiagnóstico (81 pruebas)')
rep('Ejecutar pruebas (79)', 'Ejecutar pruebas (81)')
rep('~316 preguntas', '316 preguntas', 2)
rep('Viñetas clínicas en inglés (Step 2 CK), con explicación de cada opción y guía de EE. UU. citada.',
    'Step 2 CK · 175 casos y 316 preguntas en revisión clínica. Filtra por disciplina y consulta las explicaciones al responder.')
rep('Reparto por disciplina según el Step 2 CK:', 'Reparto de este simulacro ·')
rep("""      for (const c of barajar(pool, rnd)) {
        if (n >= t) break;
        const k = Math.min(c.reactivos.length, t - n);""",
    """      const orden = barajar(pool, rnd);
      for (let i = 0; i < orden.length && n < t; i++) {
        let c = orden[i];
        // Si falta una pregunta, preferir un caso individual antes que truncar una viñeta.
        if (t - n === 1 && c.reactivos.length > 1) {
          const individual = orden.slice(i + 1).find((x) => x.reactivos.length === 1);
          if (individual) c = individual;
          else if (c.reactivos.length === 2) {
            const previo = out.findIndex((g) => g.length === 1);
            if (previo >= 0) { out[previo] = itemsDeCasos([c]); break; }
          }
        }
        const k = Math.min(c.reactivos.length, t - n);""")
armar = '    function armarSimulacro(D, modo, n, rnd) {'
rep(armar, """    // Reserva un caso individual por bloque impar. Los demás se emparejan
    // para que ninguna viñeta cruce un corte al barajar las 316 preguntas.
    function ordenarStep2(grupos, bloques, rnd) {
      const simples = [], pares = [];
      for (const grupo of barajar(grupos, rnd)) {
        if (grupo.length === 1) simples.push(grupo);
        else pares.push(grupo);
      }
      const tamanos = tamanosBloques(simples.length + 2 * pares.length, bloques, USMLE_CFG.porBloque);
      const impares = tamanos.filter((t) => t % 2).length;
      if (simples.length < impares) return barajar(grupos, rnd).flat();
      while (simples.length > impares) pares.push(simples.pop().concat(simples.pop()));
      const unidades = barajar(pares, rnd);
      return tamanos.flatMap((t) => {
        const bloque = unidades.splice(-Math.floor(t / 2), Math.floor(t / 2));
        if (t % 2) bloque.push(simples.pop());
        return barajar(bloque, rnd).flat();
      });
    }
""" + armar)
rep('      return barajar(grupos, rnd).reduce((a, g) => a.concat(g), []).slice(0, n);',
    """      if (M.step === "2ck" && grupos.every((g) => g.length <= 2)) {
        return ordenarStep2(grupos, M.bloques, rnd);
      }
      return barajar(grupos, rnd).flat().slice(0, n);""")
rep("""    function limitesBloques(items, maxBloques, porBloque) {
      const n = items.length, nb = Math.max(1, Math.min(maxBloques, Math.ceil(n / porBloque)));
      const ideal = []; let acc = 0;
      for (let k = 0; k < nb; k++) { acc += Math.floor(n / nb) + (k < n % nb ? 1 : 0); ideal.push(acc); }
      const lim = [0];
      for (let k = 0; k < nb - 1; k++) {
        let b = Math.max(ideal[k], lim[lim.length - 1] + 1);""",
    """    function tamanosBloques(n, maxBloques, porBloque) {
      const nb = Math.max(1, Math.min(maxBloques, Math.ceil(n / porBloque)));
      return Array.from({ length: nb }, (_, k) => Math.floor(n / nb) + (k < n % nb ? 1 : 0));
    }
    function limitesBloques(items, maxBloques, porBloque) {
      const n = items.length, tamanos = tamanosBloques(n, maxBloques, porBloque);
      const lim = [0]; let ideal = 0;
      for (let k = 0; k < tamanos.length - 1; k++) {
        ideal += tamanos[k];
        let b = Math.max(ideal, lim[lim.length - 1] + 1);""")

rep("""      for (const b of ix.bancos) {
        try {
          const j = await getJSON("./data/" + b.archivo);""",
    """      // Descargar en paralelo y procesar en orden de índice, incluso si falla un archivo.
      const datos = await Promise.allSettled(ix.bancos.map((b) => getJSON("./data/" + b.archivo)));
      for (const [i, b] of ix.bancos.entries()) {
        try {
          if (datos[i].status === "rejected") throw datos[i].reason;
          const j = datos[i].value;""")
rep("    boot(false);", "    const inicioBancos = boot(false);")
rep("        await raCargarPruebas();", "        await Promise.all([raCargarPruebas(), inicioBancos]);")

abrir(app / "selftest.js")
rep('conserva los 40 reactivos de Step 2 CK aparte', 'mantiene los 316 reactivos de Step 2 CK aparte')
rep('c.reactivos.length, 0) === 40 &&', 'c.reactivos.length, 0) === 316 &&')
rep('        await t("79. Sin diálogos', """        await t("79. Step 2 CK incluye 175 casos y 316 preguntas en 16 bloques de 19 o 20", () => {
          const items = armarSimulacro(S.D, "completo", 316, mulberry32(33));
          const lim = limitesBloques(items, 16, 20);
          return items.length === 316 && new Set(items.map((x) => x.rid)).size === 316 &&
            new Set(items.map((x) => x.c)).size === 175 && lim.length === 17 &&
            lim.slice(1).every((b, i) => [19, 20].includes(b - lim[i])) &&
            items.every((x) => S.D.rx[x.rid].c.step === "2ck");
        });
        await t("80. Step 2 CK completa el medio día, el bloque y los especiales sin repetir ni cortar casos", () => {
          return ["medio", "bloque", "etica", "urg"].every((modo) => {
            const items = armarSimulacro(S.D, modo, MODOS[modo].n, mulberry32(7));
            return items.length === MODOS[modo].n && new Set(items.map((x) => x.rid)).size === items.length &&
              items.every((x, i) => S.D.caso[x.c].reactivos.length === 1 ||
                (items[i - 1] && items[i - 1].c === x.c) || (items[i + 1] && items[i + 1].c === x.c));
          });
        });
        await t("81. Sin diálogos""")

abrir("index.html")
rep('appName: "USMLE Assist",\n          version: "v1.9"', 'appName: "USMLE Assist",\n          version: "v1.10"')
rep('Step 2 CK (16 bloques de 30 min): plan de estudio', 'Step 2 CK (175 casos, 316 preguntas en 16 bloques de 30 min). Plan de estudio')
rep('"Bloques 30 min · SRS", "79 pruebas"', '"Bloques 30 min · SRS", "81 pruebas"')

abrir("pruebas/usmle-step1.test.cjs")
rep("sin duplicar viñetas ni alterar la cantidad de preguntas de Step 2 CK", "sin duplicar viñetas y conserva los bancos originales de Step 2 CK")
rep('const ck = casos.filter(c => c.step === "2ck");',
    'const ck = bancos.filter(b => ["med", "peds", "obgyn", "psych", "surg"].includes(b.modulo)).flatMap(b => b.casos);\n  assert.ok(ck.every(c => c.step === "2ck"));')

abrir("pruebas/e2e_ra.cjs")
rep('USMLE Assist v1.0: tarjeta en Hub, autodiagnóstico 54/54, caché usmle-v1.0 (index, esquema, núcleo y 7 JSON)', 'USMLE Assist v1.10, tarjeta en Hub, autodiagnóstico y caché de ambos pasos')
rep("USMLE v1.9: autodiagnóstico 79/79 + integridad', usSelf === '80/80'", "USMLE v1.10 · autodiagnóstico 81/81 + integridad', usSelf === '82/82'")
rep("usmle-v1.9", "usmle-v1.10", 2)
base = "'/apps/usmle/data/med.json', "
rep(base, base + "".join("'/apps/usmle/data/" + m + ".json', " for m in modulos))
base = """    await usPage.click('#tab-casos [data-set-step="2ck"]');"""
rep(base, base + """
    const ckPractica = await usPage.textContent('#casos-body [data-practicar]');
    ok('Step 2 CK carga los 175 casos y 316 preguntas', /175 casos.*316 preguntas/.test(ckPractica), ckPractica);""")
base = """    await usPage.click('#tab-casos [data-set-step="1"]');"""
rep(base, """    await usPage.click('#tab-casos [data-set-step="2ck"]');
    await usPage.click('#f-troncal [data-ft="peds"]');
    const ckPediatria = await usPage.textContent('#casos-body [data-practicar]');
    ok('Step 2 CK filtra pediatría sin conexión', /33 casos.*60 preguntas/.test(ckPediatria) &&
      await usPage.locator('#casos-body [data-caso^="usmle_ckpediatrics_"]').count() === 26, ckPediatria);
""" + base)

abrir("CLAUDE.md")
rep('| usmle | USMLE Assist | v1.9 | 79 |', '| usmle | USMLE Assist | v1.10 | 81 |')
rep('Step 2 CK conserva 37 casos y 40 preguntas. Los 333 casos, 600 preguntas',
    'Step 2 CK tiene 175 casos y 316 preguntas para 16 bloques de 19 o 20. Los 471 casos, 876 preguntas')
abrir("README.md")
rep('USMLE Assist v1.9 (79 pruebas', 'USMLE Assist v1.10 (81 pruebas')
rep('Step 2 CK con 37 casos y 40 preguntas', 'Step 2 CK con 175 casos y 316 preguntas en 16 bloques')
abrir("docs/Resident-Assist-plan.md")
rep('v1.9 (79 pruebas más integridad, caché `usmle-v1.9`)', 'v1.10 (81 pruebas más integridad, caché `usmle-v1.10`)')
rep('Step 2 CK conserva 37 casos y 40 preguntas.',
    'Step 2 CK reúne 175 casos y 316 preguntas en 16 bloques de 19 o 20, sin repetir preguntas ni separar casos.')
for ruta, contenido in cambios.items():
    ruta.write_bytes(contenido.encode("utf-8"))
