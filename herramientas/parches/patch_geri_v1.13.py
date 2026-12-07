# Geri Assist v1.12 -> v1.13: tramadol con máximos (DECISIONES-MEDICO fila 64, 6 dic 2026; Beers 2023).
# Tramadol: máx. 400 mg/día; > 75 años máx. 300 mg/día; TFG < 30 mL/min: c/12 h y máx. 200 mg/día.
# Sin TFG capturada sigue aplicando «candado renal no evaluado» (v1.11). Sin otras dosis ni claves nuevas. 58 -> 59 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump
H = os.path.join(ROOT, "apps", "geri", "index.html"); W = os.path.join(ROOT, "apps", "geri", "sw.js")
s = rd(H)


def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)


# --- Catálogo: la dosis impresa lleva los máximos ---
R('dosis: "25–50 mg VO cada 8–12 h solo si dolor moderado refractario (vigilar delirium/estreñimiento)", dias: 7, cant: 1, acb: 2,',
  'dosis: "25–50 mg VO cada 8–12 h solo si dolor moderado refractario (vigilar delirium/estreñimiento). Máx. 400 mg/día; > 75 años: máx. 300 mg/día; TFG < 30 mL/min: c/12 h, máx. 200 mg/día", dias: 7, cant: 1, acb: 2,')

# --- Función pura + aviso en el candado de la receta ---
R('''      evalRxSafety(items, px) {''',
'''      /* v1.13 (fila 64, Beers 2023): límite diario de tramadol. TFG < 30: c/12 h y 200 mg; > 75 años: 300 mg; si no, 400 mg. */
      tramadolLimite(edad, tfg) {
        const t = raTfgOk(tfg), e = Number(edad);
        if (t !== null && t < 30) return { maxDia: 200, cada12h: true, msg: "TFG < 30 mL/min: c/12 h, máx. 200 mg/día." };
        if (Number.isFinite(e) && e > 75) return { maxDia: 300, cada12h: false, msg: "> 75 años: máx. 300 mg/día." };
        return { maxDia: 400, cada12h: false, msg: "máx. 400 mg/día." };
      },

      evalRxSafety(items, px) {''')
R('''          if (it.key === "paracetamol" && fragil) {''',
'''          if (it.key === "tramadol") {
            it._warn.push("Límite de dosis: máx. 400 mg/día; > 75 años máx. 300 mg/día; TFG < 30 mL/min: c/12 h, máx. 200 mg/día. En este paciente: " + GERI.tramadolLimite(px.edad, px.tfg).msg);
          }
          if (it.key === "paracetamol" && fragil) {''')

# --- Prueba nueva ---
ancho = '''            !!w && /Antes de enviar/.test(w.textContent) && /nombre, expediente, CURP/.test(w.textContent) &&
            !!$("vis-no-pii") && $("btn-vis-run").hasAttribute("disabled");
        }]
      ];'''
R(ancho, '''            !!w && /Antes de enviar/.test(w.textContent) && /nombre, expediente, CURP/.test(w.textContent) &&
            !!$("vis-no-pii") && $("btn-vis-run").hasAttribute("disabled");
        }],
        ["59. v1.13 (fila 64): tramadol máx. 400 mg/día; > 75 años 300 mg/día; TFG < 30: c/12 h y máx. 200 mg/día; sin TFG sigue «candado renal no evaluado»", () => {
          const L = (e, t) => GERI.tramadolLimite(e, t);
          const msg = (px) => GERI.evalRxSafety([{ key: "tramadol" }], px).alerts.map((a) => a.msg).join(" | ");
          const a60 = msg({ edad: 70, tfg: 60, peso: 65 }), a80 = msg({ edad: 80, tfg: 60, peso: 65 }), a25 = msg({ edad: 80, tfg: 25, peso: 65 }), an = msg({ edad: 80, tfg: null, peso: 65 });
          return L(70, 60).maxDia === 400 && L(75, 60).maxDia === 400 && L(76, 60).maxDia === 300 && L(70, 29).maxDia === 200 && L(70, 29).cada12h === true &&
            L(80, 25).maxDia === 200 && L(80, null).maxDia === 300 && L(70, null).maxDia === 400 && L(80, 30).maxDia === 300 &&
            /En este paciente: máx\. 400 mg\/día/.test(a60) && /En este paciente: > 75 años: máx\. 300 mg\/día/.test(a80) &&
            /En este paciente: TFG < 30 mL\/min: c\/12 h, máx\. 200 mg\/día/.test(a25) && /candado renal no evaluado/.test(an) &&
            /Máx\. 400 mg\/día; > 75 años: máx\. 300 mg\/día; TFG < 30 mL\/min: c\/12 h, máx\. 200 mg\/día/.test(DRUG_CATALOG.tramadol.dosis);
        }]
      ];''')

s = bump(s, [
    ("Geri Assist v1.12 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.13 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.12</span>', '<span class="pill-pre">GERI · </span>v1.13</span>'),
    ("Geri Assist v1.12 · Resident Assist (residentassist.app)", "Geri Assist v1.13 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.12";', 'const RA_APP_VERSION = "1.13";'),
    (eol(s, 'app: "geri-assist",\n        version: "1.12",'), eol(s, 'app: "geri-assist",\n        version: "1.13",')),
    ("Autodiagnóstico Clínico Determinístico (58 pruebas)", "Autodiagnóstico Clínico Determinístico (59 pruebas)"),
    ("Ejecutar 58 pruebas determinísticas", "Ejecutar 59 pruebas determinísticas"),
    ("// 14. SUITE DE 58 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 59 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Geri Assist v1.12", "Geri Assist v1.13")
w = rep(w, 'const CACHE_NAME = "geri-assist-v1.12";', 'const CACHE_NAME = "geri-assist-v1.13";')
wr(W, w)
print("ok geri v1.13 (59 pruebas)")
