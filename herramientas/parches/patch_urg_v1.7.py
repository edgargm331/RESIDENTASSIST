#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Urg Assist v1.7: adrenalina IM en anafilaxia con tope pediatrico 0.3 mg (< 12 anos).
Aprobado por escrito por el medico el 5 dic 2026 (WAO 2020). Uso: patch_urg_v1.7.py <repo>"""
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def load(p):
    b = p.read_bytes().decode("utf-8")
    assert b.count("\r\n") == b.count("\n"), "se esperaba CRLF puro"
    return b.replace("\r\n", "\n")  # se trabaja en LF y se restaura CRLF al guardar
def save(p, s):
    p.write_bytes(s.replace("\n", "\r\n").encode("utf-8"))
p = root / "apps" / "urg" / "index.html"
h = load(p)
def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"urg v1.7: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

# versión
rep("Urg Assist v1.6 · Motor determinístico offline", "Urg Assist v1.7 · Motor determinístico offline")
rep("<div><strong>Urg Assist v1.6</strong> ·", "<div><strong>Urg Assist v1.7</strong> ·")
rep('<span class="ver-chip">Urg v1.6</span>', '<span class="ver-chip">Urg v1.7</span>')
rep('var APP_VERSION = "1.6.0";', 'var APP_VERSION = "1.7.0";')
# contador
rep("<!-- Suite de 58 pruebas determinísticas -->", "<!-- Suite de 59 pruebas determinísticas -->")
rep("Determinístico (58 pruebas)</h4>", "Determinístico (59 pruebas)</h4>")
rep("11. SUITE DE 58 PRUEBAS DETERMINÍSTICAS", "11. SUITE DE 59 PRUEBAS DETERMINÍSTICAS")

# clínico
rep('''<option value="ped">Pediátrico (&lt; 50 kg · 0.01 mg/kg)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
              </label>
            </div>''', '''<option value="ped">Pediátrico (&lt; 50 kg · 0.01 mg/kg)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
              </label>
              <label class="field">Edad (años, opcional)
                <input type="number" id="ana-age" value="" min="0" max="120" step="1" placeholder="Sin edad: se usa el peso" />
              </label>
            </div>''')
rep('''  function calcAnaPure(weight, group, onBb, refractory) {
    var w = Math.max(3, num(weight, 70));
    var isPed = group === "ped" || w < 50;
    var epiMg = isPed ? Math.min(0.5, round(w * 0.01, 2)) : 0.5;''', '''  function calcAnaPure(weight, group, onBb, refractory, age) {
    var w = Math.max(3, num(weight, 70));
    var isPed = group === "ped" || w < 50;
    var hasAge = age !== undefined && age !== null && String(age).trim() !== "" && isFinite(Number(age)) && Number(age) >= 0;
    /* Tope: 0.3 mg en < 12 años (sin edad: < 30 kg); 0.5 mg en >= 12 años o adultos (WAO 2020; criterio del médico, 5 dic 2026) */
    var capMg = hasAge ? (Number(age) < 12 ? 0.3 : 0.5) : (w < 30 ? 0.3 : 0.5);
    var epiMg = isPed ? Math.min(capMg, round(w * 0.01, 2)) : capMg;''')
rep('$("ana-group").value, $("ana-bb").checked, $("ana-refr").checked);', '$("ana-group").value, $("ana-bb").checked, $("ana-refr").checked, $("ana-age").value);')
rep('["ana-weight", "ana-group", "ana-bb", "ana-refr"]', '["ana-weight", "ana-group", "ana-age", "ana-bb", "ana-refr"]')
rep('Ref.: WAO Anaphylaxis Guidance 2020 / EAACI · Nunca', 'Ref.: WAO Anaphylaxis Guidance 2020 / EAACI · Adrenalina IM 0.01 mg/kg, tope pediátrico 0.3 mg (WAO 2020; criterio del médico, 5 dic 2026), 0.5 mg en ≥ 12 años o adultos · Nunca')

# prueba 59
rep('''    var passed = results.filter(function (r) { return r.pass; }).length;
    var summary = $("selftest-summary");''', '''    /* 59: v1.7 · adrenalina IM con tope pediátrico 0.3 mg (ES5) */
    var ok59 = false, d59 = "";
    try {
      var a40a = calcAnaPure(40, "adulto", false, false, 10).epiMg;
      var a40b = calcAnaPure(40, "adulto", false, false, 14).epiMg;
      var a60 = calcAnaPure(60, "adulto", false, false, 35).epiMg;
      var a20 = calcAnaPure(20, "ped", false, false, "").epiMg;
      ok59 = a40a === 0.3 && a40b === 0.4 && a60 === 0.5 && a20 === 0.2;
      d59 = "40 kg/10 a " + a40a + ", 40 kg/14 a " + a40b + ", 60 kg adulto " + a60 + ", 20 kg sin edad " + a20;
    } catch (e59) { d59 = String(e59 && e59.message || e59); }
    check("59. v1.7: adrenalina IM anafilaxia con tope 0.3 mg en < 12 años (40 kg/10 a = 0.3; 40 kg/14 a = 0.4; 60 kg adulto = 0.5; 20 kg sin edad = 0.2)", ok59, d59);

    var passed = results.filter(function (r) { return r.pass; }).length;
    var summary = $("selftest-summary");''')
save(p, h)

s = root / "apps" / "urg" / "sw.js"
t = load(s)
assert t.count("Urg Assist v1.6 —") == 1 and t.count('"urg-assist-v1.6"') == 1
t = t.replace("Urg Assist v1.6 —", "Urg Assist v1.7 —").replace('"urg-assist-v1.6"', '"urg-assist-v1.7"')
save(s, t)
print("OK")
