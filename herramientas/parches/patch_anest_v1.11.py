# Anest Assist v1.10 -> v1.11 (6 dic 2026). DECISIONES-MEDICO filas 60 y 61 (hallazgos A11 y A12 de docs/AUDITORIA-FASE4.md).
# A11: con edad < 18 años o talla < 152 cm no se usa Devine; el «peso ideal» es el peso real y se muestra aviso (Miller 9.ª ed.).
# A12: filas de apixabán/rivaroxabán/edoxabán según ASRA 5.ª ed. (Kopp, RAPM 2025); las demás filas conservan su cita de 2018.
# Sin otros cambios de dosis ni claves de localStorage. 60 -> 63 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)
CR = "\r\n" in s  # el archivo usa CRLF: se parcha en LF y se restaura al escribir
s = s.replace("\r\n", "\n")
AV = "Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.)"

# --- A11: peso ideal ---
s = rep(s, '    const ibw = Math.max((sexo === "F" ? 45.5 : 50) + 0.91 * (talla - 152.4), 10);\n',
        '    // A11 (DECISIONES-MEDICO fila 60): con edad < 18 años o talla < 152 cm no se usa Devine; se usa el peso real.\n'
        '    const sinDevine = edad < 18 || talla < 152;\n'
        '    const ibw = sinDevine ? peso : Math.max((sexo === "F" ? 45.5 : 50) + 0.91 * (talla - 152.4), 10);\n')
s = rep(s, "return { tbw: rnd(peso, 1), ibw: rnd(ibw, 1), abw: rnd(abw, 1), lbw: rnd(lbw, 1), imc: rnd(imc, 1), obeso: imc >= 30, drugs };",
        'return { tbw: rnd(peso, 1), ibw: rnd(ibw, 1), abw: rnd(abw, 1), lbw: rnd(lbw, 1), imc: rnd(imc, 1), obeso: imc >= 30, sinDevine, aviso: sinDevine ? AVISO_SIN_DEVINE : "", drugs };')
s = rep(s, "  // 1. Pesos clínicos e inducción + relajantes\n",
        '  // 1. Pesos clínicos e inducción + relajantes\n  const AVISO_SIN_DEVINE = "%s";\n' % AV)
s = rep(s, '        $("cp-out").innerHTML = `<div class="kpi-grid">',
        '        $("cp-out").innerHTML = (r.sinDevine ? `<div class="res-box warn" style="font-size:13px;margin-bottom:8px"><strong>${esc(r.aviso)}</strong></div>` : "") + `<div class="kpi-grid">')
s = rep(s, '      st.innerHTML = `<p class="pv-hint">Toca un protocolo para abrirlo o plegarlo.</p>` + ANEST_PROTOCOLS',
        '      st.innerHTML = (pCalc.sinDevine ? `<div class="res-box warn" style="font-size:13px;margin-bottom:8px"><strong>${esc(pCalc.aviso)}</strong></div>` : "") + `<p class="pv-hint">Toca un protocolo para abrirlo o plegarlo.</p>` + ANEST_PROTOCOLS')
s = rep(s, 'TFG: ${gfr ?? "N/D"} mL/min\\nAlergias:',
        'TFG: ${gfr ?? "N/D"} mL/min\\n${pC.sinDevine ? pC.aviso + "\\n" : ""}Alergias:')

# --- A12: tabla ASRA ---
C5 = "ASRA 5.ª ed. (Kopp, RAPM 2025)"
viejo = ('    rivaroxaban: { nombre: "Rivaroxabán (DOAC anti-Xa)", pre: "72 h (3 días)", postCat: "6 h tras retiro de catéter", cat: "NO mantener catéter", nota: "Verificar TFG; riesgo aumentado si <30 mL/min." },\n'
         '    apixaban: { nombre: "Apixabán (DOAC anti-Xa)", pre: "72 h (3 días)", postCat: "6 h tras retiro de catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa." },\n')
nuevo = ('    rivaroxaban: { nombre: "Rivaroxabán dosis alta (DOAC anti-Xa)", pre: "≥ 72 h (3 días)", postCat: "≥ 24 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "Verificar TFG; riesgo aumentado si <30 mL/min.", cita: "%(c)s" },\n'
         '    rivaroxaban_baja: { nombre: "Rivaroxabán dosis baja (10 mg/día)", pre: "≥ 24 h (≥ 30 h con DCr < 30 mL/min)", postCat: "≥ 6 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "Verificar TFG; con DCr < 30 mL/min suspender ≥ 30 h.", cita: "%(c)s" },\n'
         '    apixaban: { nombre: "Apixabán dosis alta (DOAC anti-Xa)", pre: "≥ 72 h (3 días)", postCat: "≥ 24 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa.", cita: "%(c)s" },\n'
         '    apixaban_baja: { nombre: "Apixabán dosis baja (2.5 mg c/12 h)", pre: "≥ 36 h", postCat: "≥ 6 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa.", cita: "%(c)s" },\n'
         '    edoxaban: { nombre: "Edoxabán dosis alta (DOAC anti-Xa)", pre: "≥ 72 h (3 días)", postCat: "≥ 24 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "Verificar TFG antes de decidir.", cita: "%(c)s" },\n') % {"c": C5}
s = rep(s, viejo, nuevo)
s = rep(s, "<strong>Nota:</strong> ${esc(a.nota)}${gfr!==null&&gfr<50?",
        '<strong>Nota:</strong> ${esc(a.nota)}<br><span style="font-size:11.5px;color:var(--muted)">Fuente de esta fila: ${esc(a.cita || "ASRA 2018 (Horlocker, RAPM 2018)")}</span>${gfr!==null&&gfr<50?')
s = rep(s, "ASRA Antithrombotic Guidelines 2018/2025.</div>",
        "ASRA Antithrombotic Guidelines: filas de apixabán, rivaroxabán y edoxabán según ASRA 5.ª ed. (Kopp, RAPM 2025); las demás filas, ASRA 2018 (Horlocker, RAPM 2018).</div>")

# --- pruebas ---
a = "\n    return res;\n  }\n\n  let activeGView"
nuevas = '''
    t("61. v1.11 A11: con edad < 18 o talla < 152 cm no se usa Devine (20 kg, 110 cm, 6 años: rocuronio ISR 1.2 mg/kg = 24 mg, antes 12 mg) y se muestra el aviso; adulto sin cambio", (function () {
      const k = calcPesosInduccion({ sexo: "M", peso: 20, talla: 110, edad: 6 });
      const isr = k.drugs.find((d) => d.nombre === "Rocuronio (ISR)");
      const baja = calcPesosInduccion({ sexo: "F", peso: 50, talla: 150, edad: 30 });
      const ad = calcPesosInduccion({ sexo: "M", peso: 110, talla: 175, edad: 40 });
      return k.sinDevine === true && k.ibw === 20 && isr.lo === 24 && isr.hi === 24 && k.aviso === "%(av)s" && baja.sinDevine === true && baja.ibw === 50 && ad.sinDevine === false && Math.abs(ad.ibw - 70.6) < 0.2 && ad.aviso === "";
    })());
    t("62. v1.11 A12: ASRA 5.ª ed. (Kopp 2025): apixabán dosis baja ≥ 36 h, rivaroxabán dosis baja ≥ 24 h (30 h con DCr < 30), dosis alta ≥ 72 h con reinicio ≥ 24 h; dosis baja reinicio ≥ 6 h; las demás filas conservan 2018", (function () {
      const A = ASRA_DRUGS;
      return A.apixaban_baja.pre.indexOf("36 h") >= 0 && A.apixaban_baja.postCat.indexOf("6 h") >= 0 && A.rivaroxaban_baja.pre.indexOf("24 h") >= 0 && A.rivaroxaban_baja.pre.indexOf("30 h") >= 0 &&
        ["apixaban", "rivaroxaban", "edoxaban"].every((k) => A[k].pre.indexOf("72 h") >= 0 && A[k].postCat.indexOf("24 h") >= 0) &&
        ["apixaban", "apixaban_baja", "rivaroxaban", "rivaroxaban_baja", "edoxaban"].every((k) => A[k].cita.indexOf("5.ª ed.") >= 0) &&
        !A.enoxa_prof.cita && !A.dabigatran.cita && A.enoxa_prof.pre === "12 h desde última dosis";
    })());
    t("63. v1.11: niña de 3 años (12 kg, 90 cm) usa peso real también para el peso corregido; heparina profiláctica sin cambio", calcPesosInduccion({ sexo: "F", peso: 12, talla: 90, edad: 3 }).abw === 12 && ASRA_DRUGS.hnf_prof.postCat === "1 h tras punción/retiro");
''' % {"av": AV}
s = rep(s, a, nuevas.rstrip("\n") + a)

# --- versión ---
s = bump(s, [
    ("<title>Anest Assist v1.10 —", "<title>Anest Assist v1.11 —"), ('/* Anest Assist v1.10 · Tema "Base44"', '/* Anest Assist v1.11 · Tema "Base44"'),
    ('<span class="badge accent">v1.10</span>', '<span class="badge accent">v1.11</span>'),
    ("Autodiagnóstico (60 pruebas).</p>", "Autodiagnóstico (63 pruebas).</p>"), ('data-gview="tests">Pruebas (60)</button>', 'data-gview="tests">Pruebas (63)</button>'),
    ("Anest Assist v1.10 · Anestesiología (México) · Caché <code>anest-assist-v1.10</code>", "Anest Assist v1.11 · Anestesiología (México) · Caché <code>anest-assist-v1.11</code>"),
    ('    version: "1.10",', '    version: "1.11",'), ('cacheName: "anest-assist-v1.10",', 'cacheName: "anest-assist-v1.11",'),
    ("· ROL · 60 PRUEBAS", "· ROL · 63 PRUEBAS"), ("PRODID:-//Anest Assist v1.10//ES-MX//EN", "PRODID:-//Anest Assist v1.11//ES-MX//EN"),
    ("DETERMINÍSTICO (60 PRUEBAS)", "DETERMINÍSTICO (63 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.10'\", ANEST_CFG.cacheName === \"anest-assist-v1.10\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.11'\", ANEST_CFG.cacheName === \"anest-assist-v1.11\");"),
    ('ANEST_CFG.version === "1.10");', 'ANEST_CFG.version === "1.11");'),
])
wr(H, s.replace("\n", "\r\n") if CR else s)
w = rd(W)
CRW = "\r\n" in w
w = w.replace("\r\n", "\n")
w = bump(w, [("Anest Assist v1.10", "Anest Assist v1.11"), ('const CACHE_NAME = "anest-assist-v1.10";', 'const CACHE_NAME = "anest-assist-v1.11";')])
wr(W, w.replace("\n", "\r\n") if CRW else w)
print("ok anest v1.11 (63 pruebas)")
