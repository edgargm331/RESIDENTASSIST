# Anest Assist v1.15 (correcciones de revisión, misma versión): 71 -> 72 pruebas.
#  1) Fila 70: aviso de lidocaína IV > 1.5 mg/kg/h por PESO IDEAL (IBW), no por peso real.
#  2) Tramadol sin edad o sin TFG: aviso fijo con los límites.
#  3) Citas: tramadol «ficha técnica; Beers 2023», DAS 2025, ERAS Society año POR PRECISAR.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep

H = os.path.join(ROOT, "apps", "anest", "index.html")
s = rd(H)

# 1) lidocaína por IBW
s = rep(s, 'function calcBombaTIVA({ drugKey = "propofol", mode = "dose_to_ml", peso = 70, concMcgMl = 10000, value = 100 }) {',
        'function calcBombaTIVA({ drugKey = "propofol", mode = "dose_to_ml", peso = 70, concMcgMl = 10000, value = 100, pesoIdeal = null }) {')
s = rep(s, 'const avisoLido = drugKey === "lidocaina" && rnd(mgPorHora / peso, 3) > LIDO_MAX_MG_KG_H;',
        '// v1.15 (fix2): el tope de 1.5 mg/kg/h de lidocaína se evalúa por PESO IDEAL (Foo, Anaesthesia 2021)\n    const pesoLido = Number(pesoIdeal) > 0 ? Number(pesoIdeal) : peso;\n    const avisoLido = drugKey === "lidocaina" && rnd(mgPorHora / pesoLido, 3) > LIDO_MAX_MG_KG_H;')
s = rep(s, '<div class="field"><label>Peso de cálculo (kg)</label><input id="ct-peso" type="number" step="0.1" value="${px.peso}"/></div>\n          <div class="field"><label>Concentración (mcg/mL)</label><input id="ct-conc"',
        '<div class="field"><label id="ct-peso-lbl">Peso de cálculo (kg)</label><input id="ct-peso" type="number" step="0.1" value="${px.peso}"/></div>\n          <div class="field"><label>Concentración (mcg/mL)</label><input id="ct-conc"')
s = rep(s, '''      const syncDrug = () => {
        const d = TIVA_DRUGS[$("ct-drug").value];
        $("ct-conc").value = d.concDefault;''',
'''      const ibwPx = () => { const r = calcPesosInduccion({ sexo: px.sexo, peso: px.peso, talla: px.talla, edad: px.edad }); return (Number(px.talla) > 0 && r.ibw > 0) ? r.ibw : null; };
      const syncDrug = () => {
        const d = TIVA_DRUGS[$("ct-drug").value];
        $("ct-conc").value = d.concDefault;
        const esLido = $("ct-drug").value === "lidocaina", ib = esLido ? ibwPx() : null;
        $("ct-peso").value = ib || px.peso;''')
s = rep(s, '''        $("ct-val-lbl").textContent = mode === "dose_to_ml" ? `Dosis objetivo (${d.unit})` : "Velocidad de bomba (mL/h)";
        const r = calcBombaTIVA({ drugKey: $("ct-drug").value, mode, peso: $("ct-peso").value, concMcgMl: $("ct-conc").value, value: $("ct-val").value });''',
'''        $("ct-val-lbl").textContent = mode === "dose_to_ml" ? `Dosis objetivo (${d.unit})` : "Velocidad de bomba (mL/h)";
        const esLido = $("ct-drug").value === "lidocaina", ib = esLido ? ibwPx() : null;
        $("ct-peso-lbl").textContent = esLido ? "Peso ideal (lidocaína, Foo 2021) (kg)" : "Peso de cálculo (kg)";
        const r = calcBombaTIVA({ drugKey: $("ct-drug").value, mode, peso: $("ct-peso").value, concMcgMl: $("ct-conc").value, value: $("ct-val").value, pesoIdeal: ib });''')

# 2) tramadol sin edad o sin TFG
s = rep(s, '''          alerts.push({ sev: "warn", msg: `EDAD > 75 AÑOS: Tramadol máx. 300 mg/día (Beers 2023).` });
        }
''', '''          alerts.push({ sev: "warn", msg: `EDAD > 75 AÑOS: Tramadol máx. 300 mg/día (ficha técnica; Beers 2023).` });
        }
        if (edadN === null || gfr === null || !Number.isFinite(Number(gfr))) {
          alerts.push({ sev: "warn", msg: TRAMADOL_FALTA_DATO });
        }
''')
s = rep(s, 'Tramadol c/12 h, máx. 200 mg/día (Beers 2023).', 'Tramadol c/12 h, máx. 200 mg/día (ficha técnica; Beers 2023).')
s = rep(s, '  function validateRxSelection(', '  const TRAMADOL_FALTA_DATO = "Capture edad y TFG: > 75 años máx. 300 mg/día; TFG < 30 c/12 h máx. 200 mg/día.";\n  function validateRxSelection(')

# 3) citas
s = rep(s, 'DAS Guidelines Br J Anaesth 2015 (Frerk et al.; versión vigente POR PRECISAR)', 'Difficult Airway Society 2025 (Ahmad et al., Br J Anaesth 2025)')
s = rep(s, '(ERAS; ASA 2023)', '(ERAS Society, consenso, año POR PRECISAR; ASA 2023)')

# contador 71 -> 72
for a, b in [('Autodiagnóstico (71 pruebas)', 'Autodiagnóstico (72 pruebas)'), ('Pruebas (71)', 'Pruebas (72)'),
             ('ROL · 71 PRUEBAS', 'ROL · 72 PRUEBAS'), ('DETERMINÍSTICO (71 PRUEBAS)', 'DETERMINÍSTICO (72 PRUEBAS)')]:
    s = rep(s, a, b)

s = rep(s, '    })());\n    return res;\n', '''    })());
    t("72. v1.15 (ajuste): lidocaína IV evalúa 1.5 mg/kg/h por peso ideal, tramadol sin edad/TFG avisa y citas corregidas", (function () {
      const ibw = calcPesosInduccion({ sexo: "M", peso: 120, talla: 170, edad: 40 }).ibw;
      const real = calcBombaTIVA({ drugKey: "lidocaina", mode: "ml_to_dose", peso: 120, concMcgMl: 20000, value: 7.5 });
      const ideal = calcBombaTIVA({ drugKey: "lidocaina", mode: "ml_to_dose", peso: 120, concMcgMl: 20000, value: 7.5, pesoIdeal: ibw });
      const trSin = validateRxSelection({ selectedItems: [{ id: "tramadol", qty: 1 }], gfr: null, edad: null });
      const trCon = validateRxSelection({ selectedItems: [{ id: "tramadol", qty: 1 }], gfr: 80, edad: 40 });
      const falta = (r) => r.alerts.some((x) => x.sev === "warn" && /Capture edad y TFG: > 75 años máx\. 300 mg\/día; TFG < 30 c\/12 h máx\. 200 mg\/día/.test(x.msg));
      return ibw > 65 && ibw < 67 && real.mgPorHora === 150 && real.avisoLido === false && ideal.avisoLido === true &&
        falta(trSin) && !falta(trCon);
    })());
    return res;
''')
wr(H, s)
print("ok")
