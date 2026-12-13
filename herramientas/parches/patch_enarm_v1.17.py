# -*- coding: utf-8 -*-
"""ENARM Assist v1.17 · Pruebas y pie de página alineados con la fila 123.

Un solo cambio: el médico decidió (fila 123, 9 dic 2026) que solo el banco base (280 reactivos + 66 perlas)
queda aprobado y los Volúmenes 1–5 (1,428 reactivos + 1,080 perlas) regresan a «en revisión».
Los datos ya lo reflejan (7b87f39); las pruebas 71 y 74 y el pie de página seguían diciendo «100 % aprobado».
Sin cambios de contenido clínico, de datos ni de claves.

Uso:  python herramientas/parches/patch_enarm_v1.17.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want

PIE_VIEJO = "ENARM Assist v1.16 · Offline · 547 casos · 1,708 reactivos · 1,146 perlas aprobadas"
PIE_NUEVO = "ENARM Assist v1.17 · Offline · 547 casos · 1,708 reactivos · banco base aprobado, Vol. 1–5 en revisión"

rel = "apps/enarm/index.html"
if want(rel):
    d = Doc(rel)
    d.rep('<span id="about-ver">v1.16</span>', '<span id="about-ver">v1.17</span>', 1)
    d.rep(PIE_VIEJO, PIE_NUEVO, 1)
    d.rep('version: "1.16", cacheName: "enarm-v1.16"', 'version: "1.17", cacheName: "enarm-v1.17"', 1)
    d.rep("tests: 76,", "tests: 77,", 1)
    d.rep("Autodiagnóstico (76 pruebas)", "Autodiagnóstico (77 pruebas)", 1)
    d.rep("Ejecutar pruebas (76)</button>", "Ejecutar pruebas (77)</button>", 1)
    # la prueba 74 consulta incluirBeta(): se expone en el puente de pruebas
    d.rep('          get "esBorradorBeta"() { return esBorradorBeta; },\n',
          '          get "esBorradorBeta"() { return esBorradorBeta; },\n          get "incluirBeta"() { return incluirBeta; },\n', 1)
    d.save()

rel = "apps/enarm/selftest.js"
if want(rel):
    d = Doc(rel)
    # 71: base aprobado; Vol. 1–5 y sus perlas en revisión (borrador, aprobado null)
    d.rep('await t("71. Bancos v1.15: 12 JSON (base + Vol. 1–5 + perlas) 100 % aprobados, sin sesgo ni POR PRECISAR y anclas clínicas"',
          'await t("71. Bancos (fila 123): base + 66 perlas aprobados; Vol. 1–5 + 1,080 perlas en revisión; sin sesgo ni POR PRECISAR y anclas clínicas"', 1)
    d.rep('''          const volAprobados = volCasos.length === 5 && volCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado === "aprobado" && pVol.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pVol));''',
          '''          const volEnRevision = volCasos.length === 5 && volCasos.every((b) => b.estado !== "aprobado" && !b.aprobado && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado !== "aprobado" && !pVol.aprobado && !/POR PRECISAR/.test(JSON.stringify(pVol));''', 1)
    d.rep("baseOk && volAprobados && sg.sesgo === false", "baseOk && volEnRevision && sg.sesgo === false", 1)
    # 74: al abrir solo cuenta el banco base (o todo si el usuario activó «incluir beta»)
    d.rep('''        await t("74. ENARM v1.15 completo aprobado: 547 casos / 1,708 reactivos / 1,146 perlas y filtro inicial todos", () => {''',
          '''        await t("74. Fila 123: al abrir solo el banco base aprobado está activo (94 casos / 280 reactivos); Vol. 1–5 quedan como beta en revisión", () => {''', 1)
    d.rep('''          return S.fV === "todos" && activos.length === 547 && rxN === 1708 && S.D.perlas.length === 1146 && !!v1Case && !esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);''',
          '''          const esperados = incluirBeta() ? [547, 1708] : [94, 280];
          return S.fV === "todos" && activos.length === esperados[0] && rxN === esperados[1] && S.D.perlas.length === 1146 && !!v1Case && esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);''', 1)
    # 76 nueva + renumera la final
    d.rep('''        await t("76. Sin diálogos nativos''',
          '''        await t("76. v1.17 Pie de página honesto: dice «banco base aprobado, Vol. 1–5 en revisión» y no presume perlas aprobadas", () => {
          const pie = (document.querySelector(".app-foot") || {}).textContent || "";
          return /banco base aprobado/.test(pie) && /Vol\\. 1–5 en revisión/.test(pie) && !/perlas aprobadas/.test(pie);
        });
        await t("77. Sin diálogos nativos''', 1)
    d.save()

rel = "apps/enarm/sw.js"
if want(rel):
    d = Doc(rel)
    d.rep('const CACHE_NAME = "enarm-v1.16";', 'const CACHE_NAME = "enarm-v1.17";', 1)
    d.save()

if want("index.html"):
    d = Doc("index.html")
    d.rep('''          appName: "ENARM Assist",
          version: "v1.16",''', '''          appName: "ENARM Assist",
          version: "v1.17",''', 1)
    d.rep('"Plan · Simulacros · SRS", "76 pruebas"]', '"Plan · Simulacros · SRS", "77 pruebas"]', 1)
    d.save()

if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("enarm-v1.16", "enarm-v1.17", 2)
    d.rep("ok('ENARM v1.16: autodiagnóstico 76/76 + integridad", "ok('ENARM v1.17: autodiagnóstico 77/77 + integridad", 1)
    d.rep("enSelf === '77/77'", "enSelf === '78/78'", 1)
    d.save()
