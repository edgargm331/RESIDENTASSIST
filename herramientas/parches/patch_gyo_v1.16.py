# GyO Assist v1.15 -> v1.16: definición de HPP OMS/FIGO/ICM 2025 (>= 300 mL con inestabilidad hemodinámica, o >= 500 mL, en 24 h).
# DECISIONES-MEDICO fila 76 (7 dic 2026). Solo definición y disparador; sin cambios de dosis. 67 -> 68 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT
H = os.path.join(ROOT, "apps", "gyo", "index.html"); W = os.path.join(ROOT, "apps", "gyo", "sw.js")
s = rd(H)
def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)
# versión
R('GyO Assist v1.15 · Tema "Base44"', 'GyO Assist v1.16 · Tema "Base44"')
R('<span class="spec-pill">GyO · v1.15</span>', '<span class="spec-pill">GyO · v1.16</span>')
R("<strong>GyO Assist v1.15</strong>", "<strong>GyO Assist v1.16</strong>")
R("Ajustes · GyO Assist v1.15", "Ajustes · GyO Assist v1.16")
R('version: "1.15", prefix: "ra_v1_"', 'version: "1.16", prefix: "ra_v1_"')
# contador
R("Autodiagnóstico determinístico (67 pruebas)", "Autodiagnóstico determinístico (68 pruebas)")
R("Ejecutar pruebas (67)", "Ejecutar pruebas (68)")
R("& 67 PRUEBAS", "& 68 PRUEBAS")
R("// 67 Pruebas Determinísticas Obstétricas", "// 68 Pruebas Determinísticas Obstétricas")
# casilla
R('''                <label class="field">Sangrado (mL)<input type="number" id="hpp-ml" step="50" value="300" /></label>
              </div>
''', '''                <label class="field">Sangrado (mL)<input type="number" id="hpp-ml" step="50" value="300" /></label>
              </div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" id="hpp-inest" /> Signos de inestabilidad hemodinámica (hipovolemia)</label>
              </div>
''')
R('<div class="metric-sub" id="hpp-vol">&lt;500 mL</div>', '<div class="metric-sub" id="hpp-vol">HPP: &ge;500 mL, o &ge;300 mL con inestabilidad</div>')
R('Índice de Choque Obstétrico normal 0.7–0.9.</div>', 'Índice de Choque Obstétrico normal 0.7–0.9. Definición de HPP (OMS/FIGO/ICM 2025): pérdida &ge;300 mL con signos de inestabilidad hemodinámica (hipovolemia), o &ge;500 mL, en las primeras 24 h.</div>')
# lógica
R('''      function computeHpp(fc, pas, ml) {''', '''      function computeHpp(fc, pas, ml, inest) {''')
R('else if (si >= 0.9 || ml >= 500) { cls = "warn";', 'else if (si >= 0.9 || ml >= 500 || (inest === true && ml >= 300)) { cls = "warn";')
R('''ml = parseFloat($("hpp-ml").value) || 0;
        if (!Number.isFinite(fc) || !Number.isFinite(pas) || pas <= 0) return;
        const r = computeHpp(fc, pas, ml);''', '''ml = parseFloat($("hpp-ml").value) || 0, inest = $("hpp-inest").checked;
        if (!Number.isFinite(fc) || !Number.isFinite(pas) || pas <= 0) return;
        const r = computeHpp(fc, pas, ml, inest);''')
R('<strong>ALERTA HPP (IC &ge;0.9 o &ge;500 mL):</strong>', '<strong>ALERTA HPP (OMS/FIGO/ICM 2025: &ge;500 mL, o &ge;300 mL con inestabilidad hemodinámica, en 24 h; o IC &ge;0.9):</strong>')
R('''      ["hpp-fc", "hpp-pas", "hpp-ml"].forEach((id) => $(id).addEventListener("input", calcHpp));''', '''      ["hpp-fc", "hpp-pas", "hpp-ml"].forEach((id) => $(id).addEventListener("input", calcHpp));
      $("hpp-inest").addEventListener("change", calcHpp);''')
R(r'PROTOCOLO: CÓDIGO MATER — HEMORRAGIA OBSTÉTRICA (HPP)\n1. Pedir ayuda', r'PROTOCOLO: CÓDIGO MATER — HEMORRAGIA OBSTÉTRICA (HPP)\nDefinición y disparador (OMS/FIGO/ICM 2025): pérdida ≥300 mL con signos de inestabilidad hemodinámica (hipovolemia), o ≥500 mL, en las primeras 24 h.\n1. Pedir ayuda')
# prueba
R('''          ["HPP Código Mater por sangrado >= 1000 mL", () => computeHpp(90, 115, 1100).cls === "danger"],
''', '''          ["HPP Código Mater por sangrado >= 1000 mL", () => computeHpp(90, 115, 1100).cls === "danger"],
          ["v1.16 HPP OMS/FIGO/ICM 2025: 400 mL con inestabilidad = HPP; 400 mL estable = no; 600 mL = HPP; la guía cita la definición", () => computeHpp(82, 115, 400, true).cls === "warn" && computeHpp(82, 115, 400, false).cls === "ok" && computeHpp(82, 115, 400).cls === "ok" && computeHpp(82, 115, 600, false).cls === "warn" && computeHpp(82, 115, 299, true).cls === "ok" && buildProtocolData("hpp", { estado: "no" }).guide.includes("≥300 mL con signos de inestabilidad")],
''')
wr(H, s)
w = rd(W)
w = rep(w, "GyO Assist v1.15 (Núcleo", "GyO Assist v1.16 (Núcleo")
w = rep(w, 'const CACHE_NAME = "gyo-assist-v1.15";', 'const CACHE_NAME = "gyo-assist-v1.16";')
wr(W, w)
print("ok gyo v1.16 (68 pruebas)")
