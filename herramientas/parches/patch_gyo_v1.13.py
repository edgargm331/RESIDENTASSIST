# GyO Assist v1.12 -> v1.13: DECISIONES-MEDICO filas 51 (A2 oxitocina en HPP diluida, nunca en bolo) y 52 (A3 MgSO4 con Cr > 1.1 o diuresis < 30 mL/h). 56 -> 58 pruebas.
# Sin cambio de dosis. Claves nuevas: ninguna.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT
H = os.path.join(ROOT, "apps", "gyo", "index.html"); W = os.path.join(ROOT, "apps", "gyo", "sw.js")
s = rd(H); CR = "\r\n" in s; s = s.replace("\r\n", "\n")
OXI = "20–40 UI diluidas en 1,000 mL de solución cristaloide en infusión IV; nunca en bolo IV rápido (hipotensión) (OMS 2012/2023, FIGO 2022)"
s = rep(s, "Oxitocina 20–40 UI IV + Ergonovina", "Oxitocina " + OXI + " + Ergonovina")
s = rep(s, "Oxitocina 20–40 UI en 1000 mL cristaloide IV (o Carbetocina", "Oxitocina " + OXI + " (o Carbetocina")
# A3: guía de receta, referencia visible y aviso en la tarjeta
AV = "Con creatinina > 1.1 mg/dL o diuresis < 30 mL/h: mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR ≥ 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020)."
s = rep(s, "  - Vigilancia horaria: ROT presentes", "  - Ajuste renal: " + AV.replace("Con creatinina", "con creatinina", 1) + "\\n  - Vigilancia horaria: ROT presentes")
s = rep(s, "antídoto Gluconato de Calcio 1 g IV).</div>", "antídoto Gluconato de Calcio 1 g IV).</div>\n            <div id=\"pree-mg\" class=\"alert warn\"></div>")
s = rep(s, '''                <label class="field">PAD (mmHg)<input type="number" id="pr-pad" placeholder="95" /></label>
              </div>
''', '''                <label class="field">PAD (mmHg)<input type="number" id="pr-pad" placeholder="95" /></label>
              </div>
              <div class="grid-2">
                <label class="field">Creatinina (mg/dL)<input type="number" step="0.1" id="pr-cr" placeholder="0.8" /></label>
                <label class="field">Diuresis (mL/h)<input type="number" id="pr-diu" placeholder="50" /></label>
              </div>
''')
s = rep(s, "      // 9. PREECLAMPSIA & HELLP (TOCO 1)\n      function calcPree() {\n", '''      // 9a. Aviso renal del MgSO4 (A3, ACOG PB 222, 2020): función pura
      function mgRenalAviso(cr, diu, crCheck) {
        const alto = !!crCheck || (Number.isFinite(cr) && cr > 1.1), oli = Number.isFinite(diu) && diu < 30;
        const base = "con creatinina &gt; 1.1 mg/dL o diuresis &lt; 30 mL/h: mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR &ge; 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020). Impregnación sin cambio.";
        if (alto || oli) return { cls: "danger", html: "<strong>⛔ Ajuste renal de MgSO₄ — se cumple " + (alto && oli ? "creatinina y oliguria" : alto ? "creatinina &gt; 1.1" : "diuresis &lt; 30 mL/h") + ":</strong> mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR &ge; 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020)." };
        return { cls: "warn", html: "<strong>Ajuste renal de MgSO₄:</strong> " + base };
      }
      // 9. PREECLAMPSIA & HELLP (TOCO 1)
      function calcPree() {
        const mgA = mgRenalAviso(parseFloat($("pr-cr").value), parseFloat($("pr-diu").value), !!document.querySelector('.pr-sev[value^="Creatinina"]:checked'));
        $("pree-mg").className = "alert " + mgA.cls; $("pree-mg").innerHTML = mgA.html;
''')
s = rep(s, '["pr-pas", "pr-pad", "pr-ecl"].forEach', '["pr-pas", "pr-pad", "pr-cr", "pr-diu", "pr-ecl"].forEach')
# pruebas
a = "        const tests = [\n"
s = rep(s, a, a + '''          ["v1.13 Oxitocina en HPP: diluida en 1,000 mL de cristaloide, nunca en bolo (guía de Código Mater)", () => { const g = buildProtocolData("hpp", { estado: "no" }).guide; return g.includes("1,000 mL") && g.includes("bolo") && !g.includes("1000 mL cristaloide"); }],
          ["v1.13 MgSO4: aviso renal en rojo con Cr 1.5 o diuresis 20; fijo sin rojo con Cr 0.8 y diuresis 50", () => mgRenalAviso(1.5, NaN, false).cls === "danger" && mgRenalAviso(0.8, 20, false).cls === "danger" && mgRenalAviso(0.8, 50, false).cls === "warn" && mgRenalAviso(1.5, NaN, false).html.includes("1 g/h o suspender")],
''')
s = bump(s, [
 ('GyO Assist v1.12 · Tema "Base44"', 'GyO Assist v1.13 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.12</span>', '<span class="spec-pill">GyO · v1.13</span>'),
 ("<strong>GyO Assist v1.12</strong>", "<strong>GyO Assist v1.13</strong>"), ("Ajustes · GyO Assist v1.12", "Ajustes · GyO Assist v1.13"),
 ('version: "1.12", prefix: "ra_v1_"', 'version: "1.13", prefix: "ra_v1_"'),
 ("Autodiagnóstico determinístico (56 pruebas)", "Autodiagnóstico determinístico (58 pruebas)"), ("Ejecutar pruebas (56)", "Ejecutar pruebas (58)"),
 ("// 56 Pruebas Determinísticas Obstétricas", "// 58 Pruebas Determinísticas Obstétricas"), ("& 56 PRUEBAS", "& 58 PRUEBAS")])
wr(H, s.replace("\n", "\r\n") if CR else s)
w = rd(W)
w = bump(w, [("GyO Assist v1.12 (Núcleo", "GyO Assist v1.13 (Núcleo"), ('const CACHE_NAME = "gyo-assist-v1.12";', 'const CACHE_NAME = "gyo-assist-v1.13";')])
wr(W, w)
print("ok gyo v1.13 (58 pruebas)")
