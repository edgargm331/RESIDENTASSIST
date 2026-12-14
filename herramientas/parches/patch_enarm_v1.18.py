# -*- coding: utf-8 -*-
"""ENARM Assist v1.18 · Volúmenes 1–5 aprobados oficialmente por el médico (fila 124, 14 dic 2026).

Un solo cambio: tras aprobar vol1..vol5-enarm.json y srs-perlas-vol1-5.json con aprobar_contenido.mjs
(547 casos / 1,708 reactivos / 1,146 perlas aprobadas), actualiza ENARM Assist a v1.18 (caché enarm-v1.18,
78 pruebas), alinea la tarjeta del Hub y las pruebas unitarias/E2E. Sin cambios de dosis ni claves.

Uso:  python herramientas/parches/patch_enarm_v1.18.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want

PIE_VIEJO = "ENARM Assist v1.17 · Offline · 547 casos · 1,708 reactivos · banco base aprobado, Vol. 1–5 en revisión"
PIE_NUEVO = "ENARM Assist v1.18 · Offline · 547 casos · 1,708 reactivos · 1,146 perlas aprobadas"

rel = "apps/enarm/index.html"
if want(rel):
    d = Doc(rel)
    d.rep('<span id="about-ver">v1.17</span>', '<span id="about-ver">v1.18</span>', 1)
    d.rep(PIE_VIEJO, PIE_NUEVO, 1)
    d.rep('version: "1.17", cacheName: "enarm-v1.17"', 'version: "1.18", cacheName: "enarm-v1.18"', 1)
    d.rep("tests: 77,", "tests: 78,", 1)
    d.rep("Autodiagnóstico (77 pruebas)", "Autodiagnóstico (78 pruebas)", 1)
    d.rep("Ejecutar pruebas (77)</button>", "Ejecutar pruebas (78)</button>", 1)
    d.rep(
        'if (a === "bloque") startEstudio(itemsDeCasos(barajar(casosActivosHoy(D))).slice(0, 10), incluirBeta() ? "Bloque rápido (inc. Beta)" : "Bloque rápido (Base aprobada)", "hoy");',
        'if (a === "bloque") { const allOk = D.bancos.length >= 10 && D.bancos.every((b) => b.estado === "aprobado"); startEstudio(itemsDeCasos(barajar(casosActivosHoy(D))).slice(0, 10), allOk ? "Bloque rápido (Banco aprobado)" : (incluirBeta() ? "Bloque rápido (inc. Beta)" : "Bloque rápido (Base aprobada)"), "hoy"); }',
        1,
    )
    d.save()

rel = "apps/enarm/selftest.js"
if want(rel):
    d = Doc(rel)
    d.rep(
        'await t("71. Bancos (fila 123): base + 66 perlas aprobados; Vol. 1–5 + 1,080 perlas en revisión; sin sesgo ni POR PRECISAR y anclas clínicas"',
        'await t("71. Bancos v1.18 (fila 124): 12 JSON (base + Vol. 1–5 + perlas) 100 % aprobados, sin sesgo ni POR PRECISAR y anclas clínicas"',
        1,
    )
    d.rep(
        '''          const volEnRevision = volCasos.length === 5 && volCasos.every((b) => b.estado !== "aprobado" && !b.aprobado && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado !== "aprobado" && !pVol.aprobado && !/POR PRECISAR/.test(JSON.stringify(pVol));''',
        '''          const volAprobados = volCasos.length === 5 && volCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-14" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado === "aprobado" && pVol.aprobado === "2026-12-14" && !/POR PRECISAR/.test(JSON.stringify(pVol));''',
        1,
    )
    d.rep("baseOk && volEnRevision && sg.sesgo === false", "baseOk && volAprobados && sg.sesgo === false", 1)
    d.rep(
        '''        await t("74. Fila 123: al abrir solo el banco base aprobado está activo (94 casos / 280 reactivos); Vol. 1–5 quedan como beta en revisión", () => {''',
        '''        await t("74. Fila 124: ENARM v1.18 completo aprobado activo al abrir (547 casos / 1,708 reactivos / 1,146 perlas)", () => {''',
        1,
    )
    d.rep(
        '''          const esperados = incluirBeta() ? [547, 1708] : [94, 280];
          return S.fV === "todos" && activos.length === esperados[0] && rxN === esperados[1] && S.D.perlas.length === 1146 && !!v1Case && esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);''',
        '''          return S.fV === "todos" && activos.length === 547 && rxN === 1708 && S.D.perlas.length === 1146 && !!v1Case && !esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);''',
        1,
    )
    d.rep(
        '''        await t("76. v1.17 Pie de página honesto: dice «banco base aprobado, Vol. 1–5 en revisión» y no presume perlas aprobadas", () => {
          const pie = (document.querySelector(".app-foot") || {}).textContent || "";
          return /banco base aprobado/.test(pie) && /Vol\\. 1–5 en revisión/.test(pie) && !/perlas aprobadas/.test(pie);
        });
        await t("77. Sin diálogos nativos''',
        '''        await t("76. v1.18 Pie de página alineado con fila 124: muestra 547 casos, 1,708 reactivos y 1,146 perlas aprobadas", () => {
          const pie = (document.querySelector(".app-foot") || {}).textContent || "";
          return /v1\\.18/.test(pie) && /547 casos/.test(pie) && /1,708 reactivos/.test(pie) && /1,146 perlas aprobadas/.test(pie);
        });
        await t("77. v1.18 Hoy muestra el banco completo aprobado (547 casos / 1,708 reactivos / 1,146 perlas) sin interruptor de borrador beta", () => {
          renderHoy();
          const txt = (document.getElementById("hoy-body") || {}).textContent || "";
          return !document.getElementById("en-beta-toggle") && /Banco ENARM completo aprobado clínicamente:.*547 casos, 1708 reactivos y 1146 perlas/.test(txt);
        });
        await t("78. Sin diálogos nativos''',
        1,
    )
    d.save()

rel = "apps/enarm/sw.js"
if want(rel):
    d = Doc(rel)
    d.rep('const CACHE_NAME = "enarm-v1.17";', 'const CACHE_NAME = "enarm-v1.18";', 1)
    d.save()

if want("index.html"):
    d = Doc("index.html")
    d.rep(
        '''          appName: "ENARM Assist",
          version: "v1.17",''',
        '''          appName: "ENARM Assist",
          version: "v1.18",''',
        1,
    )
    d.rep(
        'desc: "Preparación offline para el ENARM: 280 reactivos en 94 casos seriados y 66 perlas SM-2 (banco base aprobado; Volúmenes 1–5 en borrador), plan de estudio de 14 días sincronizado con Ritmo, simulacros de 280/140/50 reactivos con pausa, búsqueda, filtros por volumen/dificultad/GPC-NOM y diagnóstico de brecha. No pertenece a la CIFRHS.",',
        'desc: "Preparación offline para el ENARM: 1,708 reactivos aprobados en 547 casos seriados y 1,146 perlas SM-2 aprobadas, plan de estudio de 14 días sincronizado con Ritmo, simulacros de 280/140/50 reactivos con pausa, búsqueda, filtros por volumen/dificultad/GPC-NOM y diagnóstico de brecha. No pertenece a la CIFRHS.",',
        1,
    )
    d.rep(
        'tags: ["280 reactivos aprobados (banco base)", "Plan · Simulacros · SRS", "77 pruebas"],',
        'tags: ["1,708 reactivos aprobados", "Plan · Simulacros · SRS", "78 pruebas"],',
        1,
    )
    d.save()

if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("enarm-v1.17", "enarm-v1.18", 2)
    d.rep(
        "ok('ENARM v1.17: autodiagnóstico 77/77 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '78/78'",
        "ok('ENARM v1.18: autodiagnóstico 78/78 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '79/79'",
        1,
    )
    d.rep("ok('ENARM v1.17: caché enarm-v1.18", "ok('ENARM v1.18: caché enarm-v1.18", 1)
    d.save()

if want("pruebas/e2e_inicio_acceso_planes.cjs"):
    d = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
    d.rep(
        '''    // 5D. ENARM Assist v1.17 (fila 123): banco base aprobado (280 reactivos + 66 perlas); Vol. 1–5 en revisión como beta opcional
    const pEn = await ctx3.newPage();
    pEn.on("pageerror", (e) => errs.push("enarmV115: " + e.message));
    await pEn.goto(BASE + "/apps/enarm/", { waitUntil: "networkidle" });
    await pEn.waitForSelector("#hoy-body .alert.ok", { timeout: 6000 });
    const enHoyTxt = await pEn.textContent("#hoy-body .alert.ok");
    const enBetaToggle = await pEn.evaluate(() => !!document.getElementById("en-beta-toggle"));
    await pEn.click('.nav-btn[data-tab="casos"]');
    await pEn.waitForSelector('#f-vol [data-fv="todos"].on', { timeout: 4000 });
    const enPracticarTxt = await pEn.textContent("#casos-body [data-practicar]");
    const enCasosTxt = await pEn.textContent("#casos-body");
    ok(
      "ENARM v1.17 arranca con el banco base aprobado (280 reactivos + 66 perlas) y ofrece Vol. 1–5 como beta en revisión",
      enBetaToggle &&
        /Banco base aprobado clínicamente:.*280 reactivos y 66 perlas/.test(enHoyTxt) &&
        !/1,?146 perlas.*0 pendientes/.test(enHoyTxt),
      `betaToggle=${enBetaToggle}, hoy=${enHoyTxt}, btn=${enPracticarTxt}`
    );''',
        '''    // 5D. ENARM Assist v1.18 (fila 124): banco completo aprobado (547 casos / 1,708 reactivos + 1,146 perlas)
    const pEn = await ctx3.newPage();
    pEn.on("pageerror", (e) => errs.push("enarmV118: " + e.message));
    await pEn.goto(BASE + "/apps/enarm/", { waitUntil: "networkidle" });
    await pEn.waitForSelector("#hoy-body .alert.ok", { timeout: 6000 });
    const enHoyTxt = await pEn.textContent("#hoy-body .alert.ok");
    const enBetaToggle = await pEn.evaluate(() => !!document.getElementById("en-beta-toggle"));
    await pEn.click('.nav-btn[data-tab="casos"]');
    await pEn.waitForSelector('#f-vol [data-fv="todos"].on', { timeout: 4000 });
    const enPracticarTxt = await pEn.textContent("#casos-body [data-practicar]");
    ok(
      "ENARM v1.18 arranca con el banco completo aprobado (547 casos / 1,708 reactivos + 1,146 perlas) sin interruptor beta",
      !enBetaToggle &&
        /Banco ENARM completo aprobado clínicamente:.*547 casos, 1708 reactivos y 1146 perlas/.test(enHoyTxt),
      `betaToggle=${enBetaToggle}, hoy=${enHoyTxt}, btn=${enPracticarTxt}`
    );''',
        1,
    )
    d.save()

if want("pruebas/piloto-herramientas.test.cjs"):
    d = Doc("pruebas/piloto-herramientas.test.cjs")
    d.rep(
        '''  assert.match(decisiones, /^\\| 122 \\|/m, "falta la fila 122 que respalda el cierre técnico de ENARM");
  // Pausa de consolidación (TRASPASO.md fila 123, paso 1): los Volúmenes 1–5 de ENARM,
  // USMLE y MIR volvieron a `borrador` / `aprobado: null` hasta nueva revisión clínica.
  // El banco base ENARM (6 archivos, 280 reactivos) sigue aprobado (fila 113).
  const bancosEnRevision = ["vol1-enarm.json", "vol2-enarm.json", "vol3-enarm.json", "vol4-enarm.json", "vol5-enarm.json", "srs-perlas-vol1-5.json"];
  for (const bankApp of ["enarm", "usmle", "mir"]) {
    const dataDir = path.join(ROOT, "apps", bankApp, "data");
    const ix = JSON.parse(fs.readFileSync(path.join(dataDir, "manifest-index.json"), "utf8"));
    for (const b of ix.bancos) {
      const j = JSON.parse(fs.readFileSync(path.join(dataDir, b.archivo), "utf8"));
      const enRevision = bancosEnRevision.includes(b.archivo) || bankApp !== "enarm";
      assert.strictEqual(j.estado, enRevision ? "borrador" : "aprobado", `${bankApp}/${b.archivo} debe estar ${enRevision ? "en borrador (pausa fila 123)" : "aprobado (banco base fila 113)"}`);
      assert.strictEqual(j.aprobado, enRevision ? null : "2026-12-09", `${bankApp}/${b.archivo} aprobado: ${enRevision ? "null" : "2026-12-09"} (pausa fila 123)`);
      if (!enRevision) assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, `${bankApp}/${b.archivo} aprobado no debe conservar POR PRECISAR`);
    }
  }''',
        '''  assert.match(decisiones, /^\\| 122 \\|/m, "falta la fila 122 que respalda el cierre técnico de ENARM");
  assert.match(decisiones, /^\\| 124 \\|/m, "falta la fila 124 que respalda la aprobación oficial de ENARM Vol. 1–5");
  // Fila 124 (14 dic 2026): los 12 archivos de ENARM (banco base fila 113 + Vol. 1–5 fila 124)
  // están aprobados sin POR PRECISAR; USMLE y MIR siguen en borrador (pausa fila 123).
  const bancosVolEnarm = new Set(["vol1-enarm.json", "vol2-enarm.json", "vol3-enarm.json", "vol4-enarm.json", "vol5-enarm.json", "srs-perlas-vol1-5.json"]);
  for (const bankApp of ["enarm", "usmle", "mir"]) {
    const dataDir = path.join(ROOT, "apps", bankApp, "data");
    const ix = JSON.parse(fs.readFileSync(path.join(dataDir, "manifest-index.json"), "utf8"));
    for (const b of ix.bancos) {
      const j = JSON.parse(fs.readFileSync(path.join(dataDir, b.archivo), "utf8"));
      if (bankApp === "enarm") {
        const fechaEsperada = bancosVolEnarm.has(b.archivo) ? "2026-12-14" : "2026-12-09";
        assert.strictEqual(j.estado, "aprobado", `enarm/${b.archivo} debe estar aprobado`);
        assert.strictEqual(j.aprobado, fechaEsperada, `enarm/${b.archivo} aprobado: ${fechaEsperada}`);
        assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, `enarm/${b.archivo} aprobado no debe conservar POR PRECISAR`);
      } else {
        assert.strictEqual(j.estado, "borrador", `${bankApp}/${b.archivo} debe estar en borrador (pausa fila 123)`);
        assert.strictEqual(j.aprobado, null, `${bankApp}/${b.archivo} aprobado: null (pausa fila 123)`);
      }
    }
  }''',
        1,
    )
    d.save()
