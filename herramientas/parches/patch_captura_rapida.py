# -*- coding: utf-8 -*-
"""Captura rápida y sin datos inventados en las 15 especialidades (26 dic 2026)."""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _version_apps import D, A, ROOT, DOCS, version, cambia, uno

ESP = A + ["psiq", "geri", "urg", "tyo", "anest"]

# ------------------------------------------------------------------ 1. Lo común: el módulo en cada app y su estilo
for app in ESP:
    d, w = D("apps/%s/index.html" % app), D("apps/%s/sw.js" % app)
    uno(d, r'(  <script defer src="\.\./\.\./core/ra-ritmo-1\.0\.js" data-ra-app="%s"[^\n]*\n)' % app,
        r'\1  <script defer src="../../core/ra-captura-1.0.js" data-ra-app="%s"></script>\n' % app)
    w.rep('"../../core/ra-ritmo-1.0.js"', '"../../core/ra-ritmo-1.0.js", "../../core/ra-captura-1.0.js"', 1)

D("core/ra-ds-1.0.css").txt = D("core/ra-ds-1.0.css").txt.rstrip("\n") + '''
/* ---------- Captura rápida (core/ra-captura-1.0.js): botón (+) y «Escríbelo todo junto» ---------- */
body .ra-mas {
  position: fixed; right: calc(16px + env(safe-area-inset-right)); bottom: calc(84px + env(safe-area-inset-bottom)); z-index: 61;
  display: inline-flex; align-items: center; justify-content: center; width: 58px; height: 58px; min-height: 0; margin: 0; padding: 0;
  border: 1.5px solid var(--gold); border-radius: 50%; background: var(--card); color: var(--gold-text); cursor: pointer;
  box-shadow: 0 10px 26px rgba(0, 0, 0, 0.32); transition: transform 0.12s ease;
}
body .ra-mas svg { width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 2.4; stroke-linecap: round; }
body .ra-mas:active { transform: scale(0.94); }
body .ra-mas:focus-visible { outline: 3px solid var(--gold-line); outline-offset: 3px; }
body .ra-mas.hidden, html.ra-kb-open .ra-mas { display: none; }
html.ra-con-mas main { padding-bottom: calc(156px + env(safe-area-inset-bottom)); }
@media (min-width: 1080px) {
  body .ra-mas { right: 32px; bottom: 32px; }
  html.ra-con-mas main { padding-bottom: 104px; }
}
body .ra-cap { margin: 0 0 14px; padding: 12px; border: 1px solid var(--gold-line); border-radius: 16px; background: var(--gold-soft); text-align: left; }
body .ra-cap.hidden { display: none; }
body .ra-cap .ra-cap-l { display: block; margin: 0 0 8px; font-size: 14.5px; font-weight: 650; line-height: 1.3; color: var(--text); }
body .ra-cap textarea { display: block; width: 100%; min-height: 72px; margin: 0; padding: 10px 12px; border: 1px solid var(--line-2); border-radius: 12px; background: var(--inset); color: var(--text); font: inherit; font-size: 16px; line-height: 1.4; resize: vertical; }
body .ra-cap .ra-cap-r { margin: 8px 0 0; font-size: 13.5px; font-weight: 400; line-height: 1.45; color: var(--muted); }
body .ra-cap .ra-cap-r.ya { font-weight: 600; color: var(--text); }
body .ra-cap .ra-cap-no { display: block; margin-top: 4px; font-weight: 400; color: var(--gold-text); }
/* En pantalla táctil, una letra menor de 16 px hace que el iPhone acerque la página al tocar el campo */
@media (pointer: coarse) {
  body :is(input:not([type="checkbox"], [type="radio"], [type="range"], [type="file"]), select, textarea):not(.stepper-wrap input) { font-size: 16px; }
}
'''

# ------------------------------------------------------------------ 2. Las diez de la misma plantilla
def resumenes(app):
    """«Enviar a la nota» usa calcSummaries. Si la calculadora queda vacía, su resumen también: antes quedaba el del paciente anterior."""
    d = D("apps/%s/index.html" % app); t = d.txt; hechas = []
    for f in reversed(list(re.finditer(r"^( {4,6})function (\w+)\([^\n]*\) \{\n", t, re.M))):
        fin = t.index("\n" + f.group(1) + "}\n", f.end() - 1); cuerpo = t[f.end():fin]; llaves = []
        for m in re.finditer(r"^( *)[^\n]*?calcSummaries\.(\w+) = ", cuerpo, re.M):
            if (len(m.group(1)) > len(f.group(1)) + 2 or re.match(r" *if ", m.group(0)) or re.search(r"\breturn\b", cuerpo[:m.start()])) and m.group(2) not in llaves: llaves.append(m.group(2))
        if llaves:
            t = t[:f.end()] + f.group(1) + "  " + " ".join("delete calcSummaries.%s;" % k for k in llaves) + "\n" + t[f.end():]; hechas.append(f.group(2))
    assert hechas or app == "radio", app  # Radio arma el resumen al tocar el botón
    d.txt = t; print("   %-8s resúmenes que se vacían: %s" % (app, ", ".join(reversed(hechas)) or "no usa"))


for app in A: resumenes(app)

# Textos que se quedaban del paciente anterior aunque el número ya dijera «--»
d = D("apps/mg/index.html")
d.rep('["ant-imc", "ant-sc", "ant-pi", "ant-tmb", "tile-antro-val"].forEach((id) => $(id).textContent = "--");\n          $("ant-res").innerHTML = ""; return;',
      '["ant-imc", "ant-sc", "ant-pi", "ant-tmb", "tile-antro-val", "ant-badge"].forEach((id) => $(id).textContent = "--");\n          $("ant-cat").textContent = "kg/m²"; $("ant-badge").className = "badge"; $("ant-res").innerHTML = ""; return;')
d.rep('$("docclin-preview").classList.add("hidden");\n          calcSummaries.docclin = "";',
      '$("docclin-preview").textContent = "";\n          $("docclin-preview").classList.add("hidden");\n          calcSummaries.docclin = "";')
D("apps/gyo/index.html").rep('$("iom-badge").textContent = "--"; $("tile-iom-val").textContent = "--"; $("iom-res").innerHTML = ""; return; }',
      '$("iom-badge").textContent = "--"; $("tile-iom-val").textContent = "--"; $("iom-cat").textContent = "--"; $("iom-meta").textContent = "Meta total"; $("iom-res").innerHTML = ""; return; }')
for app in ("mi", "uci"):
    D("apps/%s/index.html" % app).rep('$("tile-gas-val").textContent = "pH --"; $("gas-res").innerHTML = ""; return; }',
        '$("tile-gas-val").textContent = "pH --"; $("gas-ag-raw").textContent = "Normal ≤12"; $("gas-comp-sub").textContent = "Winter / esperada"; $("gas-dd-sub").textContent = "Trastorno mixto"; $("gas-res").innerHTML = ""; return; }')
d = D("apps/mi/index.html")
d.rep('$("ren-alerts").innerHTML = ""; $("tile-ren-val").textContent = "--"; renalState.valid = false; return; }',
      '$("ren-stage").textContent = "KDIGO"; $("ren-fena-sub").textContent = "--"; $("ren-alerts").innerHTML = ""; $("tile-ren-val").textContent = "--"; renalState.valid = false; return; }')
d.rep('$("hep-badge").textContent = "--"; $("tile-hep-val").textContent = "--"; $("hep-res").innerHTML = ""; return; }',
      '$("hep-gasa-sub").textContent = "--"; $("hep-badge").textContent = "--"; $("tile-hep-val").textContent = "--"; $("hep-res").innerHTML = ""; return; }')
D("apps/cx/index.html").rep('$("hep-cp-val").textContent = "--"; $("hep-meld-val").textContent = "--"; $("hep-badge").textContent = "--";',
      '$("hep-cp-val").textContent = "--"; $("hep-cp-sub").textContent = "Mortalidad Qx abd."; $("hep-meld-val").textContent = "--"; $("hep-badge").textContent = "--";')
D("apps/uci/index.html").rep('$("inf-m1-l").textContent = infMode === "dose" ? "mL/h" : d.unit;\n', '$("inf-m1-l").textContent = infMode === "dose" ? "mL/h" : d.unit; $("inf-m1-s").textContent = infMode === "dose" ? "velocidad de bomba" : d.unit;\n')

# Sexo sin capturar: la nota ya no dice «Masculino»
for app, resto in (("mi", ', f.edad ? f.edad + " años" : ""]'), ("pedi", ", formatAgeLabel(f.edad, f.euni)]")):
    D("apps/%s/index.html" % app).rep('[(f.sexo === "F" ? "Femenino" : "Masculino")' + resto, '[f.sexo === "F" ? "Femenino" : f.sexo === "M" ? "Masculino" : ""' + resto, 2)

# MG: el botón dorado de la ficha se cortaba; la barra fija queda como en las otras nueve
D("apps/mg/index.html").rep('''          <button type="button" class="btn btn-secondary" id="btn-ficha-hc"><svg class="ic gold"><use href="#i-file"/></svg>Historia clínica</button>
        </div>
        <div class="btn-row" style="margin-top:4px"><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Solo guardar (sin salir)</button></div>
        <p class="cfg-help">La historia clínica se guarda solo en este teléfono, caduca con la ficha y nunca se envía a la IA.</p>
      </div>
''', '''          <button type="button" class="btn btn-secondary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Solo guardar</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Historia clínica</h4>
        <p class="cfg-help">Se guarda solo en este teléfono, caduca con la ficha y nunca se envía a la IA.</p>
        <div class="btn-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-hc"><svg class="ic gold"><use href="#i-file"/></svg>Guardar y abrir la historia clínica</button></div>
      </div>
''')

# ------------------------------------------------------------------ 3. Pediatría: los números de ejemplo (12 kg, 24 meses) no son del paciente; sin peso no hay dosis
d = D("apps/pedi/index.html")
d.rep('"nv-talla", "dos-edad", "vit-edad", "rx-edad"];', '"nv-talla", "dos-edad", "vit-edad", "rx-edad", "cre-mes", "pal-edad", "fie-dias"];')
d.rep('''      function syncFichaToApp(f) {
        if (!f) return;
''', '''      function syncFichaToApp(f) {
        if (!f) return;
        RA_NOTA_FICHA.forEach((id) => { const el = $(id); if (el && el.defaultValue && el.value === el.defaultValue) el.value = ""; }); /* v1.40: los números de ejemplo no son de este paciente */
''')
d.rep('''        if (!r) return;
        const ana = computeAnaIm(''', '''        if (!r) { $("pal-badge").textContent = "--"; $("tile-pal-val").textContent = "--"; $("pal-grid").innerHTML = '<div class="alert warn"><strong>Falta el peso.</strong> Escríbelo aquí arriba para ver las dosis de reanimación.</div>'; return; } /* v1.40: antes se quedaban las del niño anterior */
        const ana = computeAnaIm(''')
d.rep('''if (!base) { $("liq-base").textContent = "--"; $("liq-def").textContent = "--"; $("liq-tot").textContent = "--"; return; }''',
      '''if (!base) { ["liq-base", "liq-base-h", "liq-def", "liq-tot", "liq-tot-h", "liq-badge", "tile-liq-val"].forEach((id) => { $(id).textContent = "--"; }); $("liq-res").className = "alert warn"; $("liq-res").innerHTML = "<strong>Falta el peso.</strong> Escríbelo aquí arriba para calcular los líquidos."; return; }''')
d.rep('''        const r = computeVitalesPedi($("vit-edad").value, $("vit-euni").value);
        if (!r) return;
''', '''        const r = $("vit-edad").value === "" ? null : computeVitalesPedi($("vit-edad").value, $("vit-euni").value); /* v1.40: sin edad no es un recién nacido */
        if (!r) { $("vit-badge").textContent = "--"; $("tile-vit-val").textContent = "--"; $("vit-grid").innerHTML = ""; $("vit-res").innerHTML = "<strong>Falta la edad.</strong> Escríbela aquí arriba para ver los rangos normales."; return; }
''')
d.rep('$("cre-kcal").textContent = "--"; $("cre-res").innerHTML = ""; return; }', '$("cre-kcal").textContent = "--"; $("cre-badge").textContent = "--"; $("tile-cre-val").textContent = "--"; $("cre-res").innerHTML = ""; return; }')
# Rehidratación: el plan no depende del peso; los mililitros sí
d.rep('const p = parseFloat($("oms-peso").value) || 0;', 'const p = parseFloat($("oms-peso").value) || NaN, ml = (x) => (x > 0 ? String(Math.round(x)) : "___"); /* v1.40: sin peso, los mL quedan en blanco */')
d.rep('<strong>" + Math.round(p * 20) + " mL</strong> (20 mL/kg) rápido', '<strong>" + ml(p * 20) + " mL</strong> (20 mL/kg) rápido')
d.rep('<strong>" + Math.round(p * 50) + " a " + Math.round(p * 100) + " mL</strong> en tomas fraccionadas c/20–30 min (de " + Math.round((p * 50) / 8) + " a " + Math.round((p * 100) / 8) + " mL por toma', '<strong>" + ml(p * 50) + " a " + ml(p * 100) + " mL</strong> en tomas fraccionadas c/20–30 min (de " + ml((p * 50) / 8) + " a " + ml((p * 100) / 8) + " mL por toma')
d.rep('$("oms-res").className = "alert " + cls; $("oms-res").innerHTML = msg;', '$("oms-res").className = "alert " + cls; $("oms-res").innerHTML = msg + (p > 0 || plan === "A" ? "" : "<br><strong>Falta el peso:</strong> escríbelo aquí arriba para ver los mililitros.");')
d.rep('calcSummaries.oms = "Hidratación OMS (" + p + " kg): Plan "', 'calcSummaries.oms = "Hidratación OMS" + (p > 0 ? " (" + p + " kg)" : "") + ": Plan "')
# Dosis: sin edad se aplican las restricciones de un recién nacido (como hasta hoy), pero ahora se dice por qué
d.rep('''        r.warns.forEach((w) => lines.push(escapeHtml(w)));
        $("dos-res").className''', '''        if ($("dos-edad").value === "") lines.push("<strong>⚠️ Falta la edad:</strong> mientras no la escribas se aplican las restricciones de un recién nacido.");
        r.warns.forEach((w) => lines.push(escapeHtml(w)));
        $("dos-res").className''')
# Receta: antes, sin peso, se calculaba e imprimía para 12 kg
d.rep('peso: parseFloat($("rx-peso").value) || 12,', 'peso: parseFloat($("rx-peso").value) || NaN, /* v1.40: sin peso no hay receta; antes suponía 12 kg */')
d.rep('''        rxState.bloqueo = data.bloqueo || ""; rxState.aviso = data.aviso || "";
''', '''        const sinPeso = !(ctx.peso > 0), sinEdad = $("rx-edad").value === "";
        rxState.bloqueo = (sinPeso ? "⛔ Falta el peso: escríbelo arriba para calcular la receta. " : "") + (data.bloqueo || "");
        rxState.aviso = [sinEdad ? "Falta la edad: mientras no la escribas se aplican las restricciones de un recién nacido." : "", data.aviso || ""].filter(Boolean).join(" ");
''')
d.rep('$("rx-output").textContent = data.guide;', '$("rx-output").textContent = data.guide.replace(/\\bNaN\\b/g, "___");')
d.rep('$("rx-patient-summary").textContent = ctx.peso + " kg · " + formatAgeLabel(ctx.edadVal, ctx.euni)', '$("rx-patient-summary").textContent = (sinPeso ? "Falta el peso" : ctx.peso + " kg") + " · " + (sinEdad ? "falta la edad" : formatAgeLabel(ctx.edadVal, ctx.euni))')
d.rep('rxState.items = data.items.map((x) => ({ ...x }));', 'rxState.items = sinPeso ? [] : data.items.map((x) => ({ ...x }));')
d.rep('if (!r || r.needsFreq) return { title: "", line: "", total: "", warns: [] };', 'if (!r && !(ctx.peso > 0) && PEDI_MEDS[item.key]) return { title: PEDI_MEDS[item.key].gen.toUpperCase(), line: "Falta el peso para calcular la dosis.", total: "", warns: [] };\n        if (!r || r.needsFreq) return { title: "", line: "", total: "", warns: [] };')
d.rep('"Edad: " + formatAgeLabel(ctx.edadVal, ctx.euni) + " · Peso: " + ctx.peso + " kg · Alergias: "', '"Edad: " + ($("rx-edad").value === "" ? "[FALTA LA EDAD]" : formatAgeLabel(ctx.edadVal, ctx.euni)) + " · Peso: " + (ctx.peso > 0 ? ctx.peso + " kg" : "[FALTA EL PESO]") + " · Alergias: "')

# Asma e ictericia: un signo o una edad gestacional que nadie midió no se escribe en la nota
d.rep('spo2 = parseFloat($("as-spo2").value) || 98;', 'spo2 = parseFloat($("as-spo2").value), spo2Txt = Number.isFinite(spo2) ? "SpO₂ " + spo2 + "%" : "SpO₂ sin capturar";')
d.rep('"/9 · SpO₂ " + spo2 + "% (" + sev + ")</strong><br>" + rec;', '"/9 · " + spo2Txt + " (" + sev + ")</strong><br>" + rec;')
d.rep('"/9, SpO₂ " + spo2 + "% (" + sev + ")."', '"/9, " + spo2Txt + " (" + sev + ")."')

# ------------------------------------------------------------------ 4. GyO: grupo sanguíneo y G-P-C-A solo si alguien los capturó (antes «O+» y «G1 P0»)
d = D("apps/gyo/index.html")
d.rep('<select id="ficha-rh"><option value="O+">', '<select id="ficha-rh"><option value="">Sin capturar</option><option value="O+">')
for k, v in (("g", "1"), ("p", "0"), ("c", "0"), ("a", "0")):
    d.rep('<input type="number" id="ficha-%s" min="0" value="%s" />' % (k, v), '<input type="number" id="ficha-%s" min="0" inputmode="numeric" placeholder="–" />' % k)
d.rep('$("ficha-rh").value = f?.rh || "O+";', '$("ficha-rh").value = f?.rh || "";')
d.rep('$("ficha-g").value = f?.g ?? 1;', '$("ficha-g").value = f?.g ?? "";')
d.rep('$("ficha-p").value = f?.p ?? 0; $("ficha-c").value = f?.c ?? 0; $("ficha-a").value = f?.a ?? 0;', '$("ficha-p").value = f?.p ?? ""; $("ficha-c").value = f?.c ?? ""; $("ficha-a").value = f?.a ?? "";')
d.rep('g: Number($("ficha-g").value) || 0, p: Number($("ficha-p").value) || 0, c: Number($("ficha-c").value) || 0, a: Number($("ficha-a").value) || 0,',
      'g: gpcaNum("ficha-g"), p: gpcaNum("ficha-p"), c: gpcaNum("ficha-c"), a: gpcaNum("ficha-a"),')
d.rep('''      function syncFichaToApp(f) {
        if (!f) return;
''', '''      /* v1.36 · Fórmula obstétrica: vacía es «sin capturar», no «G1 P0» */
      function gpcaNum(id) { return $(id).value === "" ? "" : Number($(id).value) || 0; }
      function gpcaTxt(f, sep) { return [f.g, f.p, f.c, f.a].some((x) => x !== "" && x != null) ? ["G" + (f.g || 0), "P" + (f.p || 0), "C" + (f.c || 0), "A" + (f.a || 0)].join(sep) : ""; }
      function syncFichaToApp(f) {
        if (!f) return;
''')
d.rep('"G" + (f.g || 0) + " P" + (f.p || 0) + " C" + (f.c || 0) + " A" + (f.a || 0)', 'gpcaTxt(f, " ")', 2)
d.rep('"G" + (f.g || 0) + "P" + (f.p || 0) + "C" + (f.c || 0) + "A" + (f.a || 0), f.rh', 'gpcaTxt(f, ""), f.rh')
d.rep('const gpca = "G" + (f.g || 0) + "P" + (f.p || 0) + "C" + (f.c || 0) + "A" + (f.a || 0);', 'const gpca = gpcaTxt(f, "");')
d.rep('"a · " + gpca + (f.sdg ? " · " + f.sdg + " SDG" : "") + " · " + (f.rh || "") + ") "', '"a" + (gpca ? " · " + gpca : "") + (f.sdg ? " · " + f.sdg + " SDG" : "") + (f.rh ? " · " + f.rh : "") + ") "')
d.rep('<option value="neg">Rh Negativo (anti-D)</option></select>', '<option value="neg">Rh Negativo (anti-D)</option><option value="">Rh sin capturar</option></select>')
d.rep('$("rx-rh").value = (f.rh || "").includes("-") ? "neg" : "pos";', '$("rx-rh").value = !f.rh ? "" : f.rh.includes("-") ? "neg" : "pos";')

# ------------------------------------------------------------------ 5. Anestesia: nada de 45 años, 75 kg, 170 cm, Cr 0.9 ni ASA II si nadie los escribió
d = D("apps/anest/index.html")
d.rep('<input id="f-edad" type="number" min="0" max="120" value="45" />', '<input id="f-edad" type="number" min="0" max="120" placeholder="Años" />')
d.rep('<select id="f-sexo"><option value="M">Hombre</option>', '<select id="f-sexo"><option value="">Elige…</option><option value="M">Hombre</option>')
d.rep('<input id="f-peso" type="number" step="0.1" min="2" max="300" value="75" />', '<input id="f-peso" type="number" step="0.1" min="2" max="300" placeholder="kg" />')
d.rep('<input id="f-talla" type="number" step="1" min="40" max="230" value="170" />', '<input id="f-talla" type="number" step="1" min="40" max="230" placeholder="cm" />')
d.rep('<input id="f-cr" type="number" step="0.01" min="0.1" max="25" value="0.9" />', '<input id="f-cr" type="number" step="0.01" min="0.1" max="25" placeholder="mg/dL" />')
d.rep('<select id="f-asa"><option>I</option><option selected>II</option>', '<select id="f-asa"><option value="">Elige…</option><option>I</option><option>II</option>')
d.rep('  const rnd = (n, d = 1) => Number.isFinite(n) ? Number(n.toFixed(d)) : 0;', '''  let sinDato = false; /* v1.35: mientras se arma un texto con datos faltantes, lo que no se puede calcular queda en «___», nunca en 0 */
  const rnd = (n, d = 1) => Number.isFinite(n) ? Number(n.toFixed(d)) : (sinDato ? NaN : 0);''')
d.rep('''    const found = list.find((p) => p.id === activeId) || list[0] || null;
    if (found) return found;
''', '''    const found = list.find((p) => p.id === activeId) || list[0] || null;
    if (found) return Object.assign({}, found, { sexo: found.sexo || "", asa: found.asa || "" });
''')
d.rep('''  // 1. Pesos clínicos e inducción + relajantes
''', '''  /* v1.35 · Sin datos inventados: lo que nadie capturó se dice, y no entra a ningún cálculo. */
  const PX_DATO = { peso: "el peso", talla: "la talla", edad: "la edad", sexo: "el sexo" };
  function pxFalta(o, llaves) { return (llaves || ["peso", "talla", "edad", "sexo"]).filter((k) => (k === "sexo" ? o.sexo !== "F" && o.sexo !== "M" : !(Number(o[k]) > 0))); }
  function faltaTxt(F) { const L = F.map((k) => PX_DATO[k]); return L.length > 1 ? "Faltan " + L.slice(0, -1).join(", ") + " y " + L[L.length - 1] + "." : "Falta " + L[0] + "."; }
  function faltaHtml(F, para) { return `<div class="res-box warn" data-falta style="font-size:13px"><strong>${faltaTxt(F)}</strong> Escríbelo aquí arriba o en la ficha del paciente ${para || "para ver las dosis"}.</div>`; }
  function raya(s) { return String(s).replace(/\\bNaN\\b/g, "___"); }
  function pesosPx(px) {
    const F = pxFalta(px), peso = Number(px.peso), talla = Number(px.talla);
    if (!F.length) return Object.assign({ faltan: F }, calcPesosInduccion({ sexo: px.sexo, peso: px.peso, talla: px.talla, edad: px.edad }));
    return { faltan: F, tbw: peso > 0 ? rnd(peso, 1) : NaN, ibw: NaN, abw: NaN, lbw: NaN, imc: peso > 0 && talla > 0 ? rnd(peso / Math.pow(talla / 100, 2), 1) : NaN, aviso: faltaTxt(F) + " Sin eso no se calculan las dosis por peso." };
  }
  function pasosProt(p, P) { sinDato = P.faltan.length > 0; try { return p.resumen(P.tbw, P.ibw, P.lbw).map(raya); } finally { sinDato = false; } }
  function tfgPx(px) { return px.sexo === "F" || px.sexo === "M" ? calcCKDEPI2021(px.cr, px.edad, px.sexo) : null; }
  function eligeOp(px, k, resto) { return (px[k] ? "" : '<option value="" selected>Elige…</option>') + resto; }

  // 1. Pesos clínicos e inducción + relajantes
''')
# calculadoras
d.rep('<select id="cp-sexo"><option value="M" ${px.sexo==="M"?"selected":""}>Hombre</option><option value="F" ${px.sexo==="F"?"selected":""}>Mujer</option></select>', '<select id="cp-sexo">${eligeOp(px, "sexo", `<option value="M" ${px.sexo==="M"?"selected":""}>Hombre</option><option value="F" ${px.sexo==="F"?"selected":""}>Mujer</option>`)}</select>')
d.rep('<input id="cp-edad" type="number" value="${px.edad}"', '<input id="cp-edad" type="number" value="${px.edad || ""}"')
d.rep('<input id="cp-peso" type="number" step="0.1" value="${px.peso}"', '<input id="cp-peso" type="number" step="0.1" value="${px.peso || ""}"')
d.rep('<input id="cp-talla" type="number" value="${px.talla}"', '<input id="cp-talla" type="number" value="${px.talla || ""}"')
d.rep('''        const r = calcPesosInduccion({ sexo: $("cp-sexo").value, edad: $("cp-edad").value, peso: $("cp-peso").value, talla: $("cp-talla").value });
''', '''        const dat = { sexo: $("cp-sexo").value, edad: $("cp-edad").value, peso: $("cp-peso").value, talla: $("cp-talla").value }, F = pxFalta(dat);
        if (F.length) { $("cp-out").innerHTML = faltaHtml(F); return; }
        const r = calcPesosInduccion(dat);
''')
d.rep('<input id="ct-peso" type="number" step="0.1" value="${px.peso}"/>', '<input id="ct-peso" type="number" step="0.1" value="${px.peso || ""}"/>')
d.rep('const ibwPx = () => { const r =', 'const ibwPx = () => { if (pxFalta(px).length) return null; const r =')
d.rep('$("ct-peso").value = ib || px.peso;', '$("ct-peso").value = esLido ? (ib || "") : (px.peso || "");')
d.rep('''        const r = calcBombaTIVA({ drugKey: $("ct-drug").value, mode, peso: $("ct-peso").value,''', '''        if (!(Number($("ct-peso").value) > 0)) { $("ct-out").innerHTML = esLido ? `<div class="res-box warn" data-falta style="font-size:13px"><strong>Falta el peso ideal.</strong> Escríbelo aquí arriba, o completa peso, talla, edad y sexo en la ficha.</div>` : faltaHtml(["peso"]); return; }
        const r = calcBombaTIVA({ drugKey: $("ct-drug").value, mode, peso: $("ct-peso").value,''')
d.rep('<input id="cal-peso" type="number" step="0.1" value="${px.peso}"/>', '<input id="cal-peso" type="number" step="0.1" value="${px.peso || ""}"/>')
d.rep('''        const r = calcAnestLocal({ peso: $("cal-peso").value,''', '''        if (!(Number($("cal-peso").value) > 0)) { $("cal-out").innerHTML = faltaHtml(["peso"]); return; }
        const r = calcAnestLocal({ peso: $("cal-peso").value,''')
d.rep('''<select id="rq-asa">
          <option value="I"''', '''<select id="rq-asa">
          ${eligeOp(px, "asa", "")}<option value="I"''')
d.rep('<div class="v">ASA ${esc(r.asa)} · ${r.leePts}/6</div>', '<div class="v">ASA ${esc(r.asa || "sin elegir")} · ${r.leePts}/6</div>')
d.rep('<select id="vt-sexo"><option value="M" ${px.sexo==="M"?"selected":""}>Hombre</option><option value="F" ${px.sexo==="F"?"selected":""}>Mujer</option></select>', '<select id="vt-sexo">${eligeOp(px, "sexo", `<option value="M" ${px.sexo==="M"?"selected":""}>Hombre</option><option value="F" ${px.sexo==="F"?"selected":""}>Mujer</option>`)}</select>')
d.rep('<input id="vt-talla" type="number" value="${px.talla}"/>', '<input id="vt-talla" type="number" value="${px.talla || ""}"/>')
d.rep('''        const r = calcVentilacion({ sexo: $("vt-sexo").value,''', '''        const tv = Number($("vt-talla").value), ev = Number(px.edad), F = pxFalta({ sexo: $("vt-sexo").value, talla: tv, peso: px.peso }, (ev > 0 && ev < 18) || (tv > 0 && tv < 152) ? ["talla", "sexo", "peso"] : ["talla", "sexo"]);
        if (F.length) { $("vt-out").innerHTML = faltaHtml(F, "para calcular el volumen corriente"); return; }
        const r = calcVentilacion({ sexo: $("vt-sexo").value,''')
d.rep('<input id="fl-peso" type="number" step="0.1" value="${px.peso}"/>', '<input id="fl-peso" type="number" step="0.1" value="${px.peso || ""}"/>')
d.rep('<select id="fl-ebv"><option value="hombre"', '<select id="fl-ebv">${eligeOp(px, "sexo", "")}<option value="hombre"')
d.rep('''        const r = calcLiquidosABL({ peso: $("fl-peso").value,''', '''        if (!(Number($("fl-peso").value) > 0)) { $("fl-out").innerHTML = faltaHtml(["peso"], "para calcular los líquidos"); return; }
        if (!$("fl-ebv").value) { $("fl-out").innerHTML = '<div class="res-box warn" data-falta style="font-size:13px"><strong>Falta el perfil de volumen sanguíneo.</strong> Elígelo aquí arriba.</div>'; return; }
        const r = calcLiquidosABL({ peso: $("fl-peso").value,''')
d.rep('<input id="bn-peso" type="number" step="0.1" value="${px.peso}"/>', '<input id="bn-peso" type="number" step="0.1" value="${px.peso || ""}"/>')
uno(d, r'(        \$\("bn-out"\)\.innerHTML = )(`[^\n]*`);\n', lambda m: m.group(1) + 'r.peso > 0 ? ' + m.group(2) + ' : faltaHtml(["peso"]);\n')
d.rep('calcCKDEPI2021(px.cr, px.edad, px.sexo)', 'tfgPx(px)', 5)
d.rep('return px.sexo === "F" || px.sexo === "M" ? tfgPx(px) : null; }', 'return px.sexo === "F" || px.sexo === "M" ? calcCKDEPI2021(px.cr, px.edad, px.sexo) : null; }')
# crisis: siempre hay cifras, pero se dice para qué peso
uno(d, r'(\n  function renderCrisis\(crId\) \{\n)', r'''
  const CRISIS_CON_PESO = ["cr-va", "cr-hm", "cr-last", "cr-anaf"];
  function avisoPesoCrisis(px, w) {
    if (CRISIS_CON_PESO.indexOf(activeCrisis) < 0 || (!px.isDemo && Number(px.peso) > 0)) return "";
    return `<div class="res-box danger" data-falta style="margin:0 0 10px;font-size:14px"><strong>${px.isDemo ? "Sin paciente activo" : "Falta el peso del paciente"}: estas dosis son para ${w} kg.</strong><div class="btn-row"><button type="button" class="btn sm" id="btn-crisis-peso">Escribir el peso</button></div></div>`;
  }
  document.addEventListener("click", (e) => { if (!e.target.closest || !e.target.closest("#btn-crisis-peso")) return; $("btn-open-ficha").click(); $("f-peso").focus(); });
\1''')
i = d.txt.index("  function renderCrisis(crId) {"); j = d.txt.index("\n  }\n", i)
assert 'st.innerHTML = `<div class="card">' in d.txt[i:j]
d.txt = d.txt[:j] + '\n    st.insertAdjacentHTML("afterbegin", avisoPesoCrisis(px, w));' + d.txt[j:]
# receta y protocolos
d.rep('const pCalc = calcPesosInduccion({ sexo: px.sexo, peso: px.peso, talla: px.talla, edad: px.edad });', 'const pCalc = pesosPx(px);')
d.rep('· ${pCalc.tbw} kg (IBW ${pCalc.ibw} / LBW ${pCalc.lbw})</div></div>', '· ${raya(`${pCalc.tbw} kg (IBW ${pCalc.ibw} / LBW ${pCalc.lbw})`)}</div></div>')
d.rep('${p.resumen(pCalc.tbw, pCalc.ibw, pCalc.lbw).map((s) => `<li>${s}</li>`).join("")}', '${pasosProt(p, pCalc).map((s) => `<li>${s}</li>`).join("")}')
d.rep('pr.resumen(pCalc.tbw, pCalc.ibw, pCalc.lbw).map((s, i)', 'pasosProt(pr, pCalc).map((s, i)')
d.rep('Paciente: ${esc(px.ini)} · ${px.edad}a · ${px.peso} kg · TFG ${gfr ?? "N/D"} mL/min · Alergias: ${esc(px.alergias || "Negadas")}</div></div>', 'Paciente: ${esc(px.ini)} · ${px.edad || "___"}a · ${px.peso || "___"} kg · TFG ${gfr ?? "sin calcular"}${gfr ? " mL/min" : ""} · Alergias: ${esc(px.alergias || "sin capturar")}</div></div>')
d.rep('$("rx-alerts").innerHTML = v.alerts.map(', '''if (gfr === null && items.some((x) => (RX_CATALOG.find((m) => m.id === x.id) || {}).renalMin > 0)) v.alerts.unshift({ sev: "warn", msg: "Función renal sin revisar: faltan creatinina, edad o sexo en la ficha." });
        if (!px.alergias) v.alerts.unshift({ sev: "warn", msg: "Alergias sin capturar: pregúntalas y escríbelas en la ficha (si no tiene, «Negadas»)." });
        $("rx-alerts").innerHTML = v.alerts.map(''')
d.rep('| Edad: ${px.edad}a | Peso: ${px.peso} kg | Dx: ${dx}`, `Alergias: ${px.alergias || "Negadas"}`', '| Edad: ${px.edad || "___"}a | Peso: ${px.peso || "___"} kg | Dx: ${dx}`, `Alergias: ${px.alergias || "sin capturar"}`')
# notas y entrega: sin paciente activo ya no se imprime al paciente de ejemplo
d.rep('''  function buildNotaTemplate(tipo) {
    const px = getActivePatient();
''', '''  function pxParaNota() { const p = getActivePatient(); return p.isDemo ? { ini: "___", sala: "___", edad: null, sexo: "", peso: null, talla: null, cr: null, asa: "", cx: "___", alergias: "", isDemo: true } : p; }
  function buildNotaTemplate(tipo) { sinDato = true; try { return raya(notaPlantilla(tipo)); } finally { sinDato = false; } }
  function notaPlantilla(tipo) {
    const px = pxParaNota();
''')
d.rep('const pC = calcPesosInduccion({ sexo: px.sexo, peso: px.peso, talla: px.talla, edad: px.edad });', 'const pC = pesosPx(px);')
d.rep('| Edad: ${px.edad} años | Sexo: ${px.sexo==="M"?"Masculino":"Femenino"}\\nPeso real: ${px.peso} kg (IBW', '| Edad: ${px.edad || "___"} años | Sexo: ${px.sexo==="M"?"Masculino":px.sexo==="F"?"Femenino":"___"}\\nPeso real: ${px.peso || "___"} kg (IBW')
d.rep('| Talla: ${px.talla} cm |', '| Talla: ${px.talla || "___"} cm |')
d.rep('${pC.aviso ? pC.aviso + "\\n" : ""}Alergias: ${px.alergias || "Negadas"} | Cirugía/Dx: ${px.cx} | ASA: ${px.asa}\\n`', '${pC.aviso && !pC.faltan.length ? pC.aviso + "\\n" : ""}Alergias: ${px.alergias || "sin capturar"} | Cirugía/Dx: ${px.cx} | ASA: ${px.asa || "___"}\\n`')
d.rep('Cr ${px.cr} mg/dL', 'Cr ${px.cr || "___"} mg/dL')
d.rep('Estratificación de riesgo: ASA ${px.asa} ·', 'Estratificación de riesgo: ASA ${px.asa || "___"} ·')
d.rep('(${edad}a, ${sexo==="M"?"H":"M"}, ASA ${asa}) en ${sala}. Cirugía: ${cx}. Técnica: ${tecnica}.`', '(${edad || "___"}a, ${sexo==="M"?"H":sexo==="F"?"M":"sexo ___"}, ASA ${asa || "___"}) en ${sala}. Cirugía: ${cx}. Técnica: ${tecnica || "___"}.`')
d.rep('Alergias: ${alergias || "Negadas"}. Vía aérea: ${va}.`', 'Alergias: ${alergias || "sin capturar"}. Vía aérea: ${va || "___"}.`')
d.rep('Balance/Sangrado: ${balance}. Analgesia y antieméticos dados: ${analgesico}.`', 'Balance/Sangrado: ${balance || "___"}. Analgesia y antieméticos dados: ${analgesico || "___"}.`')
for idc in ("sb-tec", "sb-va", "sb-bal", "sb-ana"): uno(d, r'<input id="%s" value="([^"]*)"/>' % idc, r'<input id="%s" placeholder="Ej. \1"/>' % idc)  # eran hechos inventados en la entrega
d.rep('''    } else if (activeGView === "sbar") {
''', '''    } else if (activeGView === "sbar") {
      const px = pxParaNota();
''')
# ficha: guardar lo escrito, y «Nueva ficha» en blanco
d.rep('''    $("px-pill-meta").textContent = `Peso ${px.peso} kg · ${px.talla} cm · ${px.sexo==="M"?"H":"M"} · ${px.edad}a · ASA ${px.asa}${px.alergias?" · Alerg: "+px.alergias:""}`;
''', '''    const F = pxFalta(px), dat = [px.peso > 0 ? `Peso ${px.peso} kg` : "", px.talla > 0 ? `${px.talla} cm` : "", px.sexo === "M" ? "H" : px.sexo === "F" ? "M" : "", px.edad > 0 ? `${px.edad}a` : "", px.asa ? `ASA ${px.asa}` : "", px.alergias ? "Alerg: " + px.alergias : ""].filter(Boolean);
    const deEjemplo = !px.isDemo && px.edad === 45 && px.sexo === "M" && px.peso === 75 && px.talla === 170 && px.cr === 0.9 && px.asa === "II"; /* fichas de antes de la v1.35 */
    $("px-pill-meta").textContent = (px.isDemo ? "Ejemplo: " : F.length ? faltaTxt(F) + " " : "") + dat.join(" · ") + (deEjemplo ? " · Confirma edad, peso y talla: son los de ejemplo" : "");
''')
d.rep('''    $("f-sala").value = px.sala || "";
    $("f-edad").value = px.edad || 45;
    $("f-sexo").value = px.sexo || "M";
    $("f-peso").value = px.peso || 75;
    $("f-talla").value = px.talla || 170;
    $("f-cr").value = px.cr || 0.9;
    $("f-asa").value = px.asa || "II";
''', '''    if (px.isDemo) { fichaEnBlanco(); return; }
    $("f-sala").value = px.sala || "";
    $("f-edad").value = px.edad || "";
    $("f-sexo").value = px.sexo || "";
    $("f-peso").value = px.peso || "";
    $("f-talla").value = px.talla || "";
    $("f-cr").value = px.cr || "";
    $("f-asa").value = px.asa || "";
''')
d.rep('''  function loadActiveFichaToForm() {
''', '''  /* v1.35: antes conservaba edad, sexo, peso, talla, creatinina y ASA del paciente anterior */
  function fichaEnBlanco() {
    ["f-ini", "f-sala", "f-edad", "f-sexo", "f-peso", "f-talla", "f-cr", "f-asa", "f-cx", "f-alergias"].forEach((id) => { $(id).value = ""; });
    $("f-emb").checked = false; $("f-anticoag").checked = false;
  }
  function loadActiveFichaToForm() {
''')
d.rep('lsDel("ficha_active_id"); $("f-ini").value = ""; $("f-sala").value = ""; $("f-cx").value = ""; $("f-alergias").value = ""; $("f-emb").checked = false; $("f-anticoag").checked = false; });', 'lsDel("ficha_active_id"); fichaEnBlanco(); $("f-ini").focus(); });')
d.rep('edad: Number($("f-edad").value) || 45,', 'edad: Number($("f-edad").value) || null,')
d.rep('peso: Number($("f-peso").value) || 75,', 'peso: Number($("f-peso").value) || null,')
d.rep('talla: Number($("f-talla").value) || 170,', 'talla: Number($("f-talla").value) || null,')
d.rep('cr: Number($("f-cr").value) || 0.9,', 'cr: Number($("f-cr").value) || null,')
# desde el Expediente
d.rep('''si no, una nueva). Lo que falte queda con los valores
     de la ficha de Anest y con un pendiente para verificarlo (mueven las dosis). */''', '''si no, una nueva). Lo que falte queda vacío
     y con un pendiente para capturarlo (mueve las dosis). */''')
d.rep('''    if (!p.tallaCm) faltan.push("talla");
''', '''    if (!p.tallaCm) faltan.push("talla");
    if (!p.sexo) faltan.push("sexo");
''')
d.rep('edad: p.edad || 45, sexo: p.sexo || "M", peso: p.pesoKg || 75, talla: p.tallaCm || 170, cr: 0.9, asa: "II",', 'edad: p.edad || null, sexo: p.sexo || "", peso: p.pesoKg || null, talla: p.tallaCm || null, cr: null, asa: "",')
d.rep('pendientes: ["Verificar " + faltan.join(", ") + " (no venían del Expediente; mueven las dosis)."] };', 'pendientes: ["Capturar " + faltan.join(", ") + " (no venían del Expediente; mueven las dosis)."] };')
d.rep('(r.nueva ? ". Verifica " + r.faltan.join(", ") + " antes de dosificar." : ".")', '(r.nueva ? ". Falta capturar " + r.faltan.join(", ") + "." : ".")')
D("apps/anest/selftest.js").rep('nueva.peso === 68 && nueva.talla === 170 && nueva.alergias', 'nueva.peso === 68 && nueva.talla === null && nueva.cr === null && nueva.asa === "" && nueva.alergias')

# ------------------------------------------------------------------ 6. Urgencias: sin paciente inventado («P.A.», 45 años, 70 kg, TFG 90, alergias «Negadas»)
d = D("apps/urg/index.html")
i = d.txt.index("  function defaultPatient() {"); j = d.txt.index("\n  }\n", i) + 5
d.txt = d.txt[:i] + '''  /* v1.31 · Sin datos inventados: la ficha nueva nace vacía. Antes nacía como «P.A.», hombre, 45 años, 70 kg, TFG 90 y alergias «Negadas». */
  function defaultPatient() {
    return { id: "px_" + Date.now(), initials: "", bed: "", age: null, sex: "", weight: null, egfr: null, allergies: "", preg: "no", severity: "estable", infusions: "", dx: "", pending: "", updatedAt: nowIso() };
  }
  /* Sin ningún paciente, las calculadoras enseñan cómo funcionan con un ejemplo. No se guarda ni se imprime. */
  function pacienteEjemplo() {
    var p = defaultPatient(); p.id = ""; p.isDemo = true; p.age = 45; p.sex = "M"; p.weight = 70; p.egfr = 90; return p;
  }
  /* Las que la app creaba sola y nadie tocó: no son pacientes */
  function esInventado(p) {
    return !!p && !p.rxPacienteId && /^P\\.(A|\\d{1,2})\\.$/.test(p.initials || "") && /^Urg \\d{1,2}$/.test(p.bed || "") && p.age === 45 && p.sex === "M" && p.weight === 70 && p.egfr === 90 &&
      p.allergies === "Negadas" && p.preg === "no" && p.severity === "estable" && !p.infusions && !p.dx && !p.pending;
  }
  function pacienteReal() { var p = getActivePatient(); return p.isDemo ? null : p; }
  function pxImprime() { return pacienteReal() || defaultPatient(); } /* notas, recetas y entregas: sin dato sale un hueco, nunca el ejemplo */
  function oRaya(v, sufijo) { return v ? v + (sufijo || "") : "___"; }
  function sexoTxt(s) { return s === "F" ? "Femenino" : s === "M" ? "Masculino" : "___"; }
  function conHuecos(html, que) { /* lo que no se puede calcular queda en «___» y se dice qué falta */
    if (!/\\bNaN\\b/.test(html)) return html;
    return '<div class="alert warn" data-falta><strong>Falta ' + (que || "el peso") + '.</strong> Escríbelo aquí arriba o en la ficha del paciente para ver las dosis.</div>' + html.replace(/\\bNaN\\b/g, "___");
  }
  function faltaPeso(idPeso, idSalida, idChip, chip) { /* las que dependen por completo del peso */
    if (num($(idPeso).value, 0) > 0) return false;
    if (idChip) $(idChip).textContent = chip || "Falta el peso";
    $(idSalida).innerHTML = '<div class="alert warn" data-falta><strong>Falta el peso.</strong> Escríbelo aquí arriba o en la ficha del paciente para ver las dosis.</div>';
    return true;
  }
''' + d.txt[j:]
d.rep('''    var pts = lsGet(KEYS.patients, []);
    if (!Array.isArray(pts) || pts.length === 0) {
      pts = [defaultPatient()];
      lsSet(KEYS.patients, pts);
    }
    state.patients = pts;
    var active = localStorage.getItem(KEYS.activePx) || pts[0].id;
    var found = pts.some(function (p) { return p.id === active; });
    state.activePxId = found ? active : pts[0].id;
''', '''    var pts = lsGet(KEYS.patients, []), n;
    if (!Array.isArray(pts)) pts = [];
    n = pts.length; pts = pts.filter(function (p) { return p && !esInventado(p); });
    if (pts.length !== n) lsSet(KEYS.patients, pts);
    state.patients = pts;
    var active = localStorage.getItem(KEYS.activePx) || "";
    var found = pts.some(function (p) { return p.id === active; });
    state.activePxId = found ? active : (pts[0] ? pts[0].id : "");
''')
d.rep('    return state.patients[0] || defaultPatient();\n', '    return pacienteEjemplo();\n')
# pantalla
d.rep('if (raNotaUltimoPx != null && raNotaUltimoPx !== p.id) raNotaReset();', 'if (raNotaUltimoPx && raNotaUltimoPx !== p.id) raNotaReset(); /* de «sin paciente» al primero no se borra nada */')
d.rep('''    $("px-chip-label").textContent = (p.initials || "Px") + (p.bed ? " · " + p.bed : "");
    $("btn-open-ficha").classList.add("has-ficha");
''', '''    $("px-chip-label").textContent = (p.initials || "Px") + (p.bed ? " · " + p.bed : "");
    $("btn-open-ficha").classList.toggle("has-ficha", !p.isDemo);
''')
d.rep('''    $("kpi-px-sub").textContent = (p.initials || "Px") + " · " + p.weight + " kg · TFG " + p.egfr + " · Alergias: " + (p.allergies || "Negadas");
''', '''    var falta = [p.weight ? "" : "peso", p.egfr ? "" : "TFG", p.allergies ? "" : "alergias"].filter(Boolean);
    $("kpi-px-sub").textContent = p.isDemo ? "Sin paciente · toca para capturarlo"
      : [p.initials || "Px", p.weight ? p.weight + " kg" : "", p.egfr ? "TFG " + p.egfr : "", p.allergies ? "Alergias: " + p.allergies : "", falta.length ? "Falta: " + falta.join(", ") : ""].filter(Boolean).join(" · ");
''')
d.rep('      if (el) el.value = p.weight;\n', '      if (el) el.value = p.weight || "";\n')
d.rep('if ($("sri-age")) $("sri-age").value = p.age;', 'if ($("sri-age")) $("sri-age").value = p.age || "";')
d.rep('if ($("sri-sex")) $("sri-sex").value = p.sex;', 'if ($("sri-sex")) $("sri-sex").value = p.sex || "";')
d.rep('if ($("rx-allergies")) $("rx-allergies").value = p.allergies === "Negadas" ? "" : (p.allergies || "");', 'if ($("rx-allergies")) $("rx-allergies").value = p.allergies || ""; /* v1.31: «Negadas» se ve; vacío es «sin capturar» */')
d.rep('if ($("rx-egfr")) $("rx-egfr").value = p.egfr;', 'if ($("rx-egfr")) $("rx-egfr").value = p.isDemo ? "" : (p.egfr || "");')
d.rep('<select id="sri-sex"><option value="M">Masculino</option><option value="F">Femenino</option></select>', '<select id="sri-sex"><option value="M">Masculino</option><option value="F">Femenino</option><option value="">Elige…</option></select>')
d.rep('<input type="number" id="rx-egfr" value="90" min="5" max="160" />', '<input type="number" id="rx-egfr" min="5" max="160" placeholder="Sin capturar" />')
d.rep('<input type="text" id="rx-allergies" placeholder="Ej. penicilina, AINEs, sulfa" />', '<input type="text" id="rx-allergies" placeholder="Negadas / penicilina, AINEs, sulfa" />')
# ficha
d.rep('<input type="number" id="ficha-age" min="0" max="120" value="45" />', '<input type="number" id="ficha-age" min="0" max="120" placeholder="Años" />')
d.rep('<select id="ficha-sex"><option value="M">Masculino</option>', '<select id="ficha-sex"><option value="">Elige…</option><option value="M">Masculino</option>')
d.rep('<input type="number" id="ficha-weight" min="2" max="250" step="0.5" value="70" />', '<input type="number" id="ficha-weight" min="2" max="250" step="0.5" placeholder="kg" />')
d.rep('<input type="number" id="ficha-egfr" min="5" max="160" value="90" />', '<input type="number" id="ficha-egfr" min="5" max="160" placeholder="mL/min" />')
d.rep('''    sel.innerHTML = state.patients.map(function (p) {
      return '<option value="' + esc(p.id) + '">' + esc((p.initials || "Px") + " — " + (p.bed || "Sin cama") + " (" + p.weight + " kg)") + "</option>";
    }).join("");
    sel.value = state.activePxId;
    var p = getActivePatient();
''', '''    var p = getActivePatient();
    sel.innerHTML = (p.isDemo ? '<option value="">Paciente nuevo</option>' : "") + state.patients.map(function (x) {
      return '<option value="' + esc(x.id) + '">' + esc((x.initials || "Px") + " — " + (x.bed || "Sin cama") + (x.weight ? " (" + x.weight + " kg)" : "")) + "</option>";
    }).join("");
    sel.value = state.activePxId;
    sel.parentNode.style.display = state.patients.length ? "" : "none";
    $("btn-ficha-add").classList.toggle("hidden", p.isDemo === true);
    $("btn-ficha-del").classList.toggle("hidden", p.isDemo === true);
    if (p.isDemo) p = defaultPatient();
''')
d.rep('$("ficha-age").value = p.age || 45;', '$("ficha-age").value = p.age || "";')
d.rep('$("ficha-sex").value = p.sex || "M";', '$("ficha-sex").value = p.sex || "";')
d.rep('$("ficha-weight").value = p.weight || 70;', '$("ficha-weight").value = p.weight || "";')
d.rep('$("ficha-egfr").value = p.egfr || 90;', '$("ficha-egfr").value = p.egfr || "";')
d.rep('''    var p = getActivePatient();
    p.initials = ($("ficha-initials").value || "P.A.").trim().toUpperCase();
    p.bed = ($("ficha-bed").value || "Urg").trim();
    p.age = Math.max(0, Math.min(120, num($("ficha-age").value, 45)));
    p.sex = $("ficha-sex").value || "M";
    p.weight = Math.max(2, Math.min(250, num($("ficha-weight").value, 70)));
    p.egfr = Math.max(5, Math.min(160, num($("ficha-egfr").value, 90)));
    p.allergies = ($("ficha-allergies").value || "Negadas").trim();
''', '''    var p = pacienteReal(), nuevo = !p, txt = function (id) { return String($(id).value || "").trim(); };
    var entre = function (id, lo, hi) { var v = num($(id).value, NaN); return v >= 0 ? Math.max(lo, Math.min(hi, v)) : null; }; /* lo que no se escribió queda vacío */
    if (!txt("ficha-initials") && !txt("ficha-age") && !txt("ficha-bed")) { showToast("Escribe al menos iniciales, edad o cama."); $("ficha-initials").focus(); return; }
    if (nuevo) p = defaultPatient();
    p.initials = (txt("ficha-initials") || "Px").toUpperCase();
    p.bed = txt("ficha-bed");
    p.age = entre("ficha-age", 0, 120);
    p.sex = $("ficha-sex").value || "";
    p.weight = entre("ficha-weight", 2, 250);
    p.egfr = entre("ficha-egfr", 5, 160);
    p.allergies = txt("ficha-allergies");
''')
d.rep('''    p.updatedAt = nowIso();
    lsSet(KEYS.patients, state.patients);
    syncPatientToUI();
    closeModal("modal-ficha");
''', '''    p.updatedAt = nowIso();
    if (nuevo) { state.patients.push(p); state.activePxId = p.id; localStorage.setItem(KEYS.activePx, p.id); }
    lsSet(KEYS.patients, state.patients);
    syncPatientToUI();
    closeModal("modal-ficha");
''')
d.rep('''      raScribePurge();
      var np = defaultPatient();
      np.initials = "P." + (state.patients.length + 1) + ".";
      np.bed = "Urg " + (state.patients.length + 1);
      state.patients.push(np);
      state.activePxId = np.id;
      lsSet(KEYS.patients, state.patients);
      localStorage.setItem(KEYS.activePx, state.activePxId);
      populateFichaModal();
      syncPatientToUI();
      showToast("Nueva ficha creada.");
''', '''      raScribePurge();
      state.activePxId = ""; /* v1.31: formulario en blanco; no se guarda nada hasta «Guardar» */
      populateFichaModal();
      syncPatientToUI();
      $("ficha-initials").focus();
''')
d.rep('''      $("btn-ficha-add").click();
      openModal("modal-ficha");
''', '''      openModal("modal-ficha");
      $("btn-ficha-add").click();
''')
d.rep('''      if (state.patients.length <= 1) {
        showToast("Debe permanecer al menos una ficha activa.");
        return;
      }
''', '''      if (!pacienteReal()) { showToast("No hay ninguna ficha activa."); return; }
''')
d.rep('      state.activePxId = state.patients[0].id;\n', '      state.activePxId = state.patients[0] ? state.patients[0].id : "";\n')
d.rep('''{ var p = getActivePatient(); return p && (p.dx || p.rxPacienteId) ? (p.initials || "Px")''', '''{ var p = pacienteReal(); return p ? (p.initials || "Px")''')
d.rep('''En Urg siempre hay una ficha de trabajo
     («P.A.»): la barra aparece cuando la ficha activa ya tiene diagnóstico o viene del Expediente; si no, las pestañas quedan libres. */''', '''Sin paciente no se ve
     y las pestañas quedan libres. */''')
# lo que se imprime
d.rep('''    var px = getActivePatient();
    var dx = ($("rx-dx").value''', '''    var px = pxImprime();
    var dx = ($("rx-dx").value''')
d.rep('(px.initials || "P.A.") + " | EDAD: " + px.age + " a | PESO: " + px.weight + " kg",', '(px.initials || "___") + " | EDAD: " + oRaya(px.age, " a") + " | PESO: " + oRaya(px.weight, " kg"),')
d.rep('"ALERGIAS: " + ($("rx-allergies").value || "Negadas") + " | TFG: " + $("rx-egfr").value + " mL/min | DX: " + dx,', '"ALERGIAS: " + ($("rx-allergies").value || "sin capturar") + " | TFG: " + oRaya($("rx-egfr").value, " mL/min") + " | DX: " + dx,')
d.rep('''    var px = getActivePatient();
    var doc = raDoctorGet();
    var note = [''', '''    var px = pxImprime();
    var doc = raDoctorGet();
    var note = [''')
d.rep('(px.initials || "P.A.") + " | Edad: " + px.age + " años | Sexo: " + (px.sex === "F" ? "Femenino" : "Masculino") + " | Peso: " + px.weight + " kg",', '(px.initials || "___") + " | Edad: " + oRaya(px.age, " años") + " | Sexo: " + sexoTxt(px.sex) + " | Peso: " + oRaya(px.weight, " kg"),')
d.rep('"Alergias: " + (px.allergies || "Negadas") + " | TFG est.: " + px.egfr + " mL/min",', '"Alergias: " + (px.allergies || "sin capturar") + " | TFG est.: " + oRaya(px.egfr, " mL/min"),')
d.rep('(p.initials || "P.A.") + " (" + (p.bed || "Sin cama") + ") · " + p.age + "a/" + p.sex + " · " + p.weight + " kg\\n"', '(p.initials || "Px") + " (" + (p.bed || "Sin cama") + ") · " + oRaya(p.age, "a") + "/" + (p.sex || "___") + " · " + oRaya(p.weight, " kg") + "\\n"')
d.rep('(p.allergies || "Negadas") + " | TFG: " + p.egfr + " | Embarazo: "', '(p.allergies || "sin capturar") + " | TFG: " + oRaya(p.egfr) + " | Embarazo: "')
d.rep("""esc(p.initials || "P.A.") + ' · ' + esc(p.bed || "Urg") + ' (' + p.age + 'a/' + esc(p.sex) + ', ' + p.weight + ' kg)</strong>'""", """esc(p.initials || "Px") + ' · ' + esc(p.bed || "Sin cama") + ' (' + esc([p.age ? p.age + "a" : "", p.sex || "", p.weight ? p.weight + " kg" : ""].filter(Boolean).join(" · ") || "faltan datos") + ')</strong>'""")
d.rep('px: getActivePatient().initials || "P.A.",', 'px: pxImprime().initials || "Sin paciente",')
d.rep('  function raBuildNotaInboxPayload() {\n    var px = getActivePatient();', '  function raBuildNotaInboxPayload() {\n    var px = pacienteReal();')
d.rep('var px = s.px || getActivePatient();', 'var px = s.px || pxImprime();')
d.rep('  function raScribeAddPend(lines) {\n    if (!Array.isArray(lines) || !lines.length) return;\n    var p = getActivePatient();', '  function raScribeAddPend(lines) {\n    if (!Array.isArray(lines) || !lines.length) return;\n    var p = pacienteReal();\n    if (!p) { showToast("Registra al paciente para guardar sus pendientes."); return; }')
d.rep('getPatient: getActivePatient,', 'getPatient: pacienteReal,')
d.rep('esc(p.initials || "Px") + " · <strong>Alergias:</strong> " + esc(p.allergies || "sin capturar") + "</div>",', 'esc(p.isDemo ? "ninguno" : p.initials || "Px") + (p.isDemo ? "" : " · <strong>Alergias:</strong> " + esc(p.allergies || "sin capturar")) + "</div>",')
# receta: lo que no se pudo revisar, se dice
d.rep('''    var safety = evaluateRxSafety(state.rxItems, $("rx-allergies").value, $("rx-egfr").value, $("rx-preg").value);
    var badge = $("rx-lock-badge");
''', '''    var safety = evaluateRxSafety(state.rxItems, $("rx-allergies").value, $("rx-egfr").value, $("rx-preg").value), sinVer = [];
    if (state.rxItems.length && !String($("rx-allergies").value || "").trim()) sinVer.push("Alergias sin capturar: pregúntalas (si no tiene, escribe «Negadas»).");
    if (!(num($("rx-egfr").value, 0) > 0) && state.rxItems.some(function (m) { var t = inferDrugTags(m.name, m.tags); return t.indexOf("renal_30") !== -1 || t.indexOf("renal_50") !== -1 || t.indexOf("aine") !== -1; })) sinVer.push("Función renal sin revisar: falta la TFG.");
    safety.alerts = sinVer.map(function (m) { return { level: "warn", msg: m }; }).concat(safety.alerts);
    var badge = $("rx-lock-badge");
''')
d.rep('(safety.alerts.length ? "Controlado RIS" : "Sin bloqueos")', '(sinVer.length ? "Faltan datos" : (safety.alerts.length ? "Controlado RIS" : "Sin bloqueos"))')
# calculadoras: sin peso no hay dosis (antes suponían 70 o 75 kg, incluida la alteplasa)
for f, defecto in (("calcPumpPure", "70"), ("calcSriPure", "70"), ("calcTraumaPure", "70"), ("calcParklandPure", "70"), ("calcEvcPure", "75"), ("calcToxPure", "70"), ("calcAnaPure", "70"), ("calcStatusPure", "70"), ("calcScaPure", "75"), ("calcSepsisPure", "70"), ("calcCadEhhPure", "70")):
    i = d.txt.index("  function %s(" % f); k = d.txt.index("num(weight, %s)" % defecto, i); assert k - i < 260, f
    d.txt = d.txt[:k] + "num(weight, NaN)" + d.txt[k + len("num(weight, %s)" % defecto):]
d.rep('var a = Math.max(0, num(age, 45));\n    var tet = a < 16', 'var a = Math.max(0, num(age, NaN));\n    var tet = !(a >= 0) || (a >= 16 && sex !== "F" && sex !== "M") ? NaN : a < 16')
d.rep('var tnkMg = w < 60 ? 30', 'var tnkMg = !(w > 0) ? NaN : w < 60 ? 30')
d.rep('  function renderPump() {\n', '''  function renderPump() {
    if (PUMP_DRUGS[$("pump-drug").value].weightBased && faltaPeso("pump-weight", "pump-output", "tv-bombas")) return null;
''')
d.rep('  function renderSri() {\n', '  function renderSri() {\n    if (faltaPeso("sri-weight", "sri-output", "tv-sri")) return null;\n')
d.rep('  function renderBurn() {\n', '  function renderBurn() {\n    if (faltaPeso("burn-weight", "burn-output", "tv-quemados")) return null;\n')
d.rep('$("tv-sri").textContent = "TET " + r.tet;', '$("tv-sri").textContent = "TET " + (r.tet || "—");')
d.rep('$("cv-ana").textContent = r.epiMg + " mg IM";', '$("cv-ana").textContent = r.epiMg ? r.epiMg + " mg IM" : "Falta el peso";')
d.rep('$("cv-status").textContent = r.hasIv ?', '$("cv-status").textContent = !(r.weight > 0) ? "Falta el peso" : r.hasIv ?')
d.rep('(cad.kLock ? "K+ BLOQ" : (cad.insulinRate + " UI/h"));', '(cad.kLock ? "K+ BLOQ" : cad.insulinRate ? cad.insulinRate + " UI/h" : "Falta el peso");')
for idc, que in (("sri-output", "la edad o el sexo"), ("trauma-output", "el peso"), ("evc-output", "el peso"), ("tox-output", "el peso"), ("ana-output", "el peso"), ("status-output", "el peso"), ("sca-output", "el peso"), ("sepsis-output", "el peso"), ("cad-output", "el peso")):
    d.txt, n = re.subn(r'(\$\("%s"\)\.innerHTML =)(\n.*?)(;\n)(?=\n    \$\("cv-kgluc"\)|    return r;|\n?  \})' % idc, lambda m: m.group(1) + " conHuecos(" + m.group(2) + ', "%s")' % que + m.group(3), d.txt, count=1, flags=re.S); assert n == 1, idc
# un dato vital borrado ya no cuenta como normal
d.rep('num($("tr-bd").value, -2));', 'num($("tr-bd").value, NaN));')
d.rep('  function renderTrauma() {\n', '''  function renderTrauma() {
    if (!(num($("tr-hr").value, 0) > 0) || !(num($("tr-sbp").value, 0) > 0)) {
      $("tv-trauma").textContent = "IC —"; $("trauma-output").innerHTML = '<div class="alert warn" data-falta><strong>Faltan la frecuencia cardiaca y la presión sistólica.</strong> Sin ellas no hay índice de choque.</div>'; return null;
    }
''')
d.rep('num($("evc-sbp").value, 160), num($("evc-dbp").value, 90), num($("evc-gluc").value, 120), nihss,', 'num($("evc-sbp").value, NaN), num($("evc-dbp").value, NaN), num($("evc-gluc").value, NaN), nihss,')
d.rep('    var inWindowIv = hrs <= 4.5;\n', '    if (!(sbp > 0) || !(dbp > 0) || !(gluc > 0)) blocks.push("Faltan presión arterial o glucosa capilar: captúralas antes de trombolizar.");\n\n    var inWindowIv = hrs <= 4.5;\n')
d.rep('num($("cad-k").value, 3.8)', 'num($("cad-k").value, NaN)')
d.rep('    var kLock = k < 3.5;\n    var kPlan = kLock\n', '    var kLock = k < 3.5; if (!(k > 0)) kLock = true; /* v1.31: sin potasio capturado tampoco se inicia insulina */\n    var kPlan = !(k > 0) ? "FALTA EL K+: captúralo antes de iniciar insulina." : kLock\n')
# los botones «A la nota» usan el mismo cálculo: si no hay resultado, no se manda nada
d.rep('''    var clean = String(text || "").trim();
    if (!clean) return;
    box.value''', '''    var clean = String(text || "").trim();
    if (!clean) return;
    if (/\\bNaN\\b|undefined/.test(clean)) { showToast("Faltan datos para ese cálculo: complétalos antes de mandarlo a la nota."); return; }
    box.value''')
# desde el Expediente
d.rep('"Verificar peso: no venía del Expediente (quedó el de la ficha por defecto).";', '"Falta el peso: no venía del Expediente.";')
s = D("apps/urg/selftest.js")
s.rep('/Verificar peso/.test(sinAlg.pending) && !/Verificar peso/.test(nueva.pending)', '/Falta el peso/.test(sinAlg.pending) && sinAlg.weight === null && sinAlg.sex === "" && !/Falta el peso/.test(nueva.pending)')
s.rep('solo iniciales (sin diagnóstico no se ve;', 'solo iniciales (sin paciente no se ve;')
s.rep('state.patients = [{ id: "px_pasos0", initials: "P.A.", bed: "Urg 1", age: 45, dx: "" }]; state.activePxId = "px_pasos0";', 'state.patients = []; state.activePxId = "";')
s.rep('''    check("66. v1.12 Escriba pendientes y purga: addPendientes respeta tope 30 y purge limpia sessionStorage", (function () {
      var p = getActivePatient();
      var prevPend = p.pending;
      var prevPxLs = localStorage.getItem(KEYS.patients);
      var prevSess = null;
      try { prevSess = sessionStorage.getItem("ra_v1_urg_scribe_pend"); } catch (e) {}
      try {
        p.pending = "";''', '''    check("66. v1.12 Escriba pendientes y purga: addPendientes respeta tope 30 y purge limpia sessionStorage", (function () {
      var prevList = state.patients, prevAct = state.activePxId, prevActLs = localStorage.getItem(KEYS.activePx);
      var prevPxLs = localStorage.getItem(KEYS.patients);
      var prevSess = null;
      var p = { id: "px_test66", initials: "T.S.", bed: "Urg 1", pending: "" };
      try { prevSess = sessionStorage.getItem("ra_v1_urg_scribe_pend"); } catch (e) {}
      try {
        state.patients = [p]; state.activePxId = p.id;
        p.pending = "";''')
s.rep('''      } finally {
        p.pending = prevPend;
        if (prevPxLs === null) localStorage.removeItem(KEYS.patients);
        else localStorage.setItem(KEYS.patients, prevPxLs);
        renderSbarPanel();''', '''      } finally {
        state.patients = prevList; state.activePxId = prevAct;
        if (prevPxLs === null) localStorage.removeItem(KEYS.patients);
        else localStorage.setItem(KEYS.patients, prevPxLs);
        if (prevActLs === null) localStorage.removeItem(KEYS.activePx);
        else localStorage.setItem(KEYS.activePx, prevActLs);
        renderSbarPanel();''')

d.rep('''    /* Eventos Bombas */
    $("pump-drug").addEventListener("change", function () {
      var d = PUMP_DRUGS[$("pump-drug").value];
      $("pump-amt").value = d.stdAmt;
      $("pump-vol").value = d.stdVol;
      $("pump-input-val").value = state.pumpMode === "to_ml" ? d.min : 10;
      renderPump();
    });''', '''    /* Eventos Bombas */
    var pumpLastDrug = $("pump-drug").value;
    $("pump-drug").addEventListener("change", function () {
      var cur = $("pump-drug").value;
      if (cur !== pumpLastDrug) {
        pumpLastDrug = cur;
        var d = PUMP_DRUGS[cur];
        $("pump-amt").value = d.stdAmt;
        $("pump-vol").value = d.stdVol;
        $("pump-input-val").value = state.pumpMode === "to_ml" ? d.min : 10;
      }
      renderPump();
    });''')

for f in ("renderPump", "renderSri", "renderTrauma", "renderBurn"):
    d.rep('      var r = %s();\n' % f, '      var r = %s();\n      if (!r) { showToast("Faltan datos para ese cálculo: complétalos antes de mandarlo a la nota."); return; }\n' % f)
d.rep('''  function addHistoryItem(kind, title, content) {
''', '''  function addHistoryItem(kind, title, content) {
    if (/\\bNaN\\b/.test(String(content || ""))) return; /* un cálculo sin peso no se archiva */
''')

# ------------------------------------------------------------------ 7. Geriatría: sin 78 años, 62 kg, mujer ni CFS 4 inventados; «Importar VGI» solo lleva lo que el médico capturó
d = D("apps/geri/index.html")
# Buscador móvil >= 16 px (evita zoom automático en iPhone)
d.rep('''    #quick-jump-input {
      flex: 1;
      min-width: 0;
      min-height: 0;
      height: 100%;
      border: none;
      background: transparent;
      padding: 0;
      box-shadow: none;
      font-size: 15.5px;
    }''', '''    #quick-jump-input {
      flex: 1;
      min-width: 0;
      min-height: 0;
      height: 100%;
      border: none;
      background: transparent;
      padding: 0;
      box-shadow: none;
      font-size: 16px;
    }''')
# HTML: ficha y receta sin valores prellenados; selects de calculadoras aceptan vacío
d.rep('<select id="ren-sexo" class="vgi-ren"><option value="F">Femenino</option><option value="M">Masculino</option></select>', '<select id="ren-sexo" class="vgi-ren"><option value="F">Femenino</option><option value="M">Masculino</option><option value="">Elige…</option></select>')
d.rep('<select id="hna-sexo" class="ag-hna"><option value="M">Hombre adulto mayor (ACT 0.50)</option><option value="F" selected>Mujer adulta mayor (ACT 0.45)</option></select>', '<select id="hna-sexo" class="ag-hna"><option value="M">Hombre adulto mayor (ACT 0.50)</option><option value="F" selected>Mujer adulta mayor (ACT 0.45)</option><option value="">Elige…</option></select>')
d.rep('<input type="number" id="rx-px-edad" min="50" max="115" value="78" />', '<input type="number" id="rx-px-edad" min="50" max="115" placeholder="Años" />')
d.rep('<input type="number" id="rx-px-peso" min="25" max="160" value="62" />', '<input type="number" id="rx-px-peso" min="25" max="160" placeholder="kg" />')
d.rep('<input type="number" id="px-in-edad" min="50" max="115" value="78" />', '<input type="number" id="px-in-edad" min="50" max="115" placeholder="Años" />')
d.rep('<select id="px-in-sexo"><option value="F">Femenino</option><option value="M">Masculino</option></select>', '<select id="px-in-sexo"><option value="">Elige…</option><option value="F">Femenino</option><option value="M">Masculino</option></select>')
d.rep('<input type="number" id="px-in-peso" min="25" max="160" value="62" />', '<input type="number" id="px-in-peso" min="25" max="160" placeholder="kg" />')
d.rep('<input type="number" id="px-in-cfs" min="1" max="9" value="4" />', '<input type="number" id="px-in-cfs" min="1" max="9" placeholder="1–9" />')
# Renal e Hipernatremia: si faltan datos, no se calculan con 78 años, 62 kg ni 60 kg
d.rep('''    function updateRenal() {
      const age = numVal("ren-edad", 78);
      const sex = $("ren-sexo").value || "F";
      const cr = numVal("ren-cr", 1.0);
      const weight = numVal("ren-peso", 62);
      const sarc = $("ren-sarc").checked;
      const epi = GERI.calcCKDEPI2021(age, sex, cr);
      const cg = GERI.calcCockcroftGault(age, sex, cr, weight);

      $("ren-ckdepi").textContent = epi.egfr;
      $("ren-stage").textContent = epi.stage + " mL/min/1.73m²";
      $("ren-cg").textContent = cg;
      setBoxLvl("ckdepi-mbox", epi.lvl);
      setBoxLvl("cg-mbox", cg < 30 ? "danger" : (cg < 60 ? "warn" : "ok"));
      setBadge($("renal-badge"), epi.stage, epi.lvl);
      setTileVal("tv-renal", Math.round(epi.egfr) + " mL", epi.lvl === "ok" ? "" : epi.lvl);

      const msgs = ["<strong>CKD-EPI 2021:</strong> " + epi.egfr + " mL/min/1.73m² (" + epi.stage + ") · <strong>Cockcroft-Gault:</strong> " + cg + " mL/min."];
      let lvl = epi.lvl;
      if (sarc || cr < 0.6) {
        lvl = lvl === "danger" ? "danger" : "warn";
        msgs.push("<strong>ADVERTENCIA SARCOPENIA / Cr BAJA:</strong> Creatinina sérica (" + cr + " mg/dL) puede estar falsamente baja por pérdida de masa muscular, sobreestimando la TFG real. Confirmar con Cistatina C antes de dosificar fármacos nefrotóxicos o de estrecho margen.");
      }
      if (epi.egfr < 30 || cg < 30) {
        msgs.push("<strong>TFG &lt;30 mL/min:</strong> contraindicados Metformina, AINEs y Alendronato; ajustar Enoxaparina, Gabapentina, Memantina y antibióticos.");
      } else if (epi.egfr < 60 || cg < 60) {
        msgs.push("<strong>TFG 30–59 mL/min:</strong> evitar AINEs, vigilar Metformina si &lt;45 y ajustar Gabapentina/anticoagulantes.");
      }
      setAlert("renal-alert", msgs.join("<br>"), lvl);
      state.lastScores.renal = "CKD-EPI 2021: " + epi.egfr + " mL/min/1.73m² (" + epi.stage + "), Cockcroft-Gault: " + cg + " mL/min" + (sarc || cr < 0.6 ? " [advertencia sarcopenia/Cr baja]" : "");
      state.lastScores.tfgNum = Math.round(Math.min(epi.egfr, cg));
    }''', '''    function updateRenal() {
      const age = numVal("ren-edad", NaN);
      const sex = $("ren-sexo").value;
      const cr = numVal("ren-cr", NaN);
      const weight = numVal("ren-peso", NaN);
      const sarc = $("ren-sarc").checked;
      delete state.lastScores.renal;
      delete state.lastScores.tfgNum;
      const faltan = [!(age > 0) ? "la edad" : "", sex !== "F" && sex !== "M" ? "el sexo" : "", !(cr > 0) ? "la creatinina" : ""].filter(Boolean);
      if (faltan.length) {
        $("ren-ckdepi").textContent = "--";
        $("ren-stage").textContent = "mL/min/1.73m²";
        $("ren-cg").textContent = "--";
        setBoxLvl("ckdepi-mbox", "warn");
        setBoxLvl("cg-mbox", "warn");
        setBadge($("renal-badge"), "Faltan datos", "warn");
        setTileVal("tv-renal", "--", "");
        setAlert("renal-alert", "<strong>Falta capturar " + faltan.join(", ") + ".</strong> Escríbelo aquí arriba o en la ficha para calcular la función renal.", "warn");
        return;
      }
      const epi = GERI.calcCKDEPI2021(age, sex, cr);
      const tienePeso = weight > 0;
      const cg = tienePeso ? GERI.calcCockcroftGault(age, sex, cr, weight) : null;

      $("ren-ckdepi").textContent = epi.egfr;
      $("ren-stage").textContent = epi.stage + " mL/min/1.73m²";
      $("ren-cg").textContent = tienePeso ? cg : "--";
      setBoxLvl("ckdepi-mbox", epi.lvl);
      setBoxLvl("cg-mbox", !tienePeso ? "warn" : (cg < 30 ? "danger" : (cg < 60 ? "warn" : "ok")));
      setBadge($("renal-badge"), epi.stage, epi.lvl);
      setTileVal("tv-renal", Math.round(epi.egfr) + " mL", epi.lvl === "ok" ? "" : epi.lvl);

      const msgs = ["<strong>CKD-EPI 2021:</strong> " + epi.egfr + " mL/min/1.73m² (" + epi.stage + ")" + (tienePeso ? " · <strong>Cockcroft-Gault:</strong> " + cg + " mL/min." : " · <strong>Cockcroft-Gault:</strong> falta el peso.")];
      let lvl = epi.lvl;
      if (!tienePeso && lvl === "ok") lvl = "warn";
      if (sarc || cr < 0.6) {
        lvl = lvl === "danger" ? "danger" : "warn";
        msgs.push("<strong>ADVERTENCIA SARCOPENIA / Cr BAJA:</strong> Creatinina sérica (" + cr + " mg/dL) puede estar falsamente baja por pérdida de masa muscular, sobreestimando la TFG real. Confirmar con Cistatina C antes de dosificar fármacos nefrotóxicos o de estrecho margen.");
      }
      if (epi.egfr < 30 || (tienePeso && cg < 30)) {
        msgs.push("<strong>TFG &lt;30 mL/min:</strong> contraindicados Metformina, AINEs y Alendronato; ajustar Enoxaparina, Gabapentina, Memantina y antibióticos.");
      } else if (epi.egfr < 60 || (tienePeso && cg < 60)) {
        msgs.push("<strong>TFG 30–59 mL/min:</strong> evitar AINEs, vigilar Metformina si &lt;45 y ajustar Gabapentina/anticoagulantes.");
      }
      setAlert("renal-alert", msgs.join("<br>"), lvl);
      state.lastScores.renal = "CKD-EPI 2021: " + epi.egfr + " mL/min/1.73m² (" + epi.stage + ")" + (tienePeso ? ", Cockcroft-Gault: " + cg + " mL/min" : "") + (sarc || cr < 0.6 ? " [advertencia sarcopenia/Cr baja]" : "");
      state.lastScores.tfgNum = tienePeso ? Math.round(Math.min(epi.egfr, cg)) : Math.round(epi.egfr);
    }''')
d.rep('''    function updateHiperna() {
      const na = numVal("hna-na", 140);
      const r = GERI.calcHipernatremia(
        na,
        numVal("hna-peso", 60),
        $("hna-sexo").value,
        numVal("hna-glu", 100),
        numVal("hna-bun", 18),
        numVal("hna-meta", 8)
      );''', '''    function updateHiperna() {
      const na = numVal("hna-na", NaN);
      const peso = numVal("hna-peso", NaN);
      const sexo = $("hna-sexo").value;
      delete state.lastScores.hiperna;
      const faltan = [!(na > 0) ? "el sodio (Na+)" : "", !(peso > 0) ? "el peso" : "", sexo !== "F" && sexo !== "M" ? "el sexo" : ""].filter(Boolean);
      if (faltan.length) {
        $("hna-def").textContent = "--";
        $("hna-act-sub").textContent = "ACT: --";
        $("hna-osm").textContent = "-- / --";
        $("hna-24h").textContent = "--";
        $("hna-cap-sub").textContent = "Tope <=8 mEq/L/24h";
        setBoxLvl("hna-def-box", "warn");
        setBadge($("hna-badge"), "Faltan datos", "warn");
        setTileVal("tv-hiperna", "--", "");
        setAlert("hna-alert", "<strong>Falta capturar " + faltan.join(", ") + ".</strong> Escríbelo aquí arriba o en la ficha para calcular el déficit de agua libre.", "warn");
        refreshGlobalAlerts();
        return;
      }
      const r = GERI.calcHipernatremia(
        na,
        peso,
        sexo,
        numVal("hna-glu", 100),
        numVal("hna-bun", 18),
        numVal("hna-meta", 8)
      );''')
d.rep('if (numVal("hna-na", 140) >= 150) list.push({ lvl: "danger", title: "Hipernatremia Na+ " + numVal("hna-na", 140) + " mEq/L",', 'if (numVal("hna-na", NaN) >= 150) list.push({ lvl: "danger", title: "Hipernatremia Na+ " + numVal("hna-na", NaN) + " mEq/L",')
# Receta: sin 78 años ni 62 kg inventados
d.rep('''        const peso = Number(px.peso) || 62;
        const parkinson = Boolean(px.parkinson);
        const fragil = Boolean(px.fragil) || peso < 50;''', '''        const peso = Number(px.peso) > 0 ? Number(px.peso) : null;
        const parkinson = Boolean(px.parkinson);
        const fragil = Boolean(px.fragil) || (peso !== null && peso < 50);''')
d.rep('''          if (it.key === "paracetamol" && fragil) {
            it._warn.push("Fragilidad / bajo peso / hepatopatía: limitar Paracetamol a máximo 2,000 mg/día (500 mg c/6–8 h).");
          }''', '''          if (it.key === "paracetamol" && fragil) {
            it._warn.push("Fragilidad / bajo peso / hepatopatía: limitar Paracetamol a máximo 2,000 mg/día (500 mg c/6–8 h).");
          } else if (it.key === "paracetamol" && peso === null) {
            it._warn.push("Peso sin capturar: verifica si es < 50 kg (en bajo peso o fragilidad limitar Paracetamol a máximo 2,000 mg/día).");
          }''')
d.rep('''      return {
        nombre: ($("rx-px-nombre").value || "").trim() || "[NO REFERIDO]",
        edad: numVal("rx-px-edad", 78),
        peso: numVal("rx-px-peso", 62),''', '''      return {
        nombre: ($("rx-px-nombre").value || "").trim() || "[NO REFERIDO]",
        edad: numVal("rx-px-edad", null),
        peso: numVal("rx-px-peso", null),''')
d.rep('"Paciente: " + px.nombre + " | Edad: " + px.edad + " años | Peso: " + px.peso + " kg" + raTfgLinea(px.tfg),', '"Paciente: " + px.nombre + " | Edad: " + (px.edad > 0 ? px.edad + " años" : "[NO REFERIDO]") + " | Peso: " + (px.peso > 0 ? px.peso + " kg" : "[NO REFERIDO]") + raTfgLinea(px.tfg),')
# Viaje redondo desde Expediente: lo que falta queda vacío (sin 78, 62, F ni CFS 4)
d.rep('''      const f = prev ? Object.assign({}, prev) : { id: "px_" + now, ts: now, ini: p.ini, cama: "", edad: p.edad || 78, sexo: p.sexo || "F", peso: p.pesoKg || 62,
        tfg: p.tfg || null, cuidador: "", cfs: 4, alergias: p.alergias || "", dx: p.dx || "", parkinson: false };''', '''      const f = prev ? Object.assign({}, prev) : { id: "px_" + now, ts: now, ini: p.ini, cama: "", edad: p.edad || null, sexo: p.sexo || "", peso: p.pesoKg || null,
        tfg: p.tfg || null, cuidador: "", cfs: null, alergias: p.alergias || "", dx: p.dx || "", parkinson: false };''')
d.rep('(r.faltan ? ". Revisa edad y peso: no venían del Expediente." : ".")', '(r.faltan ? ". Falta capturar edad o peso (no venían del Expediente)." : ".")')
# Nota y «Importar VGI»: solo lo capturado
d.rep('''      if (clin) $("vgi-esf-clinica").value = clin;
      if (func) $("vgi-esf-funcional").value = func;
      if (ment) $("vgi-esf-mental").value = ment;
      if (soc && !$("vgi-esf-social").value.trim()) $("vgi-esf-social").value = soc;
      showToast("Escalas VGI y agudos importados a las 4 esferas.");''', '''      if (!clin && !func && !ment && !soc) {
        showToast("Aún no has capturado escalas VGI para este paciente.");
        return;
      }
      if (clin) $("vgi-esf-clinica").value = clin;
      if (func) $("vgi-esf-funcional").value = func;
      if (ment) $("vgi-esf-mental").value = ment;
      if (soc && !$("vgi-esf-social").value.trim()) $("vgi-esf-social").value = soc;
      showToast("Escalas VGI y agudos importados a las 4 esferas.");''')
d.rep('("Paciente: " + px.ini + " | Edad: " + px.edad + " años | Sexo: " + px.sexo + " | Cama/Servicio: "', '("Paciente: " + px.ini + " | Edad: " + (px.edad ? px.edad + " años" : "[NO REFERIDO]") + " | Sexo: " + (px.sexo || "[NO REFERIDO]") + " | Cama/Servicio: "')
# Ficha y sincronización sin fabricar datos ni llenar lastScores sin intervención del médico
d.rep('''      if (!px) {
        $("px-chip-lbl").textContent = "Px";
        btnPx.classList.remove("has-ficha");
        $("kpi-px-val").textContent = "Sin Px";
        $("kpi-px-lbl").textContent = "Toca para cargar ficha geriátrica y TFG";
        $("urg-sum-pt").textContent = "Sin paciente activo";
        raHcRefresh();
        return;
      }
      $("px-chip-lbl").textContent = px.ini;
      btnPx.classList.add("has-ficha");
      $("kpi-px-val").textContent = px.ini + " · " + px.edad + "a";
      $("kpi-px-lbl").textContent = "TFG " + raTfgTxt(px.tfg) + " · CFS " + px.cfs + (px.parkinson ? " · PARKINSON/LEWY" : "");
      $("urg-sum-pt").textContent = px.ini + " (" + px.edad + "a · " + (px.cama || "Piso") + ")";

      // Sincronizar campos clínicos de forma segura
      $("ren-edad").value = px.edad;
      $("ren-sexo").value = px.sexo;
      $("ren-peso").value = px.peso;
      $("hna-peso").value = px.peso;
      $("hna-sexo").value = px.sexo;
      $("cfs-select").value = String(px.cfs || 4);
      $("del-parkinson").checked = Boolean(px.parkinson);
      $("orto-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;
      $("rx-px-nombre").value = px.ini;
      $("rx-px-edad").value = px.edad;
      $("rx-px-peso").value = px.peso;
      $("rx-px-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;
      raTfgNota("rx-px-tfg-nota", true, px.tfg);
      $("rx-px-dx").value = px.dx || "";
      $("rx-px-parkinson").checked = Boolean(px.parkinson);
      $("rx-px-fragil").checked = (Number(px.cfs) || 4) >= 5 || (Number(px.peso) || 62) < 50;
      $("lab-fragil").checked = (Number(px.cfs) || 4) >= 5;

      updateFragil();
      updateRenal();
      updateDelirium();
      updateOrto();
      updateHiperna();
      updateLabs();
      renderRx();
      raHcRefresh();''', '''      if (!px) {
        $("px-chip-lbl").textContent = "Px";
        btnPx.classList.remove("has-ficha");
        $("kpi-px-val").textContent = "Sin Px";
        $("kpi-px-lbl").textContent = "Toca para cargar ficha geriátrica y TFG";
        $("urg-sum-pt").textContent = "Sin paciente activo";
        ["rx-px-nombre", "rx-px-edad", "rx-px-peso", "rx-px-tfg", "rx-px-dx"].forEach((id) => { $(id).value = ""; });
        $("rx-px-parkinson").checked = false;
        $("rx-px-fragil").checked = false;
        raTfgNota("rx-px-tfg-nota", false, "");
        renderRx();
        raHcRefresh();
        return;
      }
      $("px-chip-lbl").textContent = px.ini;
      btnPx.classList.add("has-ficha");
      $("kpi-px-val").textContent = px.ini + (px.edad ? " · " + px.edad + "a" : "");
      $("kpi-px-lbl").textContent = "TFG " + raTfgTxt(px.tfg) + " · CFS " + (px.cfs || "sin capturar") + (px.parkinson ? " · PARKINSON/LEWY" : "");
      const urgSub = [px.edad ? px.edad + "a" : "", px.cama || ""].filter(Boolean).join(" · ");
      $("urg-sum-pt").textContent = px.ini + (urgSub ? " (" + urgSub + ")" : "");

      // Sincronizar campos clínicos de forma segura (vacío queda vacío, nunca valores inventados)
      $("ren-edad").value = px.edad || "";
      $("ren-sexo").value = px.sexo || "";
      $("ren-peso").value = px.peso || "";
      $("hna-peso").value = px.peso || "";
      $("hna-sexo").value = px.sexo || "";
      if (px.cfs) $("cfs-select").value = String(px.cfs);
      $("del-parkinson").checked = Boolean(px.parkinson);
      $("orto-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;
      $("rx-px-nombre").value = px.ini;
      $("rx-px-edad").value = px.edad || "";
      $("rx-px-peso").value = px.peso || "";
      $("rx-px-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;
      raTfgNota("rx-px-tfg-nota", true, px.tfg);
      $("rx-px-dx").value = px.dx || "";
      $("rx-px-parkinson").checked = Boolean(px.parkinson);
      $("rx-px-fragil").checked = (px.cfs != null && Number(px.cfs) >= 5) || (px.peso != null && Number(px.peso) > 0 && Number(px.peso) < 50);
      $("lab-fragil").checked = px.cfs != null ? Number(px.cfs) >= 5 : true;

      const prevScores = Object.assign({}, state.lastScores);
      updateFragil();
      updateRenal();
      updateDelirium();
      updateOrto();
      updateHiperna();
      updateLabs();
      state.lastScores = prevScores; /* v1.33: sincronizar la ficha no cuenta como escalas capturadas para «Importar VGI» */
      renderRx();
      raHcRefresh();''')
d.rep('''          '<span class="fr-main"><span class="fr-l1">' + escHtml(p.cama || "Sin cama") + " · " + p.edad + "a (" + p.sexo + ") · TFG " + raTfgTxt(p.tfg) + "</span>" +''', '''          '<span class="fr-main"><span class="fr-l1">' + escHtml([p.cama || "Sin cama", p.edad ? p.edad + "a" + (p.sexo ? " (" + p.sexo + ")" : "") : (p.sexo || ""), "TFG " + raTfgTxt(p.tfg)].filter(Boolean).join(" · ")) + "</span>" +''')
d.rep('''      if (act) {
        $("px-in-ini").value = act.ini || "";
        $("px-in-cama").value = act.cama || "";
        $("px-in-edad").value = act.edad || 78;
        $("px-in-sexo").value = act.sexo || "F";
        $("px-in-peso").value = act.peso || 62;
        $("px-in-tfg").value = act.tfg || "";
        $("px-in-cuidador").value = act.cuidador || "";
        $("px-in-cfs").value = act.cfs || 4;
        $("px-in-alergias").value = act.alergias || "";
        $("px-in-dx").value = act.dx || "";
        $("px-in-parkinson").checked = Boolean(act.parkinson);
        raTfgNota("px-in-tfg-nota", true, act.tfg);
      }''', '''      if (act) {
        $("px-in-ini").value = act.ini || "";
        $("px-in-cama").value = act.cama || "";
        $("px-in-edad").value = act.edad || "";
        $("px-in-sexo").value = act.sexo || "";
        $("px-in-peso").value = act.peso || "";
        $("px-in-tfg").value = act.tfg || "";
        $("px-in-cuidador").value = act.cuidador || "";
        $("px-in-cfs").value = act.cfs || "";
        $("px-in-alergias").value = act.alergias || "";
        $("px-in-dx").value = act.dx || "";
        $("px-in-parkinson").checked = Boolean(act.parkinson);
        raTfgNota("px-in-tfg-nota", true, act.tfg);
      } else {
        ["px-in-ini", "px-in-cama", "px-in-edad", "px-in-sexo", "px-in-peso", "px-in-tfg", "px-in-cuidador", "px-in-cfs", "px-in-alergias", "px-in-dx"].forEach((id) => { $(id).value = ""; });
        $("px-in-parkinson").checked = false;
        raTfgNota("px-in-tfg-nota", false, "");
      }''')
d.rep('''          lines.push((i + 1) + ". [" + p.ini + "] · " + (p.cama || "Sin cama") + " · " + p.edad + " años (" + p.sexo + ")");
          lines.push("   TFG: " + (raTfgOk(p.tfg) === null ? "sin capturar" : p.tfg + " mL/min") + " | CFS: " + p.cfs + " | Alergias: " + (p.alergias || "Negadas") + (p.parkinson ? " | CANDADO: PARKINSON/LEWY (NO HALOPERIDOL)" : ""));''', '''          lines.push((i + 1) + ". [" + p.ini + "] · " + (p.cama || "Sin cama") + (p.edad ? " · " + p.edad + " años" : "") + (p.sexo ? " (" + p.sexo + ")" : ""));
          lines.push("   TFG: " + (raTfgOk(p.tfg) === null ? "sin capturar" : p.tfg + " mL/min") + " | CFS: " + (p.cfs || "sin capturar") + " | Alergias: " + (p.alergias || "sin capturar") + (p.parkinson ? " | CANDADO: PARKINSON/LEWY (NO HALOPERIDOL)" : ""));''')
d.rep('''        $("px-in-edad").value = 78;
        $("px-in-sexo").value = "F";
        $("px-in-peso").value = 62;
        $("px-in-tfg").value = "";
        raTfgNota("px-in-tfg-nota", false, "");
        $("px-in-cuidador").value = "";
        $("px-in-cfs").value = 4;''', '''        $("px-in-edad").value = "";
        $("px-in-sexo").value = "";
        $("px-in-peso").value = "";
        $("px-in-tfg").value = "";
        raTfgNota("px-in-tfg-nota", false, "");
        $("px-in-cuidador").value = "";
        $("px-in-cfs").value = "";''')
d.rep('''          edad: numVal("px-in-edad", 78),
          sexo: $("px-in-sexo").value || "F",
          peso: numVal("px-in-peso", 62),
          tfg: numVal("px-in-tfg", null),
          cuidador: ($("px-in-cuidador").value || "").trim(),
          cfs: numVal("px-in-cfs", 4),''', '''          edad: numVal("px-in-edad", null),
          sexo: $("px-in-sexo").value || "",
          peso: numVal("px-in-peso", null),
          tfg: numVal("px-in-tfg", null),
          cuidador: ($("px-in-cuidador").value || "").trim(),
          cfs: numVal("px-in-cfs", null),''')
d.rep('''      updateLabs();
      renderRx();
      syncActivePxToUI();''', '''      updateLabs();
      state.lastScores = {}; /* v1.33: los ejemplos iniciales no se importan como valoración capturada */
      renderRx();
      syncActivePxToUI();''')
D("apps/geri/selftest.js").rep('sinPeso.faltan === true && sinPeso.ficha.peso === 62', 'sinPeso.faltan === true && sinPeso.ficha.peso === null && sinPeso.ficha.edad === null && sinPeso.ficha.sexo === "" && sinPeso.ficha.cfs === null')

# ------------------------------------------------------------------ 8. Psiquiatría: sin sexo ni alergias «Negadas» inventados; sin 70 kg silenciosos en ATC; receta limpia al cambiar de paciente
d = D("apps/psiq/index.html")
d.rep('<select id="ficha-sexo"><option value="M">Hombre</option><option value="F">Mujer</option><option value="X">Otro</option></select>', '<select id="ficha-sexo"><option value="">Elige…</option><option value="M">Hombre</option><option value="F">Mujer</option><option value="X">Otro</option></select>')
d.rep('''      const kg = Math.max(20, Number(opts.kg) || 70);''', '''      const pesoOk = opts.kg !== "" && opts.kg !== null && opts.kg !== undefined && Number.isFinite(Number(opts.kg)) && Number(opts.kg) > 0;
      const kg = pesoOk ? Math.max(20, Number(opts.kg)) : NaN;''')
d.rep('''      let atcOut = "QRS normal", atcLevel = "ok", atcMsg = "";
      const bicarbMin = Math.round(kg * 1);
      const bicarbMax = Math.round(kg * 2);
      const needBicarb = (Number.isFinite(qrs) && qrs >= 100) || atcConv || atcHpot;
      if (needBicarb) {
        atcLevel = "danger";
        atcOut = (Number.isFinite(qrs) ? "QRS " + qrs + " ms · " : "") + "NaHCO₃ " + bicarbMin + "–" + bicarbMax + " mEq IV";
        atcMsg = "INTOXICACIÓN GRAVE POR ATC: Administrar BICARBONATO DE SODIO IV 1–2 mEq/kg en bolo (" + bicarbMin + "–" + bicarbMax + " mEq para " + kg + " kg), meta pH sérico 7.45–7.55 y estrechamiento del QRS. Evitar antiarrítmicos clase IA/IC y flumazenil.";
      } else if (Number.isFinite(qrs) && qrs > 0) {
        atcOut = "QRS " + qrs + " ms (<100 ms)";
        atcMsg = "QRS <100 ms: continuar monitoreo ECG seriado al menos 6 horas en sospecha de ingesta de ATC.";
      }''', '''      let atcOut = pesoOk ? "QRS normal" : "Sin peso", atcLevel = "ok", atcMsg = "";
      const bicarbMin = pesoOk ? Math.round(kg * 1) : NaN;
      const bicarbMax = pesoOk ? Math.round(kg * 2) : NaN;
      const needBicarb = (Number.isFinite(qrs) && qrs >= 100) || atcConv || atcHpot;
      if (needBicarb) {
        atcLevel = "danger";
        atcOut = (Number.isFinite(qrs) ? "QRS " + qrs + " ms · " : "") + (pesoOk ? "NaHCO₃ " + bicarbMin + "–" + bicarbMax + " mEq IV" : "Falta el peso (1–2 mEq/kg IV)");
        atcMsg = "INTOXICACIÓN GRAVE POR ATC: Administrar BICARBONATO DE SODIO IV 1–2 mEq/kg en bolo (" + (pesoOk ? bicarbMin + "–" + bicarbMax + " mEq para " + kg + " kg" : "captura el peso arriba para calcular los mEq") + "), meta pH sérico 7.45–7.55 y estrechamiento del QRS. Evitar antiarrítmicos clase IA/IC y flumazenil.";
      } else if (Number.isFinite(qrs) && qrs > 0) {
        atcOut = "QRS " + qrs + " ms (<100 ms)";
        atcMsg = "QRS <100 ms: continuar monitoreo ECG seriado al menos 6 horas en sospecha de ingesta de ATC.";
      } else if (!pesoOk && !liMsg) {
        atcMsg = "Falta el peso estimado para calcular dosis de bicarbonato si QRS ≥ 100 ms.";
      }''')
d.rep('const ptAlg = $("rx-pt-allergies").value.trim() || "Negadas";', 'const ptAlg = $("rx-pt-allergies").value.trim() || "sin capturar";')
d.rep('''      const lockRes = evaluateRxLocks(state.rxItems, flags);
      $("rx-locks-alert").innerHTML = lockRes.alerts''', '''      const lockRes = evaluateRxLocks(state.rxItems, flags);
      const rxAlerts = (state.rxItems.length && !$("rx-pt-allergies").value.trim() ? [{ level: "warn", text: "Alergias sin capturar: pregúntalas antes de emitir (si no tiene, escribe «Negadas»)." }] : []).concat(lockRes.alerts);
      $("rx-locks-alert").innerHTML = rxAlerts''')
d.rep('"Paciente (iniciales): " + (ficha ? ficha.ini + " (" + (ficha.edad || "?") + " años, " + ficha.sexo + ")" : "[NO REFERIDO]") +', '"Paciente (iniciales): " + (ficha ? ficha.ini + (ficha.edad || ficha.sexo ? " (" + [ficha.edad ? ficha.edad + " años" : "", ficha.sexo || ""].filter(Boolean).join(", ") + ")" : "") : "[NO REFERIDO]") +')
d.rep('''      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) el.value = ""; });
      state.rxItems = [];
      renderRx();''', '''      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) el.value = ""; });
      ["rx-pt-name", "rx-pt-age", "rx-pt-dx", "rx-pt-allergies"].forEach((id) => { const el = $(id); if (el) el.value = ""; });
      ["rx-flag-preg", "rx-flag-qtc", "rx-flag-hepatic", "rx-flag-renal"].forEach((id) => { const el = $(id); if (el) el.checked = false; });
      state.rxItems = [];
      renderRx();''')
d.rep('''      const raAid = active ? active.id : "";
      if (raNotaUltimoPx != null && raNotaUltimoPx !== raAid && !raNotaEnPruebas) raNotaReset();
      raNotaUltimoPx = raAid; raNotaUltimoIni = active ? (active.ini || "Px") : "";''', '''      const raAid = active ? active.id : "";
      const cambioPx = raNotaUltimoPx !== raAid;
      if (raNotaUltimoPx != null && cambioPx && !raNotaEnPruebas) raNotaReset();
      raNotaUltimoPx = raAid; raNotaUltimoIni = active ? (active.ini || "Px") : "";
      if (cambioPx && !raNotaEnPruebas) {
        $("rx-pt-name").value = active ? (active.ini || "") : "";
        $("rx-pt-age").value = active ? (active.edad || "") : "";
        $("rx-pt-dx").value = active ? (active.dx || "") : "";
        $("rx-pt-allergies").value = active ? (active.alergias || "") : "";
        renderRx();
      }''')
d.rep('$("ficha-sexo").value = f ? f.sexo : "M";', '$("ficha-sexo").value = f ? (f.sexo || "") : "";')
d.rep('''              '<div class="ent-card"><strong>' + escapeHtml(f.ini) + " (" + escapeHtml(f.edad || "?") + " a · " + escapeHtml(f.sexo) + ") — " + escapeHtml(f.cama || "Urg/Piso") + "</strong>" +
              '<p class="muted-copy" style="margin-top:4px;">Dx: ' + escapeHtml(f.dx || "Pendiente") + " | Alergias: " + escapeHtml(f.alergias || "Negadas") + "</p>" +''', '''              '<div class="ent-card"><strong>' + escapeHtml(f.ini) + (f.edad || f.sexo ? " (" + escapeHtml([f.edad ? f.edad + " a" : "", f.sexo || ""].filter(Boolean).join(" · ")) + ")" : "") + " — " + escapeHtml(f.cama || "Urg/Piso") + "</strong>" +
              '<p class="muted-copy" style="margin-top:4px;">Dx: ' + escapeHtml(f.dx || "Pendiente") + " | Alergias: " + escapeHtml(f.alergias || "sin capturar") + "</p>" +''')
d.rep('''          lines.push((idx + 1) + ". " + f.ini + " (" + (f.edad || "?") + "a/" + f.sexo + ") · " + (f.cama || "Urgencias"));
          lines.push("   Dx: " + (f.dx || "[Sin dx]") + " | Alergias: " + (f.alergias || "Negadas"));''', '''          lines.push((idx + 1) + ". " + f.ini + (f.edad || f.sexo ? " (" + [f.edad ? f.edad + "a" : "", f.sexo || ""].filter(Boolean).join("/") + ")" : "") + " · " + (f.cama || "Urgencias"));
          lines.push("   Dx: " + (f.dx || "[Sin dx]") + " | Alergias: " + (f.alergias || "sin capturar"));''')
d.rep('$("ficha-sexo").value = "M";', '$("ficha-sexo").value = "";')

# ------------------------------------------------------------------ 9. Sube una versión en las 15 especialidades con su prueba y actualiza Hub, CLAUDE.md y pruebas/e2e_ra.cjs
BASE_TEST = (
    'var C = window.RACaptura; '
    'if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; '
    'var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); '
    'var n = C.leer("Ana 40 F no es alérgica a medicamentos"); '
    'if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; '
)
EXTRA_TEST = {
    "tyo": 'return !!document.getElementById("btn-fab-ingreso") && !!C.APPS.tyo;',
    "mg": 'return !!document.getElementById("ra-mas") && !!document.getElementById("btn-ficha-guardar") && !!document.getElementById("btn-ficha-hc");',
    "gyo": 'return !!document.getElementById("ra-mas") && document.getElementById("ficha-rh").options[0].value === "" && document.getElementById("ficha-g").defaultValue === "";',
    "pedi": 'return !!document.getElementById("ra-mas") && RA_NOTA_FICHA.indexOf("cre-mes") >= 0 && C.leer("RN de Martínez 3 días 3200 g", { pedi: true }).peso === 3.2;',
    "anest": 'return !!document.getElementById("ra-mas") && document.getElementById("f-peso").defaultValue === "" && document.getElementById("f-edad").defaultValue === "" && document.getElementById("f-sexo").options[0].value === "";',
    "urg": 'return !!document.getElementById("ra-mas") && document.getElementById("ficha-weight").defaultValue === "" && document.getElementById("ficha-age").defaultValue === "" && document.getElementById("ficha-sex").options[0].value === "";',
    "geri": 'return !!document.getElementById("ra-mas") && document.getElementById("px-in-peso").defaultValue === "" && document.getElementById("px-in-edad").defaultValue === "" && document.getElementById("px-in-cfs").defaultValue === "" && document.getElementById("px-in-sexo").options[0].value === "";',
    "psiq": 'return !!document.getElementById("ra-mas") && document.getElementById("ficha-sexo").options[0].value === "" && isNaN(calcLitioATC({ qrs: 116, kg: "" }).bicarbMin);',
}
for app in ESP:
    tit = "Captura rápida en Nuevo ingreso: renglón «Escríbelo todo junto» y teclado numérico (RACaptura 1.0)" if app == "tyo" else "Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)"
    nota = "Captura rápida en Nuevo ingreso [«Escríbelo todo junto» y teclado numérico, RACaptura 1.0]" if app == "tyo" else "Captura rápida [botón (+), «Escríbelo todo junto», escalas aisladas por paciente y sin datos inventados, RACaptura 1.0]"
    cond = BASE_TEST + EXTRA_TEST.get(app, 'return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function";')
    version(app, tit, cond, nota)

for d in DOCS.values(): d.save()
