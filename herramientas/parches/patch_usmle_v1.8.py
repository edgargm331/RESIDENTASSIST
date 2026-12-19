"""Integra seis bancos de Step 1 en USMLE Assist v1.7. Ejecutar desde la raíz."""
from pathlib import Path

app = Path("apps/usmle")
modulos = ["stepcardio", "stepvisceral", "stepdefense", "stepneuro", "stephormones", "stepfoundations"]
cambios = {}


def abrir(ruta):
    global archivo, texto
    archivo = Path(ruta)
    texto = archivo.read_text(encoding="utf-8")


def rep(antes, despues, veces=1):
    global texto
    if texto.count(antes) != veces:
        raise ValueError(f"{archivo}: se esperaban {veces} coincidencias de {antes[:90]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


abrir(app / "data/manifest-index.json")
perlas = '    { "archivo": "perlas-us.json"'
rep(perlas, "".join(
    '    { "archivo": "' + m + '.json", "modulo": "' + m + '", "tipo": "casos" },\n'
    for m in modulos
) + perlas)

abrir(app / "sw.js")
rep("usmle-v1.7", "usmle-v1.8")
rep('  "./data/step1.json",', '  "./data/step1.json",' + "".join('\n  "./data/' + m + '.json",' for m in modulos))

abrir(app / "index.html")
rep("v1.7", "v1.8", 4)
rep('version: "1.7"', 'version: "1.8"')
rep("tests: 75", "tests: 77")
rep("(75 pruebas)", "(77 pruebas)")
rep("Ejecutar pruebas (75)", "Ejecutar pruebas (77)")
rep("Contenido aprobado</div>", "Bancos en revisión clínica</div>")
rep("Contenido <b>aprobado</b> (9 dic 2026): Step 1 (", "Bancos <b>en revisión clínica</b> · Step 1 (")
rep("Viñetas de ciencias básicas integradas (Step 1) por sistema y mecanismo. Retroalimentación inmediata.",
    "Step 1 · 156 casos y 280 preguntas en revisión clínica. Filtra por sistema y consulta las explicaciones al responder.")
rep("Contenido educativo original basado en guías vigentes de EE. UU. (ACC/AHA, ADA, USPSTF, CDC/ACIP, ACOG, AAP, IDSA y otras), citadas en cada pregunta, con nombres de medicamentos USAN.",
    "Contenido educativo original en inglés con referencias de ciencias básicas y guías clínicas de EE. UU.")
rep("Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.",
    "Los bancos se encuentran en revisión clínica. Las referencias externas requieren conexión.")
rep('      h += "</ul><h4>Referencia</h4><p>" + rich(c.guia_ref) + "</p>";', r'''      h += "</ul><h4>Referencia</h4><p>" + rich(c.guia_ref) + "</p>";
      for (const url of c.fuentes || []) {
        if (/^https:\/\/[a-z0-9.-]+\//i.test(url)) {
          h += '<p><a class="assist-link" href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">Consultar ' + esc(new URL(url).hostname) + '</a></p>';
        }
      }''')
rep('      const xs = (D && D.casos || []).filter((c) => c.step === st);\n      return xs.length ? xs : (D && D.casos || []);',
    '      return (D && D.casos || []).filter((c) => c.step === st);')
rep('    const DIST_S1 = { cardiovascular: 0.12, respiratory: 0.10, renal_urinary: 0.10, gastrointestinal: 0.10, endocrine: 0.08, blood_lymph: 0.08, immune: 0.10, nervous: 0.09, multisystem: 0.06, musculoskeletal: 0.04, skin: 0.03, human_development: 0.03, male_repro: 0.02, behavioral: 0.02, biostat_epi: 0.02, social_sciences: 0.01 };',
    '''    /* Step 1 tiene casos de una o dos preguntas. Emparejar los individuales permite
       barajar sin separar viñetas ni rebasar el límite de 20 en los cortes de bloque. */
    function simulacroStep1(pool, n, rnd) {
      const pares = [], sueltos = [];
      for (const c of barajar(pool, rnd)) {
        const items = itemsDeCasos([c]);
        if (items.length === 1) sueltos.push(items[0]);
        else pares.push(items);
      }
      while (sueltos.length >= 2) pares.push(sueltos.splice(-2));
      // Muestreo estratificado por el sistema del primer reactivo, con peso según el banco disponible.
      const sistema = new Map(pool.map((c) => [c.id, c.sistema]));
      pares.sort((a, b) => sistema.get(a[0].c).localeCompare(sistema.get(b[0].c)));
      const cantidad = Math.min(Math.floor(n / 2), pares.length), elegidos = [];
      for (let i = 0; i < cantidad; i++) {
        const desde = Math.floor(i * pares.length / cantidad);
        const hasta = Math.floor((i + 1) * pares.length / cantidad);
        elegidos.push(pares[desde + Math.floor(rnd() * (hasta - desde))]);
      }
      const items = barajar(elegidos, rnd).flat();
      if (items.length < n && sueltos.length) items.push(sueltos[0]);
      return items;
    }''')
rep('      const pool = filtrarCasos(D, M.f, {});', '''      const pool = filtrarCasos(D, M.f, {});
      if (M.step === "1" && n % 2 === 0 && pool.every((c) => c.reactivos.length <= 2)) {
        return simulacroStep1(pool, n, rnd);
      }''')
rep("distSis: true, ", "", 3)
rep('''      } else if (M.distSis) {
        const metas = cuotas(n, DIST_S1);
        Object.keys(DIST_S1).forEach((si) => { grupos = grupos.concat(tomar(pool.filter((c) => c.sistema === si), metas[si], rnd)); });
        completarFalta();
''', "")

abrir(app / "selftest.js")
rep("≥ 35 casos, ≥ 40 preguntas (step 1)", "156 casos, 280 preguntas (step 1)")
rep("c1.length >= 35 && q1 >= 40", "c1.length === 156 && q1 === 280")
rep('        await t("75. Sin diálogos', '''        await t("75. Step 1 real cubre los 18 sistemas y conserva los 40 reactivos de Step 2 CK aparte", () => {
          const cs = S.D.casos.filter((c) => c.step === "1");
          return new Set(cs.map((c) => c.sistema)).size === 18 &&
            cs.every((c) => c.reactivos.length <= 2) &&
            S.D.casos.filter((c) => c.step === "2ck").reduce((n, c) => n + c.reactivos.length, 0) === 40 &&
            disponibles(S.D, "s1_etica") >= 20 && disponibles(S.D, "s1_mecanismo") >= 20;
        });
        await t("76. Step 1 real arma bloques de 20 sin duplicar preguntas ni separar viñetas", () => {
          return ["s1_bloque", "s1_medio", "s1_completo", "s1_etica", "s1_mecanismo"].every((modo) => {
            const m = MODOS[modo], items = armarSimulacro(S.D, modo, m.n, mulberry32(18));
            const lim = limitesBloques(items, m.bloques, 20);
            return items.length === m.n && new Set(items.map((it) => it.rid)).size === m.n &&
              lim.length === m.bloques + 1 && lim.every((fin, i) => fin === 20 * i) &&
              items.every((it, i) => {
                const c = S.D.rx[it.rid].c;
                return c.step === "1" && (c.reactivos.length === 1 ||
                  (i % 2 === 0 ? items[i + 1].c === it.c : items[i - 1].c === it.c));
              });
          });
        });
        await t("77. Sin diálogos''')

abrir("index.html")
rep('appName: "USMLE Assist",\n          version: "v1.7"', 'appName: "USMLE Assist",\n          version: "v1.8"')
rep("Step 1 (Pass/Fail, 14 bloques de 30 min)", "Step 1 (156 casos, 280 preguntas, 14 bloques de 30 min)")
rep("No afiliado a la FSMB ni al NBME · contenido clínico aprobado (0 POR PRECISAR).",
    "Bancos en revisión clínica. Sin afiliación a la FSMB ni al NBME.")
rep('"Step 1 · Step 2 CK", "Bloques 30 min · SRS", "75 pruebas"', '"Step 1 · Step 2 CK", "Bloques 30 min · SRS", "77 pruebas"')

for ruta, contenido in cambios.items():
    ruta.write_text(contenido, encoding="utf-8", newline="\n")
