# Recetario v1.12: plantillas pediátricas por peso (esquemas de Pedi Assist aprobados por el médico, 4 dic 2026). 81 -> 85 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.11 · Tema Base44", "/* Recetario v1.12 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.11</span>', '<span class="spec-pill">v1.12</span>', 1)
H = rep(H, 'const VERSION = "1.11";', 'const VERSION = "1.12";', 1)
H = rep(H, "Autodiagnóstico determinístico (81 pruebas)", "Autodiagnóstico determinístico (85 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (81)", "Ejecutar pruebas (85)", 1)
H = rep(H, "/* --------------------------------------------------- 81 Pruebas determinísticas */", "/* --------------------------------------------------- 85 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.11", "Recetario v1.12", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.11";', 'const CACHE_NAME = "receta-assist-v1.12";', 1)

# ---- Datos y funciones
DATA = r'''      ];
      /* v1.12 · Plantillas pediátricas por peso. Esquemas copiados de PEDI_MEDS / computePediDose de Pedi Assist (aprobados por el médico, 4 dic 2026).
         Se materializan con peso y edad capturados en la hoja (no se guardan en el paciente). */
      const PED_PARA = { catId: "paracetamol", pres: "jarabe 160 mg/5 mL", via: "oral", freqH: 6, dias: 3, ind: "si fiebre ≥ 38 °C o dolor",
          ped: { mgKgDose: 15, maxDoseMg: 1000, maxDayMg: 4000, maxDayMgLt50: 2000, paraAuto: true } };
      const PED_IBU = { catId: "ibuprofeno", pres: "suspensión 100 mg/5 mL", via: "oral", freqH: 8, dias: 3, ind: "con alimentos; si fiebre o dolor",
          ped: { mgKgDose: 10, concMg: 100, concMl: 5, maxDoseMg: 400, maxDayMg: 1600, minAgeMonths: 6 } };
      const PED_AMOXI = { catId: "amoxicilina", pres: "suspensión 250 mg/5 mL", via: "oral", freqH: 12, dias: 10, ind: "completar los 10 días",
          ped: { mgKgDay: 50, concMg: 250, concMl: 5, maxDoseMg: 500, maxDayMg: 1500 } };
      const RX_PLANTILLAS_PED = [
        { id: "ped_faringo", ped: true, nombre: "Faringoamigdalitis estreptocócica (niño)", grupo: "Pediatría", tags: "pediatria faringitis amigdalitis anginas garganta estreptococo niño por peso",
          diag: "Faringoamigdalitis aguda estreptocócica", cie10: "J03.0", pob: "Niño con prueba rápida o cultivo positivo; sin alergia a betalactámicos. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · Faringoamigdalitis (dosis por peso de Pedi Assist; IDSA 2012)",
          items: [PED_AMOXI, Object.assign({}, PED_PARA, { dias: 5 }), PED_IBU],
          indic: "Hidratación abundante, alimentos blandos; completar el antibiótico.\nAcudir a Urgencias si: dificultad para respirar o tragar saliva, babeo, rechazo de líquidos, rigidez de cuello o fiebre más de 72 h con tratamiento." },
        { id: "ped_faringo_alergia", ped: true, nombre: "Faringoamigdalitis · alergia a penicilina (niño)", grupo: "Pediatría", tags: "pediatria faringitis amigdalitis alergia penicilina azitromicina niño por peso",
          diag: "Faringoamigdalitis aguda estreptocócica", cie10: "J03.0", pob: "Niño con prueba positiva y alergia a penicilina. Esquema de azitromicina por decisión del médico (IDSA 2012). Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · Faringoamigdalitis con alergia (IDSA 2012; esquema aprobado por el médico, 4 dic 2026)",
          items: [{ catId: "azitromicina", pres: "suspensión 200 mg/5 mL", via: "oral", freqH: 24, dias: 5, ind: "1 vez al día por 5 días", ped: { mgKgDay: 12, concMg: 200, concMl: 5, maxDoseMg: 500, maxDayMg: 500 } }, Object.assign({}, PED_PARA, { dias: 5 })],
          indic: "Hidratación abundante, alimentos blandos; completar el antibiótico.\nAcudir a Urgencias si: dificultad para respirar o tragar saliva, babeo, rechazo de líquidos, rigidez de cuello o fiebre más de 72 h con tratamiento." },
        { id: "ped_oma", ped: true, nombre: "Otitis media aguda (niño)", grupo: "Pediatría", tags: "pediatria otitis media oido otalgia niño por peso",
          diag: "Otitis media aguda", cie10: "H66.9", pob: "Niño de 6 meses o más, sin alergia a betalactámicos. Menores de 6 meses: no usar esta plantilla (se quita la amoxicilina). Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · OMA (AAP 2013; dosis alta de amoxicilina de Pedi Assist)",
          items: [{ catId: "amoxicilina", pres: "suspensión 500 mg/5 mL", via: "oral", freqH: 12, dias: 7, ind: "completar el esquema", ped: { mgKgDay: 85, concMg: 500, concMl: 5, maxDoseMg: 1000, maxDayMg: 3000, minAgeMonths: 6, diasPorEdad: [24, 10, 7] } }, Object.assign({}, PED_PARA, { dias: 4 }), Object.assign({}, PED_IBU, { dias: 4 })],
          indic: "No introducir cotonetes ni gotas no indicadas en el oído.\nAcudir a Urgencias si: dolor o hinchazón detrás de la oreja, rigidez de cuello, somnolencia excesiva, vómito persistente o sin mejoría en 48–72 h." },
        { id: "ped_rsa", ped: true, nombre: "Rinosinusitis aguda bacteriana (niño)", grupo: "Pediatría", tags: "pediatria sinusitis rinosinusitis senos amoxiclav niño por peso",
          diag: "Rinosinusitis aguda bacteriana", cie10: "J01.9", pob: "Niño con criterios bacterianos (≥ 10 días, inicio grave o doble empeoramiento); sin alergia a betalactámicos. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · Rinosinusitis (AAP 2013; dosis de Pedi Assist)",
          items: [{ catId: "amoxiclav", pres: "suspensión 400 mg/57 mg en 5 mL", via: "oral", freqH: 12, dias: 10, ind: "con alimentos", ped: { mgKgDay: 45, concMg: 400, concMl: 5, maxDoseMg: 875, maxDayMg: 1750 } }, PED_PARA],
          indic: "Lavados nasales con solución salina; hidratación.\nAcudir a Urgencias si: hinchazón o enrojecimiento alrededor del ojo, visión doble, dolor de cabeza intenso, rigidez de cuello o somnolencia." },
        { id: "ped_fiebre", ped: true, nombre: "Fiebre sin foco (niño)", grupo: "Pediatría", tags: "pediatria fiebre calentura paracetamol ibuprofeno niño por peso",
          diag: "Fiebre, no especificada", cie10: "R50.9", pob: "Niño con fiebre y buen estado general. Menores de 28 días: no usar plantillas; menores de 3 meses con fiebre: valoración en hospital.",
          fuente: "Pedi Assist · Fiebre (Harriet Lane: año POR PRECISAR)",
          items: [PED_PARA, PED_IBU],
          indic: "Medios físicos suaves, hidratación; el antipirético es por malestar, no por la cifra.\nAcudir a Urgencias si: fiebre en menor de 3 meses, convulsión, rigidez de cuello, manchas en la piel que no desaparecen al presionar, dificultad para respirar, somnolencia, rechazo de líquidos o fiebre más de 3 días." },
        { id: "ped_gepi", ped: true, nombre: "Gastroenteritis aguda (niño)", grupo: "Pediatría", tags: "pediatria gepi diarrea gastroenteritis suero oral deshidratacion niño por peso",
          diag: "Gastroenteritis aguda probablemente infecciosa", cie10: "A09", pob: "Niño sin deshidratación grave; sin antibiótico de rutina. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · GEPI (OMS, Tratamiento de la diarrea 2005; GPC IMSS-156-08)",
          items: [{ catId: "vso", pres: "sobres para disolver en 1 L de agua", via: "oral", freqH: 24, dias: 3, cant: 3, ind: "ofrecer a sorbos; desechar el sobrante a las 24 h", ped: { texto: true, edadCorte: 12, dosisMenor: "75 mL tras cada evacuación líquida", dosisMayor: "150 mL tras cada evacuación líquida" } }],
          indic: "Continuar alimentación habitual y lactancia; lavado frecuente de manos.\nAcudir a Urgencias si: boca muy seca, ojos hundidos, no orina en más de 6 h, vómito que no cede, sangre en evacuaciones, fiebre alta o decaimiento." },
        { id: "ped_ivu", ped: true, nombre: "Infección de vías urinarias (niño)", grupo: "Pediatría", tags: "pediatria ivu infeccion urinaria pielonefritis cefixima niño por peso",
          diag: "Infección de vías urinarias", cie10: "N39.0", pob: "Niño de 6 meses o más, buen aspecto. Tomar urocultivo ANTES del antibiótico. Menores de 3 meses o aspecto grave: enviar a hospital. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · IVU (guía POR PRECISAR)",
          items: [{ catId: "cefixima", pres: "suspensión 100 mg/5 mL", via: "oral", freqH: 24, dias: 7, ind: "1 vez al día", ped: { mgKgDay: 8, concMg: 100, concMl: 5, maxDoseMg: 400, maxDayMg: 400, minAgeMonths: 6 } }, PED_PARA],
          indic: "Ingesta abundante de líquidos; no retener la orina. Ajustar el antibiótico con el urocultivo.\nAcudir a Urgencias si: fiebre alta persistente, vómito que no permite tomar el medicamento, dolor de espalda, decaimiento o menos orina." },
        { id: "ped_piel", ped: true, nombre: "Infección de piel no purulenta (niño)", grupo: "Pediatría", tags: "pediatria celulitis impetigo erisipela piel cefalexina niño por peso",
          diag: "Celulitis no complicada", cie10: "L03.9", pob: "Niño sin datos sistémicos; sin alergia a betalactámicos. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · Piel y tejidos blandos (guía POR PRECISAR)",
          items: [{ catId: "cefalexina", pres: "suspensión 250 mg/5 mL", via: "oral", freqH: 8, dias: 7, ind: "completar los 7 días", ped: { mgKgDay: 50, concMg: 250, concMl: 5, maxDoseMg: 500, maxDayMg: 2000 } }, PED_PARA],
          indic: "Higiene suave, marcar el borde del enrojecimiento y vigilar su avance.\nAcudir a Urgencias si: el enrojecimiento avanza rápido, ampollas, dolor desproporcionado, fiebre o decaimiento." },
        { id: "ped_asma", ped: true, nombre: "Crisis de asma leve a moderada (niño)", grupo: "Pediatría", tags: "pediatria asma sibilancias broncoespasmo salbutamol prednisolona niño por peso",
          diag: "Asma, no especificada", cie10: "J45.9", pob: "Niño con crisis leve a moderada que respondió al tratamiento inicial. Menores de 28 días: no usar plantillas.",
          fuente: "Pedi Assist · Asma (GINA 2024)",
          items: [{ catId: "salbutamol", pres: "aerosol 100 mcg/disparo con aerocámara", via: "inhalada", dosis: "2 a 4 disparos con espaciador/aerocámara", freqH: 4, dias: 5, cant: 1, ind: "cada 4–6 horas según sibilancias; uso obligatorio con aerocámara", ped: { texto: true } },
            { catId: "prednisolona", pres: "solución oral 15 mg/5 mL (3 mg/mL)", via: "oral", freqH: 24, dias: 3, ind: "por la mañana", ped: { mgKgDay: 1, concMg: 15, concMl: 5, maxDoseMg: 40, maxDayMg: 60 } }],
          indic: "Evitar humo y alérgenos; usar siempre aerocámara.\nAcudir a Urgencias si: respira muy rápido o con esfuerzo, se le hunden las costillas, no puede hablar o comer, labios morados o el salbutamol no le alivia cada 4 h." }
      ];
      /* Cálculo mg/kg -> mL (mismo de Pedi Assist). spec: mgKgDay | mgKgDose, freqH, concMg, concMl, maxDoseMg, maxDayMg, maxDayMgLt50, gotasPerMl */
      function pedDose(peso, spec) {
        if (!Number.isFinite(peso) || peso <= 0 || peso > 150 || !spec) return null;
        const freq = Number(spec.freqH) > 0 ? Number(spec.freqH) : 8, tpd = 24 / freq;
        const maxDose = spec.maxDoseMg || Infinity;
        let maxDay = spec.maxDayMg || Infinity;
        if (spec.maxDayMgLt50 && peso < 50) maxDay = Math.min(maxDay, spec.maxDayMgLt50);
        let mg = spec.mgKgDay ? (peso * spec.mgKgDay) / tpd : peso * (spec.mgKgDose || 0);
        let topado = false;
        if (mg > maxDose) { mg = maxDose; topado = true; }
        if (mg * tpd > maxDay) { mg = maxDay / tpd; topado = true; }
        const ml = (mg * (spec.concMl || 1)) / (spec.concMg || 1);
        return { mg, ml, topado, gotas: spec.gotasPerMl ? Math.round(ml * spec.gotasPerMl) : null };
      }
      /* Edad en meses: fecha de nacimiento, si no edad (años) × 12, si no edadMeses, si no null. */
      function pedEdadMeses(px, hoy) {
        if (!px) return null;
        const now = hoy || new Date();
        if (px.fechaNac) {
          const f = new Date(String(px.fechaNac) + "T00:00:00");
          if (!isNaN(f.getTime()) && f <= now) {
            const m = (now.getFullYear() - f.getFullYear()) * 12 + (now.getMonth() - f.getMonth()) - (now.getDate() < f.getDate() ? 1 : 0);
            return Math.max(0, m);
          }
        }
        const e = parseFloat(px.edad);
        if (Number.isFinite(e) && e > 0) return Math.round(e * 12);
        const em = parseFloat(px.edadMeses);
        return Number.isFinite(em) && em > 0 ? Math.round(em) : null;
      }
      /* Plantilla pediátrica -> plantilla normal con dosis calculadas. null si peso inválido o menor de 1 mes. */
      function tplPedMaterializar(tpl, peso, edadM) {
        if (!tpl || !tpl.ped || !Number.isFinite(peso) || peso <= 0 || peso > 150) return null;
        const em = Number.isFinite(edadM) ? edadM : null;
        if (em !== null && em < 1) return null;
        const kg = Number(peso.toFixed(2));
        const items = [], quitados = [];
        (tpl.items || []).forEach((x) => {
          const p = x.ped || {};
          const gen = tplGen(x);
          if (p.minAgeMonths && (em === null || em < p.minAgeMonths)) { quitados.push(gen + (em === null ? " (edad sin capturar)" : " (menor de " + p.minAgeMonths + " meses)")); return; }
          let dias = x.dias;
          if (p.diasPorEdad) dias = em !== null && em < p.diasPorEdad[0] ? p.diasPorEdad[1] : (em === null ? Math.max(p.diasPorEdad[1], p.diasPorEdad[2]) : p.diasPorEdad[2]);
          const base = { catId: x.catId, gen: x.gen, via: x.via, uni: 1, freqH: x.freqH, dias, pres: x.pres };
          if (p.texto) {
            let dosis = x.dosis || "";
            if (p.edadCorte) dosis = em === null ? p.dosisMenor + " si es menor de " + p.edadCorte + " meses, o " + p.dosisMayor + " si tiene " + p.edadCorte + " meses o más" : (em < p.edadCorte ? p.dosisMenor : p.dosisMayor);
            items.push(Object.assign(base, { dosis, mgToma: 0, cant: x.cant, ind: x.ind || "", texto: true }));
            return;
          }
          const spec = Object.assign({}, p, { freqH: x.freqH });
          if (p.paraAuto) {
            if (peso < 10) { spec.concMg = 100; spec.concMl = 1; spec.gotasPerMl = 20; base.pres = "solución en gotas 100 mg/mL (20 gotas = 1 mL)"; }
            else { spec.concMg = 160; spec.concMl = 5; base.pres = "jarabe 160 mg/5 mL"; }
          }
          const d = pedDose(peso, spec);
          let mlToma, mg, dosis;
          if (d.gotas !== null) { const g = Math.max(1, d.gotas); mlToma = g / spec.gotasPerMl; mg = (g / spec.gotasPerMl) * spec.concMg / spec.concMl; dosis = g + " gotas (" + Number(mg.toFixed(1)) + " mg)"; }
          else { mlToma = Math.max(0.1, Math.round(d.ml * 10) / 10); mg = mlToma * spec.concMg / spec.concMl; dosis = mlToma.toFixed(1) + " mL (" + Number(mg.toFixed(1)) + " mg)"; }
          const cant = Math.max(1, Math.ceil(mlToma * (24 / x.freqH) * dias - 1e-9));
          const ind = [x.ind, "calculado para " + kg + " kg", d.topado ? "tope aplicado" : "", "surtir " + cant + " mL"].filter(Boolean).join("; ");
          items.push(Object.assign(base, { dosis, mgToma: Number(mg.toFixed(1)), cant, ind, unidad: "mL" }));
        });
        return Object.assign({}, tpl, { ped: false, items, quitados, peso: kg, edadM: em });
      }
      const TPL_MAX = 100;'''
H = rep(H, "      ];\n      const TPL_MAX = 100;", DATA, 1)

# ---- Búsqueda y lista
H = rep(H, 'RX_PLANTILLAS.forEach((t) => { if (tplMatches(t, nq)) out.push({ t, propia: false }); });',
           'RX_PLANTILLAS.concat(RX_PLANTILLAS_PED).forEach((t) => { if (tplMatches(t, nq)) out.push({ t, propia: false }); });', 1)
H = rep(H, '''        if (tplKind !== "base") propias.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: true }));
        if (tplKind !== "mias") RX_PLANTILLAS.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));''',
'''        if (tplKind !== "base" && tplKind !== "ped") propias.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: true }));
        if (tplKind !== "mias" && tplKind !== "ped") RX_PLANTILLAS.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));
        if (tplKind === "todas" || tplKind === "ped") RX_PLANTILLAS_PED.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));''', 1)
H = rep(H, '''<div style="display:flex;gap:4px">${propia ? '<span class="badge gold">Mía</span>' ''', '''<div style="display:flex;gap:4px">${t.ped ? '<span class="badge gold">Por peso</span>' : ""}${propia ? '<span class="badge gold">Mía</span>' ''', 1)
H = rep(H, '${propia ? "Mi plantilla" : "Plantilla"}', '${propia ? "Mi plantilla" : (t.ped ? "Por peso" : "Plantilla")}', 1)
H = rep(H, '<button type="button" class="pill" data-kind="mias">Mis plantillas</button>',
           '<button type="button" class="pill" data-kind="mias">Mis plantillas</button>\n            <button type="button" class="pill" data-kind="ped">Pediatría</button>', 1)
H = rep(H, 'las alertas se recalculan.</p>\n        </div>', 'las alertas se recalculan. Pediatría: dosis calculadas por peso con los esquemas de Pedi Assist.</p>\n        </div>', 1)

# ---- Hoja de plantilla pediátrica
H = rep(H, '''      function openTplSheet(t, propia) {
        tplSel = { t, propia };
''', '''      function tplPedLeer() {
        const peso = parseFloat(String($("tpl-ped-peso").value || "").replace(",", "."));
        const eRaw = String($("tpl-ped-edad").value || "").trim().replace(",", ".");
        const em = eRaw === "" ? null : parseFloat(eRaw);
        return { peso, em: Number.isFinite(em) ? em : null };
      }
      function tplPedRender() {
        if (!tplSel || !tplSel.t || !tplSel.t.ped || !$("tpl-ped-out")) return;
        const t = tplSel.t, out = $("tpl-ped-out"), v = tplPedLeer();
        const m = tplPedMaterializar(t, v.peso, v.em);
        $("btn-tpl-use").disabled = !m; $("btn-tpl-add").disabled = !m;
        if (!m) {
          out.innerHTML = `<div class="alert danger">${v.em !== null && v.em < 1 && v.peso > 0 ? "Menores de 28 días: no usar plantillas." : "Captura el peso del paciente (entre 0.1 y 150 kg) para calcular las dosis."}</div>`;
          return;
        }
        const r = tplItems(m);
        const px = statePacientes.find((p) => p.id === activePxId) || null;
        const ev = evalRecetaAlerts(r.items, effectivePx(px));
        let h = m.items.map((x) => { const it = tplItems({ items: [x] }).items[0]; return it ? `<div class="list-item"><strong>${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días${x.unidad ? "" : " · Surtir " + esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}</div></div>` : ""; }).join("");
        if (m.quitados.length) h += `<div class="alert warn">No se carga por edad: ${esc(m.quitados.join(", "))}.</div>`;
        if (r.omitidos.length) h += `<div class="alert danger">No se carga (Grupo I, recetario especial COFEPRIS): ${esc(r.omitidos.join(", "))}</div>`;
        ev.red.forEach((x) => { h += `<div class="alert danger">${esc(x)}</div>`; });
        ev.yellow.forEach((x) => { h += `<div class="alert warn">${esc(x)}</div>`; });
        out.innerHTML = h;
      }
      function tplPedSheet(t) {
        const px = statePacientes.find((p) => p.id === activePxId) || null;
        const ep = effectivePx(px) || {};
        const pesoN = parseFloat(String(ep.peso == null ? "" : ep.peso).replace(",", "."));
        let em = pedEdadMeses(ep);
        if (em === null && rxImportCtx && rxImportCtx.paciente && rxImportCtx.paciente.edadMeses > 0) em = rxImportCtx.paciente.edadMeses;
        $("tpl-title").textContent = t.nombre;
        let h = "";
        if (t.pob) h += `<div class="alert">${esc(t.pob)}</div>`;
        h += `<div class="alert warn">El Recetario no valida mg/kg si editas la dosis a mano.</div>`;
        h += `<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><div><label class="mini-label" for="tpl-ped-peso">Peso (kg)</label><input type="number" id="tpl-ped-peso" min="0.1" max="150" step="0.1" inputmode="decimal" placeholder="Ej. 12" value="${Number.isFinite(pesoN) && pesoN > 0 ? esc(String(pesoN)) : ""}" /></div><div><label class="mini-label" for="tpl-ped-edad">Edad (meses)</label><input type="number" id="tpl-ped-edad" min="0" max="216" step="1" inputmode="numeric" placeholder="Ej. 36" value="${em !== null ? esc(String(em)) : ""}" /></div></div>`;
        h += `<div id="tpl-ped-out" style="display:flex;flex-direction:column;gap:10px"></div>`;
        h += `<div><span class="mini-label">Diagnóstico</span><div>${esc(t.diag)}${t.cie10 ? " · CIE-10 " + esc(t.cie10) : ""}</div></div>`;
        if (t.indic) h += `<div><span class="mini-label">Indicaciones</span><div class="muted" style="white-space:pre-line">${esc(t.indic)}</div></div>`;
        h += `<p class="muted" style="font-size:12px;margin:0">Fuente: ${esc(t.fuente)}. Peso y edad solo calculan la dosis: no se guardan en el paciente. Se carga editable; tú decides la dosis final.</p>`;
        $("tpl-body").innerHTML = h;
        $("tpl-ped-peso").addEventListener("input", tplPedRender);
        $("tpl-ped-edad").addEventListener("input", tplPedRender);
        const hay = rxDraftItems.length > 0;
        $("btn-tpl-use").textContent = hay ? "Reemplazar receta actual" : "Usar plantilla";
        $("btn-tpl-add").classList.toggle("hidden", !hay);
        $("btn-tpl-use").parentElement.style.gridTemplateColumns = hay ? "" : "1fr";
        $("btn-tpl-del").classList.add("hidden");
        tplPedRender();
        $("modal-tpl").classList.add("open");
      }
      function openTplSheet(t, propia) {
        tplSel = { t, propia };
        $("btn-tpl-use").disabled = false; $("btn-tpl-add").disabled = false;
        if (t.ped) return tplPedSheet(t);
''', 1)
H = rep(H, '''        const r = applyPlantilla(tplConOpc(t, marcados), modo);
        $("modal-tpl").classList.remove("open");''', '''        let tt = t;
        if (t.ped) {
          const v = tplPedLeer();
          tt = tplPedMaterializar(t, v.peso, v.em);
          if (!tt) { showToast(v.em !== null && v.em < 1 && v.peso > 0 ? "Menores de 28 días: no usar plantillas." : "Captura el peso para calcular las dosis."); return; }
        }
        const r = applyPlantilla(tplConOpc(tt, marcados), modo);
        $("modal-tpl").classList.remove("open");''', 1)

# ---- Pruebas 82-85
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("82. Pediatría: amoxicilina 250 mg/5 mL con 10 kg = 250 mg = 5.0 mL y surtir 100 mL (v1.12)", () => {
          const P = RX_PLANTILLAS_PED.find((x) => x.id === "ped_faringo");
          const d = pedDose(10, { mgKgDay: 50, freqH: 12, concMg: 250, concMl: 5, maxDoseMg: 500, maxDayMg: 1500 });
          const a = tplPedMaterializar(P, 10, 36).items[0];
          return d.mg === 250 && d.ml === 5 && d.topado === false && a.dosis === "5.0 mL (250 mg)" && a.mgToma === 250 && a.cant === 100 && a.dias === 10;
        });
        t("83. Pediatría: OMA con 40 kg topa a 1000 mg/toma; ibuprofeno se quita a los 5 meses; paracetamol en gotas con 8 kg (v1.12)", () => {
          const O = RX_PLANTILLAS_PED.find((x) => x.id === "ped_oma"), F = RX_PLANTILLAS_PED.find((x) => x.id === "ped_fiebre");
          const o40 = tplPedMaterializar(O, 40, 36), o10 = tplPedMaterializar(O, 10, 12);
          const f5 = tplPedMaterializar(F, 6, 5), f8 = tplPedMaterializar(F, 8, 24);
          return o40.items[0].mgToma === 1000 && /tope aplicado/.test(o40.items[0].ind) && o40.items[0].dias === 7 && o10.items[0].dias === 10 &&
            f5.items.length === 1 && f5.quitados.length === 1 && /buprofeno/.test(f5.quitados[0]) &&
            f8.items[0].dosis === "24 gotas (120 mg)" && f8.items[1].dosis === "4.0 mL (80 mg)";
        });
        t("84. Pediatría: sin peso o con menos de 1 mes devuelve null; con 12 kg y 36 meses todas tienen dosis y ninguna es Grupo I (v1.12)", () => {
          const O = RX_PLANTILLAS_PED.find((x) => x.id === "ped_oma");
          if (tplPedMaterializar(O, NaN, 36) !== null || tplPedMaterializar(O, 0, 36) !== null || tplPedMaterializar(O, 151, 36) !== null || tplPedMaterializar(O, 12, 0) !== null || tplPedMaterializar(RX_PLANTILLAS[0], 12, 36) !== null) return false;
          return RX_PLANTILLAS_PED.length === 9 && RX_PLANTILLAS_PED.every((P) => {
            const m = tplPedMaterializar(P, 12, 36), r = m ? tplItems(m) : null;
            return !!m && r.omitidos.length === 0 && m.items.length >= 1 && m.items.every((i) => i.dosis && (i.mgToma > 0 || i.texto)) && r.items.every((i) => i.frac !== "I");
          });
        });
        t("85. Pediatría: buscar «otitis» encuentra ped_oma y las plantillas de adulto siguen siendo 16 (v1.12)", () =>
          catSearchTemplates("otitis", 20).some((x) => x.t.id === "ped_oma") && RX_PLANTILLAS.length === 16 && RX_PLANTILLAS_PED.every((x) => /^ped_/.test(x.id) && x.ped === true));

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.12")
