# Anest v1.11 · corrección 1 (sin subir versión). Filas 60 y 61 de DECISIONES-MEDICO.
# 1) Apixabán 2.5 mg: etiqueta PROFILÁCTICO + nota FA = dosis alta; etiquetas de rivaroxabán/edoxabán.
# 2) Fuentes: cifras de resúmenes secundarios (PMID 39880411).
# 3) Edad/talla vacías o 0 no activan sinDevine; aviso de captura.
# 4) Ventilación con peso real si sinDevine.
# 5) Aviso pediátrico ampliado (fórmulas de inductores sin cambio).
# 6) Pruebas 64-66 (63 -> 66).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT

H = os.path.join(ROOT, "apps", "anest", "index.html")
s = rd(H)

# --- 3 y 5: aviso y sinDevine en calcPesosInduccion ---
AV_OLD = 'const AVISO_SIN_DEVINE = "Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.)";'
AV_NEW = ('const AVISO_SIN_DEVINE = "Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.). Los rangos de inductores (propofol, etomidato, ketamina, midazolam, fentanilo) son de adulto, no validados en pediatría.";\n'
          '  const AVISO_FALTA_DATO = "Capture edad y talla para confirmar el peso de cálculo";')
s = rep(s, AV_OLD, eol(s, AV_NEW))

s = rep(s, "    const sinDevine = edad < 18 || talla < 152;\n".replace("\n", "\r\n" if "\r\n" in s else "\n"),
        eol(s, "    // Vacío o 0 no cuentan como < 18 ni < 152 (Number(\"\") = 0): solo edad > 0 y < 18, o talla > 0 y < 152.\n"
               "    const sinDevine = (edad > 0 && edad < 18) || (talla > 0 && talla < 152);\n"
               "    const faltaDato = !(edad > 0) || !(talla > 0);\n"))
s = rep(s, 'sinDevine, aviso: sinDevine ? AVISO_SIN_DEVINE : "", drugs };',
        'sinDevine, faltaDato, aviso: sinDevine ? AVISO_SIN_DEVINE : (faltaDato ? AVISO_FALTA_DATO : ""), drugs };')

# avisos visibles también cuando solo falta capturar
s = rep(s, '$("cp-out").innerHTML = (r.sinDevine ? `<div class="res-box warn"', '$("cp-out").innerHTML = (r.aviso ? `<div class="res-box warn"')
s = rep(s, 'st.innerHTML = (pCalc.sinDevine ? `<div class="res-box warn"', 'st.innerHTML = (pCalc.aviso ? `<div class="res-box warn"')
s = rep(s, '${pC.sinDevine ? pC.aviso + "\\n" : ""}', '${pC.aviso ? pC.aviso + "\\n" : ""}')

# --- 4: ventilación ---
s = rep(s, 'function calcVentilacion({ sexo = "M", talla = 170, vtMlKg = 7,', 'function calcVentilacion({ sexo = "M", talla = 170, edad = 45, peso = 0, vtMlKg = 7,')
s = rep(s, "    talla = Number(talla); vtMlKg = Number(vtMlKg); peep",
        "    talla = Number(talla); edad = Number(edad); peso = Number(peso); vtMlKg = Number(vtMlKg); peep")
s = rep(s, '    const pbw = Math.max((sexo === "F" ? 45.5 : 50) + 0.91 * (talla - 152.4), 10);\r\n    const vtMl = pbw * vtMlKg;'.replace("\r\n", "\r\n" if "\r\n" in s else "\n"),
        eol(s, '    // Fila 60: con edad < 18 años o talla < 152 cm se usa el peso real; vacío o 0 no activan.\n'
               '    const sinDevine = (edad > 0 && edad < 18) || (talla > 0 && talla < 152);\n'
               '    const faltaDato = !(edad > 0) || !(talla > 0);\n'
               '    const pbw = sinDevine && peso > 0 ? peso : Math.max((sexo === "F" ? 45.5 : 50) + 0.91 * (talla - 152.4), 10);\n'
               '    const vtMl = pbw * vtMlKg;'))
s = rep(s, "return { pbw: rnd(pbw, 1), vtMl: rnd(vtMl, 0),",
        'return { sinDevine, faltaDato, aviso: sinDevine ? AVISO_SIN_DEVINE : (faltaDato ? AVISO_FALTA_DATO : ""), pbw: rnd(pbw, 1), vtMl: rnd(vtMl, 0),')
s = rep(s, 'const r = calcVentilacion({ sexo: $("vt-sexo").value, talla: $("vt-talla").value, vtMlKg:',
        'const r = calcVentilacion({ sexo: $("vt-sexo").value, talla: $("vt-talla").value, edad: px.edad, peso: px.peso, vtMlKg:')
s = rep(s, '$("vt-out").innerHTML = `<div class="kpi-grid">',
        '$("vt-out").innerHTML = (r.aviso ? `<div class="res-box warn" style="font-size:13px;margin-bottom:8px"><strong>${esc(r.aviso)}</strong></div>` : "") + `<div class="kpi-grid">')

# --- 1: apixabán / rivaroxabán / edoxabán ---
FA = " 2.5 mg c/12 h por FA (dosis reducida por edad, peso o creatinina) = dosis alta: ≥ 72 h."
s = rep(s, 'nombre: "Rivaroxabán dosis alta (DOAC anti-Xa)"', 'nombre: "Rivaroxabán dosis alta (15–20 mg/día)"')
s = rep(s, 'nombre: "Rivaroxabán dosis baja (10 mg/día)"', 'nombre: "Rivaroxabán dosis baja (10 mg/día profiláctico; DCr < 15: no aplica)"')
s = rep(s, 'nombre: "Edoxabán dosis alta (DOAC anti-Xa)"', 'nombre: "Edoxabán (30–60 mg/día; siempre dosis alta)"')
s = rep(s, 'nombre: "Apixabán dosis baja (2.5 mg c/12 h)"', 'nombre: "Apixabán 2.5 mg c/12 h PROFILÁCTICO (tromboprofilaxis)"')
s = rep(s, 'nombre: "Apixabán dosis alta (DOAC anti-Xa)", pre: "≥ 72 h (3 días)", postCat: "≥ 24 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa."',
        'nombre: "Apixabán dosis alta (≥ 5 mg c/12 h; DOAC anti-Xa)", pre: "≥ 72 h (3 días)", postCat: "≥ 24 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa.' + FA + '"')
s = rep(s, 'pre: "≥ 36 h", postCat: "≥ 6 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa."',
        'pre: "≥ 36 h", postCat: "≥ 6 h tras la punción o el retiro del catéter", cat: "NO mantener catéter", nota: "En ERC avanzada considerar anti-Xa. Solo para tromboprofilaxis;' + FA + '"')

# --- 2: fuentes ---
s = rep(s, "ASRA 5.ª ed. (Kopp, RAPM 2025); las demás filas,",
        "ASRA 5.ª ed. (Kopp, RAPM 2025) — cifras de resúmenes secundarios; verificar en el original (PMID 39880411); las demás filas,")

# --- pruebas: actualizar 61 y agregar 64-66 ---
s = rep(s, 'k.aviso === "Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.)" &&',
        'k.aviso.indexOf("Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.).") === 0 && k.aviso.indexOf("no validados en pediatría") > 0 &&')
NEW_T = '''    t("64. v1.11 fix1: adulto con edad y talla vacías no activa el peso real (sin aviso pediátrico; rocuronio por IBW de siempre) y muestra «Capture edad y talla»; con edad y talla capturadas no hay aviso", (function () {
      const v = calcPesosInduccion({ sexo: "M", peso: 80, talla: "", edad: "" });
      const v2 = calcPesosInduccion({ sexo: "M", peso: 80, talla: 175, edad: "" });
      const ok = calcPesosInduccion({ sexo: "M", peso: 80, talla: 175, edad: 40 });
      const roc = (r) => r.drugs.find((d) => d.nombre === "Rocuronio (estándar)");
      return v.sinDevine === false && v.aviso === "Capture edad y talla para confirmar el peso de cálculo" && v.aviso.indexOf("Pediatría") < 0 && v.ibw === 10 &&
        v2.sinDevine === false && Math.abs(v2.ibw - 70.6) < 0.2 && Math.abs(roc(v2).lo - 42.3) < 0.11 && v2.aviso.indexOf("Capture") === 0 && ok.aviso === "";
    })());
    t("65. v1.11 fix1: ventilación de niño de 20 kg y 110 cm calcula Vt con 20 kg (7 mL/kg = 140 mL) y avisa; adulto sin cambio (170 cm: 462 mL)", (function () {
      const n = calcVentilacion({ sexo: "M", talla: 110, edad: 6, peso: 20, vtMlKg: 7 });
      const a = calcVentilacion({ sexo: "M", talla: 170, edad: 45, peso: 75, vtMlKg: 7 });
      return n.sinDevine === true && n.pbw === 20 && n.vtMl === 140 && n.aviso.indexOf("no validados en pediatría") > 0 && a.sinDevine === false && a.vtMl === 462 && a.aviso === "";
    })());
    t("66. v1.11 fix1: apixabán 2.5 mg c/12 h rotulado PROFILÁCTICO y la nota de FA (dosis reducida = dosis alta ≥ 72 h) en filas alta y baja; etiquetas de rivaroxabán y edoxabán", (function () {
      const A = ASRA_DRUGS;
      return A.apixaban_baja.nombre.indexOf("PROFILÁCTICO (tromboprofilaxis)") >= 0 && A.apixaban.nota.indexOf("por FA") >= 0 && A.apixaban.nota.indexOf("≥ 72 h") >= 0 &&
        A.apixaban_baja.nota.indexOf("por FA") >= 0 && A.apixaban_baja.nota.indexOf("dosis alta") >= 0 && A.rivaroxaban.nombre.indexOf("15–20 mg/día") >= 0 &&
        A.rivaroxaban_baja.nombre.indexOf("DCr < 15: no aplica") >= 0 && A.edoxaban.nombre.indexOf("siempre dosis alta") >= 0;
    })());
    return res;
'''
s = rep(s, eol(s, "    return res;\n"), eol(s, NEW_T))

# --- contador 63 -> 66 ---
s = rep(s, "Autodiagnóstico (63 pruebas)", "Autodiagnóstico (66 pruebas)")
s = rep(s, "Pruebas (63)</button>", "Pruebas (66)</button>")
s = rep(s, "· 63 PRUEBAS", "· 66 PRUEBAS")
s = rep(s, "(63 PRUEBAS)", "(66 PRUEBAS)")

wr(H, s)
print("ok anest v1.11 fix1 (66 pruebas)")
