# -*- coding: utf-8 -*-
"""Recetario v1.37 · Plan Consultorio, paso 3 (docs/PLAN-CONSULTORIO.md): ficha del paciente reordenada.

Un solo cambio: el resumen del expediente (#exp-summary) muestra arriba ALERGIAS y MEDICAMENTOS ACTIVOS y debajo
condiciones, estudios, consentimientos y consultas, cada uno con su acceso:
  - Alergias: chips en rojo (o «Ninguna registrada»), las mismas de la ficha.
  - Medicamentos activos: renglones de recetas EMITIDAS (no anuladas) del paciente cuyo tratamiento sigue en curso
    (fecha de la receta + días de tratamiento ≥ hoy). Es un reflejo de lo recetado aquí, no una conciliación;
    el texto lo dice. Sin cambiar dosis, criterios ni alertas.
  - Condiciones: diagnósticos de la historia clínica y los recientes de notas y recetas.
  - Estudios, Consentimientos y Consultas: conteo, último y «Ver» (filtra la línea de tiempo); «Solicitar firma»
    abre el consentimiento del paciente.
Sin claves nuevas ni datos nuevos. +1 prueba (143), tarjeta del Hub, caché receta-assist-v1.37, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.37.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.36</span></h1>', '<h1>Recetario <span class="spec-pill">v1.37</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (142 pruebas)", "Autodiagnóstico determinístico (143 pruebas)", 1)

d.rep('''    .exp-chips { display: flex; flex-wrap: wrap; gap: 5px; }
''', '''    .exp-chips { display: flex; flex-wrap: wrap; gap: 5px; }
    /* v1.37 · Plan Consultorio paso 3: ficha del paciente con alergias y medicamentos activos arriba */
    .exp-top { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
    .exp-top-card { background: var(--inset, var(--card)); border: 1px solid var(--line); border-radius: 12px; padding: 9px 10px; display: flex; flex-direction: column; gap: 6px; min-width: 0; }
    .exp-top-card.is-alerta { border-color: var(--danger-line); background: var(--danger-bg); }
    .exp-mini { font-size: 11.5px; color: var(--muted); }
    .exp-rows { display: flex; flex-direction: column; }
    .exp-row { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; column-gap: 8px; row-gap: 1px; padding: 7px 0; border-top: 1px solid var(--line); }
    .exp-row:first-child { border-top: 0; }
    .exp-row strong { grid-column: 1; font-size: 13px; }
    .exp-row span { grid-column: 1; color: var(--text-2); min-width: 0; overflow-wrap: anywhere; font-size: 12.5px; }
    .exp-row-acts { grid-column: 2; grid-row: 1 / span 2; display: flex; gap: 6px; }
    .exp-row-acts .btn { min-height: 34px; padding: 0 10px; }
    @media (max-width: 420px) { .exp-top { grid-template-columns: 1fr; } }
''', 1)

d.rep('''        $("exp-summary").innerHTML =
          `<div class="exp-chips">${chips.join("")}</div>` +
          `<div class="muted"><strong>Alergias:</strong> ${esc(alTxt)}</div>` +
          (dxs.length ? `<div class="muted"><strong>Diagnósticos recientes:</strong> ${esc(dxs.join(" · "))}</div>` : "") +
          (vitLast ? `<div class="muted"><strong>Últimos vitales (${esc(lastNota.fecha)}):</strong> ${esc(vitLast)}</div>` : "");
''', '''        /* v1.37 · Plan Consultorio paso 3: arriba alergias y medicamentos activos; luego condiciones, estudios, consentimientos y consultas */
        const alList = allergyDisplay(px.alergiasClases || [], px.alergiasTexto || "");
        const medsAct = medsActivosPx(px.id, new Date().toISOString().slice(0, 10));
        const conds = [];
        if (hcPx && Array.isArray(hcPx.diagnosticos)) hcPx.diagnosticos.forEach((dg) => {
          const t = dg && dg.texto ? dg.texto + (dg.cie10 && dg.cie10.codigo ? " (" + dg.cie10.codigo + ")" : "") : "";
          if (t && !conds.includes(t) && conds.length < 5) conds.push(t);
        });
        dxs.forEach((x) => { if (!conds.includes(x) && conds.length < 5) conds.push(x); });
        const vivos = (tipo) => todasEv.filter((e) => e.tipoEv === tipo && e.estado !== "anulada");
        const resEv = vivos("resultado"), estEv = vivos("estudio"), ciEv = vivos("consent"), notaEv = vivos("nota");
        $("exp-summary").innerHTML =
          `<div class="exp-chips">${chips.join("")}</div>` +
          `<div class="exp-top">` +
            `<div class="exp-top-card${alList.length ? " is-alerta" : ""}" data-exp-alergias><span class="mini-label" style="margin:0">Alergias</span>` +
              (alList.length ? `<div class="exp-chips">${alList.map((a) => `<span class="badge danger">${esc(a)}</span>`).join("")}</div>` : `<div class="muted">Ninguna registrada</div>`) +
            `</div>` +
            `<div class="exp-top-card" data-exp-meds><span class="mini-label" style="margin:0">Medicamentos activos</span>` +
              (medsAct.length
                ? `<div class="exp-chips">${medsAct.map((m) => `<span class="badge gold" title="${esc(m.det + " · hasta " + m.hasta)}">${esc(m.gen)}</span>`).join("")}</div><div class="exp-mini">Según la duración de las recetas emitidas aquí.</div>`
                : `<div class="muted">Sin recetas vigentes</div>`) +
            `</div>` +
          `</div>` +
          `<div class="exp-rows">` +
            `<div class="exp-row"><strong>Condiciones</strong><span>${conds.length ? esc(conds.join(" · ")) : "Sin diagnósticos registrados"}</span></div>` +
            `<div class="exp-row"><strong>Estudios</strong><span>${resEv.length} resultado(s)${resEv[0] ? " · último " + esc(resEv[0].fecha) + (resEv[0].estado === "urgente" ? " (con alteraciones)" : "") : ""} · ${estEv.length} solicitud(es)</span><div class="exp-row-acts"><button type="button" class="btn btn-secondary btn-sm" data-exp-ver="resultado">Ver</button></div></div>` +
            `<div class="exp-row"><strong>Consentimientos</strong><span>${ciEv.length}${ciEv[0] ? " · último " + esc(ciEv[0].fecha) : ""}</span><div class="exp-row-acts"><button type="button" class="btn btn-secondary btn-sm" data-exp-ver="consent">Ver</button><button type="button" class="btn btn-secondary btn-sm" data-exp-firma>Solicitar firma</button></div></div>` +
            `<div class="exp-row"><strong>Consultas</strong><span>${notaEv.length} nota(s)${notaEv[0] ? " · última " + esc(notaEv[0].fecha) : ""}</span><div class="exp-row-acts"><button type="button" class="btn btn-secondary btn-sm" data-exp-ver="nota">Ver</button></div></div>` +
            (vitLast ? `<div class="exp-row"><strong>Últimos vitales</strong><span>${esc(lastNota.fecha)} · ${esc(vitLast)}</span></div>` : "") +
          `</div>`;
''', 1)

d.rep('''      function renderExpediente() {''', '''      /* v1.37 · Medicamentos activos = renglones de recetas emitidas (no anuladas) del paciente cuyo tratamiento sigue
         en curso: fecha de la receta + días de tratamiento ≥ hoy. La receta más reciente manda (sin duplicar el genérico). */
      function medsActivosPx(pxId, hoyIso) {
        const out = [], vistos = {};
        const hoy = Date.parse(String(hoyIso || new Date().toISOString().slice(0, 10)).slice(0, 10) + "T00:00:00Z");
        ((stateRecetas && stateRecetas.items) || []).forEach((r) => {
          if (!r || r.estado === "anulada" || !r.paciente || r.paciente.id !== pxId || !r.fecha) return;
          const ini = Date.parse(String(r.fecha).slice(0, 10) + "T00:00:00Z");
          if (!isFinite(ini)) return;
          (r.items || []).forEach((it) => {
            const dias = Number(it && it.dias) || 0;
            if (!it || !it.gen || dias <= 0) return;
            const fin = ini + (dias - 1) * 86400000;
            if (fin < hoy) return;
            const k = String(it.gen).toLowerCase();
            if (vistos[k]) return;
            vistos[k] = 1;
            out.push({
              gen: String(it.gen), folio: r.folio || "",
              det: [it.dosis, Number(it.freqH) > 0 ? "c/" + it.freqH + " h" : "", dias + " día(s) desde " + String(r.fecha).slice(0, 10)].filter(Boolean).join(" · "),
              hasta: new Date(fin).toISOString().slice(0, 10)
            });
          });
        });
        return out.slice(0, 12);
      }

      function renderExpediente() {''', 1)

d.rep('''      if ($("btn-exp-consent")) $("btn-exp-consent").addEventListener("click", () => openConsent(null, expPxId));''',
      '''      if ($("btn-exp-consent")) $("btn-exp-consent").addEventListener("click", () => openConsent(null, expPxId));
      /* v1.37 · accesos del resumen del expediente: «Ver» filtra la línea de tiempo y «Solicitar firma» abre el consentimiento */
      if ($("exp-summary")) $("exp-summary").addEventListener("click", (e) => {
        const ver = e.target.closest && e.target.closest("[data-exp-ver]");
        if (ver) {
          expFilter = ver.dataset.expVer;
          renderExpediente();
          const tl = $("exp-timeline");
          if (tl && typeof tl.scrollIntoView === "function") tl.scrollIntoView({ block: "nearest" });
          return;
        }
        if (e.target.closest && e.target.closest("[data-exp-firma]")) openConsent(null, expPxId);
      });''', 1)

d.rep('''        expFilter = "todo";
        renderAll();
        $("modal-expediente").classList.add("open");
      }''', '''        expFilter = "todo";
        renderAll();
        $("modal-expediente").classList.add("open");
        renderExpediente(); /* v1.37 · la ficha se pinta al abrir (antes salía vacía hasta el siguiente renderAll) */
      }''', 1)
d.rep('          get "allergyDisplay"() { return allergyDisplay; },', '''          get "allergyDisplay"() { return allergyDisplay; },
          get "medsActivosPx"() { return medsActivosPx; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("143. v1.37 Ficha del paciente: medicamentos activos por duración de recetas emitidas (sin anuladas, vencidas ni de otro paciente)", () => {
          const sR = stateRecetas;
          try {
            stateRecetas = { nextFolio: 9, items: [
              { estado: "emitida", fecha: "2026-12-10", paciente: { id: "px-t143" }, folio: "R-000003", items: [{ gen: "Losartán", dosis: "50 mg", freqH: 24, dias: 30 }, { gen: "Paracetamol", dosis: "500 mg", freqH: 8, dias: 3 }] },
              { estado: "anulada", fecha: "2026-12-12", paciente: { id: "px-t143" }, folio: "R-000004", items: [{ gen: "Amoxicilina", dosis: "500 mg", freqH: 8, dias: 7 }] },
              { estado: "emitida", fecha: "2026-12-12", paciente: { id: "otro" }, folio: "R-000005", items: [{ gen: "Metformina", dosis: "850 mg", freqH: 12, dias: 30 }] }
            ] };
            const hoy = medsActivosPx("px-t143", "2026-12-14").map((m) => m.gen);
            const ultimoDia = medsActivosPx("px-t143", "2027-01-08").map((m) => m.gen);
            const vencido = medsActivosPx("px-t143", "2027-01-09").length;
            const enCurso = medsActivosPx("px-t143", "2026-12-12").map((m) => m.gen);
            return JSON.stringify(hoy) === JSON.stringify(["Losartán"]) && JSON.stringify(ultimoDia) === JSON.stringify(["Losartán"]) && vencido === 0 &&
              JSON.stringify(enCurso) === JSON.stringify(["Losartán", "Paracetamol"]) && !!document.getElementById("exp-summary");
          } finally { stateRecetas = sR; }
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.36", "Recetario v1.37", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.36";', 'const CACHE_NAME = "receta-assist-v1.37";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.36"', 'version: "v1.37"', 1).replace('"142 pruebas"', '"143 pruebas"', 1)
assert nb != blk and 'v1.37' in nb and '143 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.36'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.36'", "'receta-assist-v1.37'")
e.rep("Recetario v1.36: 65 plantillas", "Recetario v1.37: 65 plantillas", 1)
e.rep("y 142/142 pruebas (Consultorio Lite", "y 143/143 pruebas (Consultorio Lite", 1)
e.rep("/142\\/142 pruebas aprobadas/", "/143\\/143 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.36 | 142 |", "| receta | Recetario | v1.37 | 143 |", 1)
c.rep("acciones directas `#accion=<id>` desde el Hub [12, tras el PIN] +", "acciones directas `#accion=<id>` desde el Hub [12, tras el PIN] + ficha del paciente con alergias y medicamentos activos arriba [`medsActivosPx`: recetas emitidas vigentes por duración] +", 1)
c.save()
