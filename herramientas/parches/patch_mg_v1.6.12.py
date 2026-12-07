# -*- coding: utf-8 -*-
"""Parche reproducible MG Assist v1.6.12:
Integra las 65 plantillas por especialidad (56 adulto + 9 pediatría por peso en
11 especialidades) reutilizando apps/receta/catalogo.js y apps/receta/plantillas.js,
preservando los 11 protocolos dinámicos y las 106 autopruebas previas + 4 nuevas (110).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def req_replace(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"[{label}] Se esperaba 1 coincidencia exacta, hay {cnt}")
    return text.replace(old, new, 1)


def patch_sw():
    p = ROOT / "apps" / "mg" / "sw.js"
    s = p.read_text(encoding="utf-8")
    if "mg-assist-v1.6.12" in s and "../receta/plantillas.js" in s:
        print("apps/mg/sw.js ya estaba en v1.6.12")
        return
    s = req_replace(
        s,
        "// sw.js — Service Worker Offline-First para MG Assist v1.6.11 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para MG Assist v1.6.12 (Núcleo Resident Assist)",
        "sw header",
    )
    s = req_replace(
        s,
        'const CACHE_NAME = "mg-assist-v1.6.11";',
        'const CACHE_NAME = "mg-assist-v1.6.12";',
        "sw CACHE_NAME",
    )
    s = req_replace(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-cie10-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-cie10-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2", "../receta/catalogo.js", "../receta/plantillas.js"];',
        "sw OPTIONAL_ASSETS",
    )
    p.write_text(s, encoding="utf-8")
    print("OK apps/mg/sw.js")


CSS_TPL = """
    /* v1.6.12 · Plantillas por especialidad (compartidas con Recetario) */
    .mg-tpl-ctrl { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 8px; margin-top: 10px; }
    @media (max-width: 480px) { .mg-tpl-ctrl { grid-template-columns: 1fr; } }
    .mg-tpl-ctrl input, .mg-tpl-ctrl select { width: 100%; min-width: 0; height: 42px; padding: 0 12px; border-radius: 12px; border: 1px solid var(--line-2); background: var(--inset); color: var(--text); font-size: 13.5px; }
    .mg-tpl-ctrl select { padding-right: 30px; appearance: none; }
    .mg-tpl-list { max-height: 360px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; margin-top: 12px; padding-right: 2px; }
    .mg-tpl-esp-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 11px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); margin: 8px 2px 2px; padding-bottom: 4px; border-bottom: 1px solid var(--line); }
    .mg-tpl-esp-head:first-child { margin-top: 0; }
    .mg-tpl-esp-head .badge { font-size: 10.5px; padding: 2px 8px; }
    .mg-tpl-row { display: flex; flex-direction: column; gap: 4px; width: 100%; text-align: left; padding: 11px 12px; border-radius: 14px; border: 1px solid var(--line); background: var(--inset); color: var(--text); cursor: pointer; transition: border-color .15s, background .15s; }
    .mg-tpl-row:hover { border-color: var(--gold-line); background: var(--card-2); }
    .mg-tpl-row-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; width: 100%; }
    .mg-tpl-row-title { font-size: 14px; font-weight: 700; line-height: 1.3; color: var(--text); flex: 1; min-width: 0; overflow-wrap: anywhere; }
    .mg-tpl-tags { display: flex; flex-wrap: wrap; gap: 4px; justify-content: flex-end; flex-shrink: 0; max-width: 48%; }
    .mg-tpl-chip { display: inline-flex; align-items: center; padding: 2px 7px; border-radius: 999px; font-size: 10.5px; font-weight: 700; border: 1px solid var(--line-2); background: var(--card); color: var(--text-2); white-space: nowrap; }
    .mg-tpl-chip.esp { border-color: var(--gold-line); background: var(--gold-soft); color: var(--gold-text); }
    .mg-tpl-sub { font-size: 12px; color: var(--muted); line-height: 1.35; overflow-wrap: anywhere; }
    .mg-tpl-opc-row { display: flex; align-items: flex-start; gap: 9px; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line); background: var(--inset); margin-top: 6px; font-size: 13px; color: var(--text); cursor: pointer; }
    .mg-tpl-opc-row input { margin-top: 3px; flex-shrink: 0; }
"""

HTML_TPL_CARD = """        <!-- PLANTILLAS POR ESPECIALIDAD (v1.6.12 · compartidas con Recetario) -->
        <div class="card no-print" id="mg-tpl-card" style="margin-top:14px">
          <div class="card-head">
            <h3 class="h-sm">Plantillas por especialidad</h3>
            <span class="badge ok" id="mg-tpl-count">65</span>
          </div>
          <div class="mg-tpl-ctrl">
            <input type="search" id="mg-tpl-q" placeholder="Buscar padecimiento, fármaco o CIE-10..." autocomplete="off" />
            <span class="select-wrap"><select id="mg-tpl-esp" aria-label="Filtrar plantillas por especialidad"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </div>
          <div id="mg-tpl-list" class="mg-tpl-list"></div>
          <p class="cfg-help" style="margin-top:10px;margin-bottom:0">Esquemas separados por especialidad (MG, Pediatría por peso, ORL, Derma, Oftalmo, GyO, TyO, MI, Cx, Psiq y Geri; guía citada en cada una). Se cargan editables y recalculan alergias, embarazo y TFG.</p>
        </div>

"""

HTML_TPL_MODAL = """  <!-- MODAL v1.6.12: DETALLE DE PLANTILLA POR ESPECIALIDAD (sin alert/confirm) -->
  <div class="modal-backdrop" id="modal-mg-tpl">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="mg-tpl-modal-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="mg-tpl-modal-title">Plantilla clínica</h3><button type="button" class="icon-round" id="btn-mg-tpl-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="mg-tpl-modal-meta" style="margin-top:8px"></div>
      <div id="mg-tpl-ped-box" class="hidden" style="margin-top:10px;padding:10px 12px;border-radius:14px;border:1px solid var(--gold-line);background:var(--gold-soft)">
        <div class="mini-label" style="margin-bottom:6px">Cálculo pediátrico por peso</div>
        <div class="grid-2">
          <label class="field">Peso (kg)<input type="number" id="mg-tpl-ped-peso" inputmode="decimal" step="0.1" min="0.5" max="150" placeholder="Ej. 14" /></label>
          <label class="field">Edad (meses)<input type="number" id="mg-tpl-ped-meses" inputmode="numeric" step="1" min="0" max="216" placeholder="Ej. 36" /></label>
        </div>
        <div id="mg-tpl-ped-msg" style="margin-top:8px"></div>
      </div>
      <div class="mini-label" style="margin-top:12px">Esquema incluido</div>
      <div id="mg-tpl-modal-items"></div>
      <div id="mg-tpl-modal-opc"></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-mg-tpl-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-mg-tpl-load">Cargar en receta</button>
      </div>
    </div>
  </div>

"""

JS_BRIDGE_BLOCK = """      /* =======================================================
         v1.6.12 · PLANTILLAS POR ESPECIALIDAD (RECETA_CATALOGO + RECETA_PLANTILLAS)
      ======================================================= */
      const MG_TPL_ESPS = Array.isArray(window.RECETA_ESPECIALIDADES) ? window.RECETA_ESPECIALIDADES : [];
      const MG_TPL_ADULTO = Array.isArray(window.RECETA_PLANTILLAS) ? window.RECETA_PLANTILLAS : [];
      const MG_TPL_PED = Array.isArray(window.RECETA_PLANTILLAS_PED) ? window.RECETA_PLANTILLAS_PED : [];
      const MG_TPL_ALL = MG_TPL_ADULTO.concat(MG_TPL_PED);
      const RECETA_CAT_MAP = (() => {
        const m = Object.create(null);
        if (Array.isArray(window.RECETA_CATALOGO)) window.RECETA_CATALOGO.forEach((c) => { if (c && c.id) m[c.id] = c; });
        return m;
      })();

      function mgParseTopeMg(t) {
        if (!t) return null;
        const s = String(t).replace(/,/g, "");
        let m = s.match(/(\\d+(?:\\.\\d+)?)\\s*g\\/d[ií]a/i);
        if (m) return Number(m[1]) * 1000;
        m = s.match(/(\\d+(?:\\.\\d+)?)\\s*mg\\/d[ií]a/i);
        return m ? Number(m[1]) : null;
      }

      function mgResolveDrug(item) {
        if (!item) return null;
        if (!item.tplItem && MG_DRUGS[item.key]) return MG_DRUGS[item.key];
        const cid = item.catId || item.key;
        const mg = cid ? MG_DRUGS[cid] : null;
        const cat = cid ? RECETA_CAT_MAP[cid] : null;
        if (!mg && !cat && !item.gen) return null;
        const al = Array.isArray(cat && cat.al) ? cat.al : [];
        const frac = (cat && cat.frac) || (mg && mg.controlado ? String(mg.controlado).replace(/^Grupo\\s+/, "") : "IV");
        const controlado = (mg && mg.controlado) || ((frac === "II" || frac === "III") ? "Grupo " + frac : "");
        return {
          gen: (mg && mg.gen) || (cat && cat.gen) || item.gen || cid,
          pres: item.pres || (mg && mg.pres) || (cat && cat.pres) || "",
          via: item.via || (mg && mg.via) || (cat && cat.vias) || "oral",
          max: (mg && mg.max) || (cat ? mgParseTopeMg(cat.tope) : null),
          aine: !!((mg && mg.aine) || al.indexOf("aine") >= 0),
          bl: !!((mg && mg.bl) || al.some((a) => a === "betalactamico_penicilina" || a === "betalactamico_cefalosporina" || a === "betalactamico_carbapenem")),
          pregAvoid: !!((mg && mg.pregAvoid) || (cat && cat.emb === "evitar")),
          minTfg: mg && mg.minTfg,
          renNote: (cat && cat.ren) || "",
          ieca: !!((mg && mg.ieca) || al.indexOf("ieca") >= 0),
          ara: !!((mg && mg.ara) || al.indexOf("araii") >= 0),
          tiaz: !!((mg && mg.tiaz) || al.indexOf("tiazida") >= 0),
          controlado,
          grupoI: frac === "I",
          beers: mg && mg.beers,
          tfgTope: mg && mg.tfgTope,
          tfgAviso: mg && mg.tfgAviso
        };
      }

      function mgTplNorm(s) {
        return String(s || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");
      }

      function mgTplCant(x) {
        if (Number(x.cant) > 0) return Math.round(Number(x.cant));
        const u = Number(x.uni) > 0 ? Number(x.uni) : 1;
        const f = Number(x.freqH) > 0 ? Number(x.freqH) : 24;
        const d = Number(x.dias) > 0 ? Number(x.dias) : 1;
        return Math.ceil(u * (24 / f) * d - 1e-9);
      }

      function mgInferUnidad(rawUni, dosis, pres, tot) {
        const s = String(rawUni || "").trim();
        if (s === "mL" || s === "UI" || s === "UI/día") return s;
        let base = s;
        if (!base) {
          const ref = (String(dosis || "") + " " + String(pres || "")).toLowerCase();
          if (/c[aá]psula/.test(ref)) base = "cápsula";
          else if (/tableta|comprimid/.test(ref)) base = "tableta";
          else if (/sobre/.test(ref)) base = "sobre";
          else if (/óvulo|ovulo/.test(ref)) base = "óvulo";
          else if (/frasco|gotero|jarabe|suspensi[oó]n|soluci[oó]n/.test(ref)) base = "frasco";
          else if (/tubo|crema|gel|ung[üu]ento/.test(ref)) base = "tubo";
          else if (/ampolleta/.test(ref)) base = "ampolleta";
          else if (/parche/.test(ref)) base = "parche";
          else if (/supositorio/.test(ref)) base = "supositorio";
          else if (/disparo|inhalador/.test(ref)) base = "frasco";
          else if (/pluma/.test(ref)) base = "pluma";
          else base = "unidad";
        }
        const sing = base
          .replace(/es$/i, (m) => (/unidad/i.test(base) ? "" : m))
          .replace(/(c[aá]psula|tableta|sobre|óvulo|frasco|tubo|ampolleta|parche|supositorio|pluma)s$/i, "$1")
          .replace(/^unidades$/i, "unidad");
        if (tot === 1) return sing;
        if (sing === "unidad") return "unidades";
        return /s$/i.test(sing) ? sing : sing + "s";
      }

      function mgPedDose(peso, spec) {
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

      function mgPedMotivo(tpl, peso, em) {
        if (!Number.isFinite(peso) || peso <= 0 || peso > 150) return "Captura el peso del paciente (entre 0.1 y 150 kg) para calcular las dosis.";
        if (!Number.isFinite(em)) return "Captura la edad en meses.";
        if (em < 1) return "Menores de 28 días: no usar plantillas.";
        if (tpl && tpl.minAgeMonths && em < tpl.minAgeMonths) return "Menores de " + tpl.minAgeMonths + " meses: valorar en hospital/urgencias, no usar plantilla.";
        return "";
      }

      function mgPedMaterializar(tpl, peso, edadM) {
        if (!tpl || !tpl.ped || !Number.isFinite(peso) || peso <= 0 || peso > 150) return null;
        const em = Number.isFinite(edadM) ? edadM : null;
        if (em === null || em < 1 || (tpl.minAgeMonths && em < tpl.minAgeMonths)) return null;
        const kg = Number(peso.toFixed(2));
        const items = [], quitados = [];
        (tpl.items || []).forEach((x) => {
          const p = x.ped || {};
          const cat = x.catId ? RECETA_CAT_MAP[x.catId] : null;
          const gen = x.gen || (cat ? cat.gen : x.catId || "Medicamento");
          if (p.minAgeMonths && (em === null || em < p.minAgeMonths)) {
            quitados.push(gen + " (menor de " + p.minAgeMonths + " meses)");
            return;
          }
          let dias = x.dias;
          if (p.diasPorEdad) dias = em < p.diasPorEdad[0] ? p.diasPorEdad[1] : p.diasPorEdad[2];
          const base = { catId: x.catId, gen, via: x.via, uni: 1, freqH: x.freqH, dias, pres: x.pres };
          if (p.texto) {
            let dosis = x.dosis || "";
            if (p.edadCorte) dosis = em < p.edadCorte ? p.dosisMenor : p.dosisMayor;
            items.push(Object.assign(base, { dosis, mgToma: 0, cant: x.cant, ind: x.ind || "", texto: true }));
            return;
          }
          const spec = Object.assign({}, p, { freqH: x.freqH });
          if (p.paraAuto) {
            if (peso < 10) { spec.concMg = 100; spec.concMl = 1; spec.gotasPerMl = 20; base.pres = "solución en gotas 100 mg/mL (20 gotas = 1 mL)"; }
            else { spec.concMg = 160; spec.concMl = 5; base.pres = "jarabe 160 mg/5 mL"; }
          }
          if (Array.isArray(p.maxPorEdad) && em !== null) {
            const r = p.maxPorEdad.find((par) => em < par[0]);
            if (r) { spec.maxDoseMg = Math.min(spec.maxDoseMg || Infinity, r[1]); spec.maxDayMg = Math.min(spec.maxDayMg || Infinity, r[1]); }
          }
          const d = mgPedDose(peso, spec);
          let mlToma, mg, dosis;
          if (d.gotas !== null) {
            const g = Math.max(1, d.topado ? Math.floor(d.ml * spec.gotasPerMl + 1e-9) : d.gotas);
            mlToma = g / spec.gotasPerMl;
            mg = (g / spec.gotasPerMl) * spec.concMg / spec.concMl;
            dosis = mlToma.toFixed(1) + " mL (" + g + " gotas, " + Number(mg.toFixed(1)) + " mg)";
          } else {
            mlToma = Math.max(0.1, d.topado ? Math.floor(d.ml * 10 + 1e-9) / 10 : Math.round(d.ml * 10) / 10);
            mg = mlToma * spec.concMg / spec.concMl;
            dosis = mlToma.toFixed(1) + " mL (" + Number(mg.toFixed(1)) + " mg)";
          }
          const cant = Math.max(1, Math.ceil(mlToma * (24 / x.freqH) * dias - 1e-9));
          const ind = [x.ind, "calculado para " + kg + " kg", d.topado ? "tope aplicado" : "", d.gotas !== null ? "20 gotas = 1 mL; verificar con el gotero del frasco" : "", "surtir " + cant + " mL"].filter(Boolean).join("; ");
          items.push(Object.assign(base, { dosis, mgToma: Number(mg.toFixed(1)), cant, ind, unidad: "mL" }));
        });
        return Object.assign({}, tpl, { ped: false, items, quitados, peso: kg, edadM: em });
      }

      let mgTplModalActual = null;
      function mgTplToRxItems(list) {
        const out = [], omitidos = [];
        (list || []).forEach((x) => {
          const r = mgResolveDrug({ tplItem: true, catId: x.catId, gen: x.gen, pres: x.pres, via: x.via });
          if (r && r.grupoI) { omitidos.push((r && r.gen) || x.catId); return; }
          const cant = mgTplCant(x);
          out.push({
            tplItem: true,
            key: x.catId,
            catId: x.catId,
            gen: (r && r.gen) || x.gen || x.catId,
            pres: x.pres || (r && r.pres) || "",
            via: x.via || (r && r.via) || "oral",
            dosis: x.dosis || ((x.uni || 1) + " unidad"),
            mgToma: Number(x.mgToma) || 0,
            freq: Number(x.freqH) > 0 ? Number(x.freqH) : 24,
            dias: Number(x.dias) > 0 ? Number(x.dias) : 1,
            cant,
            unidad: x.unidad || mgInferUnidad("", x.dosis, x.pres, cant),
            nota: String(x.ind || "")
          });
        });
        return { items: out, omitidos };
      }

      function mgApplyTemplate(tpl, opts) {
        if (!tpl) return false;
        let t = tpl;
        if (t.ped) {
          const peso = opts && Number(opts.peso), em = opts && Number(opts.edadM);
          t = mgPedMaterializar(t, peso, em);
          if (!t) return false;
        }
        const rawList = (t.items || []).slice();
        const opcs = Array.isArray(opts && opts.opcIdx) ? opts.opcIdx : [];
        opcs.forEach((idx) => { if (t.opc && t.opc[idx]) rawList.push(t.opc[idx]); });
        const conv = mgTplToRxItems(rawList);
        if (!conv.items.length) { showToast("Sin medicamentos válidos en la plantilla."); return false; }

        ["rx-extra-lumbalgia", "rx-extra-nac", "rx-extra-piel", "rx-extra-dm2", "rx-extra-lipidos", "rx-extra-htaseg"].forEach((id) => {
          const el = $(id); if (el) el.classList.add("hidden");
        });
        document.querySelectorAll("#rx-proto-grid .tile").forEach((b) => b.classList.remove("active"));
        activeProto = "tpl:" + t.id;
        $("rx-active-title").textContent = t.nombre;
        const espObj = MG_TPL_ESPS.find((e) => e.id === tpl.esp);
        let guide = "PROTOCOLO: " + String(t.nombre || "").toUpperCase() + (espObj ? " (" + espObj.nombre + ")" : "") + "\\n";
        if (t.fuente) guide += "Fuente: " + t.fuente + "\\n";
        if (t.pob) guide += "• Población / criterios: " + t.pob + "\\n";
        conv.items.forEach((it) => { const fx = formatRxItem(it); guide += "• " + it.gen + ": " + fx.line + " " + fx.total + "\\n"; });
        if (t.quitados && t.quitados.length) guide += "• ⚠️ Omitidos por edad: " + t.quitados.join(", ") + "\\n";
        if (conv.omitidos.length) guide += "• ⛔ Omitidos (Grupo I): " + conv.omitidos.join(", ") + "\\n";
        $("rx-output").textContent = guide.trim();
        $("rx-alerts").innerHTML = t.quitados && t.quitados.length ? '<div class="alert warn"><strong>Omitidos por edad:</strong> ' + escapeHtml(t.quitados.join(", ")) + "</div>" : "";

        rxState.blocked = false;
        rxState.edited = true;
        rxState.items = conv.items;
        rxState.diag = t.cie10 ? t.diag + " (" + t.cie10 + ")" : t.diag;
        rxState.indic = t.indic || "";
        renderReceta();
        if (t.quitados && t.quitados.length) showToast("Cargada (se omitió por edad: " + t.quitados.join(", ") + ").");
        else showToast("Plantilla cargada: " + t.nombre);
        return true;
      }

      function mgRenderTplCard(t, showEspTag) {
        const espObj = MG_TPL_ESPS.find((e) => e.id === t.esp);
        const espTxt = espObj ? espObj.corto : (t.esp || "");
        const resumen = (t.items || []).map((i) => {
          const r = mgResolveDrug({ tplItem: true, catId: i.catId, gen: i.gen });
          return (r && r.gen) || i.catId;
        }).join(" · ");
        return '<button type="button" class="mg-tpl-row" data-tpl-id="' + escapeHtml(t.id) + '">' +
          '<div class="mg-tpl-row-top"><span class="mg-tpl-row-title">' + escapeHtml(t.nombre) + '</span>' +
          '<span class="mg-tpl-tags">' + (showEspTag && espTxt ? '<span class="mg-tpl-chip esp">' + escapeHtml(espTxt) + '</span>' : '') +
          (t.cie10 ? '<span class="mg-tpl-chip">' + escapeHtml(t.cie10) + '</span>' : '') + '</span></div>' +
          '<div class="mg-tpl-sub">' + escapeHtml(resumen) + '</div></button>';
      }

      function mgInitTplEspSelect() {
        const sel = $("mg-tpl-esp");
        if (!sel) return;
        const counts = Object.create(null);
        MG_TPL_ALL.forEach((t) => { counts[t.esp] = (counts[t.esp] || 0) + 1; });
        sel.innerHTML = '<option value="todas">Todas las especialidades (' + MG_TPL_ALL.length + ')</option>' +
          MG_TPL_ESPS.map((e) => '<option value="' + escapeHtml(e.id) + '">' + escapeHtml(e.nombre) + ' (' + (counts[e.id] || 0) + ')</option>').join("");
      }

      function mgRenderPlantillas() {
        const list = $("mg-tpl-list"), cnt = $("mg-tpl-count"), sel = $("mg-tpl-esp"), qEl = $("mg-tpl-q");
        if (!list) return;
        const esp = sel ? (sel.value || "todas") : "todas";
        const q = mgTplNorm(qEl ? qEl.value.trim() : "");
        const hits = MG_TPL_ALL.filter((t) => {
          if (esp !== "todas" && t.esp !== esp) return false;
          if (!q) return true;
          const meds = (t.items || []).map((i) => {
            const r = mgResolveDrug({ tplItem: true, catId: i.catId, gen: i.gen });
            return (r && r.gen) || i.catId;
          }).join(" ");
          return mgTplNorm([t.nombre, t.diag, t.cie10, t.grupo, t.tags, meds].join(" ")).includes(q);
        });
        if (cnt) cnt.textContent = String(hits.length);
        if (!hits.length) {
          list.innerHTML = '<p class="cfg-help" style="margin:6px 0">Sin plantillas que coincidan con «' + escapeHtml(qEl ? qEl.value.trim() : "") + '».</p>';
          return;
        }
        if (esp === "todas") {
          const order = MG_TPL_ESPS.map((e) => e.id);
          const groups = new Map();
          order.forEach((id) => groups.set(id, []));
          hits.forEach((t) => {
            if (!groups.has(t.esp)) groups.set(t.esp, []);
            groups.get(t.esp).push(t);
          });
          let h = "";
          groups.forEach((arr, eid) => {
            if (!arr.length) return;
            const eo = MG_TPL_ESPS.find((e) => e.id === eid);
            h += '<div class="mg-tpl-esp-head"><span>' + escapeHtml(eo ? eo.nombre : eid) + '</span><span class="badge">' + arr.length + '</span></div>';
            h += arr.map((t) => mgRenderTplCard(t, true)).join("");
          });
          list.innerHTML = h;
        } else {
          list.innerHTML = hits.map((t) => mgRenderTplCard(t, false)).join("");
        }
      }

      function mgRenderTplModalPed() {
        const t = mgTplModalActual;
        if (!t || !t.ped) return;
        const peso = parseFloat($("mg-tpl-ped-peso").value);
        const em = parseFloat($("mg-tpl-ped-meses").value);
        const msgEl = $("mg-tpl-ped-msg"), itemsEl = $("mg-tpl-modal-items"), btn = $("btn-mg-tpl-load");
        const err = mgPedMotivo(t, peso, em);
        if (err) {
          msgEl.innerHTML = '<div class="alert warn" style="margin:0">' + escapeHtml(err) + '</div>';
          itemsEl.innerHTML = '<p class="cfg-help">Captura peso y edad en meses válidos para calcular las dosis por kg.</p>';
          btn.disabled = true;
          return;
        }
        const mat = mgPedMaterializar(t, peso, em);
        if (!mat || !mat.items.length) {
          msgEl.innerHTML = '<div class="alert danger" style="margin:0">No se pudo calcular esquema para esta edad/peso.</div>';
          itemsEl.innerHTML = "";
          btn.disabled = true;
          return;
        }
        msgEl.innerHTML = mat.quitados.length
          ? '<div class="alert warn" style="margin:0">Omitido por edad: ' + escapeHtml(mat.quitados.join(", ")) + '</div>'
          : '<div class="alert ok" style="margin:0">Dosis calculadas para ' + mat.peso + ' kg · ' + mat.edadM + ' meses.</div>';
        itemsEl.innerHTML = '<ul class="ai-prev-list">' + mat.items.map((i) => {
          const r = mgResolveDrug({ tplItem: true, catId: i.catId, gen: i.gen });
          return '<li><strong>' + escapeHtml((r && r.gen) || i.catId) + '</strong> — ' + escapeHtml(i.dosis || "") + (i.cant ? ' · surtir ' + escapeHtml(String(i.cant)) + ' ' + escapeHtml(i.unidad || '') : '') + (i.ind ? '<br><small style="color:var(--muted)">' + escapeHtml(i.ind) + '</small>' : '') + '</li>';
        }).join("") + '</ul>';
        btn.disabled = false;
      }

      function mgOpenTplModal(tplId) {
        const t = MG_TPL_ALL.find((x) => x.id === tplId);
        if (!t) return;
        mgTplModalActual = t;
        const espObj = MG_TPL_ESPS.find((e) => e.id === t.esp);
        $("mg-tpl-modal-title").textContent = t.nombre;
        $("mg-tpl-modal-meta").innerHTML =
          '<p class="cfg-help" style="margin:0 0 6px">' +
          (espObj ? '<span class="mg-tpl-chip esp" style="margin-right:6px">' + escapeHtml(espObj.nombre) + '</span>' : '') +
          (t.cie10 ? '<span class="mg-tpl-chip">CIE-10: ' + escapeHtml(t.cie10) + '</span>' : '') + '</p>' +
          (t.pob ? '<p class="cfg-help" style="margin:6px 0">' + escapeHtml(t.pob) + '</p>' : '') +
          (t.fuente ? '<p class="cfg-help" style="margin:4px 0"><strong>Fuente:</strong> ' + escapeHtml(t.fuente) + '</p>' : '');
        const pedBox = $("mg-tpl-ped-box");
        if (t.ped) {
          pedBox.classList.remove("hidden");
          const px = getActiveFicha();
          const pVal = parseFloat($("rx-peso").value) || (px && parseFloat(px.peso)) || "";
          const eAnios = parseFloat($("rx-edad").value);
          const mVal = Number.isFinite(eAnios) && eAnios > 0 && eAnios < 18 ? Math.round(eAnios * 12) : (px && Number(px.edad) > 0 && Number(px.edad) < 18 ? Math.round(Number(px.edad) * 12) : "");
          $("mg-tpl-ped-peso").value = pVal;
          $("mg-tpl-ped-meses").value = mVal;
          mgRenderTplModalPed();
        } else {
          pedBox.classList.add("hidden");
          $("btn-mg-tpl-load").disabled = false;
          $("mg-tpl-modal-items").innerHTML = '<ul class="ai-prev-list">' + (t.items || []).map((i) => {
            const r = mgResolveDrug({ tplItem: true, catId: i.catId, gen: i.gen });
            return '<li><strong>' + escapeHtml((r && r.gen) || i.catId) + '</strong> — ' + escapeHtml(i.pres || "") + '<br><small style="color:var(--muted)">' + escapeHtml((i.dosis || "") + (i.freqH ? " c/" + i.freqH + " h" : "") + (i.dias ? " × " + i.dias + " d" : "")) + '</small></li>';
          }).join("") + '</ul>';
        }
        const opcBox = $("mg-tpl-modal-opc");
        if (Array.isArray(t.opc) && t.opc.length) {
          opcBox.innerHTML = '<div class="mini-label" style="margin-top:12px">Opcional (solo si lo indicas)</div>' + t.opc.map((o, idx) => {
            const r = mgResolveDrug({ tplItem: true, catId: o.catId, gen: o.gen });
            return '<label class="mg-tpl-opc-row"><input type="checkbox" class="mg-tpl-opc-chk" data-oidx="' + idx + '" />' +
              '<span><strong>' + escapeHtml((r && r.gen) || o.catId) + '</strong> — ' + escapeHtml(o.pres || "") + (o.dosis ? '<br><small style="color:var(--muted)">' + escapeHtml(o.dosis + (o.freqH ? " c/" + o.freqH + " h" : "") + (o.dias ? " × " + o.dias + " d" : "")) + '</small>' : '') + '</span></label>';
          }).join("");
        } else {
          opcBox.innerHTML = "";
        }
        $("modal-mg-tpl").classList.add("open");
      }

      if ($("mg-tpl-esp")) {
        mgInitTplEspSelect();
        mgRenderPlantillas();
        $("mg-tpl-esp").addEventListener("change", mgRenderPlantillas);
        $("mg-tpl-q").addEventListener("input", mgRenderPlantillas);
        $("mg-tpl-list").addEventListener("click", (e) => {
          const b = e.target.closest("[data-tpl-id]");
          if (b) mgOpenTplModal(b.dataset.tplId);
        });
      }
      if ($("mg-tpl-ped-peso")) $("mg-tpl-ped-peso").addEventListener("input", mgRenderTplModalPed);
      if ($("mg-tpl-ped-meses")) $("mg-tpl-ped-meses").addEventListener("input", mgRenderTplModalPed);
      const mgCloseTplModal = () => { if ($("modal-mg-tpl")) $("modal-mg-tpl").classList.remove("open"); };
      if ($("btn-mg-tpl-close")) $("btn-mg-tpl-close").addEventListener("click", mgCloseTplModal);
      if ($("btn-mg-tpl-cancel")) $("btn-mg-tpl-cancel").addEventListener("click", mgCloseTplModal);
      if ($("btn-mg-tpl-load")) $("btn-mg-tpl-load").addEventListener("click", () => {
        if (!mgTplModalActual) return;
        const opcIdx = Array.from(document.querySelectorAll("#mg-tpl-modal-opc .mg-tpl-opc-chk:checked")).map((c) => Number(c.dataset.oidx));
        const ok = mgApplyTemplate(mgTplModalActual, {
          peso: parseFloat($("mg-tpl-ped-peso").value),
          edadM: parseFloat($("mg-tpl-ped-meses").value),
          opcIdx
        });
        if (ok) {
          mgCloseTplModal();
          if ($("rx-receta-items")) $("rx-receta-items").scrollIntoView({ behavior: "smooth", block: "nearest" });
        }
      });

"""

FORMAT_VALIDATE_BUILD_NEW = """      function formatRxItem(item) {
        const d = mgResolveDrug(item);
        if (!d) return { title: "", line: "", total: "", controlado: "", gen: "", dailyMg: 0, totNum: 0, unidad: "" };
        if (item.tplItem) {
          const freq = Number(item.freq) > 0 ? Number(item.freq) : 24;
          const dias = Number(item.dias) > 0 ? Number(item.dias) : 1;
          const tpd = 24 / freq;
          const tot = Number(item.cant) > 0 ? Math.round(Number(item.cant)) : Math.max(1, Math.ceil((Number(item.uni) || 1) * tpd * dias - 1e-9));
          const via = String(item.via || d.via || "oral").trim();
          const dosisRaw = String(item.dosis || "").trim() || "1 unidad";
          const hasVerb = /^(tomar|aplicar|administrar|inhalar|disolver|colocar|ofrecer|tomar)\\b/i.test(dosisRaw);
          let lead = dosisRaw;
          if (!hasVerb) {
            if (/inhalad/i.test(via)) lead = "Inhalar " + dosisRaw;
            else if (/tópic|topic|oftálm|oftalm|ótic|otic|nasal|vaginal|rectal|subcut|intramusc|\\bim\\b|\\biv\\b/i.test(via)) lead = "Aplicar " + dosisRaw;
            else lead = "Tomar " + dosisRaw;
          }
          const freqTxt = freq === 24 ? "cada 24 horas" : "cada " + freq + " horas";
          const diasTxt = dias === 1 ? "1 día" : dias + " días";
          const line = lead + (via ? " por vía " + via : "") + " " + freqTxt + " durante " + diasTxt + (item.nota ? ", " + item.nota : "") + ".";
          const uniTot = mgInferUnidad(item.unidad, dosisRaw, d.pres, tot);
          const total = "Surtir: " + tot + (d.controlado ? " (" + numeroEnLetras(tot) + ")" : "") + " " + uniTot + ".";
          const mgToma = Number(item.mgToma) || 0;
          return { title: d.gen.toUpperCase() + (d.pres ? " — " + d.pres : ""), line, total, controlado: d.controlado || "", gen: d.gen, dailyMg: mgToma > 0 ? mgToma * tpd : 0, totNum: tot, unidad: uniTot };
        }
        const tpd = 24 / Number(item.freq || 8);
        const cant = Number(item.cant || 1), dias = Number(item.dias || 1);
        const tot = Math.ceil(cant * tpd * dias);
        if (d.ui) {
          const pluma = d.uni === "pluma";
          const totUI = Math.ceil((cant + (pluma ? 2 : 0)) * tpd * dias), env = Math.max(1, Math.ceil(totUI / d.uiTam), Math.ceil(dias / 28));
          const lineUI = "Aplicar " + cant + " UI por vía " + d.via + " cada " + item.freq + " horas" + (Number(item.freq) === 24 ? " (una vez al día)" : "") + " durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ". Insulina U-100; desechar a los 28 días de abierta o según el instructivo; sin abrir, en refrigerador 2–8 °C, no congelar (vida útil abierta por ficha técnica: POR PRECISAR).";
          const totalUI = "Surtir: " + env + " " + (env === 1 ? d.uni : d.uni + "s") + " " + d.envMed + (env > 1 ? " c/u" : "") + " (" + totUI + " UI para " + dias + " días" + (pluma ? ", con 2 UI de cebado por aplicación" : "") + ").";
          return { title: d.gen.toUpperCase() + " — " + d.pres, line: lineUI, total: totalUI, controlado: "", gen: d.gen, dailyMg: 0, envases: env, totUI };
        }
        const uni = cant === 1 || (d.media && cant === 0.5) ? d.uni : d.uni + "s";
        const uniTot = tot === 1 ? d.uni : d.uni + "s";
        const mgT = rxMgTab(item, d);
        const dosisMg = mgT ? " (" + (mgT * cant) + " mg)" : "";
        const line = "Tomar " + rxCantTxt(item, d) + " " + uni + dosisMg + " por vía " + d.via + " cada " + item.freq + " horas durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ".";
        const total = "Surtir: " + tot + (d.controlado ? " (" + numeroEnLetras(tot) + ")" : "") + " " + uniTot + ".";
        return { title: d.gen.toUpperCase() + " — " + rxPresTxt(item, d), line, total, controlado: d.controlado || "", gen: d.gen, dailyMg: mgT ? mgT * cant * tpd : 0 };
      }

      function validateReceta(items, ctx) {
        const warns = [];
        let aines = 0;
        ctx = ctx || {};
        items.forEach((it) => {
          const d = mgResolveDrug(it); if (!d) return;
          if (d.grupoI) { warns.push("⛔ GRUPO I: " + d.gen + " requiere Recetario Especial COFEPRIS (no se emite aquí)."); return; }
          const fx = formatRxItem(it);
          const cid = it.catId || it.key;
          let max = (cid === "paracetamol" && (ctx.hepato || (Number.isFinite(ctx.peso) && ctx.peso < 50))) ? 2000 : d.max;
          if (cid === "amoxicilina" && Number.isFinite(ctx.edad) && ctx.edad > 0 && ctx.edad < 18) max = Math.max(max || 0, 4000);
          if (max && fx.dailyMg > max) warns.push("⛔ Dosis diaria de " + d.gen + " (" + fx.dailyMg + " mg/d) excede el máximo (" + max + " mg/d).");
          let hadRen = false;
          if (d.aine) { aines++; if (Number.isFinite(ctx.tfg) && ctx.tfg < 60) { hadRen = true; warns.push("⚠️ " + d.gen + " (AINE) con TFG < 60 mL/min: riesgo renal."); } }
          if (d.bl && ctx.alergiaBL) warns.push("⛔ ALERGIA: " + d.gen + " es betalactámico y el paciente tiene alergia registrada.");
          if (d.pregAvoid && ctx.embarazo) warns.push("⛔ EMBARAZO: evitar " + d.gen + " en embarazo/lactancia.");
          if (d.minTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.minTfg) { hadRen = true; warns.push("⛔ RENAL: " + d.gen + " contraindicado con TFG < " + d.minTfg + " mL/min."); }
          if (d.ui && ((it.key === "insulina_glargina" && Number(it.freq) !== 24) || (it.key === "insulina_nph" && Number(it.freq) < 12))) warns.push("⚠️ " + d.gen + ": frecuencia atípica para insulina basal (glargina c/24 h; NPH no más frecuente que c/12 h).");
          let tope = false;
          if (d.tfgTope && Number.isFinite(ctx.tfg)) {
            const tt = [].concat(d.tfgTope).sort((a, b) => a.tfg - b.tfg).find((x) => ctx.tfg < x.tfg && fx.dailyMg > x.max);
            if (tt) { tope = true; hadRen = true; warns.push("⛔ " + (tt.txt || d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día" + (tt.src ? " (" + tt.src + ")" : ""))); }
          }
          if (d.tfgAviso && !tope && Number.isFinite(ctx.tfg) && ctx.tfg < d.tfgAviso.tfg && fx.dailyMg > d.tfgAviso.max) { hadRen = true; warns.push("⚠️ " + d.gen + ": " + d.tfgAviso.txt + "."); }
          if (it.tplItem && !hadRen && d.renNote && Number.isFinite(ctx.tfg)) {
            const cuts = Array.from(String(d.renNote).matchAll(/TFG\\s*(?:<=|<|≤)\\s*(\\d+)/gi)).map((m) => Number(m[1]));
            if (cuts.some((u) => ctx.tfg < u)) warns.push("⚠️ RENAL (" + d.gen + "): " + d.renNote + ".");
          }
          if (d.beers && Number.isFinite(ctx.edad) && ctx.edad >= 65) warns.push("⚠️ BEERS 2023 (≥ 65 años): " + d.gen + ": " + d.beers + ".");
        });
        if (aines > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de un AINE en la receta.");
        const hk = items.map((i) => mgResolveDrug(i)).filter(Boolean);
        if (hk.some((d) => d.ieca) && hk.some((d) => d.ara)) warns.push("⛔ IECA + ARA2 juntos: no se combinan (AHA/ACC 2025 §5.2.8).");
        if (hk.filter((d) => d.tiaz).length > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de una tiazida en la receta.");
        return warns;
      }

      function readMedico() {
        const g = (k) => (localStorage.getItem(K(k)) || "").trim();
        return { nombre: g("med_nombre"), tituloProf: g("med_titulo_prof"), cedula: g("med_cedula"), titulo: g("med_titulo"), unidad: g("med_unidad"), domicilio: g("med_domicilio"), tel: g("med_tel") };
      }

      function buildRecetaText() {
        const m = readMedico();
        const px = getActiveFicha();
        const normales = rxState.items.filter((i) => !mgResolveDrug(i)?.controlado);
        const controlados = rxState.items.filter((i) => mgResolveDrug(i)?.controlado);
        const head = () => [
          (m.nombre || "[FALTA NOMBRE DEL MÉDICO]") + (m.tituloProf ? " · " + m.tituloProf : ""),
          "Céd. Prof. " + (m.cedula || "[FALTA CÉDULA]") + (m.titulo ? " · " + m.titulo : ""),
          (m.unidad ? m.unidad + " · " : "") + (m.domicilio || "[FALTA DOMICILIO]") + (m.tel ? " · Tel. " + m.tel : ""),
          "--------------------------------------------",
          "Fecha: " + formatFechaMx() + " | Paciente: " + (px?.nombre || "[NOMBRE DEL PACIENTE]"),
          (px ? ("Edad: " + (px.edad || "--") + " años · Peso: " + (px.peso || "--") + " kg · Alergias: " + (px.alergias || "Sin referir")) : "Alergias: [VERIFICAR]"),
          "Diagnóstico: " + (rxState.diag || "[DIAGNÓSTICO]"),
          "--------------------------------------------"
        ];
        const lines = ["RECETA MÉDICA (ART. 29–30 RIS)"].concat(head(), ["Rp."]);
        normales.forEach((it, idx) => {
          const fx = formatRxItem(it);
          lines.push((idx + 1) + ". " + fx.title, "   " + fx.line, "   " + fx.total);
        });
        if (controlados.length) lines.push("(Medicamento controlado emitido en receta individual aparte)");
        if (rxState.indic.trim()) lines.push("", "INDICACIONES Y DATOS DE ALARMA:", rxState.indic.trim());
        lines.push("", "Firma autógrafa: ___________________________");
        controlados.forEach((it) => {
          const fx = formatRxItem(it);
          lines.push("", "============================================", "RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO (" + fx.controlado + ")");
          lines.push(...head(), "Rp.", "1. " + fx.title, "   " + fx.line, "   " + fx.total, "", "Firma autógrafa: ___________________________");
          if (fx.controlado === "Grupo II") lines.push("Receta retenida por la farmacia; se surte una sola vez (LGS art. 245-III/251, DOF 15 ene 2026).");
          else if (fx.controlado === "Grupo III") lines.push("Receta de psicotrópico Grupo III (LGS art. 226 fr. III); surtir hasta 3 veces dentro de 6 meses salvo indicación en contrario.");
        });
        return lines.join("\\n");
      }"""

RENDER_RECETA_OLD = """        box.innerHTML = rxState.items.map((it, idx) => {
          const fx = formatRxItem(it);
          return '<details class="rx-item' + (fx.controlado ? " rxi-controlado" : "") + '" data-ridx="' + idx + '">' +
            '<summary><span class="rxi-text"><strong>' + (idx + 1) + '. ' + escapeHtml(fx.title) + '</strong><br>' + escapeHtml(fx.line) + '<br><small style="color:var(--muted)">' + escapeHtml(fx.total) + '</small>' +
            (fx.controlado ? '<br><span class="rxi-ctrl">Controlado (' + escapeHtml(fx.controlado) + ') · receta aparte</span>' : "") +
            '</span><span style="color:var(--gold-text);font-size:12px;font-weight:700">Editar</span></summary>' +
            '<div class="rxi-body"><div class="grid-3">' +
            '<label class="field">Cant.<input type="number" data-rf="cant" step="0.5" min="0.5" value="' + it.cant + '" /></label>' +
            '<label class="field">Cada (h)<input type="number" data-rf="freq" min="4" max="24" value="' + it.freq + '" /></label>' +
            '<label class="field">Días<input type="number" data-rf="dias" min="1" max="90" value="' + it.dias + '" /></label></div>' +
            '<label class="field" style="margin-top:8px">Nota<input type="text" data-rf="nota" value="' + escapeHtml(it.nota) + '" /></label>' +
            '<button type="button" class="btn btn-danger btn-sm" style="margin-top:8px" data-ract="del">Quitar</button></div></details>';
        }).join("") || '<p class="cfg-help">Sin fármacos. Agrega desde el selector inferior.</p>';"""

RENDER_RECETA_NEW = """        box.innerHTML = rxState.items.map((it, idx) => {
          const fx = formatRxItem(it);
          const campos = it.tplItem
            ? '<label class="field">Dosis<input type="text" data-rf="dosis" value="' + escapeHtml(it.dosis || "") + '" /></label>' +
              '<div class="grid-3" style="margin-top:8px">' +
              '<label class="field">Cada (h)<input type="number" data-rf="freq" min="1" max="168" value="' + it.freq + '" /></label>' +
              '<label class="field">Días<input type="number" data-rf="dias" min="1" max="90" value="' + it.dias + '" /></label>' +
              '<label class="field">Surtir (' + escapeHtml(fx.unidad || it.unidad || "u.") + ')<input type="number" data-rf="cant" min="1" max="999" value="' + (fx.totNum || it.cant) + '" /></label></div>'
            : '<div class="grid-3">' +
              '<label class="field">Cant.<input type="number" data-rf="cant" step="0.5" min="0.5" value="' + it.cant + '" /></label>' +
              '<label class="field">Cada (h)<input type="number" data-rf="freq" min="4" max="24" value="' + it.freq + '" /></label>' +
              '<label class="field">Días<input type="number" data-rf="dias" min="1" max="90" value="' + it.dias + '" /></label></div>';
          return '<details class="rx-item' + (fx.controlado ? " rxi-controlado" : "") + '" data-ridx="' + idx + '">' +
            '<summary><span class="rxi-text"><strong>' + (idx + 1) + '. ' + escapeHtml(fx.title) + '</strong><br>' + escapeHtml(fx.line) + '<br><small style="color:var(--muted)">' + escapeHtml(fx.total) + '</small>' +
            (fx.controlado ? '<br><span class="rxi-ctrl">Controlado (' + escapeHtml(fx.controlado) + ') · receta aparte</span>' : "") +
            '</span><span style="color:var(--gold-text);font-size:12px;font-weight:700">Editar</span></summary>' +
            '<div class="rxi-body">' + campos +
            '<label class="field" style="margin-top:8px">Nota<input type="text" data-rf="nota" value="' + escapeHtml(it.nota) + '" /></label>' +
            '<button type="button" class="btn btn-danger btn-sm" style="margin-top:8px" data-ract="del">Quitar</button></div></details>';
        }).join("") || '<p class="cfg-help">Sin fármacos. Agrega desde el selector inferior.</p>';"""

NEW_TESTS = r"""          ["v1.6.12 Plantillas: carga 65 plantillas en 11 especialidades (56 adulto + 9 pediatría), #mg-tpl-esp con 12 opciones (Derma 7, TyO 7) y entradas en JUMP_ITEMS", () => {
            const sel = $("mg-tpl-esp");
            if (!sel || sel.options.length !== 12 || MG_TPL_ESPS.length !== 11 || MG_TPL_ADULTO.length !== 56 || MG_TPL_PED.length !== 9) return false;
            sel.value = "derma"; mgRenderPlantillas();
            const dermaN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "tyo"; mgRenderPlantillas();
            const tyoN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "todas"; mgRenderPlantillas();
            return dermaN === 7 && tyoN === 7 && JUMP_ITEMS.some((x) => /Acné leve a moderado/i.test(x.lbl));
          }],
          ["v1.6.12 Plantillas: derma_acne y psiq_tag (clonazepam solo opcional -> Grupo II hoja aparte) y borrador al Recetario válido con catId", () => {
            const prevState = { items: rxState.items.slice(), diag: rxState.diag, indic: rxState.indic, edited: rxState.edited, blocked: rxState.blocked, proto: activeProto };
            const prevTitle = $("rx-active-title").textContent, prevOut = $("rx-output").textContent;
            const acne = MG_TPL_ADULTO.find((t) => t.id === "derma_acne");
            const tag = MG_TPL_ADULTO.find((t) => t.id === "psiq_tag");
            const ok1 = mgApplyTemplate(acne, {});
            const bor1 = raBuildBorrador();
            const ok2 = mgApplyTemplate(tag, {});
            const sinClona = rxState.items.length === 1 && rxState.items[0].catId === "escitalopram";
            const ok3 = mgApplyTemplate(tag, { opcIdx: [0] });
            const conClona = rxState.items.length === 2 && rxState.items[1].catId === "clonazepam";
            const txtClona = buildRecetaText();
            const bor3 = raBuildBorrador();
            rxState.items = prevState.items; rxState.diag = prevState.diag; rxState.indic = prevState.indic; rxState.edited = prevState.edited; rxState.blocked = prevState.blocked; activeProto = prevState.proto;
            $("rx-active-title").textContent = prevTitle; $("rx-output").textContent = prevOut; renderReceta();
            return ok1 && ok2 && ok3 && sinClona && conClona &&
              !!bor1 && bor1.items[0].catId === "peroxido_benzoilo" && bor1.items[0].cant >= 1 &&
              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \(Grupo II\)/.test(txtClona) && /art\. 245-III\/251/.test(txtClona) &&
              !!bor3 && bor3.items[1].catId === "clonazepam" && bor3.items[1].grupoOrigen === "II";
          }],
          ["v1.6.12 Plantillas pediátricas: bloqueo <1 mes y edad mínima, ped_oma (10 kg 10 d vs 60 kg tope 2,000 mg), ped_fiebre (<10 kg gotas, <6 m sin ibuprofeno) y ped_asma tope GINA", () => {
            const O = MG_TPL_PED.find((t) => t.id === "ped_oma");
            const F = MG_TPL_PED.find((t) => t.id === "ped_fiebre");
            const A = MG_TPL_PED.find((t) => t.id === "ped_asma");
            if (mgPedMaterializar(O, 10, 0) !== null || mgPedMaterializar(O, 10, 5) !== null || mgPedMaterializar(F, 6, 2) !== null) return false;
            const o10 = mgPedMaterializar(O, 10, 12), o60 = mgPedMaterializar(O, 60, 36);
            const f5 = mgPedMaterializar(F, 8, 5), f12 = mgPedMaterializar(F, 12, 24);
            const a1 = mgPedMaterializar(A, 30, 18).items.find((i) => i.catId === "prednisolona").mgToma;
            const a2 = mgPedMaterializar(A, 50, 120).items.find((i) => i.catId === "prednisolona").mgToma;
            return o10.items[0].dias === 10 && o60.items[0].dias === 7 && o60.items[0].mgToma === 2000 &&
              /gotas/.test(f5.items[0].pres) && f5.items.length === 1 && /jarabe/.test(f12.items[0].pres) && f12.items.length === 2 &&
              a1 <= 20 && a1 > 19 && a2 <= 40 && a2 > 39;
          }],
          ["v1.6.12 Plantillas seguridad: alergia betalactámico (⛔), AINE + TFG < 60 (⚠️), doxiciclina en embarazo (⛔), exceso de tope (⛔) y tramadol Grupo II en hoja aparte", () => {
            const wBl = validateReceta([{ tplItem: true, catId: "amoxicilina", gen: "Amoxicilina", mgToma: 500, freq: 12, dias: 10, cant: 20 }], { alergiaBL: true, tfg: 90 });
            const wAine = validateReceta([{ tplItem: true, catId: "ibuprofeno", gen: "Ibuprofeno", mgToma: 400, freq: 8, dias: 3, cant: 9 }], { tfg: 45 });
            const wEmb = validateReceta([{ tplItem: true, catId: "doxiciclina", gen: "Doxiciclina", mgToma: 100, freq: 12, dias: 7, cant: 14 }], { embarazo: true, tfg: 90 });
            const wMax = validateReceta([{ tplItem: true, catId: "paracetamol", gen: "Paracetamol", mgToma: 1000, freq: 4, dias: 3, cant: 18 }], { tfg: 90 });
            const prevItems = rxState.items.slice();
            rxState.items = [{ tplItem: true, catId: "tramadol", gen: "Tramadol", pres: "cápsulas 50 mg", via: "oral", dosis: "1 cápsula (50 mg)", mgToma: 50, freq: 8, dias: 3, cant: 9, unidad: "cápsulas", nota: "" }];
            const txtTram = buildRecetaText();
            rxState.items = prevItems;
            return wBl.some((w) => w.startsWith("⛔ ALERGIA")) && wAine.some((w) => w.startsWith("⚠️") && /riesgo renal/.test(w)) &&
              wEmb.some((w) => w.startsWith("⛔ EMBARAZO")) && wMax.some((w) => w.startsWith("⛔") && /excede el máximo/.test(w)) &&
              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \(Grupo II\)/.test(txtTram);
          }]"""


def patch_mg_index():
    p = ROOT / "apps" / "mg" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "v1.6.12 · PLANTILLAS POR ESPECIALIDAD" in s:
        print("apps/mg/index.html ya estaba en v1.6.12")
        return

    # 1. Versiones y contadores
    s = req_replace(s, 'MG Assist v1.6.11 · Tema "Base44"', 'MG Assist v1.6.12 · Tema "Base44"', "css header")
    s = req_replace(s, '<span class="spec-pill">MG · v1.6.11</span>', '<span class="spec-pill">MG · v1.6.12</span>', "spec pill")
    s = req_replace(s, "<strong>MG Assist v1.6.11</strong>", "<strong>MG Assist v1.6.12</strong>", "footer")
    s = req_replace(s, 'id="cfg-title">Ajustes · MG Assist v1.6.11</h3>', 'id="cfg-title">Ajustes · MG Assist v1.6.12</h3>', "cfg title")
    s = req_replace(s, "<h4>Autodiagnóstico determinístico (106 pruebas)</h4>", "<h4>Autodiagnóstico determinístico (110 pruebas)</h4>", "selftest h4")
    s = req_replace(s, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (106)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (110)</button>', "selftest btn")
    s = req_replace(s, 'version: "1.6.11", prefix: "ra_v1_"', 'version: "1.6.12", prefix: "ra_v1_"', "APP_META.version")

    # 2. CSS
    s = req_replace(
        s,
        "    @media print { .pv { display: none !important; } .pv-src { display: block !important; } }\n  </style>",
        "    @media print { .pv { display: none !important; } .pv-src { display: block !important; } }" + CSS_TPL + "  </style>",
        "CSS insert",
    )

    # 3. Tarjeta en tab-rx
    s = req_replace(
        s,
        "        <!-- RECETA MÉDICA ART. 29-30 RIS -->",
        HTML_TPL_CARD + "        <!-- RECETA MÉDICA ART. 29-30 RIS -->",
        "tab-rx tpl card",
    )

    # 4. Modal #modal-mg-tpl
    s = req_replace(
        s,
        "  <!-- MODAL v1.5.6: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->",
        HTML_TPL_MODAL + "  <!-- MODAL v1.5.6: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->",
        "modal-mg-tpl",
    )

    # 5. Scripts compartidos de Recetario (antes del script principal)
    s = req_replace(
        s,
        '  <script src="../../core/ra-cie10-1.0.js"></script>\n  <script>',
        '  <script src="../../core/ra-cie10-1.0.js"></script>\n  <script src="../receta/catalogo.js"></script>\n  <script src="../receta/plantillas.js"></script>\n  <script>',
        "script includes",
    )

    # 6. Puente + UI plantillas justo antes de buildProtocolData / tras rxState o antes de MG_DRUGS? Mejor tras let activeProto / justo antes de pediDose o después de renderReceta.
    # Insertamos funciones puente justo antes de formatRxItem y lógica de modal/UI justo después de $("btn-receta-recetario") listener.
    # Mejor aún: insertar funciones de catálogo/resolución justo antes de `function formatRxItem` y UI de plantillas justo después de `renderProtocol`/`selectProtocol` bindings!
    old_fmt_idx = s.index("      // v1.6.1: fármacos con varias presentaciones por tableta")
    old_fmt_end = s.index("      function renderReceta() {")
    bridge_helpers = JS_BRIDGE_BLOCK[: JS_BRIDGE_BLOCK.index("      let mgTplModalActual = null;")]
    bridge_ui = "      let mgTplModalActual = null;" + JS_BRIDGE_BLOCK.split("      let mgTplModalActual = null;", 1)[1]

    s = s[:old_fmt_idx] + bridge_helpers + s[old_fmt_idx:]
    # Ahora reemplaza formatRxItem + validateReceta + readMedico + buildRecetaText
    old_block = s[s.index("      function formatRxItem(item) {") : s.index("      function renderReceta() {")]
    expected_tail = '        controlados.forEach((it) => {'
    if expected_tail not in old_block:
        raise RuntimeError("No se encontró el bloque exacto de formatRxItem..buildRecetaText")
    s = req_replace(s, old_block, FORMAT_VALIDATE_BUILD_NEW + "\n\n", "formatRxItem..buildRecetaText")

    # 7. renderReceta campos editables + live alertas on input
    s = req_replace(s, RENDER_RECETA_OLD, RENDER_RECETA_NEW, "renderReceta items")
    s = req_replace(
        s,
        """      $("rx-receta-items").addEventListener("input", (e) => {
        const rf = e.target.dataset.rf, det = e.target.closest(".rx-item");
        if (!rf || !det) return;
        const it = rxState.items[Number(det.dataset.ridx)]; if (!it) return;
        it[rf] = rf === "nota" ? e.target.value : Number(e.target.value);
        rxState.edited = true;
        $("rx-receta-output").textContent = buildRecetaText();
      });""",
        """      $("rx-receta-items").addEventListener("input", (e) => {
        const rf = e.target.dataset.rf, det = e.target.closest(".rx-item");
        if (!rf || !det) return;
        const it = rxState.items[Number(det.dataset.ridx)]; if (!it) return;
        it[rf] = (rf === "nota" || rf === "dosis") ? e.target.value : Number(e.target.value);
        rxState.edited = true;
        const warns = validateReceta(rxState.items, getRxCtx());
        $("rx-receta-alerts").innerHTML = warns.map((w) => '<div class="alert ' + (w.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
        $("rx-receta-output").textContent = buildRecetaText();
      });""",
        "rx-receta-items input",
    )

    # 8. Actualizar select de medicamentos + UI de plantillas después de selectProtocol bindings
    s = req_replace(
        s,
        '      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText(); if (t) saveToHistory("Receta · " + (rxState.diag || activeProto), t); });',
        bridge_ui + '      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText(); if (t) saveToHistory("Receta · " + (rxState.diag || activeProto), t); });',
        "bridge_ui insert",
    )

    # 9. raRecetarioEnabled & raBuildBorrador
    s = req_replace(
        s,
        '      function raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!MG_DRUGS[i.key]); }',
        '      function raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => { const d = mgResolveDrug(i); return !!d && !d.grupoI; }); }',
        "raRecetarioEnabled",
    )
    s = req_replace(
        s,
        """        const items = st.items.map((it) => {
          const d = MG_DRUGS[it.key];
          const fx = formatRxItem(it);
          const cant = Number(it.cant || 1);
          const tpd = 24 / Number(it.freq || 8);
          const tot = d.ui ? fx.envases : Math.ceil(cant * tpd * Number(it.dias || 1));
          const uni = cant === 1 || (d.media && cant === 0.5) ? d.uni : d.uni + "s";
          return {
            origenKey: it.key, catId: it.key === "paracetamol_ped" ? "" : it.key, gen: d.gen, pres: rxPresTxt(it, d), via: d.via,
            dosis: d.ui ? cant + " UI" : rxCantTxt(it, d) + " " + uni + (rxMgTab(it, d) ? " (" + (rxMgTab(it, d) * cant) + " mg)" : ""),
            mgToma: rxMgTab(it, d) ? fin0(rxMgTab(it, d) * cant) : 0, freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(tot),
            unidad: tot === 1 ? d.uni : d.uni + "s", ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
            grupoOrigen: d.controlado ? String(d.controlado).replace(/^Grupo\\s+/, "") : ""
          };
        });""",
        """        const items = st.items.map((it) => {
          const d = mgResolveDrug(it);
          const fx = formatRxItem(it);
          if (it.tplItem) {
            return {
              origenKey: "tpl_" + (it.catId || it.key), catId: it.catId || "", gen: d.gen, pres: it.pres || d.pres || "", via: it.via || d.via || "oral",
              dosis: String(it.dosis || ""), mgToma: fin0(it.mgToma), freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(fx.totNum || it.cant),
              unidad: fx.unidad || it.unidad || "unidades", ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
              grupoOrigen: d.controlado ? String(d.controlado).replace(/^Grupo\\s+/, "") : ""
            };
          }
          const cant = Number(it.cant || 1);
          const tpd = 24 / Number(it.freq || 8);
          const tot = d.ui ? fx.envases : Math.ceil(cant * tpd * Number(it.dias || 1));
          const uni = cant === 1 || (d.media && cant === 0.5) ? d.uni : d.uni + "s";
          return {
            origenKey: it.key, catId: it.key === "paracetamol_ped" ? "" : it.key, gen: d.gen, pres: rxPresTxt(it, d), via: d.via,
            dosis: d.ui ? cant + " UI" : rxCantTxt(it, d) + " " + uni + (rxMgTab(it, d) ? " (" + (rxMgTab(it, d) * cant) + " mg)" : ""),
            mgToma: rxMgTab(it, d) ? fin0(rxMgTab(it, d) * cant) : 0, freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(tot),
            unidad: tot === 1 ? d.uni : d.uni + "s", ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
            grupoOrigen: d.controlado ? String(d.controlado).replace(/^Grupo\\s+/, "") : ""
          };
        });""",
        "raBuildBorrador",
    )

    # 10. JUMP_ITEMS: agregar plantillas + búsqueda sin acentos
    s = req_replace(
        s,
        """        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
      $("quick-jump-input").addEventListener("input", () => {
        const q = $("quick-jump-input").value.toLowerCase().trim();
        $("quick-jump-clear").classList.toggle("hidden", !q);
        const menu = $("quick-jump-menu");
        if (!q) { menu.classList.add("hidden"); return; }
        const matches = JUMP_ITEMS.filter((x) => x.lbl.toLowerCase().includes(q) || x.tag.toLowerCase().includes(q)).slice(0, 8);""",
        """        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
      MG_TPL_ALL.forEach((t) => {
        const eo = MG_TPL_ESPS.find((e) => e.id === t.esp);
        JUMP_ITEMS.push({
          lbl: "Plantilla: " + t.nombre + (t.cie10 ? " (" + t.cie10 + ")" : ""),
          tag: eo ? eo.corto : "Plantilla",
          tags: [t.diag, t.cie10, t.grupo, t.tags].filter(Boolean).join(" "),
          fn: () => { switchTab("tab-rx"); mgOpenTplModal(t.id); }
        });
      });
      $("quick-jump-input").addEventListener("input", () => {
        const q = mgTplNorm($("quick-jump-input").value.trim());
        $("quick-jump-clear").classList.toggle("hidden", !q);
        const menu = $("quick-jump-menu");
        if (!q) { menu.classList.add("hidden"); return; }
        const matches = JUMP_ITEMS.filter((x) => mgTplNorm(x.lbl + " " + x.tag + " " + (x.tags || "")).includes(q)).slice(0, 8);""",
        "JUMP_ITEMS",
    )

    # 11. 4 autopruebas nuevas (106 -> 110)
    s = req_replace(
        s,
        '              $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");\n          }]\n        ];',
        '              $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");\n          }],\n' + NEW_TESTS + "\n        ];",
        "selftest 110",
    )

    p.write_text(s, encoding="utf-8")
    print("OK apps/mg/index.html")


def patch_hub_docs_e2e():
    # index.html (Hub)
    p_hub = ROOT / "index.html"
    h = p_hub.read_text(encoding="utf-8")
    if 'appName: "MG Assist",\n          version: "v1.6.12"' not in h:
        h = req_replace(
            h,
            """        {
          id: "mg",
          name: "Medicina General",
          appName: "MG Assist",
          version: "v1.6.11",""",
            """        {
          id: "mg",
          name: "Medicina General",
          appName: "MG Assist",
          version: "v1.6.12",""",
            "hub mg version",
        )
        h = req_replace(
            h,
            'tags: ["16 escalas", "Schwartz ped.", "Art. 29-30 RIS", "Historia clínica NOM-004", "CIE-10 offline", "106 pruebas"],',
            'tags: ["16 escalas", "65 plantillas · 11 esp.", "Art. 29-30 RIS", "Historia clínica NOM-004", "CIE-10 offline", "110 pruebas"],',
            "hub mg tags",
        )
        p_hub.write_text(h, encoding="utf-8")
        print("OK index.html")

    # CLAUDE.md
    p_cl = ROOT / "CLAUDE.md"
    cl = p_cl.read_text(encoding="utf-8")
    if "| mg | MG Assist | v1.6.12 | 110 |" not in cl:
        cl = req_replace(
            cl,
            "| mg | MG Assist | v1.6.11 | 106 | A (`APP_META`, `K()` / `KA()`) |",
            "| mg | MG Assist | v1.6.12 | 110 | A (`APP_META`, `K()` / `KA()`) |",
            "CLAUDE.md mg",
        )
        p_cl.write_text(cl, encoding="utf-8")
        print("OK CLAUDE.md")

    # README.md
    p_rm = ROOT / "README.md"
    rm = p_rm.read_text(encoding="utf-8")
    if "MG Assist v1.6.12" not in rm:
        rm = req_replace(
            rm,
            "├── mg/    MG Assist v1.6.11  (106 pruebas)",
            "├── mg/    MG Assist v1.6.12  (110 pruebas · 65 plantillas)",
            "README.md mg",
        )
        p_rm.write_text(rm, encoding="utf-8")
        print("OK README.md")

    # pruebas/e2e_ra.cjs
    p_e2e = ROOT / "pruebas" / "e2e_ra.cjs"
    e = p_e2e.read_text(encoding="utf-8")
    if "mg-assist-v1.6.12" not in e:
        e = req_replace(
            e,
            "['resident-assist-hub-v0.18', 'mg-assist-v1.6.11', 'urg-assist-v1.11',",
            "['resident-assist-hub-v0.18', 'mg-assist-v1.6.12', 'urg-assist-v1.11',",
            "e2e caches list",
        )
        e = req_replace(
            e,
            """  await mg.evaluate(() => { document.getElementById('modal-ai-diff').classList.remove('open'); });""",
            """  await mg.evaluate(() => { document.getElementById('modal-ai-diff').classList.remove('open'); });
  // MG v1.6.12: 65 plantillas por especialidad en tab-rx (filtro Derma=7, TyO=7, modal, carga y borrador)
  await mg.click('[data-tab="tab-rx"]'); await mg.waitForTimeout(200);
  await mg.selectOption('#mg-tpl-esp', 'derma'); await mg.waitForTimeout(100);
  const mgDermaN = await mg.evaluate(() => document.querySelectorAll('#mg-tpl-list .mg-tpl-row').length);
  await mg.selectOption('#mg-tpl-esp', 'tyo'); await mg.waitForTimeout(100);
  const mgTyoN = await mg.evaluate(() => document.querySelectorAll('#mg-tpl-list .mg-tpl-row').length);
  await mg.selectOption('#mg-tpl-esp', 'derma'); await mg.waitForTimeout(100);
  await mg.click('#mg-tpl-list [data-tpl-id="derma_acne"]');
  await mg.waitForSelector('#modal-mg-tpl.open', { timeout: 4000 });
  await mg.click('#btn-mg-tpl-load'); await mg.waitForTimeout(150);
  const mgTplRes = await mg.evaluate(() => ({ items: document.querySelectorAll('#rx-receta-items .rx-item').length, btnDis: document.getElementById('btn-receta-recetario').disabled, selOpts: document.getElementById('mg-tpl-esp').options.length }));
  ok('MG v1.6.12: 65 plantillas en 11 especialidades (#mg-tpl-esp Derma 7, TyO 7) y carga a receta con envío al Recetario', mgDermaN === 7 && mgTyoN === 7 && mgTplRes.selOpts === 12 && mgTplRes.items >= 1 && !mgTplRes.btnDis, JSON.stringify({ mgDermaN, mgTyoN, mgTplRes }));""",
            "e2e mg tpl check",
        )
        e = req_replace(
            e,
            """  const mgCore = await hub.evaluate(async () => { try { return (await (await caches.open('mg-assist-v1.6.11')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('MG: la caché de MG contiene /core/ra-core-1.2.js (RACore 1.2, cama oculta)', mgCore.includes('/core/ra-core-1.2.js'), mgCore.join(', '));
  ok('MG: la caché de MG contiene /core/ra-cie10-1.0.js', mgCore.includes('/core/ra-cie10-1.0.js'), mgCore.join(', '));
  await ctx.setOffline(true);
  let mgOff = 'sin datos';
  try { await mg.reload(); await mg.waitForTimeout(800); mgOff = await mg.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { mgOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('MG sin red: recarga y abre con window.RACore definido', /^object 1\\./.test(mgOff) && /MG Assist/.test(mgOff), mgOff);""",
            """  const mgCore = await hub.evaluate(async () => { try { return (await (await caches.open('mg-assist-v1.6.12')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('MG: la caché de MG contiene /core/ra-core-1.2.js, ra-cie10, plantillas.js y catalogo.js', ['/core/ra-core-1.2.js', '/core/ra-cie10-1.0.js', '/apps/receta/plantillas.js', '/apps/receta/catalogo.js'].every((p) => mgCore.includes(p)), mgCore.join(', '));
  await ctx.setOffline(true);
  let mgOff = 'sin datos';
  try { await mg.reload(); await mg.waitForTimeout(800); mgOff = await mg.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + (window.RECETA_PLANTILLAS_PED && window.RECETA_PLANTILLAS_PED.length) + ' ' + document.title); } catch (x) { mgOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('MG sin red: recarga con RACore 1.2 y 65 plantillas (56 adulto + 9 pediatría)', /^object 1\\..* 56 9 MG Assist/.test(mgOff), mgOff);""",
            "e2e mg cache & offline",
        )
        p_e2e.write_text(e, encoding="utf-8")
        print("OK pruebas/e2e_ra.cjs")


if __name__ == "__main__":
    patch_sw()
    patch_mg_index()
    patch_hub_docs_e2e()
    print("PATCH MG v1.6.12 COMPLETO")
