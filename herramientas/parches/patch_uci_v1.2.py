# UCI v1.1 -> v1.2: calculadora SOFA-2 (Ranzani, Singer, Salluh et al., JAMA 2025;334(23):2090–2103, tabla 2 y notas)
# junto al SOFA original de 1996 (Sepsis-3 se sigue definiendo con él), y claves de GPC IMSS verificadas.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 39 (5 dic 2026).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "uci", "index.html"); W = os.path.join(ROOT, "apps", "uci", "sw.js")
s = rd(H)

# 1. Mosaico
TILE_SOFA = '<span class="tile-title">SOFA</span><span class="tile-sub">Sepsis-3 · 0–24</span></button>\n'
s = rep(s, TILE_SOFA, TILE_SOFA +
  '          <button type="button" class="tile" data-calc="sofa2"><div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-sof2-val">--</span></div><span class="tile-title">SOFA-2</span><span class="tile-sub">JAMA 2025 · 0–24</span></button>\n')

# 2. Panel
SEL = lambda i, opts: ('<span class="select-wrap"><select id="' + i + '">' + "".join('<option value="%s">%s</option>' % o for o in opts) + '</select><svg class="ic"><use href="#i-chevron"/></svg></span>')
NUM = lambda i, lbl, ph="", val="", step="any": '<label class="field">' + lbl + '<input type="number" id="' + i + '" inputmode="decimal" step="' + step + '" placeholder="' + ph + '"' + (' value="' + val + '"' if val else "") + ' /></label>'
CHK = lambda i, lbl: '<label class="check-pill"><input type="checkbox" id="' + i + '" /> ' + lbl + '</label>'
panel = (
  '        <div id="calc-sofa2" class="calc-panel">\n'
  '          <div class="card">\n'
  '            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>SOFA-2 (JAMA 2025)</h3><span class="badge" id="sof2-badge">--</span></div>\n'
  '            <div class="alert info" style="margin-top:0">Peor valor de cada órgano en 24 h. Sepsis-3 se sigue definiendo con el SOFA original; SOFA-2 describe la gravedad de la disfunción orgánica.</div>\n'
  '            <div class="inset">\n'
  '              <div class="mini-label">Cerebro</div>\n'
  '              <div class="grid-2">' + NUM("s2-gcs", "Glasgow (3–15)", "", "15", "1") + '</div>\n'
  '              <div class="checks">' + CHK("s2-delirio", "Recibe tratamiento farmacológico para delirio") + CHK("s2-mioclono", "Mioclono generalizado") + '</div>\n'
  '              <div class="ref-text">Sedado: usa el último Glasgow antes de sedar (si no se conoce, cuenta 0). Si no se evalúan los 3 dominios, usa el mejor motor.</div>\n'
  '              <div class="mini-label">Respiratorio</div>\n'
  '              <div class="grid-2">' + NUM("s2-pf", "PaO₂/FiO₂", "300") + NUM("s2-sf", "SpO₂/FiO₂ (sin gasometría)", "") + '</div>\n'
  '              <div class="checks">' + CHK("s2-adv", "Soporte respiratorio avanzado (alto flujo, CPAP, VNI o VMI), o no disponible por techo terapéutico") + '</div>\n'
  '              <label class="field">ECMO' + SEL("s2-ecmo", [("", "Sin ECMO"), ("resp", "ECMO por falla respiratoria (+4 respiratorio)"), ("cv", "ECMO por indicación cardiovascular (+4 respiratorio y cardiovascular)")]) + '</label>\n'
  '              <div class="ref-text">SpO₂/FiO₂ solo si no hay PaO₂/FiO₂ y la SpO₂ es menor de 98 %. Sin soporte avanzado, el máximo respiratorio es 2.</div>\n'
  '              <div class="mini-label">Cardiovascular</div>\n'
  '              <label class="field">Vasopresores (infusión continua ≥ 1 h)' + SEL("s2-cv", [
      ("0", "PAM ≥ 70 mmHg sin vasopresor (0)"),
      ("1", "PAM &lt; 70 mmHg sin vasopresor (+1)"),
      ("2", "NE + adrenalina ≤ 0.2 µg/kg/min, u otro vasopresor o inotrópico; dopamina sola ≤ 20 (+2)"),
      ("3", "NE + adrenalina &gt; 0.2–0.4, o ≤ 0.2 con otro fármaco; dopamina sola &gt; 20–40 (+3)"),
      ("4", "NE + adrenalina &gt; 0.4, o 0.2–0.4 con otro fármaco, o soporte mecánico; dopamina sola &gt; 40 (+4)"),
      ("pam", "Sin vasopresor disponible o por techo terapéutico: puntuar por PAM")]) + '</label>\n'
  '              <div class="grid-2">' + NUM("s2-pam", "PAM (mmHg)", "") + '</div>\n'
  '              <div class="ref-text">Norepinefrina en base: 1 mg de base = 2 mg de bitartrato monohidratado. Soporte mecánico: ECMO VA, balón intraaórtico, LVAD o bomba microaxial. Por PAM: 60–69 = 1, 50–59 = 2, 40–49 = 3, &lt; 40 = 4.</div>\n'
  '              <div class="mini-label">Hígado, riñón y coagulación</div>\n'
  '              <div class="grid-2">' + NUM("s2-bil", "Bilirrubina (mg/dL)", "1.0") + NUM("s2-cr", "Creatinina (mg/dL)", "1.0") + NUM("s2-plt", "Plaquetas (×10³/µL)", "150") + '</div>\n'
  '              <label class="field">Uresis' + SEL("s2-uo", [("", "Sin dato o normal"), ("1", "&lt; 0.5 mL/kg/h por 6–12 h (+1)"), ("2", "&lt; 0.5 mL/kg/h por 12 h o más (+2)"), ("3", "&lt; 0.3 mL/kg/h por 24 h o más, o anuria por 12 h o más (+3)")]) + '</label>\n'
  '              <div class="checks">' + CHK("s2-trr", "En terapia de reemplazo renal por causa renal, o con criterios para iniciarla (+4)") + '</div>\n'
  '              <div class="ref-text">Criterios de TRR: creatinina &gt; 1.2 mg/dL o uresis &lt; 0.3 mL/kg/h por más de 6 h, más K ≥ 6.0 mmol/L o pH ≤ 7.20 con HCO₃ ≤ 12 mmol/L. En TRR intermitente cuenta 4 también los días sin sesión.</div>\n'
  '            </div>\n'
  '            <div class="metric-row"><div class="metric-box"><div class="metric-label">SOFA-2</div><div class="metric-val" id="sof2-total">--</div><div class="metric-sub">de 24</div></div></div>\n'
  '            <div id="sof2-res" class="alert"></div>\n'
  '            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-sof2-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>\n'
  '            <div class="alert info fuente-uci" data-topic="sofa2"></div>\n'
  '          </div>\n'
  '        </div>\n\n')
s = rep(s, '        <div id="calc-qsofa" class="calc-panel">\n', panel + '        <div id="calc-qsofa" class="calc-panel">\n')

# 3. Fuentes
s = rep(s, "SOFA-2 (JAMA 2025): POR PRECISAR para la v1.1. Marco nacional: GPC IMSS de sepsis y choque séptico en el adulto (clave y año: POR PRECISAR).",
           "SOFA-2 (JAMA 2025) va en su propia calculadora. Marco nacional: GPC IMSS-084-08 Diagnóstico y tratamiento de sepsis grave y choque séptico en el adulto (2009; anterior a Sepsis-3).")
s = rep(s, '        qsofa: { titulo: "qSOFA",',
  '        sofa2: { titulo: "SOFA-2", fuente: "Ranzani, Singer, Salluh et al., JAMA 2025;334(23):2090–2103 (SOFA-2, tabla 2 y sus notas). Sepsis-3 se sigue definiendo con el SOFA original (Singer et al., JAMA 2016). POR PRECISAR: redacción exacta de los cortes de uresis y de anuria, lista de fármacos para delirio (el artículo remite a PADIS 2018) y una posible errata en la celda cardiovascular de 4 puntos. Sin mortalidad. Aprobado por el médico (DECISIONES-MEDICO fila 39)." },\n'
  '        qsofa: { titulo: "qSOFA",')
s = rep(s, "Marco nacional: GPC IMSS de SDRA o ventilación mecánica (clave y año: POR PRECISAR).",
           "Marco nacional: no se encontró GPC IMSS de SDRA del adulto (POR PRECISAR); IMSS-624-24 trata la neumonía asociada a ventilación, no el SDRA.")
s = rep(s, "Marco nacional: GPC IMSS de sedación y analgesia en UCI (clave y año: POR PRECISAR).",
           "Marco nacional: no se encontró GPC IMSS de sedación y analgesia en UCI (POR PRECISAR); respaldo: PADIS 2018.")
s = rep(s, "Marco nacional: GPC IMSS de nutrición en el paciente crítico (clave y año: POR PRECISAR).",
           "Marco nacional: GPC IMSS-818-17 Nutrición parenteral y enteral en el paciente adulto en estado crítico (CENETEC 2017; vigencia posterior a 2022: POR PRECISAR).")

# 4. Lógica
s = rep(s, "      function computeQsofa(fr, pas, mental) {\n",
  r'''      // SOFA-2 (Ranzani et al., JAMA 2025; tabla 2 y notas). Peor valor en 24 h; faltantes cuentan 0.
      function computeSofa2(o) {
        const faltan = [], num = (v) => (v === "" || v === null || v === undefined ? NaN : Number(v));
        let sn = 0, resp = 0, cv = 0, hep = 0, ren = 0, coag = 0;
        if (fin(o.gcs)) sn = o.gcs >= 15 ? 0 : o.gcs >= 13 ? 1 : o.gcs >= 9 ? 2 : o.gcs >= 6 ? 3 : 4; else faltan.push("Glasgow");
        if (o.delirio) sn = Math.max(sn, 1);
        if (o.mioclono) sn = 4;
        const tope = (p) => (o.adv ? p : Math.min(p, 2));
        if (fin(o.pf)) resp = tope(o.pf > 300 ? 0 : o.pf > 225 ? 1 : o.pf > 150 ? 2 : o.pf > 75 ? 3 : 4);
        else if (fin(o.sf)) resp = tope(o.sf > 300 ? 0 : o.sf > 250 ? 1 : o.sf > 200 ? 2 : o.sf > 120 ? 3 : 4);
        else if (!o.ecmo) faltan.push("PaO₂/FiO₂ o SpO₂/FiO₂");
        if (o.ecmo === "resp" || o.ecmo === "cv") resp = 4;
        if (o.cv === "pam") { if (fin(o.pam)) cv = o.pam >= 70 ? 0 : o.pam >= 60 ? 1 : o.pam >= 50 ? 2 : o.pam >= 40 ? 3 : 4; else faltan.push("PAM"); }
        else { const c = num(o.cv); cv = fin(c) ? Math.max(0, Math.min(4, Math.round(c))) : 0; }
        if (o.ecmo === "cv") cv = 4;
        if (fin(o.bil)) hep = o.bil <= 1.2 ? 0 : o.bil <= 3 ? 1 : o.bil <= 6 ? 2 : o.bil <= 12 ? 3 : 4; else faltan.push("bilirrubina");
        if (fin(o.cr)) ren = o.cr <= 1.2 ? 0 : o.cr <= 2 ? 1 : o.cr <= 3.5 ? 2 : 3;
        const uo = num(o.uo); if (fin(uo)) ren = Math.max(ren, Math.max(0, Math.min(3, Math.round(uo))));
        if (o.trr) ren = 4;
        if (!fin(o.cr) && !fin(uo) && !o.trr) faltan.push("creatinina");
        if (fin(o.plt)) coag = o.plt > 150 ? 0 : o.plt > 100 ? 1 : o.plt > 80 ? 2 : o.plt > 50 ? 3 : 4; else faltan.push("plaquetas");
        return { sn, resp, cv, hep, ren, coag, total: sn + resp + cv + hep + ren + coag, faltan };
      }
      function calcSofa2() {
        const r = computeSofa2({ gcs: nv("s2-gcs"), delirio: $("s2-delirio").checked, mioclono: $("s2-mioclono").checked, pf: nv("s2-pf"), sf: nv("s2-sf"), adv: $("s2-adv").checked, ecmo: $("s2-ecmo").value,
          cv: $("s2-cv").value, pam: nv("s2-pam"), bil: nv("s2-bil"), cr: nv("s2-cr"), uo: $("s2-uo").value, trr: $("s2-trr").checked, plt: nv("s2-plt") });
        const cls = r.total >= 6 ? "danger" : r.total >= 2 ? "warn" : "ok";
        $("sof2-total").textContent = r.total;
        setBadge("sof2-badge", r.total + "/24", cls); setTile("tile-sof2-val", r.total + " pts", cls === "ok" ? "" : cls);
        setAlert("sof2-res", cls, "<strong>SOFA-2 " + r.total + "/24</strong> (cerebro " + r.sn + ", respiratorio " + r.resp + ", cardiovascular " + r.cv + ", hígado " + r.hep + ", riñón " + r.ren + ", coagulación " + r.coag + ")<br>Para definir sepsis (Sepsis-3) usa el SOFA original." +
          (r.faltan.length ? "<br>Faltan: " + escapeHtml(r.faltan.join(", ")) + " (cuentan 0)." : ""));
        calcSummaries.sofa2 = "SOFA-2 (JAMA 2025) " + r.total + "/24 (cerebro " + r.sn + ", resp " + r.resp + ", CV " + r.cv + ", hígado " + r.hep + ", riñón " + r.ren + ", coag " + r.coag + ").";
      }
      function computeQsofa(fr, pas, mental) {
''')
s = rep(s, "        calcSofa(); calcQsofa(); calcApache();", "        calcSofa(); calcSofa2(); calcQsofa(); calcApache();")
s = rep(s, '[["#calc-sofa", calcSofa], ["#calc-qsofa", calcQsofa],', '[["#calc-sofa", calcSofa], ["#calc-sofa2", calcSofa2], ["#calc-qsofa", calcQsofa],')
s = rep(s, 'const noteMap = { "btn-sof-note": "sofa", ', 'const noteMap = { "btn-sof-note": "sofa", "btn-sof2-note": "sofa2", ')
s = rep(s, '        { lbl: "SOFA (Sepsis-3)", tag: "Escalas", fn: go("tab-calc", "sofa") },\n',
           '        { lbl: "SOFA (Sepsis-3)", tag: "Escalas", fn: go("tab-calc", "sofa") },\n        { lbl: "SOFA-2 (JAMA 2025)", tag: "Escalas", fn: go("tab-calc", "sofa2") },\n')

# 5. Pruebas
s = rep(s, "&& ks.length === 15 && UCI_TOPICS.sofa.fuente.indexOf(\"1996\") !== -1", "&& ks.length === 16 && UCI_TOPICS.sofa.fuente.indexOf(\"1996\") !== -1")
ancla = '          ["qSOFA: FR ≥ 22, PAS ≤ 100'
s = rep(s, ancla,
  r'''          ["v1.2 SOFA-2 (JAMA 2025, fila 39): cortes por órgano, tope respiratorio de 2 sin soporte avanzado, ECMO, PAM por techo, TRR y GPC verificadas", () => {
            const b = { gcs: 15, pf: 400, bil: 1, cr: 1, plt: 200, cv: "0", uo: "" }, f = (x) => computeSofa2(Object.assign({}, b, x));
            return f({}).total === 0 && f({}).faltan.length === 0 && f({ gcs: 14 }).sn === 1 && f({ gcs: 9 }).sn === 2 && f({ gcs: 8 }).sn === 3 && f({ gcs: 5 }).sn === 4 && f({ delirio: true }).sn === 1 && f({ mioclono: true }).sn === 4 &&
              f({ pf: 300 }).resp === 1 && f({ pf: 225 }).resp === 2 && f({ pf: 150 }).resp === 2 && f({ pf: 150, adv: true }).resp === 3 && f({ pf: 75, adv: true }).resp === 4 && f({ pf: NaN, sf: 250 }).resp === 2 && f({ pf: NaN, sf: 120, adv: true }).resp === 4 && f({ ecmo: "resp" }).resp === 4 && f({ ecmo: "resp" }).cv === 0 && f({ ecmo: "cv" }).cv === 4 &&
              f({ cv: "3" }).cv === 3 && f({ cv: "pam", pam: 55 }).cv === 2 && f({ cv: "pam", pam: 39 }).cv === 4 && f({ bil: 1.2 }).hep === 0 && f({ bil: 3 }).hep === 1 && f({ bil: 12.1 }).hep === 4 && f({ cr: 2 }).ren === 1 && f({ cr: 3.6 }).ren === 3 && f({ uo: "2" }).ren === 2 && f({ trr: true }).ren === 4 &&
              f({ plt: 150 }).coag === 1 && f({ plt: 80 }).coag === 3 && f({ plt: 50 }).coag === 4 && f({ gcs: NaN, plt: NaN }).faltan.length === 2 &&
              UCI_TOPICS.sofa.fuente.indexOf("IMSS-084-08") !== -1 && UCI_TOPICS.nutri.fuente.indexOf("IMSS-818-17") !== -1 && UCI_TOPICS.sofa2.fuente.indexOf("JAMA 2025") !== -1 && !!document.querySelector('#calc-subnav [data-calc="sofa2"]');
          }],
''' + ancla)

# 6. Versión y contador
for a, b in [('UCI Assist v1.1 · Tema "Base44"', 'UCI Assist v1.2 · Tema "Base44"'), ("UCI · v1.1</span>", "UCI · v1.2</span>"), ("<strong>UCI Assist v1.1</strong>", "<strong>UCI Assist v1.2</strong>"),
             ('version: "1.1", prefix', 'version: "1.2", prefix'), ("Autodiagnóstico determinístico (76 pruebas)", "Autodiagnóstico determinístico (77 pruebas)"),
             ("Ejecutar pruebas (76)", "Ejecutar pruebas (77)"), ("// 76 pruebas determinísticas reales", "// 77 pruebas determinísticas reales")]:
    s = rep(s, a, b)
s = rep(s, "Ajustes · UCI Assist v1.1", "Ajustes · UCI Assist v1.2")
wr(H, s)
w = rd(W)
w = rep(w, "UCI Assist v1.1 (Núcleo", "UCI Assist v1.2 (Núcleo")
w = rep(w, 'const CACHE_NAME = "uci-assist-v1.1";', 'const CACHE_NAME = "uci-assist-v1.2";')
wr(W, w)
print("ok uci v1.2")
