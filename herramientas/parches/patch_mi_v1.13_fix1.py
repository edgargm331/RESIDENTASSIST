# MI Assist v1.13 fix1 (sin subir version): correcciones a criterios CAD/EHH (fila 55) y metformina TFG 30-44 en Alta cronicos.
# 61 -> 64 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT

H = os.path.join(ROOT, "apps", "mi", "index.html")
s = rd(H)


def R(s, a, b, n=1):
    return rep(s, eol(s, a), eol(s, b), n)


# contadores
for a, b in [("Autodiagnóstico determinístico (61 pruebas)", "Autodiagnóstico determinístico (64 pruebas)"),
             ("Ejecutar pruebas (61)", "Ejecutar pruebas (64)"),
             ("& 61 PRUEBAS", "& 64 PRUEBAS"),
             ("// 61 Pruebas Determinísticas", "// 64 Pruebas Determinísticas")]:
    s = R(s, a, b)

# 1 y 2: HTML
s = R(s, 'id="cad-cet" checked />', 'id="cad-cet" />')
s = R(s,
 '''                <label class="check-pill danger-pill"><input type="checkbox" class="cad-in" id="cad-estup" /> Estupor / coma</label>''',
 '''                <label class="check-pill"><input type="checkbox" class="cad-in" id="cad-dm" /> DM conocida o uso de iSGLT2</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="cad-in" id="cad-estup" /> Estupor / coma</label>''')

# computeCad
s = R(s, "function computeCad(glu, ph, hco3, k, na, peso, cet, estup) {", "function computeCad(glu, ph, hco3, k, na, peso, cet, estup, dm) {")
s = R(s,
 '''        let dx = "Hiperglucemia simple", cls = "ok";
        if (glu >= 600 && osmEf !== null && osmEf > 300 && !cet && (!Number.isFinite(ph) || ph >= 7.30) && (!Number.isFinite(hco3) || hco3 >= 15)) {
          dx = "Estado Hiperosmolar Hiperglucémico (EHH)"; cls = "danger";
        } else if (glu >= 200 && cet && ((Number.isFinite(ph) && ph < 7.30) || (Number.isFinite(hco3) && hco3 < 18))) {
          cls = "danger";
          if (ph < 7.0 || hco3 < 10 || estup) dx = "CAD GRAVE (UCI)";''',
 '''        let dx = "Hiperglucemia simple", cls = "ok", ehh = false;
        const acid = (Number.isFinite(ph) && ph < 7.30) || (Number.isFinite(hco3) && hco3 < 18);
        const hiperosm = glu >= 600 && osmEf !== null && osmEf > 300;
        const noAcid = (!Number.isFinite(ph) || ph >= 7.30) && (!Number.isFinite(hco3) || hco3 >= 15);
        const cadCrit = (glu >= 200 || !!dm) && !!cet && acid;
        if (cadCrit && hiperosm) {
          dx = "CAD con hiperosmolaridad (estado mixto)"; cls = "danger";
        } else if (hiperosm && !cet && noAcid) {
          dx = "Estado Hiperosmolar Hiperglucémico (EHH)"; cls = "danger"; ehh = true;
        } else if (hiperosm && cet && noAcid) {
          dx = "EHH con cetosis: descartar estado mixto (medir BHB)"; cls = "danger"; ehh = true;
        } else if (cadCrit) {
          cls = "danger";
          if (ph < 7.0 || hco3 < 10 || estup) dx = "CAD GRAVE (UCI)";''')
s = R(s,
 '''        } else if (glu >= 250) { cls = "warn"; dx = "Hiperglucemia severa (descartar cetosis/osmolaridad)"; }''',
 '''        } else if (cet && acid && glu < 200 && !dm) {
          cls = "danger"; dx = "Cetoacidosis con glucosa < 200: si hay DM conocida o iSGLT2, es CAD euglucémica";
        } else if (glu >= 250) { cls = "warn"; dx = "Hiperglucemia severa (descartar cetosis/osmolaridad)"; }''')
s = R(s, "return { dx, cls, osmEf, blockIns, insRate, k };", "return { dx, cls, osmEf, blockIns, insRate, k, ehh };")
s = R(s, '$("cad-cet").checked, $("cad-estup").checked);', '$("cad-cet").checked, $("cad-estup").checked, $("cad-dm").checked);')
s = R(s,
 '''(r.insRate ? "<strong>" + r.insRate + " UI/h</strong> (0.1 UI/kg/h)" : "0.1 UI/kg/h") + " (en EHH 0.05 UI/kg/h tras reposición hídrica inicial).");''',
 '''(r.ehh ? "0.05 UI/kg/h tras reposición hídrica inicial" + (r.insRate ? " (<strong>" + (r.insRate / 2).toFixed(1) + " UI/h</strong>)" : "") + "." : (r.insRate ? "<strong>" + r.insRate + " UI/h</strong> (0.1 UI/kg/h)" : "0.1 UI/kg/h") + " (en EHH 0.05 UI/kg/h tras reposición hídrica inicial)."));''')

# 3: metformina
s = R(s,
 '''        else if (tfg >= 30) items.push(it("metformina", 1, 24, 30, "con alimentos; solo si ya la tomaba (máx. 1,000 mg/día con TFG 30–44; no iniciar)"));
''', "")
s = R(s,
 '''(PA <130/80, HbA1c <7 %, LDL según riesgo CV).\\n• Verificar función renal y K⁺ en 1–2 semanas si se iniciaron IECA/ARA-II/ARM/iSGLT2.";''',
 '''(PA <130/80, HbA1c <7 %, LDL según riesgo CV).\\n• Verificar función renal y K⁺ en 1–2 semanas si se iniciaron IECA/ARA-II/ARM/iSGLT2." + (tfg >= 30 && tfg < 45 ? "\\n• Metformina: si ya la tomaba, máximo 1,000 mg/día; no iniciar con TFG 30–44 (FDA 2016, KDIGO 2022)." : "");''')

# pruebas existentes
s = R(s, '!computeCad(720, 7.36, 20, 4.2, 150, 70, true, false).dx.includes("EHH")',
         'computeCad(720, 7.36, 20, 4.2, 150, 70, true, false).dx.includes("con cetosis")')
s = R(s, "glucosa 210 cuenta (≥200); glucosa 150 no\"", "glucosa 210 cuenta (≥200)\"")
s = R(s, '&& !computeCad(150, 7.20, 12, 4.2, 132, 70, true, false).dx.includes("CAD") && !computeCad(420, 7.35, 20',
         '&& !computeCad(420, 7.35, 20')
s = R(s, "Alta crónicos con TFG 40 da metformina 1 vez al día", "Alta crónicos con TFG 40 no prellena metformina y trae la nota")
s = R(s, '''(() => { const mt = buildProtocolData("alta", { tfg: 40 }).items.find((i) => i.key === "metformina"); return !!mt && mt.freq === 24; })()''',
 '''(() => { const d = buildProtocolData("alta", { tfg: 40 }); return !d.items.some((i) => i.key === "metformina") && d.guide.includes("Metformina: si ya la tomaba, máximo 1,000 mg/día") && buildProtocolData("alta", { tfg: 50 }).items.some((i) => i.key === "metformina"); })()''')

# pruebas nuevas
s = R(s, '''          ["CAD dosis insulina IV 70 kg = 7.0 UI/h"''',
 '''          ["v1.13 fix1 EHH clásico: con valores de fábrica (cetonas sin marcar) se reconoce; con cetonas positivas y sin acidosis es «EHH con cetosis» en rojo, nunca hiperglucemia amarilla", () => { const a = computeCad(720, 7.36, 20, 4.2, 150, 70, false, false); const b = computeCad(720, 7.36, 20, 4.2, 150, 70, true, false); return a.dx.includes("Hiperosmolar") && a.cls === "danger" && b.dx.includes("EHH con cetosis") && b.cls === "danger" && !document.getElementById("cad-cet").checked; }],
          ["v1.13 fix1 estado mixto: cetonas + acidosis + glucosa ≥600 + osm >300 es «CAD con hiperosmolaridad (estado mixto)» en rojo", () => { const r = computeCad(720, 7.10, 10, 4.2, 150, 70, true, false); return r.dx.includes("estado mixto") && r.cls === "danger"; }],
          ["v1.13 fix1 CAD euglucémica: glucosa 150 + cetonas + pH 7.10 con DM/iSGLT2 es CAD; sin la casilla es aviso rojo, nunca «Hiperglucemia simple»", () => { const a = computeCad(150, 7.10, 12, 4.2, 132, 70, true, false, true); const b = computeCad(150, 7.10, 12, 4.2, 132, 70, true, false, false); return a.dx.includes("CAD") && a.cls === "danger" && b.cls === "danger" && b.dx.includes("glucosa < 200") && !b.dx.includes("Hiperglucemia simple"); }],
          ["CAD dosis insulina IV 70 kg = 7.0 UI/h"''')

wr(H, s)
print("ok")
