#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.6.4 «Crónicos · Seguimiento de hipertensión» (AHA/ACC 2025, GPC IMSS-076-21, NOM-030).
Decisiones del médico por escrito el 5 dic 2026 (ver docs/PROPUESTA-MG-v1.6.3-HTA.md).
Nota: la v1.6.3 ya la ocupó la biblioteca CIE-10, por eso esta versión es la 1.6.4.
Uso: python herramientas/parches/patch_mg_v1.6.4.py [raiz del repo]
"""
import io, pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
P = root / "apps" / "mg" / "index.html"
h = io.open(P, encoding="utf-8", newline="").read()
assert "\r" not in h


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, "conteo %d != %d para: %s" % (c, count, old[:100])
    h = h.replace(old, new)


NTEST_OLD, NTEST_NEW = 91, 99

# ---------------------------------------------------------------- versión y contador
rep("MG Assist v1.6.3 · Tema", "MG Assist v1.6.4 · Tema")
rep("MG · v1.6.3</span>", "MG · v1.6.4</span>")
rep("<strong>MG Assist v1.6.3</strong>", "<strong>MG Assist v1.6.4</strong>")
rep("Ajustes · MG Assist v1.6.3", "Ajustes · MG Assist v1.6.4")
rep('version: "1.6.3", prefix', 'version: "1.6.4", prefix')
rep("(91 pruebas)", "(99 pruebas)")
rep("Ejecutar pruebas (91)", "Ejecutar pruebas (99)")
rep("& 91 PRUEBAS", "& 99 PRUEBAS")
rep("// 91 Pruebas Determinísticas Reales", "// 99 Pruebas Determinísticas Reales")

# ---------------------------------------------------------------- tile en Crónicos
rep("<h2>Crónicos (2)</h2>", "<h2>Crónicos (3)</h2>")
rep('''            <span class="tile-title">Lípidos</span><span class="tile-sub">Riesgo ASCVD · estatina · meta de LDL</span>
          </button>
        </div>''', '''            <span class="tile-title">Lípidos</span><span class="tile-sub">Riesgo ASCVD · estatina · meta de LDL</span>
          </button>
          <button type="button" class="tile" data-calc="htaseg" data-mod="calc-htaseg">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-htaseg-val">--</span></div>
            <span class="tile-title">Hipertensión</span><span class="tile-sub">Tomas en casa · meta · siguiente paso</span>
          </button>
        </div>''')

# ---------------------------------------------------------------- cita de #hta-ref (decisión del médico)
rep('<div class="ref-text" id="hta-ref">AHA/ACC 2025 (sustituye a ACC/AHA 2017); ESC 2024; GPC IMSS-076-08 Hipertensión Arterial Sistémica.</div>',
    '<div class="ref-text" id="hta-ref">AHA/ACC 2025 (Jones DW, Hypertension 2025;82:e212); ESC 2024; GPC IMSS-076-21; NOM-030-SSA2-2009.</div>')

# ---------------------------------------------------------------- panel #calc-htaseg
PANEL = '''
        <!-- 11. CRÓNICOS · HIPERTENSIÓN, SEGUIMIENTO (v1.6.4) -->
        <div id="calc-htaseg" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>Hipertensión · seguimiento</h3><span class="badge" id="hs-badge">--</span></div>
            <div class="inset">
              <div class="mini-label">TA de consultorio</div>
              <div class="grid-2">
                <label class="field">PA sistólica (mmHg)<input type="number" id="hs-pas" inputmode="numeric" min="60" max="260" placeholder="148" /></label>
                <label class="field">PA diastólica (mmHg)<input type="number" id="hs-pad" inputmode="numeric" min="30" max="160" placeholder="92" /></label>
              </div>
              <div class="mini-label" style="margin-top:12px">Tomas fuera del consultorio</div>
              <label class="field">Tomas en casa (AMPA), una por renglón «134/86»<textarea id="hs-casa" inputmode="numeric" placeholder="134/86&#10;130/84&#10;138/88"></textarea></label>
              <div class="ref-text" id="hs-casa-res" style="margin-top:6px"></div>
              <label class="field" style="margin-top:10px">Si usa MAPA, elija el promedio que captura<span class="select-wrap"><select id="hs-fuente"><option value="ampa">Solo tomas en casa (AMPA)</option><option value="dia">MAPA diurno</option><option value="noche">MAPA nocturno</option><option value="h24">MAPA de 24 h</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <div class="grid-2">
                <label class="field">MAPA sistólica<input type="number" id="hs-mapa-pas" inputmode="numeric" min="60" max="260" placeholder="opcional" /></label>
                <label class="field">MAPA diastólica<input type="number" id="hs-mapa-pad" inputmode="numeric" min="30" max="160" placeholder="opcional" /></label>
              </div>
              <div class="mini-label" style="margin-top:12px">Paciente y laboratorio</div>
              <div class="grid-2">
                <label class="field">Edad (años)<input type="number" id="hs-edad" inputmode="numeric" min="18" max="110" placeholder="58" /></label>
                <label class="field">TFG (mL/min/1.73 m²)<input type="number" id="hs-tfg" inputmode="decimal" min="1" max="200" placeholder="CKD-EPI 2021" /></label>
                <label class="field">TFG antes de iniciar IECA/ARA2<input type="number" id="hs-tfg0" inputmode="decimal" min="1" max="200" placeholder="opcional" /></label>
                <label class="field">Potasio (mEq/L)<input type="number" id="hs-k" inputmode="decimal" min="2" max="9" step="0.1" placeholder="4.2" /></label>
                <label class="field">Riesgo PREVENT ECV total (%)<input type="number" id="hs-prevent" inputmode="decimal" min="0" max="100" step="0.1" placeholder="solo etapa 1 sin ECV, DM ni ERC" /></label>
              </div>
              <div class="ref-text" style="margin-top:6px">PREVENT ECV total: calcúlelo en la calculadora oficial de la AHA; integración POR PRECISAR.</div>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-hs-tfg" style="margin-top:10px"><svg class="ic"><use href="#i-refresh"/></svg>Usar TFG de Función Renal</button>
              <div class="mini-label" style="margin-top:12px">Condiciones</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-fragil" /> Frágil o ≥ 85 años</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="hs-in" id="hs-ecv" /> ECV clínica</label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-dm" /> Diabetes</label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-erc" /> ERC</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="hs-in" id="hs-embarazo" /> Embarazo</label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-retencion" /> Retención de líquidos</label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-tos" /> Tos con IECA</label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-adher" /> Adherencia confirmada</label>
              </div>
              <div class="mini-label" style="margin-top:12px">Fármacos actuales (dosis en mg al día)</div>
              <div class="grid-2" style="align-items:end">
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-enal-on" /> Enalapril (IECA)</label>
                <label class="field"><input type="number" id="hs-enal" inputmode="decimal" min="0" max="80" step="2.5" placeholder="mg/día" aria-label="Dosis de enalapril" /></label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-losa-on" /> Losartán (ARA2)</label>
                <label class="field"><input type="number" id="hs-losa" inputmode="decimal" min="0" max="200" step="25" placeholder="mg/día" aria-label="Dosis de losartán" /></label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-amlo-on" /> Amlodipino</label>
                <label class="field"><input type="number" id="hs-amlo" inputmode="decimal" min="0" max="20" step="2.5" placeholder="mg/día" aria-label="Dosis de amlodipino" /></label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-ctd-on" /> Clortalidona</label>
                <label class="field"><input type="number" id="hs-ctd" inputmode="decimal" min="0" max="50" step="12.5" placeholder="mg/día" aria-label="Dosis de clortalidona" /></label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-hctz-on" /> Hidroclorotiazida</label>
                <label class="field"><input type="number" id="hs-hctz" inputmode="decimal" min="0" max="100" step="12.5" placeholder="mg/día" aria-label="Dosis de hidroclorotiazida" /></label>
                <label class="check-pill"><input type="checkbox" class="hs-in" id="hs-espi-on" /> Espironolactona</label>
                <label class="field"><input type="number" id="hs-espi" inputmode="decimal" min="0" max="100" step="25" placeholder="mg/día" aria-label="Dosis de espironolactona" /></label>
              </div>
              <div class="checks"><label class="check-pill"><input type="checkbox" class="hs-in" id="hs-otro" /> Otro antihipertensivo (otra clase)</label></div>
            </div>
            <div id="hs-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-hs-rx"><svg class="ic"><use href="#i-pill"/></svg>Llevar a Recetas</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-hs-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="ref-text" id="htaseg-ref">AHA/ACC 2025 (Jones DW, Hypertension 2025;82:e212, Tablas 1, 7, 13 y 14); ESC 2024; GPC IMSS-076-21; NOM-030-SSA2-2009. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
'''
rep('''            <div class="ref-text">ACC/AHA 2026 Dislipidemia (Circulation, DOI 10.1161/CIR.0000000000001423); PREVENT (Khan SS, Circulation 2024;149:430); ESC/EAS 2019 y actualización 2025; KDIGO 2013 Lípidos en ERC; GPC IMSS-233-22 (metas POR PRECISAR); NOM-037-SSA2-2012. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
''', '''            <div class="ref-text">ACC/AHA 2026 Dislipidemia (Circulation, DOI 10.1161/CIR.0000000000001423); PREVENT (Khan SS, Circulation 2024;149:430); ESC/EAS 2019 y actualización 2025; KDIGO 2013 Lípidos en ERC; GPC IMSS-233-22 (metas POR PRECISAR); NOM-037-SSA2-2012. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
''' + PANEL)

# ---------------------------------------------------------------- Recetas: tile y bloque extra
rep('''<span class="tile-sub">Atorvastatina / rosuvastatina · ezetimiba opcional</span></button>
        </div>''', '''<span class="tile-sub">Atorvastatina / rosuvastatina · ezetimiba opcional</span></button>
          <button type="button" class="tile" data-proto="htaseg"><span class="tile-title">HTA · Seguimiento</span><span class="tile-sub">Esquema por escalones · AHA/ACC 2025</span></button>
        </div>''')
rep('''          <div id="rx-alerts"></div>
          <div class="output-box" id="rx-output"></div>''', '''          <div id="rx-extra-htaseg" class="hidden">
            <label class="field">Esquema<span class="select-wrap"><select id="rx-hs-esq"><option value="">Sin esquema (elegir)</option><option value="panel">Plan del panel de Hipertensión</option><option value="losa_amlo">Losartán 50 mg + amlodipino 5 mg</option><option value="enal_amlo">Enalapril 5 mg + amlodipino 5 mg</option><option value="losa_ctd">Losartán 50 mg + clortalidona 12.5 mg</option><option value="enal_ctd">Enalapril 5 mg + clortalidona 12.5 mg</option><option value="losa">Losartán 50 mg</option><option value="enal">Enalapril 5 mg</option><option value="amlo">Amlodipino 5 mg</option><option value="ctd">Clortalidona 12.5 mg</option><option value="espi">Espironolactona 25 mg (4.º fármaco)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            <div class="ref-text" style="margin-top:6px">Nunca IECA + ARA2. Espironolactona solo con TFG ≥ 45 y K ≤ 4.5; K y creatinina a las 2–4 semanas.</div>
          </div>
          <div id="rx-alerts"></div>
          <div class="output-box" id="rx-output"></div>''')
rep('''        $("rx-extra-lipidos").classList.toggle("hidden", activeProto !== "lipidos");''',
    '''        $("rx-extra-lipidos").classList.toggle("hidden", activeProto !== "lipidos");
        $("rx-extra-htaseg").classList.toggle("hidden", activeProto !== "htaseg");''')
rep('"rx-lip-int", "rx-lip-est", "rx-lip-eze"].forEach((id) => {', '"rx-lip-int", "rx-lip-est", "rx-lip-eze", "rx-hs-esq"].forEach((id) => {')
rep('''          lipDial: $("rx-lip-dial").checked
        };''', '''          lipDial: $("rx-lip-dial").checked,
          htaEsq: $("rx-hs-esq").value,
          htaPlan: htaRxPlan
        };''')

# ---------------------------------------------------------------- MG_DRUGS
rep('mg: 50, uni: "tableta", via: "oral", max: 100, pregAvoid: true },\n        amlodipino: { gen: "Amlodipino", pres: "tabletas de 5 mg", mg: 5, uni: "tableta", via: "oral", max: 10 },',
    '''mg: 50, pm: [50, 100], uni: "tableta", via: "oral", max: 100, pregAvoid: true, ara: true, kUp: true },
        amlodipino: { gen: "Amlodipino", pres: "tabletas de 5 mg", mg: 5, pm: [5, 10], uni: "tableta", via: "oral", max: 10, media: true },
        enalapril: { gen: "Enalapril", pres: "tabletas de 10 mg", mg: 10, pm: [5, 10, 20], uni: "tableta", via: "oral", max: 40, pregAvoid: true, ieca: true, kUp: true, media: true },
        clortalidona: { gen: "Clortalidona", pres: "tabletas de 25 mg", mg: 25, uni: "tableta", via: "oral", max: 25, pregAvoid: true, tiaz: true, media: true, tfgAviso: { tfg: 30, max: 0, txt: "TFG < 30: menor eficacia de la tiazida; valorar diurético de asa (GPC IMSS-076-21)" } },
        hidroclorotiazida: { gen: "Hidroclorotiazida", pres: "tabletas de 25 mg", mg: 25, pm: [12.5, 25], uni: "tableta", via: "oral", max: 50, pregAvoid: true, tiaz: true, media: true, tfgAviso: { tfg: 30, max: 0, txt: "TFG < 30: pierde eficacia; valorar diurético de asa (GPC IMSS-076-21)" } },
        espironolactona: { gen: "Espironolactona", pres: "tabletas de 25 mg", mg: 25, pm: [25, 50], uni: "tableta", via: "oral", max: 50, minTfg: 45, pregAvoid: true, kUp: true, media: true },''')

# ---------------------------------------------------------------- formatRxItem / borrador: media tableta
rep('const uni = cant === 1 ? d.uni : d.uni + "s";', 'const uni = cant === 1 || (d.media && cant === 0.5) ? d.uni : d.uni + "s";', 2)
rep('const line = "Tomar " + cant + " " + uni + dosisMg', 'const line = "Tomar " + rxCantTxt(item, d) + " " + uni + dosisMg')
rep('dosis: d.ui ? cant + " UI" : cant + " " + uni + (rxMgTab(it, d)', 'dosis: d.ui ? cant + " UI" : rxCantTxt(it, d) + " " + uni + (rxMgTab(it, d)')
rep('''      function rxPresTxt(item, d) {''', '''      // v1.6.4: «½ tableta» en los fármacos con d.media (enalapril 2.5 mg, clortalidona 12.5 mg…)
      function rxCantTxt(item, d) { const c = Number(item.cant || 1); return d.media && c % 1 === 0.5 ? (Math.floor(c) ? String(Math.floor(c)) : "") + "½" : String(c); }
      function rxPresTxt(item, d) {''')

# ---------------------------------------------------------------- validateReceta
rep('''        if (aines > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de un AINE en la receta.");''',
    '''        if (aines > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de un AINE en la receta.");
        const hk = items.map((i) => MG_DRUGS[i.key]).filter(Boolean);
        if (hk.some((d) => d.ieca) && hk.some((d) => d.ara)) warns.push("⛔ IECA + ARA2 juntos: no se combinan (AHA/ACC 2025 §5.2.8).");
        if (hk.filter((d) => d.tiaz).length > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de una tiazida en la receta.");''')

# ---------------------------------------------------------------- protocolo htaseg
rep('''        if (proto === "dm2") {
          const items = [];
          const mt = computeMetforminaTfg(c.tfg);''', '''        if (proto === "htaseg") {
          let plan = c.htaEsq === "panel" ? (Array.isArray(c.htaPlan) ? c.htaPlan : []) : (HTA_ESQ[c.htaEsq] || []);
          let guide = "PROTOCOLO: HIPERTENSIÓN · SEGUIMIENTO (AHA/ACC 2025 · GPC IMSS-076-21 · NOM-030-SSA2-2009)\\n";
          guide += "• Meta: < 130/80 mmHg, alentando PAS < 120; en frágil o ≥ 85 años, individualizada (tan baja como se tolere).\\n";
          if (c.embarazo) {
            const quita = plan.filter((p) => MG_DRUGS[p.key] && (MG_DRUGS[p.key].ieca || MG_DRUGS[p.key].ara || p.key === "espironolactona"));
            plan = plan.filter((p) => quita.indexOf(p) < 0);
            guide += "• ⛔ Embarazo: IECA, ARA2 y espironolactona están contraindicados" + (quita.length ? " y se quitaron del esquema" : "") + ". Referir a ginecoobstetricia (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).\\n";
          }
          const items = plan.map((p) => htaRxItem(p.key, p.mgDia));
          if (!items.length) guide += "• Sin esquema: elija uno en «Esquema» o use «Llevar a Recetas» desde el panel de Hipertensión.\\n";
          items.forEach((x) => { const dd = MG_DRUGS[x.key]; guide += "• " + dd.gen + ": " + htaMgDia(x) + " mg/día (máximo " + dd.max + " mg/día).\\n"; });
          if (items.some((x) => x.key === "enalapril")) guide += "• Enalapril: 2.5 mg/día si TFG ≤ 30, con diurético o frágil; no combinar con ARA2; avisar si hay tos persistente o hinchazón de labios o cara.\\n";
          if (items.some((x) => x.key === "espironolactona")) guide += "• Espironolactona: solo con TFG ≥ 45 y K ≤ 4.5; máximo 50 mg/día; evitar suplementos de potasio y AINE.\\n";
          if (items.some((x) => MG_DRUGS[x.key].ieca || MG_DRUGS[x.key].ara || MG_DRUGS[x.key].tiaz || x.key === "espironolactona")) guide += "• Laboratorio: K, Na y creatinina/TFG a las 2–4 semanas de iniciar o subir IECA, ARA2, diurético o espironolactona; UACR de rutina.\\n";
          guide += "• Seguimiento: cita en 1 mes hasta controlar (AHA/ACC 2025 §5.3.10); ya controlado, cada 3 meses (GPC IMSS-076-21; cada 3–6 meses POR PRECISAR).";
          return { title: "Hipertensión · Seguimiento", diag: "Hipertensión arterial sistémica", guide, items, indic: "Tomar el medicamento a la misma hora todos los días. Dieta baja en sodio (< 2 g/día), ejercicio aeróbico 150 min/semana y bitácora de presión en casa (mañana y noche).\\nLaboratorio de control (potasio y creatinina) a las 2–4 semanas.\\nAcudir a Urgencias si: PA ≥ 180/120 mmHg con dolor de pecho, falta de aire, dolor de cabeza intenso o debilidad súbita." };
        }
        if (proto === "dm2") {
          const items = [];
          const mt = computeMetforminaTfg(c.tfg);''')

# ---------------------------------------------------------------- buscador y arranque
rep('''        { lbl: "Estatinas · indicación e intensidad (ACC/AHA 2026)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("lipidos"); } },''',
    '''        { lbl: "Estatinas · indicación e intensidad (ACC/AHA 2026)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("lipidos"); } },
        { lbl: "Hipertensión (seguimiento) · etapa, meta, siguiente paso, K y TFG (AHA/ACC 2025)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("htaseg"); } },''')
rep("calcHta(); calcDm2(); calcLip();", "calcHta(); calcDm2(); calcLip(); calcHtaSeg();")

# ---------------------------------------------------------------- bloque JS: funciones puras y panel
JS = r'''      /* =======================================================
         v1.6.4 · CRÓNICOS · HIPERTENSIÓN, SEGUIMIENTO (AHA/ACC 2025)
         Decisiones del médico por escrito (5 dic 2026): meta < 130/80 alentando PAS < 120 (frágil o ≥ 85 años: individualizada);
         etapa 1 sin ECV, DM ni ERC con PREVENT ECV total (captura manual) ≥ 7.5 %; etapa 2 con ARA2/IECA + amlodipino
         (clortalidona si hay retención); espironolactona solo con TFG ≥ 45 y K ≤ 4.5, 25 mg, máximo 50 mg.
         Jones DW et al., Hypertension 2025;82:e212 (Tablas 1, 7, 13 y 14); ESC 2024; GPC IMSS-076-21; NOM-030-SSA2-2009.
         Fuente: docs/PROPUESTA-MG-v1.6.3-HTA.md. Funciones puras; no se manda nada a la IA y no crea claves de localStorage.
      ======================================================= */
      // Tabla 7 de AHA/ACC 2025: equivalencias de consultorio 120/80, 130/80, 140/90 y 160/100
      const HTA_EQUIV = {
        niveles: ["120/80", "130/80", "140/90", "160/100"],
        ofic: [[120, 80], [130, 80], [140, 90], [160, 100]],
        ampa: [[120, 80], [130, 80], [135, 85], [145, 90]],
        dia: [[120, 80], [130, 80], [135, 85], [145, 90]],
        noche: [[100, 65], [110, 65], [120, 70], [140, 85]],
        h24: [[115, 75], [125, 75], [130, 80], [145, 90]]
      };
      const HTA_FUENTES = { ofic: "consultorio", ampa: "AMPA (casa)", dia: "MAPA diurno", noche: "MAPA nocturno", h24: "MAPA de 24 h" };
      const HTA_ETIQ = { normal: "Normal", elevada: "PA elevada", etapa1: "Etapa 1", etapa2: "Etapa 2", grave: "Hipertensión grave (≥ 180/120)" };
      const HTA_EQ_TXT = { normal: "< 120/80", elevada: "120–129/< 80", etapa1: "≥ 130/80", etapa2: "≥ 140/90", grave: "≥ 180/120" };
      // Tabla 13 (rango habitual, mg/día): pasos de titulación y máximo en HTA
      const HTA_PASOS = { enalapril: [2.5, 5, 10, 20, 40], losartan: [50, 100], amlodipino: [2.5, 5, 10], clortalidona: [12.5, 25], hidroclorotiazida: [12.5, 25, 50], espironolactona: [25, 50] };
      const HTA_CLASE = { enalapril: "ra", losartan: "ra", amlodipino: "ccb", clortalidona: "tz", hidroclorotiazida: "tz", espironolactona: "arm" };
      const HTA_FARM_KEY = { enal: "enalapril", losa: "losartan", amlo: "amlodipino", ctd: "clortalidona", hctz: "hidroclorotiazida", espi: "espironolactona" };
      const HTA_ESQ = {
        losa_amlo: [{ key: "losartan", mgDia: 50 }, { key: "amlodipino", mgDia: 5 }],
        enal_amlo: [{ key: "enalapril", mgDia: 5 }, { key: "amlodipino", mgDia: 5 }],
        losa_ctd: [{ key: "losartan", mgDia: 50 }, { key: "clortalidona", mgDia: 12.5 }],
        enal_ctd: [{ key: "enalapril", mgDia: 5 }, { key: "clortalidona", mgDia: 12.5 }],
        losa: [{ key: "losartan", mgDia: 50 }], enal: [{ key: "enalapril", mgDia: 5 }], amlo: [{ key: "amlodipino", mgDia: 5 }],
        ctd: [{ key: "clortalidona", mgDia: 12.5 }], espi: [{ key: "espironolactona", mgDia: 25 }]
      };
      let htaState = null, htaRxPlan = null;

      const htaNum = (v) => { if (v === null || v === undefined || v === "" || typeof v === "boolean") return null; const n = typeof v === "number" ? v : parseFloat(v); return Number.isFinite(n) ? n : null; };
      const htaGen = (key) => (MG_DRUGS[key] ? MG_DRUGS[key].gen.toLowerCase() : key);

      function htaParseTomas(txt) {
        const out = [];
        String(txt || "").split(/[\n;]+/).forEach((ln) => {
          const m = ln.match(/(\d{2,3})\s*[\/\-]\s*(\d{2,3})/); if (!m) return;
          const s = Number(m[1]), d = Number(m[2]);
          if (s >= 60 && s <= 260 && d >= 30 && d <= 160 && s > d) out.push({ pas: s, pad: d });
        });
        return out;
      }
      function htaPromedio(tomas) {
        const t = Array.isArray(tomas) ? tomas : [], n = t.length;
        if (!n) return { n: 0, pas: null, pad: null, suficiente: false };
        const r1 = (x) => Math.round(x * 10) / 10;
        return { n, pas: r1(t.reduce((a, b) => a + b.pas, 0) / n), pad: r1(t.reduce((a, b) => a + b.pad, 0) / n), suficiente: n >= 12 }; // mínimo orientativo POR PRECISAR (AHA Figura 4 frente a GPC 10 días)
      }
      function htaUmbral(fuente, nivel) {
        const i = HTA_EQUIV.niveles.indexOf(nivel), t = Object.prototype.hasOwnProperty.call(HTA_EQUIV, fuente) && fuente !== "niveles" ? HTA_EQUIV[fuente] : null;
        return i >= 0 && t ? { pas: t[i][0], pad: t[i][1] } : null;
      }
      function htaNom(pas, pad) { // NOM-030-SSA2-2009 (equivalencia en consultorio)
        if (pas >= 140 && pad < 90) return "HTA sistólica aislada";
        const a = pas < 120 ? 0 : pas < 130 ? 1 : pas < 140 ? 2 : pas < 160 ? 3 : pas < 180 ? 4 : 5;
        const b = pad < 80 ? 0 : pad < 85 ? 1 : pad < 90 ? 2 : pad < 100 ? 3 : pad < 110 ? 4 : 5;
        return ["óptima", "normal", "limítrofe", "HTA 1", "HTA 2", "HTA 3"][Math.max(a, b)];
      }
      function htaClasificar(pas, pad, fuente) {
        const f = fuente || "ofic", T = Object.prototype.hasOwnProperty.call(HTA_EQUIV, f) && f !== "niveles" ? HTA_EQUIV[f] : null;
        pas = htaNum(pas); pad = htaNum(pad);
        if (!T || pas === null || pad === null) return null;
        const ge = (i) => pas >= T[i][0] || pad >= T[i][1];
        let cat;
        if (f === "ofic" && (pas >= 180 || pad >= 120)) cat = "grave";
        else if (ge(2)) cat = "etapa2";
        else if (ge(1)) cat = "etapa1";
        else if (pas >= T[0][0]) cat = "elevada";
        else cat = "normal";
        return { cat, etiqueta: HTA_ETIQ[cat], equiv: HTA_EQ_TXT[cat], nom: f === "ofic" ? htaNom(pas, pad) : null };
      }
      function htaFragil(ctx) { const e = htaNum(ctx.edad); return !!ctx.fragil || (e !== null && e >= 85); }
      function htaMeta(ctx) {
        if (htaFragil(ctx)) return { individualizada: true, pas: null, pad: null, alentada: null, txt: "Meta individualizada: tan baja como se tolere (AHA/ACC 2025 §5.2.7); decisión compartida con el paciente." };
        return { individualizada: false, pas: 130, pad: 80, alentada: 120, txt: "< 130/80 mmHg, alentando PAS < 120 (AHA/ACC 2025 §5.2.7)." };
      }
      // TA que decide: AMPA o MAPA si hay, y si no, la de consultorio
      function htaEfectiva(ctx) {
        const f = ctx.fuente || "ampa";
        if (f === "ampa") { const p = htaPromedio(ctx.tomas || []); if (p.n) return { pas: p.pas, pad: p.pad, fuente: "ampa", n: p.n, suficiente: p.suficiente }; }
        else if (HTA_FUENTES[f] && htaNum(ctx.mapaPas) !== null && htaNum(ctx.mapaPad) !== null) return { pas: htaNum(ctx.mapaPas), pad: htaNum(ctx.mapaPad), fuente: f };
        if (htaNum(ctx.pas) !== null && htaNum(ctx.pad) !== null) return { pas: htaNum(ctx.pas), pad: htaNum(ctx.pad), fuente: "ofic" };
        return null;
      }
      function htaCat(ctx) {
        const ef = htaEfectiva(ctx);
        return { ef, cl: ef ? htaClasificar(ef.pas, ef.pad, ef.fuente) : null, of: htaClasificar(ctx.pas, ctx.pad, "ofic") };
      }
      function htaIndicaFarmaco(ctx) {
        const cl = htaCat(ctx).cl;
        if (!cl) return { si: null, motivo: "Capture la TA." };
        if (cl.cat === "normal" || cl.cat === "elevada") return { si: false, motivo: "Sin hipertensión por TA: estilo de vida y reevaluar (AHA/ACC 2025)." };
        if (cl.cat === "etapa2" || cl.cat === "grave") return { si: true, motivo: "≥ 140/90: iniciar fármaco en todos (AHA/ACC 2025 §5.2.2, COR 1, A)." };
        const tfg = htaNum(ctx.tfg);
        if (ctx.ecv || ctx.dm || ctx.erc || (tfg !== null && tfg < 60)) return { si: true, motivo: "Etapa 1 con ECV, diabetes o ERC: iniciar fármaco (AHA/ACC 2025 §5.2.2, COR 1)." };
        const pv = htaNum(ctx.prevent);
        if (pv === null) return { si: null, motivo: "Etapa 1 sin ECV, DM ni ERC: capture el riesgo PREVENT ECV total (%) para decidir (umbral 7.5 %)." };
        if (pv >= 7.5) return { si: true, motivo: "Etapa 1 con PREVENT ECV total ≥ 7.5 %: iniciar fármaco (AHA/ACC 2025 §5.2.2)." };
        return { si: false, motivo: "Etapa 1 con PREVENT ECV total < 7.5 %: estilo de vida 3–6 meses y reevaluar; fármaco si persiste ≥ 130/80 (AHA/ACC 2025 §5.2.2, COR 1, B-R)." };
      }
      function htaDrugs(ctx) { // {clave MG: mg/día}; 0 = lo toma, dosis sin capturar
        const f = ctx.farm || {}, out = {};
        Object.keys(HTA_FARM_KEY).forEach((k) => { const v = f[k]; if (v !== undefined && v !== null && v !== false) out[HTA_FARM_KEY[k]] = htaNum(v) || 0; });
        return out;
      }
      function htaClases(ctx) { const dr = htaDrugs(ctx), c = {}; Object.keys(dr).forEach((k) => { c[HTA_CLASE[k]] = true; }); if (ctx.otro) c.otro = true; return c; }
      function htaCaida(ctx) { const a = htaNum(ctx.tfg0), b = htaNum(ctx.tfg); return a !== null && b !== null && a > 0 ? (a - b) / a * 100 : null; }
      function htaResistente(ctx) {
        const cc = htaCat(ctx), dr = htaDrugs(ctx), cl = htaClases(ctx), nCl = Object.keys(cl).length;
        const fuera = !!cc.cl && cc.cl.cat !== "normal" && cc.cl.cat !== "elevada";
        const tres = !!(cl.ra && cl.ccb && cl.tz);
        const max = ["enalapril", "losartan", "amlodipino", "clortalidona", "hidroclorotiazida"].every((k) => dr[k] === undefined || dr[k] >= HTA_PASOS[k][HTA_PASOS[k].length - 1]);
        const si = (tres && max && fuera) || nCl >= 4;
        const confirmada = si && !!ctx.adher && !!cc.ef && cc.ef.fuente !== "ofic";
        const motivos = [];
        if (si) motivos.push(nCl >= 4 ? "≥ 4 clases de fármaco" : "3 clases (IECA/ARA2 + calcioantagonista + tiazida) a dosis máxima y fuera de meta");
        return { si, confirmada, motivos };
      }
      function htaEscalon(ctx) {
        const R = (accion, items, txt) => ({ accion, items: items || [], txt });
        const item = (key, mg) => ({ key, mgDia: mg });
        const cc = htaCat(ctx), cl = cc.cl, dr = htaDrugs(ctx), clases = htaClases(ctx), nCl = Object.keys(clases).length;
        const frag = htaFragil(ctx), tfg = htaNum(ctx.tfg), k = htaNum(ctx.k), caida = htaCaida(ctx);
        if (!cl) return R("sin_datos", [], "Capture la TA de consultorio, las tomas de casa o el MAPA.");
        if (ctx.embarazo) return R("embarazo", [], "Embarazo: no se inician IECA, ARA2 ni espironolactona. Referir a ginecoobstetricia para el esquema (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).");
        if (dr.enalapril !== undefined && dr.losartan !== undefined) return R("quitar_duplicado", [], "IECA + ARA2 juntos no se combinan (AHA/ACC 2025 §5.2.8): suspender uno.");
        if ((k !== null && k > 5.5 && (clases.ra || clases.arm)) || (caida !== null && caida > 30 && clases.ra)) return R("bloqueo", [], "No intensificar IECA, ARA2 ni espironolactona: resolver primero el K > 5.5 o la caída de TFG > 30 % (ver alertas).");
        const fuera = cl.cat !== "normal" && cl.cat !== "elevada", prefijo = frag ? "Individualizar con el paciente (frágil o ≥ 85 años). " : "";
        if (!Object.keys(dr).length && !ctx.otro) {
          const ind = htaIndicaFarmaco(ctx);
          if (ind.si === null) return R("pendiente_prevent", [], ind.motivo);
          if (!ind.si) return R("estilo", [], ind.motivo);
          if (k !== null && k > 5.5) return R("iniciar_mono", [item("amlodipino", 5)], "K > 5.5: no iniciar IECA ni ARA2; amlodipino 5 mg/día y estudiar la hiperkalemia.");
          const ra = item("losartan", 50);
          if ((cl.cat === "etapa2" || cl.cat === "grave") && !frag) {
            const seg = ctx.retencion ? item("clortalidona", 12.5) : item("amlodipino", 5);
            return R("iniciar_combo", [ra, seg], "Combinación inicial (AHA/ACC 2025 §5.2.4): losartán 50 mg/día + " + (ctx.retencion ? "clortalidona 12.5 mg/día (con retención de líquidos el diurético se adelanta)" : "amlodipino 5 mg/día") + ". Alternativa: enalapril 5 mg/día en lugar de losartán (nunca los dos).");
          }
          return R("iniciar_mono", [ra], (frag ? "Frágil o ≥ 85 años: iniciar con un solo fármaco. " : "Etapa 1 con indicación de tratamiento: un solo fármaco. ") + "Losartán 50 mg/día (alternativa: enalapril " + (tfg !== null && tfg <= 30 ? "2.5 mg/día por TFG ≤ 30" : "5 mg/día") + ").");
        }
        if (!fuera) return R("mantener", [], "Dentro de meta: continuar el esquema actual y vigilar.");
        const espiOk = tfg !== null && k !== null && tfg >= 45 && k <= 4.5;
        for (const key of ["enalapril", "losartan", "amlodipino", "clortalidona", "hidroclorotiazida", "espironolactona"]) {
          if (dr[key] === undefined) continue;
          if (dr[key] === 0) return R("capturar_dosis", [], "Capture la dosis actual de " + htaGen(key) + " para sugerir el siguiente paso.");
          const sig = HTA_PASOS[key].find((p) => p > dr[key]);
          if (sig === undefined || (key === "espironolactona" && !espiOk)) continue;
          return R("titular", [item(key, sig)], prefijo + "Fuera de meta: subir " + htaGen(key) + " de " + dr[key] + " a " + sig + " mg/día.");
        }
        if (clases.arm || nCl >= 4) return R("referir", [], prefijo + "Fuera de meta con ≥ 4 fármacos, o espironolactona que no se puede subir: referir a medicina interna o cardiología (GPC IMSS-076-21) y tamizar aldosteronismo primario.");
        if (clases.ra && clases.ccb && clases.tz) {
          if (!cc.ef || cc.ef.fuente === "ofic" || !ctx.adher) return R("resistente_aparente", [], "HTA resistente aparente (3 clases a dosis máxima y fuera de meta): confirmar adherencia, técnica y AMPA/MAPA, y revisar AINE y descongestionantes (AHA/ACC 2025 §5.6). Tamizar aldosteronismo primario (§3.2.3.1).");
          if (tfg === null || k === null) return R("falta_dato", [], "HTA resistente confirmada: capture TFG y K para decidir la espironolactona.");
          if (espiOk) return R("resistente", [item("espironolactona", 25)], "HTA resistente confirmada: agregar espironolactona 25 mg c/24 h (máximo 50 mg/día); K y creatinina a las 2–4 semanas (AHA/ACC 2025 §5.6; solo con TFG ≥ 45 y K ≤ 4.5). Tamizar aldosteronismo primario (§3.2.3.1).");
          return R("referir", [], "HTA resistente confirmada con TFG < 45 o K > 4.5: no se indica espironolactona. Referir a medicina interna o nefrología y tamizar aldosteronismo primario.");
        }
        const pref = ctx.retencion ? ["ra", "tz", "ccb"] : ["ra", "ccb", "tz"], sc = pref.find((c) => !clases[c]);
        const nuevo = sc === "ra" ? item("losartan", 50) : sc === "ccb" ? item("amlodipino", frag ? 2.5 : 5) : item("clortalidona", 12.5);
        return R("agregar", [nuevo], prefijo + "Fuera de meta: agregar el " + (nCl + 1) + ".º fármaco de otra clase: " + htaGen(nuevo.key) + " " + nuevo.mgDia + " mg/día" + (sc === "tz" && ctx.retencion ? " (retención de líquidos: el diurético se adelanta)" : "") + ". Nunca IECA + ARA2.");
      }
      function htaLabs(ctx) {
        const esc = htaEscalon(ctx), out = [], tfg = htaNum(ctx.tfg), k = htaNum(ctx.k);
        if (k === null && tfg === null) out.push({ estudio: "Basal: Na, K, creatinina/TFG, glucosa o HbA1c, perfil de lípidos y EGO", cuando: "Si no hay estudios recientes (AHA/ACC 2025 §5.2.8)" });
        if (esc.items.some((i) => ["ra", "tz", "arm"].indexOf(HTA_CLASE[i.key]) >= 0)) out.push({ estudio: "K, Na y creatinina/TFG", cuando: "2–4 semanas después de iniciar o subir IECA, ARA2, diurético o espironolactona (AHA/ACC 2025 §5.2.8–5.2.9)" });
        if (esc.items.some((i) => i.key === "espironolactona")) out.push({ estudio: "K y creatinina con espironolactona", cuando: "2–4 semanas; evitar suplementos de potasio y AINE" });
        out.push({ estudio: "UACR (albuminuria)", cuando: "De rutina (AHA/ACC 2025 §5.2.8); periodicidad POR PRECISAR" });
        if (htaResistente(ctx).si || (k !== null && k < 3.5)) out.push({ estudio: "Aldosterona plasmática, actividad de renina y cociente aldosterona/renina", cuando: "HTA resistente o hipokalemia (AHA/ACC 2025 §3.2.3.1, COR 1)" });
        return out;
      }
      function htaCita(ctx) {
        const cl = htaCat(ctx).cl, esc = htaEscalon(ctx);
        if (!cl) return "";
        if (esc.accion === "mantener") return "Controlado: cita cada 3 meses (GPC IMSS-076-21); cada 3–6 meses POR PRECISAR.";
        return "Cita en 1 mes, y cada mes hasta controlar (AHA/ACC 2025 §5.3.10).";
      }
      function htaAlertas(ctx) {
        const A = [], add = (nivel, txt) => A.push({ nivel, txt });
        const dr = htaDrugs(ctx), has = (k) => dr[k] !== undefined, ra = has("enalapril") || has("losartan"), arm = has("espironolactona"), tz = has("clortalidona") || has("hidroclorotiazida");
        const k = htaNum(ctx.k), tfg = htaNum(ctx.tfg), caida = htaCaida(ctx), cc = htaCat(ctx), cl = cc.cl;
        if (ctx.embarazo && (ra || arm)) add("danger", "⛔ Embarazo con IECA, ARA2 o espironolactona: contraindicados. Suspender y referir a ginecoobstetricia.");
        else if (ctx.embarazo) add("warn", "⚠️ Embarazo con HTA: no iniciar IECA, ARA2 ni espironolactona; referir a ginecoobstetricia (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).");
        if (has("enalapril") && has("losartan")) add("danger", "⛔ IECA + ARA2 juntos: no se combinan (AHA/ACC 2025 §5.2.8). Suspender uno.");
        if (k !== null && k > 5.5 && (ra || arm)) add("danger", "⛔ K " + k + " mEq/L con IECA, ARA2 o espironolactona: reducir o suspender y repetir K. El corte de 5.5 está POR PRECISAR (AHA/ACC 2025 solo dice «hiperkalemia»).");
        else if (k !== null && k > 5.0 && k <= 5.5 && (ra || arm)) add("warn", "⚠️ K " + k + " mEq/L con IECA, ARA2 o espironolactona: vigilar y repetir K; no subir la dosis.");
        if (caida !== null && ra && caida > 30) add("danger", "⛔ La TFG cayó " + Math.round(caida) + " % desde la basal (> 30 %) con IECA o ARA2: reducir o suspender y descartar estenosis renal bilateral (AHA/ACC 2025 §5.3.8).");
        else if (caida !== null && ra && caida > 0) add("ok", "Caída de TFG de " + Math.round(caida) + " % (≤ 30 %) con IECA o ARA2: esperable; no suspender.");
        if (ctx.tos && has("enalapril")) add("warn", "⚠️ Tos con IECA: cambiar enalapril por un ARA2 (losartán 50 mg/día).");
        if (tz && tfg !== null && tfg < 30) add("warn", "⚠️ Tiazida con TFG < 30: menor eficacia; valorar un diurético de asa (GPC IMSS-076-21).");
        if (arm && ((tfg !== null && tfg < 45) || (k !== null && k > 4.5))) add("warn", "⚠️ Espironolactona con TFG < 45 o K > 4.5: fuera de los criterios (TFG ≥ 45 y K ≤ 4.5); valorar referir.");
        if (cl && cl.cat === "grave") add("warn", "⚠️ TA ≥ 180/120: descartar daño agudo a órgano blanco (botón «Evaluar Crisis HTA» en Presión Arterial).");
        const res = htaResistente(ctx);
        if (res.si) add("warn", "⚠️ HTA resistente" + (res.confirmada ? "" : " aparente") + ": tamizar aldosteronismo primario (aldosterona plasmática, actividad de renina y cociente), aunque el K sea normal (AHA/ACC 2025 §3.2.3.1, COR 1); revisar AINE y descongestionantes.");
        else if (k !== null && k < 3.5) add("warn", "⚠️ Hipokalemia: considerar tamizaje de aldosteronismo primario (AHA/ACC 2025 §3.2.3.1).");
        if (cc.of && cc.ef && cc.ef.fuente !== "ofic" && cl) {
          const altoO = cc.of.cat === "etapa2" || cc.of.cat === "grave", altoF = cl.cat === "etapa1" || cl.cat === "etapa2";
          if (altoO && !altoF) add("warn", "⚠️ Consultorio alto y fuera del consultorio normal: posible hipertensión de bata blanca; decide la medición fuera del consultorio.");
          if (!altoO && altoF && cc.of.cat !== "etapa1") add("warn", "⚠️ Consultorio normal y fuera del consultorio alto: posible hipertensión enmascarada.");
        }
        return A;
      }
      function htaReferir(ctx) {
        const cc = htaCat(ctx), cl = cc.cl, esc = htaEscalon(ctx), res = htaResistente(ctx), m = [];
        const hta = !!cl && (cl.cat === "etapa1" || cl.cat === "etapa2" || cl.cat === "grave");
        if (esc.accion === "referir") m.push("fuera de meta sin más escalón en primer nivel");
        if (res.confirmada) m.push("HTA resistente confirmada");
        if (hta && htaNum(ctx.edad) !== null && htaNum(ctx.edad) < 40) m.push("edad < 40 años: buscar HTA secundaria (GPC IMSS-076-21)");
        if (htaNum(ctx.k) !== null && htaNum(ctx.k) < 3.5) m.push("hipokalemia: sospecha de aldosteronismo");
        if (htaCaida(ctx) !== null && htaCaida(ctx) > 30 && (htaDrugs(ctx).enalapril !== undefined || htaDrugs(ctx).losartan !== undefined)) m.push("caída de TFG > 30 %: sospecha renovascular");
        if (ctx.embarazo && hta) m.push("embarazo con HTA");
        if (res.si && htaNum(ctx.tfg) !== null && htaNum(ctx.tfg) < 30) m.push("TFG < 30 con necesidad de un 4.º fármaco");
        if (cl && cl.cat === "grave") m.push("TA ≥ 180/120: descartar urgencia o emergencia hipertensiva");
        return { si: m.length > 0, motivos: m };
      }
      function htaEvaluar(ctx) {
        const cc = htaCat(ctx);
        return { ef: cc.ef, cl: cc.cl, of: cc.of, meta: htaMeta(ctx), indica: htaIndicaFarmaco(ctx), escalon: htaEscalon(ctx), labs: htaLabs(ctx), cita: htaCita(ctx), alertas: htaAlertas(ctx), resistente: htaResistente(ctx), referir: htaReferir(ctx) };
      }
      function htaNota(ev, ctx) { // solo números y siglas; sin nombre ni datos que identifiquen al paciente
        const p = [], r1 = (x) => Math.round(x * 10) / 10, dr = htaDrugs(ctx);
        if (htaNum(ctx.pas) !== null && htaNum(ctx.pad) !== null) p.push("TA consultorio " + ctx.pas + "/" + ctx.pad + ".");
        if (ev.ef && ev.ef.fuente !== "ofic") p.push(HTA_FUENTES[ev.ef.fuente].replace(" (casa)", "") + " " + r1(ev.ef.pas) + "/" + r1(ev.ef.pad) + (ev.ef.n ? " (n = " + ev.ef.n + "; equivale a " + ev.cl.equiv + ")" : "") + ".");
        if (ev.cl) p.push(ev.cl.etiqueta + " (AHA/ACC 2025).");
        p.push("Meta " + (ev.meta.individualizada ? "individualizada." : "< 130/80."));
        const tx = Object.keys(dr).map((k) => htaGen(k) + (dr[k] ? " " + dr[k] + " mg/d" : ""));
        if (tx.length) p.push("Tx: " + tx.join(", ") + ".");
        const lab = [htaNum(ctx.k) !== null ? "K " + ctx.k : "", htaNum(ctx.tfg) !== null ? "TFG " + ctx.tfg : "", htaCaida(ctx) !== null ? "(" + (htaCaida(ctx) > 0 ? "−" : "+") + Math.abs(Math.round(htaCaida(ctx))) + " % vs basal)" : ""].filter(Boolean);
        if (lab.length) p.push(lab.join(", ") + ".");
        const acc = { mantener: "continuar esquema", estilo: "estilo de vida", referir: "referir", embarazo: "referir a GyO", bloqueo: "no intensificar", resistente_aparente: "confirmar resistencia", pendiente_prevent: "falta PREVENT", sin_datos: "", capturar_dosis: "", falta_dato: "falta TFG o K", quitar_duplicado: "suspender IECA o ARA2" };
        const plan = ev.escalon.items.length ? ev.escalon.items.map((i) => htaGen(i.key) + " " + i.mgDia + " mg/d").join(" + ") : (acc[ev.escalon.accion] || "");
        if (plan) p.push("Plan: " + plan + (ev.labs.some((l) => /2–4 semanas/.test(l.cuando)) ? "; K/Cr en 2–4 sem" : "") + "; " + (ev.escalon.accion === "mantener" ? "cita en 3 meses" : "cita en 1 mes") + ".");
        return "HTA seguimiento. " + p.join(" ");
      }
      // Recetas: dosis diaria → renglón de receta (tabletas por toma y presentación)
      function htaRxItem(key, mgDia) {
        const d = MG_DRUGS[key]; let freq = 24, mg = mgDia;
        if (key === "enalapril" && mgDia > 20) { freq = 12; mg = mgDia / 2; }
        let best = null;
        (d.pm || [d.mg]).slice().sort((a, b) => b - a).forEach((pp) => { const r = mg / pp; if (r >= 0.5 && (r * 2) % 1 === 0) { const sc = (r % 1 === 0 ? 0 : 1000) + r; if (best === null || sc < best.sc) best = { pp, cant: r, sc }; } });
        if (!best) best = { pp: d.mg, cant: Math.max(0.5, Math.round(mg / d.mg * 2) / 2) };
        const nota = HTA_CLASE[key] === "tz" ? "por la mañana" : key === "espironolactona" ? "con alimentos; K y creatinina a las 2–4 semanas" : "a la misma hora todos los días";
        const out = { key, cant: best.cant, freq, dias: 30, nota };
        if (best.pp !== d.mg) out.mgTab = best.pp;
        return out;
      }
      function htaMgDia(x) { const d = MG_DRUGS[x.key]; return (x.mgTab || d.mg) * x.cant * (24 / x.freq); }

      function htaCtxDom() {
        const g = (id) => parseFloat($(id).value), farm = {};
        Object.keys(HTA_FARM_KEY).forEach((k) => { if ($("hs-" + k + "-on").checked) { const v = g("hs-" + k); farm[k] = Number.isFinite(v) && v > 0 ? v : 0; } });
        return {
          pas: g("hs-pas"), pad: g("hs-pad"), tomas: htaParseTomas($("hs-casa").value), fuente: $("hs-fuente").value, mapaPas: g("hs-mapa-pas"), mapaPad: g("hs-mapa-pad"),
          edad: g("hs-edad"), tfg: g("hs-tfg"), tfg0: g("hs-tfg0"), k: g("hs-k"), prevent: g("hs-prevent"),
          fragil: $("hs-fragil").checked, ecv: $("hs-ecv").checked, dm: $("hs-dm").checked, erc: $("hs-erc").checked, embarazo: $("hs-embarazo").checked,
          retencion: $("hs-retencion").checked, tos: $("hs-tos").checked, adher: $("hs-adher").checked, otro: $("hs-otro").checked, farm
        };
      }
      function calcHtaSeg() {
        const ctx = htaCtxDom();
        const prom = htaPromedio(ctx.tomas);
        $("hs-casa-res").textContent = prom.n ? "Promedio de casa: " + prom.pas + "/" + prom.pad + " mmHg con " + prom.n + (prom.n === 1 ? " toma" : " tomas") + (prom.suficiente ? "." : "; faltan tomas (mínimo orientativo 12, POR PRECISAR).") : "";
        const any = [ctx.pas, ctx.pad, ctx.mapaPas, ctx.mapaPad, ctx.tfg, ctx.k, ctx.edad, ctx.prevent].some((v) => htaNum(v) !== null) || prom.n > 0 || document.querySelectorAll("#calc-htaseg input[type=checkbox]:checked").length > 0;
        if (!any) { $("hs-res").innerHTML = ""; $("hs-badge").textContent = "--"; $("hs-badge").className = "badge"; $("tile-htaseg-val").textContent = "--"; $("tile-htaseg-val").className = "tile-val"; htaState = null; delete calcSummaries.htaseg; return; }
        const ev = htaEvaluar(ctx), parts = [], add = (cls, tit, body) => parts.push('<div class="alert ' + cls + '"><strong>' + escapeHtml(tit) + ":</strong> " + escapeHtml(body) + "</div>");
        const catCls = !ev.cl ? "warn" : ev.cl.cat === "normal" ? "ok" : ev.cl.cat === "elevada" ? "warn" : "danger";
        if (ev.cl) {
          const ofE = ev.ef.fuente !== "ofic" && ev.of ? " Consultorio: " + ev.of.etiqueta.toLowerCase() + (ev.of.nom ? " (NOM-030: " + ev.of.nom + ")" : "") + "." : "";
          add(catCls, ev.cl.etiqueta + " (AHA/ACC 2025)", "TA " + (Math.round(ev.ef.pas * 10) / 10) + "/" + (Math.round(ev.ef.pad * 10) / 10) + " por " + HTA_FUENTES[ev.ef.fuente] + (ev.ef.n ? " (" + ev.ef.n + " tomas)" : "") + ", equivale a " + ev.cl.equiv + " en consultorio (Tabla 7)." + (ev.cl.nom ? " NOM-030-SSA2-2009: " + ev.cl.nom + "." : "") + ofE);
        } else add("warn", "TA", "Capture la TA de consultorio, las tomas de casa o el MAPA.");
        add("ok", "Meta", ev.meta.txt);
        const a = ev.escalon.accion, escCls = ["referir", "embarazo", "bloqueo", "quitar_duplicado"].indexOf(a) >= 0 ? "danger" : ["resistente", "resistente_aparente", "pendiente_prevent", "sin_datos", "capturar_dosis", "falta_dato"].indexOf(a) >= 0 ? "warn" : "ok";
        add(escCls, "Siguiente paso", ev.escalon.txt);
        if (!Object.keys(htaDrugs(ctx)).length && ev.indica.si !== null) add(ev.indica.si ? "warn" : "ok", "Indicación de fármaco", ev.indica.motivo);
        parts.push('<div class="alert ok"><strong>Laboratorio:</strong><ul style="margin:6px 0 0 18px">' + ev.labs.map((l) => "<li>" + escapeHtml(l.estudio) + ": " + escapeHtml(l.cuando) + "</li>").join("") + "</ul></div>");
        if (ev.cita) add("ok", "Seguimiento", ev.cita);
        ev.alertas.forEach((x) => parts.push('<div class="alert ' + x.nivel + '">' + escapeHtml(x.txt) + "</div>"));
        if (ev.referir.si) add("danger", "Referir a segundo nivel", ev.referir.motivos.join("; ") + ". Enviar con bitácora domiciliaria, esquema y laboratorio (GPC IMSS-076-21).");
        $("hs-res").innerHTML = parts.join("");
        const worst = ["danger", "warn"].find((c) => parts.some((p) => p.indexOf('alert ' + c) >= 0)) || "ok";
        $("hs-badge").textContent = ev.cl ? ev.cl.etiqueta.replace(/ \(.*/, "") : "HTA"; $("hs-badge").className = "badge " + (ev.cl ? catCls : "");
        $("tile-htaseg-val").textContent = ev.cl ? ev.cl.etiqueta.replace(/ \(.*/, "") : "HTA"; $("tile-htaseg-val").className = "tile-val" + (catCls === "danger" ? " lvl-danger" : catCls === "warn" ? " lvl-warn" : "");
        htaState = { ev, ctx, worst };
        calcSummaries.htaseg = htaNota(ev, ctx);
      }
      document.querySelectorAll("#calc-htaseg input, #calc-htaseg select, #calc-htaseg textarea").forEach((e) => { e.addEventListener("input", calcHtaSeg); e.addEventListener("change", calcHtaSeg); });
      $("btn-hs-tfg").addEventListener("click", () => {
        if (!renalState.valid || renalState.pediatric || !Number.isFinite(renalState.egfr)) { showToast("Captura primero la Función Renal de un adulto."); return; }
        $("hs-tfg").value = Math.round(renalState.egfr);
        if (!$("hs-edad").value) $("hs-edad").value = Math.round(renalState.age);
        calcHtaSeg(); showToast("TFG (CKD-EPI 2021) traída de Función Renal.");
      });
      $("btn-hs-note").addEventListener("click", () => {
        if (!calcSummaries.htaseg) { showToast("Captura datos en el seguimiento de hipertensión."); return; }
        appendToNota(calcSummaries.htaseg);
      });
      $("btn-hs-rx").addEventListener("click", () => {
        const ctx = htaCtxDom(), ev = htaState ? htaState.ev : null;
        if (Number.isFinite(ctx.edad)) $("rx-edad").value = Math.round(ctx.edad);
        if (Number.isFinite(ctx.tfg)) $("rx-tfg").value = Math.round(ctx.tfg);
        $("rx-embarazo").checked = !!ctx.embarazo;
        htaRxPlan = ev && ev.escalon.items.length ? ev.escalon.items.map((i) => ({ key: i.key, mgDia: i.mgDia })) : null;
        $("rx-hs-esq").value = htaRxPlan ? "panel" : "";
        selectProtocol("htaseg"); switchTab("tab-rx");
        showToast(htaRxPlan ? "Plan del panel cargado. Revisa dosis, TFG y K antes de recetar." : "El panel no propone fármaco: elige el esquema a mano o revisa.");
      });

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS'''
rep('''      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS''', JS)

# ---------------------------------------------------------------- pruebas
rep('e.length === 2 && e[0] === "dm2" && e[1] === "lipidos" && !!$("calc-dm2")',
    'e.length === 3 && e[0] === "dm2" && e[1] === "lipidos" && e[2] === "htaseg" && !!$("calc-dm2")')
TESTS = r'''$("rx-receta-diag").dataset.cie10Attached === "1";
          }],
          ["v1.6.4 HTA seguimiento: etapas AHA/ACC 2025 y bordes (119/79 normal; 120–129/<80 elevada; 130/79 y 129/80 etapa 1; 140/89 y 139/90 etapa 2; ≥ 180/120 grave), Tabla 7 por fuente y NOM-030", () => {
            const c = (p, d, f) => htaClasificar(p, d, f).cat;
            return c(119, 79) === "normal" && c(120, 79) === "elevada" && c(129, 79) === "elevada" && c(130, 79) === "etapa1" && c(129, 80) === "etapa1" && c(139, 89) === "etapa1" &&
              c(140, 89) === "etapa2" && c(139, 90) === "etapa2" && c(179, 119) === "etapa2" && c(180, 100) === "grave" && c(130, 120) === "grave" &&
              c(136, 84, "ampa") === "etapa2" && c(134, 84, "ampa") === "etapa1" && c(125, 75, "h24") === "etapa1" && c(124, 74, "h24") === "elevada" && c(110, 65, "noche") === "etapa1" &&
              htaUmbral("ampa", "140/90").pas === 135 && htaUmbral("ampa", "140/90").pad === 85 && htaUmbral("noche", "130/80").pas === 110 && htaUmbral("noche", "130/80").pad === 65 && htaUmbral("h24", "130/80").pas === 125 &&
              htaClasificar(142, 92).nom === "HTA 1" && htaClasificar(150, 85).nom === "HTA sistólica aislada" && htaClasificar(125, 70).etiqueta === "PA elevada" && HTA_ETIQ.etapa2 === "Etapa 2";
          }],
          ["v1.6.4 HTA seguimiento: tomas en casa (ignora renglones inválidos), promedio 131.5/82.5, AMPA decide sobre consultorio y sin tomas decide el consultorio", () => {
            const t = htaParseTomas("135/85\nx\n128/80\n300/90\n120/130"), p = htaPromedio(t);
            const doce = htaPromedio(htaParseTomas(new Array(12).fill("130/80").join("\n")));
            const e1 = htaEfectiva({ pas: 150, pad: 95, tomas: t, fuente: "ampa" }), e2 = htaEfectiva({ pas: 150, pad: 95, tomas: [], fuente: "ampa" });
            return t.length === 2 && p.n === 2 && p.pas === 131.5 && p.pad === 82.5 && !p.suficiente && doce.suficiente && htaPromedio([]).n === 0 &&
              e1.fuente === "ampa" && e1.pas === 131.5 && e2.fuente === "ofic" && e2.pas === 150 && htaEfectiva({}) === null;
          }],
          ["v1.6.4 HTA seguimiento: meta < 130/80 alentando PAS < 120; con «frágil» o ≥ 85 años queda individualizada (tan baja como se tolere)", () => {
            const a = htaMeta({}), b = htaMeta({ fragil: true }), c = htaMeta({ edad: 85 }), d = htaMeta({ edad: 84 });
            return !a.individualizada && a.pas === 130 && a.pad === 80 && a.alentada === 120 && /< 130\/80/.test(a.txt) && /alentando PAS < 120/.test(a.txt) &&
              b.individualizada && b.pas === null && /tan baja como se tolere/.test(b.txt) && c.individualizada && !d.individualizada;
          }],
          ["v1.6.4 HTA seguimiento: etapa 1 sin ECV, DM ni ERC decide por PREVENT ECV total (7.4 % no, 7.5 % sí, vacío pendiente); con DM o etapa 2 sí sin PREVENT", () => {
            const b = { pas: 134, pad: 84 };
            return htaIndicaFarmaco(Object.assign({ prevent: 7.4 }, b)).si === false && /3–6 meses/.test(htaIndicaFarmaco(Object.assign({ prevent: 7.4 }, b)).motivo) &&
              htaIndicaFarmaco(Object.assign({ prevent: 7.5 }, b)).si === true && htaIndicaFarmaco(b).si === null && htaIndicaFarmaco(Object.assign({ dm: true }, b)).si === true &&
              htaIndicaFarmaco({ pas: 142, pad: 92 }).si === true && htaIndicaFarmaco({ pas: 126, pad: 76 }).si === false && htaEscalon(Object.assign({ prevent: 7.4 }, b)).accion === "estilo" &&
              htaEscalon(Object.assign({ prevent: 7.5 }, b)).accion === "iniciar_mono" && htaEscalon(b).accion === "pendiente_prevent";
          }],
          ["v1.6.4 HTA seguimiento: escalones (sin fármaco → combinación; retención → clortalidona; titular; agregar; 3 clases confirmadas → espironolactona 25 mg; TFG 44 o K 4.6 → referir)", () => {
            const tomas = htaParseTomas("150/95\n148/94"), tres = { losa: 100, amlo: 10, ctd: 25 };
            const a = htaEscalon({ pas: 152, pad: 96 }), b = htaEscalon({ pas: 152, pad: 96, retencion: true }), c = htaEscalon({ pas: 138, pad: 84, farm: { losa: 50 } }), d = htaEscalon({ pas: 150, pad: 92, farm: { losa: 100, amlo: 10 } });
            const r = (x) => htaEscalon(Object.assign({ pas: 150, pad: 95, tomas, adher: true, tfg: 60, k: 4.2, farm: tres }, x));
            return a.accion === "iniciar_combo" && a.items.length === 2 && a.items[0].key === "losartan" && a.items[0].mgDia === 50 && a.items[1].key === "amlodipino" &&
              b.items[1].key === "clortalidona" && b.items[1].mgDia === 12.5 && htaEscalon({ pas: 152, pad: 96, fragil: true }).accion === "iniciar_mono" &&
              c.accion === "titular" && c.items[0].key === "losartan" && c.items[0].mgDia === 100 && d.accion === "agregar" && d.items[0].key === "clortalidona" &&
              r({}).accion === "resistente" && r({}).items[0].key === "espironolactona" && r({}).items[0].mgDia === 25 && htaResistente({ pas: 150, pad: 95, tomas, adher: true, farm: tres }).confirmada &&
              r({ tfg: 44 }).accion === "referir" && r({ tfg: 45 }).accion === "resistente" && r({ k: 4.6 }).accion === "referir" && r({ k: 4.5 }).accion === "resistente" &&
              r({ adher: false }).accion === "resistente_aparente" && r({ tomas: [] }).accion === "resistente_aparente" &&
              r({ farm: Object.assign({ espi: 25 }, tres) }).accion === "titular" && r({ farm: Object.assign({ espi: 50 }, tres) }).accion === "referir" &&
              htaEscalon({ pas: 118, pad: 74, farm: { losa: 50 } }).accion === "mantener" && htaEscalon({ pas: 152, pad: 96, embarazo: true }).accion === "embarazo" &&
              htaEscalon({ pas: 150, pad: 92, farm: { enal: 20, losa: 50 } }).accion === "quitar_duplicado";
          }],
          ["v1.6.4 HTA seguimiento: alertas (K > 5.5 con ARA2, embarazo con IECA ⛔, caída de TFG > 30 % ⛔ y ≤ 30 % informativa, tos con IECA, IECA + ARA2, HTA resistente con aldosterona) y laboratorio a 2–4 semanas", () => {
            const al = (x) => htaAlertas(Object.assign({ pas: 150, pad: 92 }, x)), has = (x, n, re) => al(x).some((a) => a.nivel === n && re.test(a.txt));
            const lab = htaLabs({ pas: 152, pad: 96 }), labE = htaLabs({ pas: 150, pad: 95, tomas: htaParseTomas("150/95\n148/94"), adher: true, tfg: 60, k: 4.2, farm: { losa: 100, amlo: 10, ctd: 25 } });
            return has({ k: 5.7, farm: { losa: 50 } }, "danger", /K 5\.7/) && !has({ k: 5.7 }, "danger", /K 5\.7/) && has({ k: 5.3, farm: { losa: 50 } }, "warn", /vigilar/) &&
              has({ embarazo: true, farm: { enal: 10 } }, "danger", /Embarazo con IECA/) && has({ tfg0: 80, tfg: 52, farm: { enal: 10 } }, "danger", /35 %/) &&
              has({ tfg0: 80, tfg: 64, farm: { losa: 50 } }, "ok", /20 %/) && has({ tos: true, farm: { enal: 10 } }, "warn", /Tos con IECA/) && has({ farm: { enal: 10, losa: 50 } }, "danger", /IECA \+ ARA2/) &&
              has({ pas: 190, pad: 125 }, "warn", /Crisis/) && labE.some((l) => /aldosterona/i.test(l.estudio)) && htaAlertas({ pas: 150, pad: 95, tomas: htaParseTomas("150/95\n148/94"), adher: true, tfg: 60, k: 4.2, farm: { losa: 100, amlo: 10, ctd: 25 } }).some((a) => /aldosteronismo/.test(a.txt)) &&
              lab.some((l) => l.estudio === "K, Na y creatinina/TFG" && /2–4 semanas/.test(l.cuando)) && lab.some((l) => /UACR/.test(l.estudio)) && htaReferir({ pas: 150, pad: 92, edad: 35 }).si;
          }],
          ["v1.6.4 HTA seguimiento: recetas de enalapril, clortalidona, HCTZ y espironolactona (½ tableta, tope, TFG < 45 ⛔, IECA + ARA2 ⛔, embarazo ⛔) y borrador al Recetario con catId", () => {
            const mk = (key, cant, freq, extra) => Object.assign({ key, cant, freq: freq || 24, dias: 30, nota: "" }, extra || {});
            const f1 = formatRxItem(mk("clortalidona", 0.5)), f2 = formatRxItem(mk("enalapril", 0.5, 24, { mgTab: 5 })), e40 = htaRxItem("enalapril", 40), c125 = htaRxItem("clortalidona", 12.5), e25 = htaRxItem("espironolactona", 25);
            const w = (items, ctx) => validateReceta(items, ctx || { tfg: 90 });
            const bor = raBuildBorrador({ ficha: null, items: [c125, htaRxItem("enalapril", 10)], ctx: { tfg: 90, edad: 55, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "htaseg", blocked: false });
            return /Tomar ½ tableta \(12\.5 mg\)/.test(f1.line) && /Surtir: 15 tabletas/.test(f1.total) && /½ tableta \(2\.5 mg\)/.test(f2.line) && e40.freq === 12 && e40.mgTab === 20 && htaMgDia(e40) === 40 && c125.cant === 0.5 &&
              w([e25]).length === 0 && w([e25], { tfg: 40 }).some((x) => /RENAL.*45/.test(x)) && w([mk("clortalidona", 2)]).some((x) => /excede el máximo/.test(x)) &&
              w([mk("enalapril", 1, 24, { mgTab: 5 }), mk("losartan", 1)]).some((x) => /IECA \+ ARA2/.test(x)) && w([mk("enalapril", 1, 24, { mgTab: 5 })], { embarazo: true, tfg: 90 }).some((x) => /EMBARAZO/.test(x)) &&
              w([mk("clortalidona", 1), mk("hidroclorotiazida", 1)]).some((x) => /tiazida/.test(x)) && w([mk("clortalidona", 1)], { tfg: 25 }).some((x) => /menor eficacia/.test(x)) &&
              !!bor && bor.items[0].catId === "clortalidona" && bor.items[1].catId === "enalapril" && /½ tableta \(12\.5 mg\)/.test(bor.items[0].dosis) && bor.items[0].cant === 15;
          }],
          ["v1.6.4 HTA seguimiento: tile y panel en Crónicos, #hta-ref con AHA/ACC 2025 (Hypertension 2025;82:e212), IMSS-076-21 y NOM-030, protocolo de Recetas «htaseg» (embarazo quita IECA/ARA2) sin regresión del protocolo «hta», y la nota sale solo con números", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc), r = $("hta-ref").textContent;
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 }, a = buildProtocolData("htaseg", Object.assign({}, base, { htaEsq: "losa_amlo" })), z = buildProtocolData("htaseg", Object.assign({}, base, { htaEsq: "losa_amlo", embarazo: true })), h = buildProtocolData("hta", base);
            const ctx = { pas: 148, pad: 92, tomas: htaParseTomas("141/88\n140/88"), fuente: "ampa", tfg: 72, k: 4.6, farm: { losa: 50 } }, nota = htaNota(htaEvaluar(ctx), ctx);
            return e.length === 3 && e[2] === "htaseg" && !!$("calc-htaseg") && !!$("rx-extra-htaseg") && !!document.querySelector('#rx-proto-grid .tile[data-proto="htaseg"]') && /IMSS-076-21/.test($("htaseg-ref").textContent) &&
              /AHA\/ACC 2025 \(Jones DW, Hypertension 2025;82:e212\)/.test(r) && /ESC 2024/.test(r) && /GPC IMSS-076-21/.test(r) && /NOM-030-SSA2-2009/.test(r) && JUMP_ITEMS.some((x) => /Hipertensión \(seguimiento\)/.test(x.lbl)) &&
              a.items.length === 2 && a.items[0].key === "losartan" && a.items[1].key === "amlodipino" && /Nunca|K, Na y creatinina/.test(a.guide) && z.items.length === 1 && z.items[0].key === "amlodipino" && /Embarazo/.test(z.guide) &&
              h.items.length === 1 && h.items[0].key === "losartan" && h.items[0].cant === 1 && h.items[0].freq === 24 && h.items[0].dias === 30 &&
              /Meta < 130\/80/.test(nota) && /AMPA 140\.5\/88/.test(nota) && /K 4\.6/.test(nota) && !/curp|nacimiento|nombre|paciente/i.test(nota);
          }]
        ];'''
rep('''$("rx-receta-diag").dataset.cie10Attached === "1";
          }]
        ];''', TESTS)

io.open(P, "w", encoding="utf-8", newline="").write(h)

# ---------------------------------------------------------------- service worker
S = root / "apps" / "mg" / "sw.js"
s = io.open(S, encoding="utf-8", newline="").read()
assert s.count('"mg-assist-v1.6.3"') == 1
io.open(S, "w", encoding="utf-8", newline="").write(s.replace('"mg-assist-v1.6.3"', '"mg-assist-v1.6.4"'))

# ---------------------------------------------------------------- documentos
D = root / "docs" / "PROPUESTA-MG-v1.6.3-HTA.md"
d = io.open(D, encoding="utf-8", newline="").read()
crlf = "\r\n" in d
d = d.replace("\r\n", "\n")
assert d.count("# Propuesta: MG Assist v1.6.3 «Crónicos · Seguimiento de hipertensión» (5 dic 2026)\n") == 1
NOTA = '''# Propuesta: MG Assist v1.6.3 «Crónicos · Seguimiento de hipertensión» (5 dic 2026)

> **DECISIONES DEL MÉDICO (por escrito, 5 dic 2026). Implementadas en MG v1.6.4.**
> La v1.6.3 ya la ocupó la biblioteca CIE-10 (commit f5d51db), así que esta función se publica como **v1.6.4** (script `herramientas/parches/patch_mg_v1.6.4.py`).
> 1. **Meta:** < 130/80, alentando PAS < 120. Casilla «frágil o ≥ 85 años»: con ella la meta es individualizada, «tan baja como se tolere» (AHA/ACC 2025 §5.2.7). La edad ≥ 85 activa la casilla sola.
> 2. **Etapa 1 sin ECV, DM ni ERC:** se inicia fármaco si el riesgo **PREVENT de ECV total es ≥ 7.5 %**, capturado a mano en «Riesgo PREVENT ECV total (%)» con la nota «calcúlelo en la calculadora oficial de la AHA; integración POR PRECISAR». No se usa `computePrevent` (es de ASCVD). Con < 7.5 %: estilo de vida 3–6 meses y reevaluar.
> 3. **Etapa 2 (≥ 140/90):** combinación inicial de losartán o enalapril + amlodipino. El tercer fármaco es clortalidona, y se adelanta si hay retención de líquidos.
> 4. **HTA resistente:** espironolactona como 4.º fármaco solo con TFG ≥ 45 y K ≤ 4.5; 25 mg c/24 h, máximo 50 mg; K y creatinina a las 2–4 semanas. Si no cumple los criterios: referir.
>
> **Pendientes para una versión siguiente (fuera del alcance de la v1.6.4):**
> - `calcHta()` dice «Grado 1/2»; AHA/ACC 2025 dice «etapa» (nota 1.a).
> - `buildProtocolData("hta")` ofrece amlodipino en embarazo; AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada (nota 1.c).
> - Corte de K > 5.5, periodicidad de UACR y cita ya controlado cada 3 meses: siguen POR PRECISAR.
> - Combinaciones en dosis fija (Recetario) y PREVENT ECV total integrado (coeficientes de Khan 2024).
'''
d = d.replace("# Propuesta: MG Assist v1.6.3 «Crónicos · Seguimiento de hipertensión» (5 dic 2026)\n", NOTA, 1)
io.open(D, "w", encoding="utf-8", newline="").write(d.replace("\n", "\r\n") if crlf else d)

PL = root / "docs" / "Resident-Assist-plan.md"
pl = io.open(PL, encoding="utf-8", newline="").read()
old = "      - **Siguiente, v1.6.2: seguimiento de HTA.**"
assert pl.count(old) == 1
pl = pl.replace(old, "      - ~~Seguimiento de HTA: etapa AHA/ACC 2025, tomas en casa, meta, escalones, K/TFG y recetas.~~ hecho (5 dic 2026, MG v1.6.4; la v1.6.3 fue la biblioteca CIE-10). Pendientes: «Grado» → «etapa» en `calcHta()` y amlodipino en embarazo (ver `docs/PROPUESTA-MG-v1.6.3-HTA.md`).")
io.open(PL, "w", encoding="utf-8", newline="").write(pl)
print("ok")
