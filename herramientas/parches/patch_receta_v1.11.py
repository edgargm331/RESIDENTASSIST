# Recetario v1.11: decisiones clínicas del médico (4 dic 2026) en las plantillas integradas.
# 1) Faringo: antibiótico con Centor/McIsaac >= 4 o prueba positiva. 2) OMA adulto: amoxicilina-clavulanato (aprobado; sin POR PRECISAR).
# 3) Bell: valaciclovir opcional (no se carga; casilla en la vista previa). 4) Lumbalgia ACP 2017: sin paracetamol; omeprazol opcional solo con riesgo GI.
# Nuevo campo de plantilla «opc» (medicamentos opcionales, desmarcados). 80 -> 81 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.10 · Tema Base44", "/* Recetario v1.11 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.10</span>', '<span class="spec-pill">v1.11</span>', 1)
H = rep(H, 'const VERSION = "1.10";', 'const VERSION = "1.11";', 1)
H = rep(H, "Autodiagnóstico determinístico (80 pruebas)", "Autodiagnóstico determinístico (81 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (80)", "Ejecutar pruebas (81)", 1)
H = rep(H, "/* --------------------------------------------------- 80 Pruebas determinísticas */", "/* --------------------------------------------------- 81 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.10", "Recetario v1.11", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.10";', 'const CACHE_NAME = "receta-assist-v1.11";', 1)

# 1) Faringo
H = rep(H, 'pob: "Adulto con prueba rápida o cultivo positivo (IDSA 2012; MG usa Centor/McIsaac ≥ 4: decide el médico); sin alergia a betalactámicos.',
           'pob: "Adulto con Centor/McIsaac ≥ 4 o prueba rápida/cultivo positivo (criterio del médico, 4 dic 2026; IDSA 2012 pide prueba positiva); sin alergia a betalactámicos.', 1)
H = rep(H, 'pob: "Adulto con prueba positiva y alergia a betalactámicos."',
           'pob: "Adulto con Centor/McIsaac ≥ 4 o prueba positiva, y alergia a betalactámicos."', 1)
# 2) OMA
H = rep(H, 'fuente: "MG Assist · OMA (esquema del adulto extrapolado de guía pediátrica AAP 2013: POR PRECISAR)"',
           'fuente: "MG Assist · OMA (amoxicilina-clavulanato en el adulto: criterio del médico, 4 dic 2026; referencia pediátrica AAP 2013)"', 1)
# 3) Bell
H = rep(H, 'Valaciclovir es opcional (nunca solo; quítalo si no lo indicas); ajustar si TFG < 50.',
           'Valaciclovir es opcional y no se carga: márcalo abajo si lo indicas (nunca solo; ajustar si TFG < 50).', 1)
H = rep(H, '''dias: 10, ind: "por la mañana con alimentos; sin reducción gradual" },
            { catId: "valaciclovir", pres: "tabletas de 500 mg", via: "oral", dosis: "2 tabletas (1,000 mg)", uni: 2, mgToma: 1000, freqH: 8, dias: 7, ind: "opcional, junto con el esteroide" }],''',
           '''dias: 10, ind: "por la mañana con alimentos; sin reducción gradual" }],
          opc: [{ catId: "valaciclovir", pres: "tabletas de 500 mg", via: "oral", dosis: "2 tabletas (1,000 mg)", uni: 2, mgToma: 1000, freqH: 8, dias: 7, ind: "junto con el esteroide; nunca solo" }],''', 1)
# 4) Lumbalgia
H = rep(H, 'pob: "Adulto SIN banderas rojas. Ibuprofeno/naproxeno solo si TFG ≥ 60, sin embarazo ni gastritis (si no, quítalo).",\n          fuente: "MG Assist · Lumbalgia (ACP 2017; paracetamol, omeprazol profiláctico y dosis de metocarbamol: POR PRECISAR)",',
           'pob: "Adulto SIN banderas rojas. Naproxeno solo si TFG ≥ 60, sin embarazo ni gastritis (si no, quítalo). Omeprazol opcional: márcalo solo si hay riesgo gastrointestinal (≥ 65 años, úlcera o sangrado previo, anticoagulante, antiagregante o esteroide).",\n          fuente: "MG Assist · Lumbalgia (ACP 2017: AINE y/o relajante muscular, sin paracetamol; criterio del médico, 4 dic 2026; dosis de metocarbamol POR PRECISAR)",', 1)
H = rep(H, '''          items: [TPL_PARA,
            { catId: "naproxeno", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 12, dias: 5, ind: "con alimentos" },
            { catId: "omeprazol", pres: "cápsulas de 20 mg", via: "oral", dosis: "1 cápsula (20 mg)", uni: 1, mgToma: 20, freqH: 24, dias: 5, ind: "en ayunas" },
            { catId: "metocarbamol",''',
           '''          items: [{ catId: "naproxeno", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 12, dias: 5, ind: "con alimentos" },
            { catId: "metocarbamol",''', 1)
H = rep(H, '''ind: "solo si espasmo muscular; puede causar somnolencia" }],
          indic: "Calor local''', '''ind: "solo si espasmo muscular; puede causar somnolencia" }],
          opc: [{ catId: "omeprazol", pres: "cápsulas de 20 mg", via: "oral", dosis: "1 cápsula (20 mg)", uni: 1, mgToma: 20, freqH: 24, dias: 5, ind: "en ayunas; solo si hay riesgo gastrointestinal" }],
          indic: "Calor local''', 1)

# Opcionales en la vista previa
H = rep(H, "      function applyPlantilla(tpl, modo) {", '''      function tplConOpc(t, idxs) { // v1.11 · suma los opcionales marcados
        const opc = Array.isArray(t.opc) ? t.opc : [];
        const sel = (idxs || []).map(Number).filter((i) => i >= 0 && i < opc.length).map((i) => opc[i]);
        return sel.length ? Object.assign({}, t, { items: (t.items || []).concat(sel) }) : t;
      }
      function applyPlantilla(tpl, modo) {''', 1)
H = rep(H, '''        if (r.omitidos.length) h += `<div class="alert danger">No se carga (Grupo I''', '''        const ro = tplItems({ items: Array.isArray(t.opc) ? t.opc : [] }).items;
        ro.forEach((it, i) => { h += `<label class="list-item" style="display:flex;flex-direction:row;gap:10px;align-items:flex-start;cursor:pointer"><input type="checkbox" class="tpl-opc" data-i="${i}" style="margin-top:4px;width:20px;height:20px;flex:0 0 20px"><div><strong>Opcional: ${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · Surtir ${esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}</div></div></label>`; });
        if (r.omitidos.length) h += `<div class="alert danger">No se carga (Grupo I''', 1)
H = rep(H, '''        const { t, propia } = tplSel;
        const r = applyPlantilla(t, modo);''', '''        const { t, propia } = tplSel;
        const marcados = Array.from(document.querySelectorAll("#tpl-body .tpl-opc:checked")).map((c) => c.dataset.i);
        const r = applyPlantilla(tplConOpc(t, marcados), modo);''', 1)

# Prueba 81
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("81. Decisiones del médico en plantillas: Centor ≥ 4, OMA sin POR PRECISAR, valaciclovir y omeprazol opcionales, lumbalgia sin paracetamol (v1.11)", () => {
          const P = (id) => RX_PLANTILLAS.find((x) => x.id === id);
          const ids = (t) => tplItems(t).items.map((i) => i.catId);
          const bell = P("bell"), lum = P("lumbalgia");
          const bell2 = ids(tplConOpc(bell, ["0"])), lum2 = ids(tplConOpc(lum, [0, 5, -1]));
          return /Centor/.test(P("faringo").pob) && /Centor/.test(P("faringo_alergia").pob) && !/POR PRECISAR/.test(P("oma").fuente) &&
            ids(bell).join() === "prednisona" && bell2.join() === "prednisona,valaciclovir" && tplConOpc(bell, []) === bell &&
            ids(lum).join() === "naproxeno,metocarbamol" && lum2.join() === "naproxeno,metocarbamol,omeprazol" &&
            RX_PLANTILLAS.every((t) => ids(t).length >= 1) && bell.items.length === 1;
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.11")
