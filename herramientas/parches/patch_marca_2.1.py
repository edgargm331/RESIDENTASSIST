# -*- coding: utf-8 -*-
"""Marca 2.1 · Una sola voz (24 dic 2026, docs/MARCA.md). Segunda pasada del rebrand, ya con la app en la mano.

  · Letra: ni letra de máquina ni mayúsculas forzadas en etiquetas, notas, recetas y dosis. La auditoría encontró Consolas en 9 apps y Arial en los
    números de Ritmo (los botones no heredaban la letra). Las fuentes nuevas ya traen ≥ ≤ → ₂ ⁺ Δ β ✓ (herramientas/marca/fuentes.py).
  · Orden: casillas de una misma fila a la misma altura, botones chicos en un renglón, sin resplandores en la tarjeta de dictado y una sola pestaña activa.
  · «Las 5 de hoy» y los simulacros de ENARM y MIR ya no enseñan el diagnóstico en la etiqueta antes de contestar (decía «Abdomen agudo · Apendicitis aguda»).
  · Texto: 20 títulos decían «indicaciones,seguras» sin espacio; «CANDADOS JS», «OFFLINE» y compañía se leen en español y en minúsculas.
Las alertas clínicas en mayúsculas («⛔ ACTIVAR CÓDIGO MATER») NO se tocan: son énfasis de seguridad. Sin cambios clínicos, de dosis, datos ni claves.

Uso:  python herramientas/parches/patch_marca_2.1.py      (las fuentes van aparte: fuentes.py)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _version_apps import A, D, ROOT, TODAS, cambia, guarda, sube_todas

CAPA = '''
/* =====================================================================
   Marca 2.1 · Una sola voz (24 dic 2026 · docs/MARCA.md)
   Notas, recetas, dosis y etiquetas en Commissioner: ni letra de máquina ni mayúsculas forzadas.
   La letra ya trae ≥ ≤ → ₂ ⁺ Δ β ✓ y cifras que alinean en columna (herramientas/marca/fuentes.py).
   ===================================================================== */
body:not(.ra-ritmo) { --mono: var(--font); }
body :is(code, kbd, samp, pre) { font-family: var(--font); }
/* Cifras tabulares solo donde se comparan en columna o corren (tablas y cronómetros); lo demás, con su espaciado natural */
body :is(table td, .timer-display, .timer-val, .rec-timer, .exam-bar .clock) { font-variant-numeric: tabular-nums; }
body :is(.metric-val, .m-val, .kpi-num, .kpi .v, .tile-val, .rol-num, .rol-d, .pv-num, .nr-count, .hc-prog-pill, small.hc-prog, .tabular, .badge, .chip small, .score, .hbtn-px, .tpl-chip, .stepper-wrap input, .heat-cell b, .countdown b, .qmap button, .meta-item b, .hero-index, .cie-code) {
  font-variant-numeric: normal;
}
body :is(.output-box, .nota-output, #nota-output, #note-final-text, #sbar-output, #rx-preview, .ai-prev-text) {
  font-size: 13.5px !important; /* algunas la llevan escrita en la etiqueta, a 12.5 */
  line-height: 1.56;
  letter-spacing: 0;
}
body :is(.timer-display, .timer-val) { letter-spacing: -0.01em; }

/* Etiquetas: se leen como texto, no como letrero */
body :is(.tag, .mini-label, .spec-pill, .metric-label, .m-lbl, .pv-sec, .pv-meta-k, .mini-head, .hc-group, .nota-pdf-lbl, .rol-day-h, .ai-prev-lbl, .ai-split-col h5, .inset .field, .kpi .k, .rol-cell small, .q-meta,
  .clf-lat-lbl, .clf-svg-cap, .clf-mlbl, .clf-nv-title, .clf-nv-lbl, .mg-tpl-esp-head, .tpl-esp-head, .rasl-sug-lbl, .ra-r-sec h4, table th) {
  text-transform: none;
  letter-spacing: 0;
}
body [style*="text-transform:uppercase"] { text-transform: none !important; }
body .tag { font-size: 12px; font-weight: 600; }
body :is(.mini-label, .hc-group) { font-size: 13.5px; font-weight: 650; }
body :is(.pv-sec, .nota-pdf-lbl, .mini-head, .rol-day-h, .clf-nv-title, .mg-tpl-esp-head, .tpl-esp-head, .ai-prev-lbl, .ai-split-col h5) { font-size: 13px; font-weight: 650; }
body :is(.metric-label, .m-lbl, .pv-meta-k, .clf-lat-lbl, .clf-svg-cap, .clf-mlbl, .clf-nv-lbl, table th) { font-size: 12.5px; font-weight: 600; }
body .rol-cell small { font-size: 10.5px; }

/* Orden: en una misma fila las casillas quedan a la misma altura, aunque una etiqueta ocupe dos renglones */
body :is(.grid-2, .grid-3, .grid-4, .lab-grid, .field-duo, .rahc-grid) > :is(.field, .rahc-field) { justify-content: flex-end; }
body .lab-grid { row-gap: 14px; }
body .lab-grid > .field { margin-top: 0; }
/* Botones y enlaces chicos en un renglón; los títulos reparten sus palabras */
body .section-hdr h2 { text-wrap: balance; }
body .section-hdr > :is(.link-gold, .tag, .badge, .btn),
body .btn-ghost-gold.btn-sm { flex: none; white-space: nowrap; }
body .btn-trio:has(> .btn-primary.btn-sm:first-child) { grid-template-columns: repeat(2, minmax(0, 1fr)); }
body .btn-trio > .btn-primary.btn-sm:first-child { grid-column: 1 / -1; }
body .chips { align-items: center; }
/* un enlace dentro de una frase no abre un hueco; su zona para tocar sigue siendo de 44 px */
body .page-sub .link-gold { position: relative; display: inline; min-height: 0 !important; padding: 0; font-size: inherit; line-height: inherit; }
body .page-sub .link-gold::after { content: ""; position: absolute; inset: -12px -6px; }
body .quick-search-wrap + div:has(> .btn-primary) { margin-top: 12px !important; }
body .alert + .section-hdr { margin-top: 18px; }
body summary:has(> .sum-text) { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
body summary > .sum-text { flex: 1; min-width: 0; }
body summary > .chev { flex: none; }
/* Superficies lisas: sin resplandor en el dictado, y la pestaña activa se marca sin gastar el dorado */
body .rec-card { background: var(--card); }
body :is(.rec-mic, .hero-mic) { background: var(--gold); }
body .rec-mic { box-shadow: 0 0 0 7px var(--gold-soft); }
body .seg button.active { background: var(--tint-2, var(--inset)); color: var(--gold-text); box-shadow: inset 0 0 0 1px var(--line-2); }
'''

RITMO = '''
/* v2.2 · Marca 2.1: una sola voz. Etiquetas sin mayúsculas forzadas, superficies lisas y un solo oro por pantalla (el botón +) */
.eyebrow { font-size: 12.5px; font-weight: 600; letter-spacing: 0; text-transform: none; }
.eyebrow::first-letter { text-transform: uppercase; }
.now-badge { font-size: 11.5px; font-weight: 650; letter-spacing: 0; text-transform: none; }
.stat-label { font-size: 12px; font-weight: 600; letter-spacing: 0; text-transform: none; }
.wd-dow { font-size: 10px; font-weight: 600; letter-spacing: 0; }
.now-card { background: color-mix(in srgb, var(--nc, #8a6218) 58%, #14110b); box-shadow: none; }
.now-blob-1, .now-blob-2 { display: none; }
.btn-primary, .dock-tab.active, .btn-focus-main, .apply-pill, .act-card.done .act-check { box-shadow: none; }
.dock-tab.active { background: var(--accent); color: var(--accent-fg); }
.empty-badge { background: var(--accent); }
.toast { left: 16px; right: 16px; width: fit-content; max-width: min(440px, calc(100vw - 32px)); margin: 0 auto; border-radius: 18px; transform: translateY(10px); }
.toast.show { transform: none; }
/* Cifras que alinean solo en cronómetros; en horas y fechas, el espaciado natural */
.pr-label, .wd-num, .now-time, .now-meta, .act-meta, .act-meta-item, .sem-eje, .sem-fecha span, .sem-total b, .sem-total small, .horas-lista b, .m-cell, .habito-n b, .stat-value { font-variant-numeric: normal; }
'''

# Etiquetas decorativas escritas en mayúsculas: solo dentro de <span class="tag|q-meta|fr-tag">, nunca en alertas
ROTULOS = {"OFFLINE": "Sin internet", "CANDADOS JS": "Candados de seguridad", "PROTOCOLO": "Protocolo", "ART. 29–30 RIS": "RIS art. 29–30", "ADULTO + PED": "Adulto + Ped", "ACCIÓN RÁPIDA": "Acción rápida",
           "CANDADO RENAL / K⁺": "Candado renal / K⁺", "CANDADO EMBARAZO": "Candado de embarazo", "CANDADO EDAD / PESO": "Candado edad / peso", "PISO MI": "Piso de MI", "PEDIATRÍA": "Pediatría",
           "FISIOLOGÍA OBS": "Fisiología obstétrica", "VENCIDAS": "Vencidas", "NUEVAS": "Nuevas", "ACTIVO": "Activo", "ADULTO": "Adulto", "AUDITADO": "Auditado", "RACHA": "Racha", "HOY": "Hoy"}


def textos():
    rot = coma = 0
    for app in TODAS:
        d = D("apps/%s/index.html" % app)
        for a, b in ROTULOS.items():
            d.txt, n = re.subn(r'(<span\b[^>]*class="(?:tag|tag tag-gold|q-meta|fr-tag)"[^>]*>)' + re.escape(a) + r"(</span>)", lambda m: m.group(1) + b + m.group(2), d.txt); rot += n
        d.txt, n = re.subn(r',<br />(<span class="gold-text">)', r', <br />\1', d.txt); coma += n
    assert rot == 69 and coma == 20, ("rótulos", rot, "comas", coma)
    # la unidad va dentro de la etiqueta: suelta, cada pedazo ocupaba su propio renglón
    D("apps/uci/index.html").rep('<label class="field">Cantidad (<span id="inf-amt-u">mg</span>)<input', '<label class="field"><span>Cantidad (<span id="inf-amt-u">mg</span>)</span><input', 1)
    u = D("apps/urg/index.html")
    u.txt, n = re.subn(r'(<label class="field"[^>]*>)(Dosis objetivo \(<span id="pump-unit-lbl">mcg/kg/min</span>\)|Cantidad en mezcla \(<span id="pump-amt-unit">mg</span>\))(\s*<input)', r"\1<span>\2</span>\3", u.txt); assert n == 2, n
    # al cambiar de modo la app reescribe ese texto («Dosis objetivo» / «Velocidad de bomba»): ahora vive un nivel más adentro
    u.rep('$("pump-input-label").childNodes[0].textContent', '$("pump-input-label").firstElementChild.childNodes[0].textContent', 1)
    D("apps/receta/index.html").rep('id="btn-vault-create">Crear mi cuenta y generar código de recuperación</button>', 'id="btn-vault-create">Crear mi cuenta</button>', 1)


TEMA = """/** Antes de contestar solo se ve el área («Abdomen agudo»): el tema completo («… · Apendicitis aguda») regalaba la respuesta. */
%(s)sfunction temaTag(c, abierto) {
%(s)s  const area = c.subtema.indexOf(" · ") > 0 ? c.subtema.split(" · ")[0] : "", tema = abierto ? c.subtema : area;
%(s)s  return tema ? '<span class="tag">' + esc(tema) + "</span>" : "";
%(s)s}
%(s)s"""


def tema_sin_respuesta():
    """La etiqueta del caso decía el diagnóstico antes de responder: en «Las 5 de hoy» y en los simulacros de ENARM y MIR (USMLE ya no lo hacía)."""
    for app in ("enarm", "mir"):
        d = D("apps/%s/index.html" % app)
        d.rep("    function vinetaHtml(c, extra) {\n", "    " + TEMA % {"s": "    "} + "function vinetaHtml(c, extra, abierto) {\n", 1)
        viejo = """'</span><span class="tag">' + esc(c.subtema) + "</span>" + ("""; d.rep(viejo, """'</span>' + temaTag(c, abierto) + (""", 1)
        d.rep("      h += vinetaHtml(c);\n", '      h += vinetaHtml(c, "", resp);\n', 1)
    p = D("diagnostico/index.html")
    p.rep("      function renderQuestion() {\n", "      " + (TEMA % {"s": "      "}).replace("const ", "var ") + "function renderQuestion() {\n", 1)
    p.rep("""        h += '    <span class="tag">' + esc(item.caso.subtema) + '</span>';\n""", "        h += '    ' + temaTag(item.caso, answered);\n", 1)


def contadores():
    """«PREGUNTA 1 DE 3 DEL CASO» → «Pregunta 1 de 3 del caso», y sus marcas."""
    M = [(">PREGUNTA '", ">Pregunta '"), (">REACTIVO '", ">Reactivo '"), (">PARTE '", ">Parte '"), (" DEL CASO<", " del caso<"), (" DEL CASO'", " del caso'"), (' · MARCADO"', ' · Marcado"'), (' · MARCADA"', ' · Marcada"'),
         (' · RESERVA (NO CUENTA)"', ' · Reserva (no cuenta)"'), (' · CON DUDA"', ' · Con duda"'), (' · EN BLANCO"', ' · En blanco"')]
    for app, total in (("enarm", 6), ("usmle", 6), ("mir", 9)):
        d = D("apps/%s/index.html" % app); k = 0
        for a, b in M: k += d.txt.count(a); d.txt = d.txt.replace(a, b)
        d.txt, n = re.subn(r'\(e\.n \+ 1\) \+ " DE " \+ ((?:e\.)?c\.reactivos\.length)', r'(e.n + 1) + " de " + \1', d.txt); assert n == 2, (app, "de", n)
        assert k == total, (app, "contadores", k)


def capas():
    ds = D("core/ra-ds-1.0.css"); assert "Marca 2.1" not in ds.txt; ds.txt = ds.txt.rstrip("\n") + "\n" + CAPA
    r = D("apps/ritmo/styles.css"); assert "Marca 2.1" not in r.txt
    r.rep("  text-rendering: optimizeLegibility;\n}\n\n.hidden", "  text-rendering: optimizeLegibility;\n}\nbutton, input, select, textarea { font-family: inherit; } /* sin esto, los números de los botones salían en Arial */\n\n.hidden", 1)
    r.rep(".mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.8rem !important; }", ".mono { font-variant-numeric: tabular-nums; font-size: 0.8rem !important; }", 1)
    r.txt = r.txt.rstrip("\n") + "\n" + RITMO


COND = ('const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); '
        'return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none");')
COND_RITMO = ("const b = document.createElement('button'); document.body.append(b); const f = getComputedStyle(b).fontFamily; b.remove(); "
              "return /Commissioner/.test(f) && getComputedStyle(document.querySelector('.eyebrow')).textTransform === 'none';")
ENTRADA = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "_entrada_2.1.txt"), encoding="utf-8").read().strip() if os.path.exists(os.path.join(ROOT, "docs", "_entrada_2.1.txt")) else ""

if __name__ == "__main__":
    textos(); tema_sin_respuesta(); contadores(); capas()
    guarda(sube_todas("Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", COND, "Marca 2.1 [una sola letra con ≥ → ₂ ⁺, casillas alineadas y etiquetas en minúsculas]", por_app={"ritmo": COND_RITMO}), ENTRADA)
