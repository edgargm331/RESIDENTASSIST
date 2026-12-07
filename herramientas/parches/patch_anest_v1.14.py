# Anest Assist v1.13 -> v1.14: filas 64 y 66 de DECISIONES-MEDICO (6 dic 2026, «aprobado todo, adelante»).
#  - Tramadol: máx. 400 mg/día; > 75 años máx. 300 mg/día; TFG < 30: c/12 h, máx. 200 mg/día (ya no bloquea por TFG < 30).
#  - Ketorolaco en >= 65 años: 15 mg por dosis, máx. 60 mg/día, máx. 5 días (ficha técnica).
#  - Aviso Beers 2023 para diazepam y clonazepam en >= 65 años (caídas, delirium).
#  - Sin ficha real activa (paciente DEMO) la receta queda desactivada: «Active o cree una ficha para recetar».
# 68 -> 69 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)

# 1) Catálogo: tramadol con pauta completa y sin bloqueo renal duro (la pauta renal se aplica en validateRxSelection).
s = rep(s, 'dosis: "1 cápsula (50 mg) VO c/8 h si dolor moderado por 5 días (máx. 400 mg/día)", envase: "caja con 10 cápsulas", clase: "opioide", renalMin: 30,',
        'dosis: "1 cápsula (50 mg) VO c/8 h si dolor moderado por 5 días (máx. 400 mg/día; > 75 años máx. 300 mg/día; TFG < 30: c/12 h, máx. 200 mg/día)", envase: "caja con 10 cápsulas", clase: "opioide", renalMin: 0,')

# 2) validateRxSelection: edad y avisos.
s = rep(s, 'function validateRxSelection({ selectedItems = [], alergias = "", gfr = 90, emb = false, anticoag = false }) {',
        'function validateRxSelection({ selectedItems = [], alergias = "", gfr = 90, emb = false, anticoag = false, edad = null }) {')
s = rep(s, '''      const entry = { ...med, qty, qtyLetra: `${qty} (${numeroALetras(qty)})`, blocked };
''', '''      const entry = { ...med, qty, qtyLetra: `${qty} (${numeroALetras(qty)})`, blocked };
      const edadN = (edad !== null && edad !== "" && Number.isFinite(Number(edad))) ? Number(edad) : null;
      if (med.id === "tramadol") {
        if (gfr !== null && Number.isFinite(gfr) && gfr < 30) {
          entry.dosis = "1 cápsula (50 mg) VO c/12 h si dolor moderado por 5 días (TFG < 30: máx. 200 mg/día)";
          alerts.push({ sev: "warn", msg: `AJUSTE RENAL (TFG ${gfr} < 30): Tramadol c/12 h, máx. 200 mg/día (Beers 2023).` });
        } else if (edadN !== null && edadN > 75) {
          entry.dosis = "1 cápsula (50 mg) VO c/8 h si dolor moderado por 5 días (> 75 años: máx. 300 mg/día)";
          alerts.push({ sev: "warn", msg: `EDAD > 75 AÑOS: Tramadol máx. 300 mg/día (Beers 2023).` });
        }
      }
      if (med.id === "ketorolaco" && edadN !== null && edadN >= 65) {
        alerts.push({ sev: "warn", msg: `EDAD ≥ 65 AÑOS: Ketorolaco 15 mg por dosis, máx. 60 mg/día, máx. 5 días (ficha técnica).` });
      }
      if (med.clase === "benzo" && edadN !== null && edadN >= 65) {
        alerts.push({ sev: "warn", msg: `AVISO BEERS 2023 (≥ 65 AÑOS): ${med.nombre} aumenta el riesgo de caídas y delirium; evitar si es posible.` });
      }
''')
s = rep(s, "emb: px.emb, anticoag: px.anticoag });", "emb: px.emb, anticoag: px.anticoag, edad: px.edad });", 2)

# 3) Receta desactivada sin ficha real.
s = rep(s, '''  let activeRxView = "prot";
''', '''  /* v1.14 · La receta exige una ficha real activa; el paciente DEMO solo sirve para demostrar los cálculos. */
  const RX_SIN_FICHA_MSG = "Active o cree una ficha para recetar";
  function rxDisponible(px) { return !!px && !px.isDemo; }
  let activeRxView = "prot";
''')
s = rep(s, '''    } else {
      st.innerHTML = `<div class="card"><div class="card-hd">
        <div><div class="card-title">Receta Médica Art. 29–30 RIS (México)</div>''', '''    } else if (!rxDisponible(px)) {
      st.innerHTML = `<div class="card"><div class="card-hd">
        <div><div class="card-title">Receta Médica Art. 29–30 RIS (México)</div><div class="card-sub">Sin ficha activa</div></div>
        <span class="badge gold">RIS 29–30</span></div>
        <div class="res-box warn" id="rx-sin-ficha" style="font-size:13px"><strong>${esc(RX_SIN_FICHA_MSG)}</strong></div></div>`;
    } else {
      st.innerHTML = `<div class="card"><div class="card-hd">
        <div><div class="card-title">Receta Médica Art. 29–30 RIS (México)</div>''')

# 4) Prueba 69.
a = eol(s, "    })());\n    return res;\n")
s = rep(s, a, eol(s, '''    })());
    t("69. v1.14: tramadol con pauta por edad/TFG (sin bloqueo), ketorolaco ≥ 65 años, aviso Beers en benzodiacepinas y receta desactivada sin ficha real", (function () {
      const v = (id, o) => validateRxSelection(Object.assign({ selectedItems: [{ id: id, qty: 1 }] }, o || {}));
      const trRen = v("tramadol", { gfr: 25, edad: 50 });
      const trAnc = v("tramadol", { gfr: 80, edad: 80 });
      const trJov = v("tramadol", { gfr: 80, edad: 40 });
      const ket = v("ketorolaco", { gfr: 80, edad: 70 });
      const ketJov = v("ketorolaco", { gfr: 80, edad: 40 });
      const dz = v("diazepam", { edad: 70 }), cl = v("clonazepam", { edad: 66 }), dzJov = v("diazepam", { edad: 40 });
      const tieneW = (r, re) => r.alerts.some((x) => x.sev === "warn" && re.test(x.msg));
      return trRen.controlados[0].blocked === false && /c\\/12 h/.test(trRen.controlados[0].dosis) && tieneW(trRen, /máx\\. 200 mg\\/día/) &&
        tieneW(trAnc, /máx\\. 300 mg\\/día/) && !tieneW(trJov, /máx\\. (200|300) mg/) &&
        tieneW(ket, /15 mg por dosis, máx\\. 60 mg\\/día, máx\\. 5 días/) && !tieneW(ketJov, /15 mg por dosis/) &&
        tieneW(dz, /BEERS 2023/) && tieneW(cl, /BEERS 2023/) && !tieneW(dzJov, /BEERS/) &&
        rxDisponible({ id: "x", ini: "A.B." }) === true && rxDisponible({ isDemo: true }) === false && RX_SIN_FICHA_MSG === "Active o cree una ficha para recetar";
    })());
    return res;
'''))

s = bump(s, [
    ("<title>Anest Assist v1.13 —", "<title>Anest Assist v1.14 —"), ('/* Anest Assist v1.13 · Tema "Base44"', '/* Anest Assist v1.14 · Tema "Base44"'),
    ('<span class="badge accent">v1.13</span>', '<span class="badge accent">v1.14</span>'),
    ("Autodiagnóstico (68 pruebas).</p>", "Autodiagnóstico (69 pruebas).</p>"), ('data-gview="tests">Pruebas (68)</button>', 'data-gview="tests">Pruebas (69)</button>'),
    ("Anest Assist v1.13 · Anestesiología (México) · Caché <code>anest-assist-v1.13</code>", "Anest Assist v1.14 · Anestesiología (México) · Caché <code>anest-assist-v1.14</code>"),
    ('    version: "1.13",', '    version: "1.14",'), ('cacheName: "anest-assist-v1.13",', 'cacheName: "anest-assist-v1.14",'),
    ("· ROL · 68 PRUEBAS", "· ROL · 69 PRUEBAS"), ("PRODID:-//Anest Assist v1.13//ES-MX//EN", "PRODID:-//Anest Assist v1.14//ES-MX//EN"),
    ("DETERMINÍSTICO (68 PRUEBAS)", "DETERMINÍSTICO (69 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.13'\", ANEST_CFG.cacheName === \"anest-assist-v1.13\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.14'\", ANEST_CFG.cacheName === \"anest-assist-v1.14\");"),
    ('ANEST_CFG.version === "1.13");', 'ANEST_CFG.version === "1.14");'),
])
wr(H, s)
w = rd(W)
w = bump(w, [("Anest Assist v1.13", "Anest Assist v1.14"), ('const CACHE_NAME = "anest-assist-v1.13";', 'const CACHE_NAME = "anest-assist-v1.14";')])
wr(W, w)
print("ok anest v1.14")
