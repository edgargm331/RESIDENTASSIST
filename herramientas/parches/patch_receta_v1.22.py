# Recetario v1.21 -> v1.22: hoja de plantilla por padecimiento más legible. Solo presentación. 99 -> 100 pruebas.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el rediseño de Recetas el mismo día.
# - Cada fármaco en tarjeta: genérico en grande, presentación aparte y datos en píldoras (dosis, vía, c/ h, días, surtir).
# - Indicaciones línea por línea con viñeta dorada; «Acudir a Urgencias…» en rojo.
# - Diagnóstico con CIE-10 en píldora y fuente en recuadro tenue.
# Mismos datos y mismas plantillas: sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "receta", "index.html"); W = os.path.join(ROOT, "apps", "receta", "sw.js")
s = rd(H)
E = lambda t: eol(s, t)

s = rep(s, "</style>", E(
    "\n    /* v1.22 · Hoja de plantilla legible (solo presentación) */\n"
    "    .tpl-med { display: flex; flex-direction: column; gap: 8px; }\n"
    "    .tpl-med-hd { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 8px; }\n"
    "    .tpl-med-gen { font-family: var(--font-display, Georgia, serif); font-size: 17px; font-weight: 600; letter-spacing: -0.01em; color: var(--text); }\n"
    "    .tpl-med-pres { font-size: 12.5px; color: var(--muted); }\n"
    "    .tpl-chips { display: flex; flex-wrap: wrap; gap: 6px; }\n"
    "    .tpl-chip { display: inline-flex; align-items: center; gap: 4px; padding: 3px 9px; border-radius: 999px; background: var(--inset, rgba(127,127,127,0.08)); border: 1px solid var(--line); color: var(--text); font-size: 12.5px; font-weight: 600; font-variant-numeric: tabular-nums; }\n"
    "    .tpl-chip.is-gold { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }\n"
    "    .tpl-med-ind { font-size: 13px; color: var(--muted); line-height: 1.4; }\n"
    "    .tpl-med-ind.is-warn { color: var(--warn-ink); }\n"
    "    .tpl-dx { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-size: 15px; color: var(--text); }\n"
    "    .tpl-ind { display: flex; flex-direction: column; gap: 6px; }\n"
    "    .tpl-ind-row { display: grid; grid-template-columns: 14px minmax(0, 1fr); gap: 8px; font-size: 14px; line-height: 1.45; color: var(--text); }\n"
    "    .tpl-ind-row::before { content: \"\"; width: 6px; height: 6px; border-radius: 50%; background: var(--gold); margin: 8px 0 0 4px; }\n"
    "    .tpl-ind-row.is-danger { color: var(--danger-ink); }\n"
    "    .tpl-ind-row.is-danger::before { background: var(--danger-ink); }\n"
    "    .tpl-src { font-size: 12px; line-height: 1.45; color: var(--muted); padding: 8px 12px; border-radius: 12px; background: var(--inset, rgba(127,127,127,0.06)); border: 1px solid var(--line); margin: 0; }\n"
    "  ") + "</style>")

# Ayudantes de presentación (antes de openTplSheet)
s = rep(s, E("      function openTplSheet(t, propia) {\n"), E(
    "      /* v1.22 · Presentación de la hoja de plantilla (mismos datos; solo cambia cómo se ven) */\n"
    "      function tplMedHtml(it, opt) {\n"
    "        opt = opt || {};\n"
    "        const chips = [`<span class=\"tpl-chip is-gold\">${esc(it.dosis)}</span>`, `<span class=\"tpl-chip\">Vía ${esc(it.via)}</span>`,\n"
    "          `<span class=\"tpl-chip\">c/${esc(it.freqH)} h</span>`, `<span class=\"tpl-chip\">${esc(it.dias)} días</span>`];\n"
    "        if (!opt.sinSurtir) chips.push(`<span class=\"tpl-chip\">Surtir ${esc(it.cant)}</span>`);\n"
    "        return `<div class=\"tpl-med-hd\"><strong class=\"tpl-med-gen\">${opt.opcional ? \"Opcional: \" : \"\"}${esc(it.gen)}</strong><span class=\"tpl-med-pres\">${esc(it.pres)}</span></div>` +\n"
    "          `<div class=\"tpl-chips\">${chips.join(\"\")}</div>` +\n"
    "          (it.ind ? `<div class=\"tpl-med-ind\">${esc(it.ind)}</div>` : \"\") +\n"
    "          (it.libre && !opt.opcional ? `<div class=\"tpl-med-ind is-warn\">Sin verificación de alertas</div>` : \"\");\n"
    "      }\n"
    "      function tplDxHtml(t) {\n"
    "        return `<div><span class=\"mini-label\">Diagnóstico</span><div class=\"tpl-dx\"><span>${esc(t.diag)}</span>${t.cie10 ? `<span class=\"badge gold\">CIE-10 ${esc(t.cie10)}</span>` : \"\"}</div></div>`;\n"
    "      }\n"
    "      function tplIndHtml(indic) {\n"
    "        const filas = String(indic || \"\").split(/\\n+/).map((x) => x.trim()).filter(Boolean);\n"
    "        return `<div><span class=\"mini-label\">Indicaciones</span><div class=\"tpl-ind\">` +\n"
    "          filas.map((x) => `<div class=\"tpl-ind-row${/^Acudir a Urgencias/i.test(x) ? \" is-danger\" : \"\"}\">${esc(x)}</div>`).join(\"\") + `</div></div>`;\n"
    "      }\n"
    "      function openTplSheet(t, propia) {\n"))

# Hoja de plantilla de adulto / propia
s = rep(s,
    '        const fila = (it) => `<div class="list-item"><strong>${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · Surtir ${esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}${it.libre ? " · Sin verificación de alertas" : ""}</div></div>`;',
    '        const fila = (it) => `<div class="list-item tpl-med">${tplMedHtml(it)}</div>`;')
s = rep(s,
    '        if (t.diag) h += `<div><span class="mini-label">Diagnóstico</span><div>${esc(t.diag)}${t.cie10 ? " · CIE-10 " + esc(t.cie10) : ""}</div></div>`;',
    '        if (t.diag) h += tplDxHtml(t);')
s = rep(s,
    '<div><strong>Opcional: ${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · Surtir ${esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}</div></div></label>`; });',
    '<div class="tpl-med" style="flex:1;min-width:0">${tplMedHtml(it, { opcional: true })}</div></label>`; });')
s = rep(s,
    '        if (t.indic) h += `<div><span class="mini-label">Indicaciones</span><div class="muted" style="white-space:pre-line">${esc(t.indic)}</div></div>`;',
    '        if (t.indic) h += tplIndHtml(t.indic);', 2)
s = rep(s,
    '        h += `<p class="muted" style="font-size:12px;margin:0">${propia ? "Plantilla propia cifrada en tu cuenta." : "Fuente: " + esc(t.fuente) + "."} Se carga editable; tú decides la dosis final.</p>`;',
    '        h += `<p class="tpl-src">${propia ? "Plantilla propia cifrada en tu cuenta." : "<strong>Fuente:</strong> " + esc(t.fuente) + "."} Se carga editable; tú decides la dosis final.</p>`;')

# Hoja pediátrica (por peso)
s = rep(s,
    'return it ? `<div class="list-item"><strong>${esc(it.gen)} — ${esc(it.pres)}</strong><div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días${x.unidad ? "" : " · Surtir " + esc(it.cant)}${it.ind ? " · " + esc(it.ind) : ""}</div></div>` : ""; }).join("");',
    'return it ? `<div class="list-item tpl-med">${tplMedHtml(it, { sinSurtir: !!x.unidad })}</div>` : ""; }).join("");')
s = rep(s,
    '        h += `<div><span class="mini-label">Diagnóstico</span><div>${esc(t.diag)}${t.cie10 ? " · CIE-10 " + esc(t.cie10) : ""}</div></div>`;',
    '        h += tplDxHtml(t);')
s = rep(s,
    '        h += `<p class="muted" style="font-size:12px;margin:0">Fuente: ${esc(t.fuente)}. Peso y edad solo calculan la dosis: no se guardan en el paciente. Se carga editable; tú decides la dosis final.</p>`;',
    '        h += `<p class="tpl-src"><strong>Fuente:</strong> ${esc(t.fuente)}. Peso y edad solo calculan la dosis: no se guardan en el paciente. Se carga editable; tú decides la dosis final.</p>`;')

# Prueba 100
s = rep(s, E("\n        const passCount = res.filter((x) => x.pass).length;\n"), E(
    "        t(\"100. v1.22: hoja de plantilla legible (fármaco en tarjeta, datos en píldoras, indicaciones por línea, Urgencias en rojo) con texto escapado\", () => {\n"
    "          const it = { gen: \"Amoxicilina <b>\", pres: \"cápsulas de 500 mg\", dosis: \"1 cápsula (500 mg)\", via: \"oral\", freqH: 12, dias: 10, cant: 20, ind: \"completar los 10 días\" };\n"
    "          const d = document.createElement(\"div\");\n"
    "          d.innerHTML = tplMedHtml(it) + tplIndHtml(\"Hidratación abundante.\\nAcudir a Urgencias si: dificultad para respirar.\") + tplDxHtml({ diag: \"Faringoamigdalitis\", cie10: \"J03.0\" });\n"
    "          const d2 = document.createElement(\"div\"); d2.innerHTML = tplMedHtml(it, { sinSurtir: true, opcional: true });\n"
    "          return d.querySelectorAll(\".tpl-chip\").length === 5 && d.querySelector(\".tpl-chip.is-gold\").textContent === \"1 cápsula (500 mg)\" &&\n"
    "            d.querySelector(\".tpl-med-gen\").textContent === \"Amoxicilina <b>\" && !d.querySelector(\".tpl-med-gen b\") &&\n"
    "            d.querySelectorAll(\".tpl-ind-row\").length === 2 && d.querySelectorAll(\".tpl-ind-row.is-danger\").length === 1 &&\n"
    "            d.querySelector(\".tpl-dx .badge\").textContent === \"CIE-10 J03.0\" &&\n"
    "            d2.querySelectorAll(\".tpl-chip\").length === 4 && d2.querySelector(\".tpl-med-gen\").textContent.indexOf(\"Opcional: \") === 0;\n"
    "        });\n"
    "\n        const passCount = res.filter((x) => x.pass).length;\n"))

s = bump(s, [
    ("/* Recetario v1.21 · Tema Base44", "/* Recetario v1.22 · Tema Base44"),
    ('<h1>Recetario <span class="spec-pill">v1.21</span></h1>', '<h1>Recetario <span class="spec-pill">v1.22</span></h1>'),
    ("Autodiagnóstico determinístico (99 pruebas)", "Autodiagnóstico determinístico (100 pruebas)"),
    ("Ejecutar pruebas (99)", "Ejecutar pruebas (100)"),
    ('const VERSION = "1.21";', 'const VERSION = "1.22";'),
])
wr(H, s)
w = rd(W)
w = rep(w, "Recetario v1.21", "Recetario v1.22")
w = rep(w, 'const CACHE_NAME = "receta-assist-v1.21";', 'const CACHE_NAME = "receta-assist-v1.22";')
wr(W, w)
print("ok receta v1.22 (100 pruebas)")
