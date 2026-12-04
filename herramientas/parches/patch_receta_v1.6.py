# Recetario v1.6: plantillas de receta por padecimiento (integradas, copiadas de protocolos auditados de MG/ORL/GyO)
# + «Mis plantillas» del médico cifradas en ra_v1_receta_plantillas (misma DEK, AAD por sección). 69 -> 73 pruebas.
import io, sys
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old)
    assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70])
    return s.replace(old, new)

# --- versión y contadores
H = rep(H, "/* Recetario v1.5.2 · Tema Base44", "/* Recetario v1.6 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.5.2</span>', '<span class="spec-pill">v1.6</span>', 1)
H = rep(H, 'const VERSION = "1.5.2";', 'const VERSION = "1.6";', 1)
H = rep(H, "Autodiagnóstico determinístico (69 pruebas)", "Autodiagnóstico determinístico (73 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (69)", "Ejecutar pruebas (73)", 1)
H = rep(H, "/* --------------------------------------------------- 69 Pruebas determinísticas */", "/* --------------------------------------------------- 73 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.5.2", "Recetario v1.6", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.5.2";', 'const CACHE_NAME = "receta-assist-v1.6";', 1)

# --- HTML: tarjeta de plantillas arriba del encabezado clínico
H = rep(H, '''        <div class="hidden" id="rx-origen-card"></div>
''', '''        <div class="hidden" id="rx-origen-card"></div>
        <div class="card" id="rx-tpl-card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-rx"/></svg> Plantillas por padecimiento</h3>
            <span class="badge" id="rx-tpl-count">0</span>
          </div>
          <input type="text" id="rx-tpl-q" placeholder="Buscar padecimiento o fármaco (ej. faringitis, IVU, lumbalgia)..." autocomplete="off" />
          <div class="pill-wrap" id="rx-tpl-kind">
            <button type="button" class="pill active" data-kind="todas">Todas</button>
            <button type="button" class="pill" data-kind="base">Integradas</button>
            <button type="button" class="pill" data-kind="mias">Mis plantillas</button>
          </div>
          <div class="cat-list" id="rx-tpl-list"></div>
          <p class="muted" style="font-size:12px;margin:0">Esquemas de adulto copiados de los protocolos de MG, ORL y GyO (guía citada en cada una). Se cargan editables: revisa alergias, embarazo y función renal; las alertas se recalculan.</p>
        </div>
''', 1)

H = rep(H, '''          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-rx-emit-pdf">''', '''          <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-tpl-save">Guardar como plantilla</button>
          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-rx-emit-pdf">''', 1)

H = rep(H, '''  <div class="modal-backdrop" id="modal-free-med">''', '''  <div class="modal-backdrop" id="modal-tpl">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="tpl-title">
      <div class="modal-head"><h3 id="tpl-title">Plantilla</h3><button type="button" class="icon-round" id="btn-tpl-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="tpl-body" style="display:flex;flex-direction:column;gap:8px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-tpl-use">Usar plantilla</button>
        <button type="button" class="btn btn-secondary" id="btn-tpl-add">Agregar a la receta actual</button>
      </div>
      <button type="button" class="btn btn-danger btn-sm hidden" id="btn-tpl-del">Eliminar esta plantilla</button>
    </div>
  </div>
  <div class="modal-backdrop" id="modal-tpl-save">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="tpl-save-title">
      <div class="modal-head"><h3 id="tpl-save-title">Guardar como plantilla</h3><button type="button" class="icon-round" id="btn-tpl-save-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <p class="muted">Se guarda cifrada en tu bóveda (solo medicamentos, diagnóstico e indicaciones; nunca datos del paciente).</p>
      <div><label class="mini-label" for="tpl-save-name">Nombre de la plantilla *</label><input type="text" id="tpl-save-name" maxlength="80" placeholder="Ej. Faringitis · mi esquema" /></div>
      <label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="tpl-save-diag" checked /> Incluir diagnóstico, CIE-10 e indicaciones generales</label>
      <button type="button" class="btn btn-primary" id="btn-tpl-save-ok">Guardar plantilla</button>
    </div>
  </div>
  <div class="modal-backdrop" id="modal-free-med">''', 1)

# --- estado y bóveda
H = rep(H, "      let stateAgenda = { items: [] }; // v1.4 · ra_v1_receta_agenda (cifrada)\n",
           "      let stateAgenda = { items: [] }; // v1.4 · ra_v1_receta_agenda (cifrada)\n      let statePlantillas = { items: [] }; // v1.6 · ra_v1_receta_plantillas (cifrada): plantillas propias del médico\n", 1)
H = rep(H, 'RK("estudios"), RK("referencias"), RK("agenda")];', 'RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas")];', 1)
H = rep(H, "encPx, encRx, encSig, encImgs, encEst, encRef, encAg;", "encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl;", 1)
H = rep(H, '          encAg = await encryptSection("agenda", { items: [] }, dek, vId);\n',
           '          encAg = await encryptSection("agenda", { items: [] }, dek, vId);\n          encTpl = await encryptSection("plantillas", { items: [] }, dek, vId);\n', 1)
H = rep(H, '          safeSet(RK("agenda"), encAg);\n', '          safeSet(RK("agenda"), encAg);\n          safeSet(RK("plantillas"), encTpl);\n', 1)
# reinicio de memoria al crear bóveda (1277) y al bloquear (1351)
H = rep(H, "        stateAgenda = { items: [] };\n        activePxId = null;\n        touchActivity();",
           "        stateAgenda = { items: [] };\n        statePlantillas = { items: [] };\n        activePxId = null;\n        touchActivity();", 1)
H = rep(H, "        stateAgenda = { items: [] };\n        agSel = null;", "        stateAgenda = { items: [] };\n        statePlantillas = { items: [] }; tplSel = null;\n        agSel = null;", 1)
H = rep(H, '["modal-importar", "modal-free-med"].forEach', '["modal-importar", "modal-free-med", "modal-tpl", "modal-tpl-save"].forEach', 1)
H = rep(H, '''        const ag = await decryptSection("agenda", localStorage.getItem(RK("agenda")), dek, meta.vaultId, { items: [] });
''', '''        const ag = await decryptSection("agenda", localStorage.getItem(RK("agenda")), dek, meta.vaultId, { items: [] });
        const tpl = await decryptSection("plantillas", localStorage.getItem(RK("plantillas")), dek, meta.vaultId, { items: [] });
''', 1)
H = rep(H, "        stateAgenda = normalizeAgenda(ag);\n", "        stateAgenda = normalizeAgenda(ag);\n        statePlantillas = normalizePlantillas(tpl);\n", 1)

# --- guardas del autodiagnóstico
H = rep(H, "est: stateEstudios, ref: stateRefs, ag: stateAgenda,\n          estDraft: estDraft,", "est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, tpSel: tplSel,\n          estDraft: estDraft,", 1)
H = rep(H, "stateRefs = s.ref; stateAgenda = s.ag;\n        estDraft = s.estDraft;", "stateRefs = s.ref; stateAgenda = s.ag; statePlantillas = s.tp; tplSel = s.tpSel;\n        estDraft = s.estDraft;", 1)
H = rep(H, "ref: stateRefs, ag: stateAgenda, sig: stateFirma, imgs: stateImgs, act: activePxId };",
           "ref: stateRefs, ag: stateAgenda, tp: statePlantillas, sig: stateFirma, imgs: stateImgs, act: activePxId };", 1)
H = rep(H, "stateRefs = sv.ref; stateAgenda = sv.ag; stateFirma = sv.sig;", "stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateFirma = sv.sig;", 1)

# --- renderAll refresca la lista
H = rep(H, '          $("rx-folio-badge").textContent = formatFolio(stateRecetas.nextFolio);\n',
           '          $("rx-folio-badge").textContent = formatFolio(stateRecetas.nextFolio);\n          renderTplList();\n', 1)

# --- lógica de plantillas (antes de openCatEditor)
JS = r'''      /* --------------------------------------------------- v1.6 · Plantillas por padecimiento */
      /* Integradas: copia literal de los esquemas de adulto que ya usan los protocolos de MG, ORL y GyO (no son dosis nuevas).
         Se cargan como borrador editable; las alertas del Recetario (alergia, embarazo, TFG, topes, grupos) se recalculan igual. */
      const TPL_PARA = { catId: "paracetamol", pres: "tabletas de 500 mg", via: "oral", dosis: "2 tabletas (1,000 mg)", uni: 2, mgToma: 1000, freqH: 8, dias: 5, ind: "si hay dolor o fiebre (1 tableta si pesa menos de 50 kg o hay hepatopatía)" };
      const TPL_IBU = { catId: "ibuprofeno", pres: "tabletas de 400 mg", via: "oral", dosis: "1 tableta (400 mg)", uni: 1, mgToma: 400, freqH: 8, dias: 3, ind: "con alimentos" };
      const RX_PLANTILLAS = [
        { id: "faringo", nombre: "Faringoamigdalitis estreptocócica", grupo: "Infección", tags: "faringitis amigdalitis anginas garganta estreptococo centor",
          diag: "Faringoamigdalitis aguda estreptocócica", cie10: "J03.0", pob: "Adulto con Centor/McIsaac ≥ 4 o prueba positiva; sin alergia a betalactámicos.",
          fuente: "MG y ORL Assist · Faringoamigdalitis (IDSA 2012; marco nacional GPC IMSS-073-08)",
          items: [{ catId: "amoxicilina", pres: "cápsulas de 500 mg", via: "oral", dosis: "1 cápsula (500 mg)", uni: 1, mgToma: 500, freqH: 12, dias: 10, ind: "completar los 10 días" }, TPL_PARA, TPL_IBU],
          indic: "Hidratación abundante, gárgaras tibias, completar esquema antibiótico.\nAcudir a Urgencias si: dificultad para respirar o tragar saliva, babeo, trismo o fiebre persistente >72 h." },
        { id: "faringo_alergia", nombre: "Faringoamigdalitis · alergia a betalactámicos", grupo: "Infección", tags: "faringitis amigdalitis alergia penicilina clindamicina",
          diag: "Faringoamigdalitis aguda estreptocócica", cie10: "J03.0", pob: "Adulto con prueba positiva y alergia a betalactámicos.",
          fuente: "ORL Assist · Faringoamigdalitis (IDSA 2012)",
          items: [{ catId: "clindamicina", pres: "cápsulas de 300 mg", via: "oral", dosis: "1 cápsula (300 mg)", uni: 1, mgToma: 300, freqH: 8, dias: 10, ind: "" }, TPL_PARA],
          indic: "Hidratación abundante, gárgaras tibias; completar el esquema antibiótico.\nAcudir a Urgencias si: dificultad para respirar o tragar saliva, babeo, trismo, voz «de papa caliente», dolor unilateral intenso o fiebre persistente más de 72 h." },
        { id: "rsa", nombre: "Rinosinusitis aguda bacteriana", grupo: "Infección", tags: "sinusitis rinosinusitis senos paranasales amoxiclav",
          diag: "Rinosinusitis aguda bacteriana", cie10: "J01.9", pob: "Adulto con criterios bacterianos (≥ 10 días, inicio grave o doble empeoramiento); sin alergia a betalactámicos.",
          fuente: "ORL Assist · Rinosinusitis (AAO-HNSF 2015; marco nacional GPC IMSS-080-08)",
          items: [{ catId: "amoxiclav", pres: "tabletas de 875 mg/125 mg", via: "oral", dosis: "1 tableta (875/125 mg)", uni: 1, mgToma: 875, freqH: 12, dias: 7, ind: "con alimentos" }, TPL_PARA, TPL_IBU],
          indic: "Lavados nasales con solución salina; hidratación.\nAcudir a Urgencias si: hinchazón o enrojecimiento alrededor del ojo, visión doble o pérdida de visión, ojo saltado, cefalea intensa, rigidez de cuello, confusión o hinchazón de la frente." },
        { id: "oma", nombre: "Otitis media aguda (adulto)", grupo: "Infección", tags: "otitis media oido otalgia",
          diag: "Otitis media aguda", cie10: "H66.9", pob: "Adulto; sin alergia a betalactámicos.",
          fuente: "MG Assist · OMA (esquema del adulto extrapolado de guía pediátrica AAP 2013: POR PRECISAR)",
          items: [{ catId: "amoxiclav", pres: "tabletas de 875 mg/125 mg", via: "oral", dosis: "1 tableta (875/125 mg)", uni: 1, mgToma: 875, freqH: 12, dias: 7, ind: "con alimentos" }, TPL_PARA],
          indic: "No introducir cotonetes ni gotas no indicadas en el oído; lavados nasales con solución salina.\nAcudir a Urgencias si: dolor o inflamación detrás de la oreja, vértigo intenso, visión doble o cefalea intensa." },
        { id: "oea", nombre: "Otitis externa aguda", grupo: "Infección", tags: "otitis externa oido nadador gotas oticas ciprofloxacino",
          diag: "Otitis externa aguda", cie10: "H60.9", pob: "Adulto o niño ≥ 6 meses; gota no ototóxica (útil si la membrana no se ve).",
          fuente: "ORL Assist · Otitis externa (AAO-HNSF, Rosenfeld 2014; marco nacional GPC IMSS-438-11)",
          items: [{ catId: "ciprofloxacino_otico", pres: "solución ótica ciprofloxacino 0.3 % con dexametasona 0.1 %, frasco gotero", via: "ótica", dosis: "4 gotas en el oído afectado", uni: 1, mgToma: 0, freqH: 12, dias: 7, cant: 1, ind: "1 frasco; permanecer de lado 3–5 min; mantener el oído seco" }, TPL_PARA, TPL_IBU],
          indic: "Mantener el oído seco (no nadar; protegerlo al bañarse). No usar cotonetes.\nAcudir a Urgencias si: dolor intenso que empeora, fiebre, hinchazón alrededor de la oreja, parálisis facial o sin mejoría en 48–72 h." },
        { id: "nac", nombre: "Neumonía adquirida en la comunidad (ambulatoria)", grupo: "Infección", tags: "neumonia nac curb-65 tos fiebre",
          diag: "Neumonía adquirida en la comunidad (CURB-65 0–1)", cie10: "J18.9", pob: "Adulto sano sin comorbilidades, CURB-65 0–1; sin alergia a betalactámicos.",
          fuente: "MG Assist · NAC (ATS/IDSA 2019; CURB-65, Lim et al. Thorax 2003)",
          items: [{ catId: "amoxicilina", pres: "cápsulas de 500 mg", via: "oral", dosis: "2 cápsulas (1,000 mg)", uni: 2, mgToma: 1000, freqH: 8, dias: 5, ind: "" }, Object.assign({}, TPL_PARA, { ind: "si fiebre o malestar (1 tableta si pesa menos de 50 kg o hay hepatopatía)" })],
          indic: "Reposo, hidratación, control clínico obligatorio en 48–72 h.\nAcudir a Urgencias si: falta de aire, saturación <92 %, confusión, labios morados o fiebre persistente." },
        { id: "ivu", nombre: "Cistitis no complicada · nitrofurantoína", grupo: "Infección", tags: "ivu cistitis infeccion urinaria disuria nitrofurantoina",
          diag: "Infección de vías urinarias bajas no complicada", cie10: "N30.0", pob: "Mujer adulta no embarazada, TFG ≥ 30 mL/min.",
          fuente: "MG Assist · IVU (IDSA/ESCMID 2011, cistitis no complicada)",
          items: [{ catId: "nitrofurantoina", pres: "cápsulas de 100 mg", via: "oral", dosis: "1 cápsula (100 mg)", uni: 1, mgToma: 100, freqH: 12, dias: 5, ind: "con alimentos" }],
          indic: "Ingesta hídrica adecuada, no retener orina.\nAcudir a Urgencias si: fiebre >38 °C, escalofríos, dolor lumbar intenso, náusea o vómito." },
        { id: "ivu_fosfo", nombre: "Cistitis no complicada · fosfomicina dosis única", grupo: "Infección", tags: "ivu cistitis infeccion urinaria fosfomicina dosis unica tfg",
          diag: "Infección de vías urinarias bajas no complicada", cie10: "N30.0", pob: "Mujer adulta no embarazada; opción si TFG < 30 mL/min (evitar nitrofurantoína).",
          fuente: "MG Assist · IVU (IDSA/ESCMID 2011, cistitis no complicada)",
          items: [{ catId: "fosfomicina", pres: "sobre de 3 g", via: "oral", dosis: "1 sobre (3 g) en dosis única", uni: 1, mgToma: 3000, freqH: 24, dias: 1, ind: "disolver en medio vaso de agua, dosis única antes de dormir" }],
          indic: "Ingesta hídrica adecuada, no retener orina.\nAcudir a Urgencias si: fiebre >38 °C, escalofríos, dolor lumbar intenso, náusea o vómito." },
        { id: "gepi", nombre: "Gastroenteritis aguda (diarrea)", grupo: "Infección", tags: "gepi diarrea gastroenteritis suero oral deshidratacion",
          diag: "Gastroenteritis aguda probablemente infecciosa", cie10: "A09", pob: "Adulto sin deshidratación grave; sin antibiótico de rutina.",
          fuente: "MG Assist · GEPI (OMS, Plan A/B de rehidratación)",
          items: [{ catId: "vso", pres: "sobres para disolver en 1 L de agua", via: "oral", dosis: "1 sobre disuelto en 1 litro de agua", uni: 1, mgToma: 0, freqH: 24, dias: 3, ind: "tomar a sorbos tras cada evacuación" }],
          indic: "Dieta blanda astringente sin lácteos ni irritantes; lavado frecuente de manos.\nAcudir a Urgencias si: boca muy seca, ojos hundidos, no orina en >6 h, vómito incoercible, sangre en evacuaciones o fiebre alta." },
        { id: "celulitis", nombre: "Celulitis no purulenta", grupo: "Infección", tags: "celulitis piel erisipela cefalexina",
          diag: "Celulitis no complicada", cie10: "L03.9", pob: "Adulto sin datos sistémicos; sin alergia a betalactámicos.",
          fuente: "MG Assist · Piel y tejidos blandos (IDSA 2014)",
          items: [{ catId: "cefalexina", pres: "cápsulas de 500 mg", via: "oral", dosis: "1 cápsula (500 mg)", uni: 1, mgToma: 500, freqH: 6, dias: 5, ind: "" }, TPL_PARA],
          indic: "Delimitación con marcador del borde eritematoso, elevación de extremidad y higiene suave.\nAcudir a Urgencias si: el enrojecimiento avanza rápido, ampollas, dolor desproporcionado, fiebre o escalofríos." },
        { id: "piel_purulenta", nombre: "Infección purulenta de piel (absceso drenado)", grupo: "Infección", tags: "absceso forunculo piel purulenta sarm trimetoprima",
          diag: "Absceso cutáneo / infección purulenta de piel", cie10: "L02.9", pob: "Adulto no embarazada, tras drenaje; sin alergia a sulfas.",
          fuente: "MG Assist · Piel y tejidos blandos (IDSA 2014)",
          items: [{ catId: "tmpsmx", pres: "tabletas de 160 mg/800 mg", via: "oral", dosis: "1 tableta (160/800 mg)", uni: 1, mgToma: 160, freqH: 12, dias: 7, ind: "" }, TPL_PARA],
          indic: "Delimitación con marcador del borde eritematoso, elevación de extremidad y higiene suave.\nAcudir a Urgencias si: el enrojecimiento avanza rápido, ampollas, dolor desproporcionado, fiebre o escalofríos." },
        { id: "vaginosis", nombre: "Vaginosis bacteriana", grupo: "Gineco", tags: "vaginosis flujo vaginitis metronidazol tricomona",
          diag: "Vaginosis bacteriana", cie10: "N76.0", pob: "Mujer adulta (metronidazol también es seguro en embarazo).",
          fuente: "GyO Assist · Vulvovaginitis (CDC STI 2021)",
          items: [{ catId: "metronidazol", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 12, dias: 7, ind: "evitar alcohol" }],
          indic: "Evitar duchas vaginales y ropa ajustada; abstinencia sexual durante el tratamiento.\nAcudir a Urgencias si: fiebre, dolor pélvico intenso o sangrado." },
        { id: "candida", nombre: "Candidosis vulvovaginal", grupo: "Gineco", tags: "candidiasis candida vaginitis hongos fluconazol",
          diag: "Candidiasis vulvovaginal", cie10: "B37.3", pob: "Mujer adulta NO embarazada (en embarazo usar clotrimazol vaginal).",
          fuente: "GyO Assist · Vulvovaginitis (CDC STI 2021)",
          items: [{ catId: "fluconazol", pres: "cápsulas de 150 mg", via: "oral", dosis: "1 cápsula (150 mg) en dosis única", uni: 1, mgToma: 150, freqH: 24, dias: 1, ind: "" }],
          indic: "Evitar duchas vaginales y ropa ajustada; abstinencia sexual durante el tratamiento.\nAcudir a Urgencias si: fiebre, dolor pélvico intenso o sangrado." },
        { id: "lumbalgia", nombre: "Lumbalgia mecánica aguda", grupo: "Dolor", tags: "lumbalgia lumbago espalda dolor naproxeno metocarbamol",
          diag: "Lumbalgia mecánica aguda", cie10: "M54.5", pob: "Adulto SIN banderas rojas; sin contraindicación para AINE.",
          fuente: "MG Assist · Lumbalgia (ACP 2017)",
          items: [TPL_PARA,
            { catId: "naproxeno", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 12, dias: 5, ind: "con alimentos" },
            { catId: "omeprazol", pres: "cápsulas de 20 mg", via: "oral", dosis: "1 cápsula (20 mg)", uni: 1, mgToma: 20, freqH: 24, dias: 5, ind: "en ayunas" },
            { catId: "metocarbamol", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 8, dias: 3, ind: "solo si espasmo muscular; puede causar somnolencia" }],
          indic: "Calor local 15–20 min c/8h, higiene de columna.\nAcudir a Urgencias si: pérdida de fuerza en piernas, adormecimiento genital, incontinencia o retención urinaria, o fiebre." },
        { id: "hta", nombre: "Hipertensión arterial · inicio", grupo: "Crónico", tags: "hta hipertension presion losartan",
          diag: "Hipertensión arterial sistémica", cie10: "I10", pob: "Adulto NO embarazada (ARA-II contraindicado en embarazo).",
          fuente: "MG Assist · HTA (ACC/AHA y ESC 2024; marco nacional GPC IMSS-076-08)",
          items: [{ catId: "losartan", pres: "tabletas de 50 mg", via: "oral", dosis: "1 tableta (50 mg)", uni: 1, mgToma: 50, freqH: 24, dias: 30, ind: "" }],
          indic: "Dieta baja en sodio (<2 g/día), ejercicio aeróbico 150 min/sem, bitácora de presión arterial y cita de control en 2–4 semanas.\nAcudir a Urgencias si: PA ≥180/120 mmHg acompañada de dolor de pecho, falta de aire, dolor de cabeza intenso o debilidad súbita." },
        { id: "bell", nombre: "Parálisis de Bell (< 72 h)", grupo: "Neuro / ORL", tags: "bell paralisis facial prednisona valaciclovir",
          diag: "Parálisis facial periférica (Bell)", cie10: "G51.0", pob: "Adulto ≥ 16 años, dentro de las primeras 72 h, sin datos de alarma. Valaciclovir es opcional (nunca solo); ajustar si TFG < 50.",
          fuente: "ORL Assist · Bell (AAO-HNSF, Baugh 2013; marco nacional GPC IMSS-066-08)",
          items: [{ catId: "prednisona", pres: "tabletas de 50 mg", via: "oral", dosis: "1 tableta (50 mg)", uni: 1, mgToma: 50, freqH: 24, dias: 10, ind: "por la mañana con alimentos; sin reducción gradual" },
            { catId: "valaciclovir", pres: "comprimidos de 1,000 mg", via: "oral", dosis: "1 comprimido (1,000 mg)", uni: 1, mgToma: 1000, freqH: 8, dias: 7, ind: "opcional, junto con el esteroide" }],
          indic: "Cuidado del ojo: gotas lubricantes durante el día, ungüento y oclusión nocturna; lentes protectores.\nAcudir a Urgencias si: debilidad en brazo o pierna, dificultad para hablar, dolor de cabeza intenso, vesículas en el oído, ojo que no cierra con dolor o visión borrosa." }
      ];
      const TPL_MAX = 100;
      const TPL_FRAC_RANK = { I: 1, II: 2, III: 3, IV: 4, V: 5 };
      let tplKind = "todas";
      let tplSel = null; // { t, propia }
      function tplNorm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
      function tplClip(s, n, multi) {
        const re = multi ? /[\u0000-\u0009\u000b-\u001f\u007f]/g : /[\u0000-\u001f\u007f]/g;
        return String(s == null ? "" : s).replace(re, " ").slice(0, n || 300);
      }
      function tplCant(x) {
        if (Number(x.cant) > 0) return Math.round(Number(x.cant));
        const u = Number(x.uni) > 0 ? Number(x.uni) : 1, f = Number(x.freqH) > 0 ? Number(x.freqH) : 24, d = Number(x.dias) > 0 ? Number(x.dias) : 1;
        return Math.ceil(u * (24 / f) * d - 1e-9);
      }
      function tplGen(x) { const c = x.catId ? CATALOG.find((m) => m.id === x.catId) : null; return x.gen || (c ? c.gen : x.catId || "Medicamento"); }
      /* Convierte una plantilla en ítems del borrador. El grupo lo manda el catálogo (o el más restrictivo); el Grupo I nunca entra. */
      function tplItems(tpl) {
        const items = [], omitidos = [];
        (tpl.items || []).forEach((x) => {
          const cat = x.catId ? CATALOG.find((m) => m.id === x.catId) : null;
          const fx = TPL_FRAC_RANK[x.frac] ? x.frac : null;
          let frac = cat ? cat.frac : (fx || "IV");
          if (fx && TPL_FRAC_RANK[fx] < TPL_FRAC_RANK[frac]) frac = fx;
          if (frac === "I") { omitidos.push(tplGen(x)); return; }
          items.push({
            catId: cat ? cat.id : null, gen: String(x.gen || (cat ? cat.gen : "")), pres: String(x.pres || ""), via: String(x.via || ""),
            dosis: String(x.dosis || ""), mgToma: Number(x.mgToma) || 0, freqH: Number(x.freqH) || 0, dias: Number(x.dias) || 0,
            cant: tplCant(x), ind: String(x.ind || ""), frac, ab: cat ? !!cat.ab : !!x.ab, libre: !cat
          });
        });
        return { items, omitidos };
      }
      function applyPlantilla(tpl, modo) {
        const r = tplItems(tpl);
        rxDraftItems = (modo === "reemplazar" ? [] : rxDraftItems.slice()).concat(r.items).slice(0, 20);
        const dg = $("rx-diag"), cie = $("rx-cie10"), ind = $("rx-indic");
        if (tpl.diag && (modo === "reemplazar" || !dg.value.trim())) dg.value = tpl.diag;
        if (tpl.cie10 && (modo === "reemplazar" || !cie.value.trim())) cie.value = tpl.cie10;
        if (tpl.indic) {
          const cur = ind.value.trim();
          if (modo === "reemplazar" || !cur) ind.value = tpl.indic;
          else if (cur.indexOf(tpl.indic) < 0) ind.value = cur + "\n" + tpl.indic;
        }
        return r;
      }
      function normalizePlantillas(v) {
        const items = v && Array.isArray(v.items) ? v.items.filter((p) => p && typeof p.id === "string" && typeof p.nombre === "string" && Array.isArray(p.items)).slice(0, TPL_MAX) : [];
        return { items };
      }
      async function savePlantilla(nombre, items, extra) {
        if (!vaultDek) throw new Error("Abre tu bóveda primero.");
        const nom = tplClip(nombre, 80).trim();
        if (!nom) throw new Error("Escribe un nombre para la plantilla.");
        const its = (items || []).filter((it) => it && it.frac !== "I").slice(0, 20).map((it) => ({
          catId: it.catId || null, gen: tplClip(it.gen), pres: tplClip(it.pres), via: tplClip(it.via, 60), dosis: tplClip(it.dosis),
          mgToma: Number(it.mgToma) || 0, freqH: Number(it.freqH) || 0, dias: Number(it.dias) || 0, cant: Number(it.cant) || 0,
          ind: tplClip(it.ind), frac: TPL_FRAC_RANK[it.frac] ? it.frac : "IV", ab: !!it.ab
        }));
        if (!its.length) throw new Error("Agrega al menos un medicamento a la receta.");
        const ex = extra || {};
        const p = { id: "p_" + randomId(10), nombre: nom, diag: tplClip(ex.diag), cie10: tplClip(ex.cie10, 20), indic: tplClip(ex.indic, 2000, true), items: its, creado: new Date().toISOString(), usos: 0 };
        const next = { items: statePlantillas.items.slice() };
        const i = next.items.findIndex((x) => tplNorm(x.nombre) === tplNorm(nom));
        if (i >= 0) { p.id = next.items[i].id; p.usos = next.items[i].usos || 0; next.items[i] = p; }
        else { if (next.items.length >= TPL_MAX) throw new Error("Máximo " + TPL_MAX + " plantillas propias."); next.items.unshift(p); }
        await persistSection("plantillas", next);
        statePlantillas = next;
        return p;
      }
      async function deletePlantilla(id) {
        const next = { items: statePlantillas.items.filter((x) => x.id !== id) };
        await persistSection("plantillas", next);
        statePlantillas = next;
      }
      async function bumpPlantillaUso(id) {
        const next = { items: statePlantillas.items.map((x) => (x.id === id ? Object.assign({}, x, { usos: (Number(x.usos) || 0) + 1 }) : x)) };
        try { await persistSection("plantillas", next); statePlantillas = next; } catch (_) {}
      }
      function tplMatches(t, q) {
        if (!q) return true;
        const h = tplNorm([t.nombre, t.tags, t.diag, t.cie10, t.grupo].join(" ") + " " + (t.items || []).map(tplGen).join(" "));
        return q.split(/\s+/).every((w) => h.indexOf(w) >= 0);
      }
      function renderTplList() {
        const host = $("rx-tpl-list");
        if (!host) return;
        const q = tplNorm($("rx-tpl-q").value.trim());
        document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.classList.toggle("active", b.dataset.kind === tplKind));
        const propias = vaultDek ? statePlantillas.items.slice().sort((a, b) => (Number(b.usos) || 0) - (Number(a.usos) || 0)) : [];
        const list = [];
        if (tplKind !== "base") propias.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: true }));
        if (tplKind !== "mias") RX_PLANTILLAS.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));
        $("rx-tpl-count").textContent = String(list.length);
        host.innerHTML = list.length ? "" : '<p class="muted">' + (tplKind === "mias" && !propias.length ? "Aún no tienes plantillas propias: arma una receta y toca «Guardar como plantilla»." : "Sin coincidencias.") + "</p>";
        list.forEach(({ t, propia }) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "cat-row";
          b.innerHTML = `<div class="cat-top"><span class="cat-name">${esc(t.nombre)}</span><div style="display:flex;gap:4px">${propia ? '<span class="badge gold">Mía</span>' : `<span class="badge">${esc(t.grupo)}</span>`}${t.cie10 ? `<span class="badge">${esc(t.cie10)}</span>` : ""}</div></div>
            <div class="muted">${esc((t.items || []).map(tplGen).join(" · "))}</div>`;
          b.onclick = () => openTplSheet(t, propia);
          host.appendChild(b);
        });
      }
      function openTplSheet(t, propia) {
        tplSel = { t, propia };
        const r = tplItems(t);
        $("tpl-title").textContent = t.nombre;
        const px = statePacientes.find((p) => p.id === activePxId) || null;
        const ev = evalRecetaAlerts(r.items, effectivePx(px));
        const fila = (it) => `<div class="list-item"><strong>${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · Surtir ${esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}${it.libre ? " · Sin verificación de alertas" : ""}</div></div>`;
        let h = "";
        if (t.pob) h += `<div class="alert">${esc(t.pob)}</div>`;
        if (t.diag) h += `<div><span class="mini-label">Diagnóstico</span><div>${esc(t.diag)}${t.cie10 ? " · CIE-10 " + esc(t.cie10) : ""}</div></div>`;
        h += r.items.map(fila).join("");
        if (r.omitidos.length) h += `<div class="alert danger">No se carga (Grupo I, recetario especial COFEPRIS): ${esc(r.omitidos.join(", "))}</div>`;
        ev.red.forEach((x) => { h += `<div class="alert danger">${esc(x)}</div>`; });
        ev.yellow.forEach((x) => { h += `<div class="alert warn">${esc(x)}</div>`; });
        if (t.indic) h += `<div><span class="mini-label">Indicaciones</span><div class="muted" style="white-space:pre-line">${esc(t.indic)}</div></div>`;
        h += `<p class="muted" style="font-size:12px;margin:0">${propia ? "Plantilla propia cifrada en tu bóveda." : "Fuente: " + esc(t.fuente)} Se carga editable; tú decides la dosis final.</p>`;
        $("tpl-body").innerHTML = h;
        const hay = rxDraftItems.length > 0;
        $("btn-tpl-use").textContent = hay ? "Reemplazar receta actual" : "Usar plantilla";
        $("btn-tpl-add").classList.toggle("hidden", !hay);
        $("btn-tpl-del").classList.toggle("hidden", !propia);
        $("modal-tpl").classList.add("open");
      }
      function tplUse(modo) {
        if (!tplSel) return;
        const { t, propia } = tplSel;
        const r = applyPlantilla(t, modo);
        $("modal-tpl").classList.remove("open");
        tplSel = null;
        renderRxItems();
        if (propia) bumpPlantillaUso(t.id).then(renderTplList);
        showToast(`Plantilla cargada: ${r.items.length} medicamento${r.items.length === 1 ? "" : "s"}. Revisa y emite.`);
        try { $("rx-items-list").scrollIntoView({ block: "start", behavior: "smooth" }); } catch (_) {}
      }
      $("rx-tpl-q").addEventListener("input", renderTplList);
      document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.addEventListener("click", () => { tplKind = b.dataset.kind; renderTplList(); }));
      $("btn-tpl-close").addEventListener("click", () => { tplSel = null; $("modal-tpl").classList.remove("open"); });
      $("btn-tpl-use").addEventListener("click", () => tplUse(rxDraftItems.length ? "reemplazar" : "agregar"));
      $("btn-tpl-add").addEventListener("click", () => tplUse("agregar"));
      $("btn-tpl-del").addEventListener("click", async () => {
        if (!tplSel || !tplSel.propia) return;
        const t = tplSel.t;
        const ok = await appConfirm("Eliminar plantilla", "¿Eliminar «" + t.nombre + "» de tus plantillas? No afecta recetas ya emitidas.");
        if (!ok) return;
        try { await deletePlantilla(t.id); $("modal-tpl").classList.remove("open"); tplSel = null; renderTplList(); showToast("Plantilla eliminada."); }
        catch (e) { showToast(e.message || "No se pudo eliminar."); }
      });
      $("btn-rx-tpl-save").addEventListener("click", () => {
        if (!rxDraftItems.length) { showToast("Agrega al menos un medicamento antes de guardar la plantilla."); return; }
        $("tpl-save-name").value = $("rx-diag").value.trim().slice(0, 80);
        $("modal-tpl-save").classList.add("open");
        try { $("tpl-save-name").focus(); } catch (_) {}
      });
      $("btn-tpl-save-close").addEventListener("click", () => $("modal-tpl-save").classList.remove("open"));
      $("btn-tpl-save-ok").addEventListener("click", async () => {
        const nom = $("tpl-save-name").value.trim();
        if (!nom) { showToast("Escribe un nombre para la plantilla."); return; }
        if (statePlantillas.items.some((x) => tplNorm(x.nombre) === tplNorm(nom))) {
          const ok = await appConfirm("Ya existe", "Ya tienes una plantilla llamada «" + nom + "». ¿Reemplazarla?");
          if (!ok) return;
        }
        const conDx = $("tpl-save-diag").checked;
        try {
          await savePlantilla(nom, rxDraftItems, conDx ? { diag: $("rx-diag").value, cie10: $("rx-cie10").value, indic: $("rx-indic").value } : {});
          $("modal-tpl-save").classList.remove("open");
          tplKind = "mias"; renderTplList();
          showToast("Plantilla «" + nom + "» guardada cifrada.");
        } catch (e) { showToast(e.message || "No se pudo guardar la plantilla."); }
      });
      renderTplList();

      function openCatEditor(cat, pre, idx) {'''
H = rep(H, "      function openCatEditor(cat, pre, idx) {", JS, 1)

# --- pruebas 70-73
TESTS = r'''        t("70. Plantillas integradas: ≥ 16, ids únicos, cada fármaco existe en el catálogo, ninguna Grupo I y todos los campos RIS completos (v1.6)", () => {
          const ids = new Set(RX_PLANTILLAS.map((x) => x.id));
          return RX_PLANTILLAS.length >= 16 && ids.size === RX_PLANTILLAS.length && RX_PLANTILLAS.every((tp) => {
            const r = tplItems(tp);
            return tp.diag && tp.cie10 && tp.fuente && tp.pob && tp.indic && r.omitidos.length === 0 && r.items.length === tp.items.length &&
              tp.items.every((x) => CATALOG.some((m) => m.id === x.catId && m.frac !== "I")) &&
              r.items.every((it) => !it.libre && it.gen && it.pres && it.via && it.dosis && it.freqH > 0 && it.dias > 0 && it.cant > 0 && it.cant <= 999);
          });
        });
        t("71. Usar plantilla: cantidades calculadas, antibiótico marcado, «agregar» respeta el diagnóstico escrito y «reemplazar» lo cambia; Grupo I nunca se carga (v1.6)", () => {
          const dom = ["rx-diag", "rx-cie10", "rx-indic"].map((id) => [id, $(id).value]);
          const draft = rxDraftItems;
          try {
            rxDraftItems = [];
            ["rx-diag", "rx-cie10", "rx-indic"].forEach((id) => { $(id).value = ""; });
            const far = RX_PLANTILLAS.find((x) => x.id === "faringo");
            applyPlantilla(far, "agregar");
            const a = rxDraftItems.map((i) => i.catId + ":" + i.cant).join(",") === "amoxicilina:20,paracetamol:30,ibuprofeno:9" && rxDraftItems[0].ab === true && $("rx-diag").value === far.diag && $("rx-cie10").value === "J03.0";
            $("rx-diag").value = "DX_MEDICO";
            applyPlantilla(RX_PLANTILLAS.find((x) => x.id === "ivu"), "agregar");
            const b = rxDraftItems.length === 4 && $("rx-diag").value === "DX_MEDICO" && $("rx-indic").value.indexOf("no retener orina") > 0;
            applyPlantilla(RX_PLANTILLAS.find((x) => x.id === "oea"), "reemplazar");
            const c = rxDraftItems.length === 3 && rxDraftItems[0].cant === 1 && $("rx-diag").value === "Otitis externa aguda";
            const g1 = tplItems({ items: [{ catId: "morfina", gen: "Morfina", dosis: "x", freqH: 8, dias: 1 }, { gen: "Libre", frac: "I", dosis: "x", freqH: 8, dias: 1 }, { gen: "Libre 2", dosis: "1", via: "oral", pres: "x", freqH: 12, dias: 2, uni: 1 }] });
            const morfI = CATALOG.some((m) => m.id === "morfina" && m.frac === "I");
            return a && b && c && g1.omitidos.length === (morfI ? 2 : 1) && g1.items.length === (morfI ? 1 : 2) && g1.items[g1.items.length - 1].libre === true && g1.items[g1.items.length - 1].cant === 4;
          } finally { rxDraftItems = draft; dom.forEach(([id, v]) => { $(id).value = v; }); }
        });
        await ta("72. Mis plantillas: cifradas en ra_v1_receta_plantillas (sin texto en claro), sobreviven bloquear/abrir, se reemplazan por nombre y se eliminan (v1.6)", () => scratch("frase-tpl-prueba-10", async () => {
          const vacia = !!localStorage.getItem(RK("plantillas")) && statePlantillas.items.length === 0;
          await savePlantilla("PLANTILLA_CENTINELA", [{ catId: "amoxicilina", gen: "Amoxicilina", pres: "cápsulas 500 mg", via: "oral", dosis: "DOSIS_CENTINELA", freqH: 12, dias: 10, cant: 20, frac: "IV", ab: true }], { diag: "DX_CENTINELA", indic: "línea 1\nlínea 2" });
          const raw = localStorage.getItem(RK("plantillas"));
          const claro = /CENTINELA/.test(raw);
          lockVault();
          const limpia = statePlantillas.items.length === 0;
          await unlockVault("frase-tpl-prueba-10", false);
          const p = statePlantillas.items[0];
          const ok1 = statePlantillas.items.length === 1 && p.nombre === "PLANTILLA_CENTINELA" && p.items[0].dosis === "DOSIS_CENTINELA" && p.indic === "línea 1\nlínea 2";
          await savePlantilla("plantilla_centinela", [{ gen: "Otro", pres: "x", via: "oral", dosis: "1", freqH: 8, dias: 1, cant: 3 }], {});
          const ok2 = statePlantillas.items.length === 1 && statePlantillas.items[0].id === p.id && statePlantillas.items[0].items[0].gen === "Otro";
          await deletePlantilla(p.id);
          return vacia && !claro && limpia && ok1 && ok2 && statePlantillas.items.length === 0 && vaultKeyList().includes(RK("plantillas")) && !RAC.keys.isSecret(RK("plantillas"));
        }));
        await ta("73. Respaldo a-v2 incluye ra_v1_receta_plantillas y la restaura; una bóveda anterior a v1.6 (sin la clave) abre con lista vacía (v1.6)", () => scratch("frase-bk-tpl-10", async () => {
          await savePlantilla("TPL_BK", [{ catId: "losartan", gen: "Losartán", pres: "tabletas 50 mg", via: "oral", dosis: "1 tableta", freqH: 24, dias: 30, cant: 30 }], {});
          const env = await exportRecetaBackup("clave-bk-tpl-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-tpl-8");
          const tiene = Object.keys(opened.data).includes(RK("plantillas")) && !JSON.stringify(opened.data[RK("plantillas")]).includes("TPL_BK");
          localStorage.removeItem(RK("plantillas"));
          lockVault();
          await unlockVault("frase-bk-tpl-10", false);
          const vieja = statePlantillas.items.length === 0;
          await importRecetaBackup(env, "clave-bk-tpl-8");
          await unlockVault("frase-bk-tpl-10", false);
          return tiene && vieja && statePlantillas.items.length === 1 && statePlantillas.items[0].nombre === "TPL_BK";
        }));

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + TESTS, 1)

save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.6")
