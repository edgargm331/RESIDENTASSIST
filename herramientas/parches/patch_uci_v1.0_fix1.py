# UCI Assist v1.0 (fix1): correcciones de la auditoría clínica. Misma versión (v1.0). 72 -> 75 pruebas.
# Se corre DESPUÉS de build_uci_v10.py (el build deja v1.0 base; este script aplica las correcciones).
import io
P = r"C:\Users\52445\residentassist\apps\uci\index.html"
with io.open(P, encoding="utf-8", newline="") as f: s = f.read()
def rep(old, new, n):
    global s
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:90]); s = s.replace(old, new)

# 1. Pb: botón Bajío + aviso con Pb 760
rep('<input type="number" id="sd-pb" inputmode="decimal" step="1" placeholder="" value="760" /></label></div>',
    '<input type="number" id="sd-pb" inputmode="decimal" step="1" placeholder="" value="760" /></label></div><button type="button" class="btn btn-secondary btn-sm" id="sd-pb-bajio">Bajío ≈ 610</button>', 1)
rep('        if (r.berlin) l.push("Berlín 2012',
    '        if (r.pbNivelMar) l.push("Pb 760 = nivel del mar. En el Bajío (~1,800 m) la Pb es ≈ 610 mmHg: ajústela para corregir el P/F.");\n        if (r.berlin) l.push("Berlín 2012', 1)
rep('berlin: null, aplica:', 'berlin: null, pbNivelMar: pb === 760, pronoInfo: false, aplica:', 1)
rep('      $("sp-choque").addEventListener("change", tickSepsis);',
    '      $("sp-choque").addEventListener("change", tickSepsis);\n      $("sd-pb-bajio").addEventListener("click", () => { const e = $("sd-pb"); e.value = 610; e.dispatchEvent(new Event("input", { bubbles: true })); calcSdra(); });', 1)

# 2. Prono con P/F crudo (PROSEVA); informativo si solo el corregido < 150
rep('r.prono = invasiva && r.metrica === "pf" && r.pfc < 150 && fio >= 0.6 && peepOk;',
    'r.prono = invasiva && r.metrica === "pf" && r.pf < 150 && fio >= 0.6 && peepOk;\n        r.pronoInfo = invasiva && r.metrica === "pf" && r.pf >= 150 && r.pfc < 150 && fio >= 0.6 && peepOk;', 1)
rep('<strong>Prono ≥ 16 h al día</strong>: P/F &lt; 150 con FiO₂ ≥ 0.6 y PEEP ≥ 5."); }',
    '<strong>Prono ≥ 16 h al día</strong>: P/F crudo &lt; 150 con FiO₂ ≥ 0.6 y PEEP ≥ 5 (PROSEVA, Guérin, NEJM 2013)."); }\n        else if (r.pronoInfo) l.push("Información: con P/F corregido por altitud sería &lt; 150; PROSEVA usó P/F crudo (POR PRECISAR).");', 1)

# 3. Nutrición: 70 % de días 1-3 solo sin obesidad
rep('const fase = o.fase === 1 ? 0.7 : 1;', 'const fase = o.fase === 1 && !(fin(im) && im >= 30) ? 0.7 : 1;', 1)
rep('ASPEN/SCCM 2022 (Compher et al., JPEN 2022); ESPEN 2023',
    'ASPEN/SCCM 2022 (Compher et al., JPEN 2022); McClave, JPEN 2016 (ASPEN/SCCM): regla de obesidad y sin reducción al 70 % de los días 1–3 en obesidad; ESPEN 2023', 1)

# 4. Vasopresina con ne >= 0.25 sin tope
rep('vaso: ne >= 0.25 && ne <= 0.5, hidro', 'vaso: ne >= 0.25, hidro', 1)
rep('"<strong>Noradrenalina 0.25–0.5 mcg/kg/min:</strong> valora agregar vasopresina."', '"<strong>Noradrenalina ≥ 0.25 mcg/kg/min:</strong> valora agregar vasopresina."', 1)
rep('vasopresina entre 0.25 y 0.5;', 'vasopresina desde 0.25 sin tope;', 1)
rep('computeSepsis({ peso: 70, ne: 0.6 }).vaso === false', 'computeSepsis({ peso: 70, ne: 0.6 }).vaso === true && computeSepsis({ peso: 70, ne: 0.24 }).vaso === false', 1)

# 5. Privacidad: aviso visible en la vista previa
rep('el nombre, el folio y la línea «Elabora» no viajan.</p>\';',
    'el nombre, el folio y la línea «Elabora» no viajan.</p>\';\n            h += \'<div class="alert warn">Revise que no haya datos identificables (cama, nombre, expediente) antes de enviar.</div>\';', 1)

# 6. Fuente de Sepsis
rep('dependen del antibiograma local. Marco nacional: GPC IMSS de sepsis y choque séptico en el adulto (clave y año: POR PRECISAR).',
    'dependen del antibiograma local. Marco nacional: GPC IMSS-084-08 Sepsis grave y choque séptico en el adulto (2009; anterior a SSC 2021).', 1)

# Pruebas nuevas (3)
nuevas = '''          ["SDRA: prono por P/F crudo (PROSEVA); si solo el corregido < 150 es informativo; Pb 760 avisa nivel del mar", () => { const f = (pao2, pb) => computeSdra({ pao2, fio2: 0.8, peep: 10, modo: "vmi", pb }); return f(110, 760).prono === true && f(110, 760).pbNivelMar === true && f(130, 610).prono === false && f(130, 610).pronoInfo === true && f(130, 610).pbNivelMar === false && f(100, 610).prono === true && f(100, 610).pronoInfo === false; }],
          ["Nutrición: el 70 % de los días 1–3 aplica sin obesidad y no con obesidad (McClave 2016)", () => computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 1 }).fase === 0.7 && computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 1 }).fase === 1 && computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 1 }).kMax === 1470 && computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 2 }).fase === 1],
          ["Privacidad: «cama 7» (distinta del folio) pasa por la vista previa obligatoria con aviso visible de datos identificables", () => {
            const r = aiPrepare(["Paciente en cama 7, TA 100/60"]); if (!r) return false;
            const llega = r.text.join(" ").toLowerCase().indexOf("cama 7") !== -1;
            const obligatoria = Array.from(document.scripts).some((sc) => sc.textContent.indexOf("await aiPre" + "view(prep)") !== -1);
            const p = aiPreview(r), t = $("ai-preview-body").textContent; $("btn-ai-preview-cancel").click();
            const aviso = t.indexOf("datos identificables") !== -1;
            /* Si «cama 7» llega al texto, solo la vista previa con aviso lo detiene; el borrado automático queda para RACore 1.2. */
            return obligatoria && aviso && (!llega || aviso);
          }],
'''
rep('          ["Sepsis: el cronómetro de la hora cero marca h:min"', nuevas + '          ["Sepsis: el cronómetro de la hora cero marca h:min"', 1)

# Contador 72 -> 75
rep('Autodiagnóstico determinístico (72 pruebas)', 'Autodiagnóstico determinístico (75 pruebas)', 1)
rep('Ejecutar pruebas (72)', 'Ejecutar pruebas (75)', 1)
rep('& 72 PRUEBAS', '& 75 PRUEBAS', 1)
rep('// 72 pruebas determinísticas reales', '// 75 pruebas determinísticas reales', 1)
with io.open(P, "w", encoding="utf-8", newline="") as f: f.write(s)
print("ok")
