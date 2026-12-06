# MG v1.6.10 -> v1.6.11: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama ya no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4. Decisión del médico: «Sí, empieza» (6 dic 2026) con la opción por defecto (sí se oculta la cama).
# Sin cambios de dosis, criterios ni claves de localStorage. 105 -> 106 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, add_test, bump

H = os.path.join(ROOT, "apps", "mg", "index.html"); W = os.path.join(ROOT, "apps", "mg", "sw.js")
s = rd(H)
s = rep(s, '<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-core-1.2.js"></script>')
s = rep(s, "Array.from(document.scripts).some((s) => /core\\/ra-core-1\\.1\\.js$/.test(s.getAttribute(\"src\") || \"\"));",
           "Array.from(document.scripts).some((s) => /core\\/ra-core-1\\.2\\.js$/.test(s.getAttribute(\"src\") || \"\"));")
s = rep(s, "el nombre, el folio y la línea «Elabora» no viajan.", "el nombre, el folio, el número de cama y la línea «Elabora» no viajan.")
s = add_test(s, "        const tests = [\n",
    '          ["v1.6.11 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => {\n'
    '            if (!RAC || RAC.version !== "1.2.0") return false;\n'
    '            const r = aiPrepare(["Paciente en cama 12, TA 120/80. Reposo en cama 24 horas. Identificación: Hombre 40 a | Cama 3-B"]);\n'
    '            return !!r && r.ok && r.text[0] === "Paciente en cama [CAMA], TA 120/80. Reposo en cama 24 horas. Identificación: Hombre 40 a | Cama [CAMA]" &&\n'
    '              r.redactions.some((z) => z.tipo === "cama" && z.count === 2);\n'
    '          }],\n')
s = bump(s, [
    ("<strong>MG Assist v1.6.10</strong>", "<strong>MG Assist v1.6.11</strong>"),
    ('MG Assist v1.6.10 · Tema "Base44"', 'MG Assist v1.6.11 · Tema "Base44"'),
    ("Ajustes · MG Assist v1.6.10", "Ajustes · MG Assist v1.6.11"),
    ('<span class="spec-pill">MG · v1.6.10</span>', '<span class="spec-pill">MG · v1.6.11</span>'),
    ('version: "1.6.10", prefix: "ra_v1_"', 'version: "1.6.11", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (105 pruebas)", "Autodiagnóstico determinístico (106 pruebas)"),
    ("Ejecutar pruebas (105)", "Ejecutar pruebas (106)"),
    ("// 105 Pruebas Determinísticas", "// 106 Pruebas Determinísticas"),
    ("& 100 PRUEBAS", "& 106 PRUEBAS"),
])
wr(H, s)
w = rd(W)
w = bump(w, [("MG Assist v1.6.10", "MG Assist v1.6.11"), ('const CACHE_NAME = "mg-assist-v1.6.10";', 'const CACHE_NAME = "mg-assist-v1.6.11";'),
             ('"../../core/ra-core-1.1.js"]; // el núcleo va en la instalación atómica', '"../../core/ra-core-1.2.js"]; // el núcleo va en la instalación atómica')])
wr(W, w)
print("ok mg v1.6.11 (106 pruebas)")
